CREATE TABLE IF NOT EXISTS counts (k TEXT PRIMARY KEY, n INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS daily  (k TEXT NOT NULL, d TEXT NOT NULL, n INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (k, d));
-- Community tools form (/contribute). The worker also creates this table itself on first use.
CREATE TABLE IF NOT EXISTS submissions (id INTEGER PRIMARY KEY AUTOINCREMENT, created TEXT NOT NULL, lang TEXT, status TEXT NOT NULL DEFAULT 'new', email TEXT NOT NULL, data TEXT NOT NULL, ip_day TEXT, note TEXT, updated TEXT);
CREATE INDEX IF NOT EXISTS submissions_ip_day ON submissions (ip_day);
CREATE INDEX IF NOT EXISTS submissions_status ON submissions (status, created);

-- Ratings from the in-app help assistant (POST /feedback). The worker also creates this table itself on first use.
CREATE TABLE IF NOT EXISTS feedback (id INTEGER PRIMARY KEY AUTOINCREMENT, created TEXT NOT NULL, app TEXT NOT NULL, version TEXT, platform TEXT, lang TEXT, stars INTEGER NOT NULL, text TEXT, contact TEXT, unanswered TEXT, ip_day TEXT);
CREATE INDEX IF NOT EXISTS feedback_app ON feedback (app, id);
CREATE INDEX IF NOT EXISTS feedback_ip_day ON feedback (ip_day);
