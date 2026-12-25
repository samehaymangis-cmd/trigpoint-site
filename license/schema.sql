-- Trigpoint license server (Cloudflare D1). One row per purchase code, one row per activated device.
-- Apply once:  npx wrangler d1 execute trigpoint-license --remote --file=license/schema.sql
-- The worker also creates these tables itself on first use.

-- A purchase code for one app: a Polar license key, or a manual code (TS-...) issued from /admin.
CREATE TABLE IF NOT EXISTS licenses (
  lic          TEXT PRIMARY KEY,          -- public license id written into the app's token (random, not the code)
  code         TEXT NOT NULL UNIQUE,      -- the code the buyer types
  app          TEXT NOT NULL,             -- baseline-pmp | waypoint107 | benchmarkgisp
  source       TEXT NOT NULL,             -- polar | manual
  status       TEXT NOT NULL DEFAULT 'active', -- active | revoked
  polar_key_id TEXT,                      -- Polar license key id (source = polar)
  customer_id  TEXT,                      -- Polar customer id
  buyer        TEXT,                      -- name or email shown inside the app (watermark)
  email        TEXT,
  note         TEXT,
  created      TEXT NOT NULL,
  polar_checked TEXT,                     -- last time Polar confirmed the key (UTC ISO)
  phone        TEXT,                      -- manual sales: buyer's WhatsApp number
  amount       REAL,                      -- manual sales: amount paid (a bundle's price is shared over its codes)
  currency     TEXT,                      -- EGP | USD | SAR ...
  method       TEXT,                      -- InstaPay, Vodafone Cash, ...
  bundle       TEXT,                      -- same id on the codes of one bundle sale
  ref          TEXT,                      -- discount code the buyer used (LAUNCH10, a marketer's code, ...)
  commission_pct REAL                     -- the marketer's rate when the sale was made
);
CREATE INDEX IF NOT EXISTS licenses_email ON licenses (email);
CREATE INDEX IF NOT EXISTS licenses_polar ON licenses (polar_key_id);

-- Devices: at most one active Android and one active Windows device per license.
CREATE TABLE IF NOT EXISTS devices (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  lic         TEXT NOT NULL,
  device      TEXT NOT NULL,              -- the app's Device ID
  plat        TEXT NOT NULL,              -- android | win | other
  ver         TEXT,                       -- app version at activation
  activated   TEXT NOT NULL,
  last_seen   TEXT,
  removed     TEXT,                       -- set when the slot is freed
  removed_by  TEXT                        -- user (counts as a transfer) | admin (does not count)
);
CREATE INDEX IF NOT EXISTS devices_lic ON devices (lic, removed);

-- Orders reported by Polar webhooks (the purchase record).
CREATE TABLE IF NOT EXISTS orders (
  id        TEXT PRIMARY KEY,             -- Polar order id
  created   TEXT NOT NULL,
  email     TEXT,
  product   TEXT,
  amount    INTEGER,                      -- smallest currency unit, as Polar sends it
  currency  TEXT,
  status    TEXT NOT NULL DEFAULT 'paid', -- paid | refunded
  raw       TEXT,
  ref       TEXT,                         -- discount code used at Polar's checkout
  commission_pct REAL                     -- the marketer's rate when the sale was made
);

-- Marketers: each has a discount code for buyers and earns a commission on what the buyer actually paid.
CREATE TABLE IF NOT EXISTS partners (
  code              TEXT PRIMARY KEY,      -- letters and digits only (Polar's rule), upper case
  name              TEXT NOT NULL,
  phone             TEXT,
  discount_pct      REAL NOT NULL DEFAULT 20,
  commission_pct    REAL NOT NULL DEFAULT 20,
  polar_discount_id TEXT,                  -- the same code made as a Polar discount
  active            INTEGER NOT NULL DEFAULT 1,
  note              TEXT,
  created           TEXT NOT NULL
);

-- Webhook log and a small per-IP limit for /api/activate.
CREATE TABLE IF NOT EXISTS events (id TEXT PRIMARY KEY, type TEXT, received TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS hits (k TEXT PRIMARY KEY, n INTEGER NOT NULL, until INTEGER NOT NULL);
