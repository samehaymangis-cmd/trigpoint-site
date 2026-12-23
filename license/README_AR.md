# خادم التراخيص (Trigpoint License Server)

عامل Cloudflare صغير بيفعّل التطبيقات أوتوماتيك بعد الدفع على Polar. مش منشور لسه، ومش بيغيّر حاجة في الموقع.

## بيعمل إيه

- العميل يدفع على Polar، وPolar يديله كود ترخيص (License Key).
- يلصق الكود في شاشة التفعيل في التطبيق.
- الخادم يتأكد من الكود عند Polar، ويطبّق القاعدة: أندرويد واحد + ويندوز واحد لكل كود، ونقلتين في السنة.
- يرجّع للتطبيق «تذكرة» موقّعة (ECDSA P-256) مربوطة برقم الجهاز ونوعه، ويبعتله النسخة الكاملة مشفّرة بمفتاح خاص بالترخيص ده.
- الاسترجاع (Refund) بيوقف الكود في أول فحص للتطبيق بعدها (الفحص كل 7 أيام لما يلاقي نت، والخادم يسأل Polar مرة في اليوم بالكتير).
- البيع اليدوي (واتساب أو تحويل): من صفحة `/admin` تطلّع كود `TS-XXXX-XXXX-XXXX-XXXX` يشتغل بنفس الطريقة من غير Polar.

## الواجهة (نفس اللي جوه vault.js في Baseline PMP 2.7.4)

| الطلب | المحتوى | الرد |
| --- | --- | --- |
| `POST /api/activate` | `{code, device, app, ver, plat?}` | `{token}` أو `{error: invalid_code / device_limit / revoked / server}` |
| `GET /api/pack` | `Authorization: Bearer <token>` | `BLP1` + iv + AES-GCM(gzip JSON `{lic, ver, data}`)، والـAAD هو `lic` |
| `POST /api/check` | `{token}` | `{status:"active", current}` أو `{error: revoked / device_removed}` |
| `POST /api/deactivate` | `{token}` | `{ok:true}` (يفضّي الخانة، وتتحسب نقل) |
| `POST /webhook/polar` | أحداث Polar الموقّعة | سجل الطلبات، وإيقاف الكود لما الميزة تتسحب |
| `GET /admin/` | أداة التفعيل (بتتثبّت على الموبايل والكمبيوتر، بكلمة `ADMIN_TOKEN`) | بيع يدوي بتاب لكل تطبيق والباقة، بحث، تفضية خانة، إيقاف، تصدير |

- `plat` اختياري: `android` أو `win`. لو التطبيق مابعتوش، الخادم يعرفه من User-Agent (WebView أندرويد أو Electron ويندوز). التطبيق نفسه بيرفض تذكرة نوعها غير نوعه.
- التذكرة فيها: `{v:1, app, dev, plat, lic, buyer, wk, iat}`. `wk` = مفتاح المحتوى ملفوف بـ SHA-256("baseline-dk|app|lic|dev").
- أسماء التطبيقات (appId) زي ما هي جوه التطبيقات: `baseline-pmp`، `waypoint107`، `benchmarkgisp`.

## أداة التفعيل على الموبايل والكمبيوتر (`/admin/`)

صفحة الإدارة بقت تطبيق صغير بيتثبّت (PWA) على أندرويد وويندوز، فيه تاب لكل تطبيق: Baseline PMP وWaypoint 107 وBenchmark GISP، وتاب للباقة، وتاب للبحث والإدارة.

- **التثبيت:** افتح `https://license.trigpointstudio.com/admin/` من Chrome على الموبايل ← القايمة ← «تثبيت التطبيق» أو «إضافة إلى الشاشة الرئيسية». على الكمبيوتر من Chrome أو Edge: زرار التثبيت في شريط العنوان.
- **أول مرة على كل جهاز:** تلصق `ADMIN_TOKEN` مرة واحدة وتختار رقم سري (6 أرقام أو أكتر). الكلمة بتتحفظ على الجهاز مشفّرة بالرقم السري (PBKDF2 600 ألف مرة + AES-GCM)، و5 محاولات غلط بتمسحها. الأداة بتتقفل لوحدها لو سبتها 5 دقايق.
- **كل بيعة:** تختار التاب، تكتب الاسم ورقم الواتساب، المبلغ بيتملى لوحده (بالجنيه أو بالدولار)، تختار طريقة الدفع، وتدوس «اطلع كود التفعيل». بيطلع كود `TS-...` ورسالة جاهزة، وزرار يفتح واتساب على رقم المشتري بالرسالة.
- **الباقة:** 3 أكواد (كود لكل تطبيق) في رسالة واحدة، والمبلغ بيتسجل مرة واحدة.
- **البحث:** برقم الموبايل (حتى من غير كود الدولة)، أو الكود، أو الاسم. منه تفضّي خانة أندرويد أو ويندوز، أو توقف كود، أو ترجّعه.
- **التصدير:** ملف CSV بكل المبيعات والأجهزة يفتح في Excel.
- **المفاتيح:** مفتاح التوقيع عمره ما بيوصل للموبايل. الموبايل شايل كلمة الإدارة بس (مشفّرة)، ولو اتسرق تغيّرها من Cloudflare: `npx wrangler secret put ADMIN_TOKEN`.
- **حماية زيادة (مستحسن):** حط `/admin/*` ورا Cloudflare Access بكود على إيميل support، زي صفحة /review.
- مصدر الصفحة في `license/admin/`. بعد أي تعديل: `node license/tools/build-admin.mjs` (بيكتب `src/admin-assets.js`).
- اختبار الواجهة: `node --no-warnings license/test/ui-serve.mjs` وفي نافذة تانية `node --no-warnings license/test/ui.mjs` (محتاج `npm i jsdom`).

- **رفع محتوى إصدار:** من «بحث وإدارة» ← «رفع محتوى إصدار جديد»، تختار full.json بتاع التطبيق. الأداة بتضغطه على الجهاز وترفعه على `/admin/api/upload-pack` (نفس نتيجة `tools/make-pack.mjs`) ويبقى الإصدار الحالي.

ملفات التفعيل القديمة (`.w107lic` و`.bgisplic` و`.baseline`) لسه شغالة احتياطي من أدوات البائع. برنامج الويندوز `activation-center/` بيجمع الاتنين: تاب «أكواد الخادم» وتاب لأداة البائع بتاعة كل تطبيق (من ملف HTML على الجهاز، من غير ما يقرا المفاتيح). البناء: `npm i` ثم `npx electron-builder --win --x64 --dir` ثم `node tools-set-icon.mjs "dist/win-unpacked/Trigpoint Activation.exe" build/icon.ico`. الاختبار على Linux: `xvfb-run -a npx electron --no-sandbox test/run.js`. خطوات النشر بالتفصيل في `activation-center/DEPLOY_AR.txt`.

## الاختبار

```
node --no-warnings license/test/run.mjs
```

45 اختبار بـ Polar وهمي وقاعدة بيانات في الذاكرة، والتطبيق متمثّل بنفس خطوات vault.js (فحص التوقيع، فك المفتاح، فك التشفير، فك الضغط). واتجرّب كمان جوه بيئة Cloudflare المحلية (`wrangler dev`) بمحتوى 1.3 ميجا: التفعيل والتحميل والفحص والنقل شغالين.

## الإعداد (مرة واحدة)

### عليك إنت في Polar
1. افتح حساب Polar باسم المنظمة Trigpoint Studio، وكمّل التحقق وحساب السحب (Stripe) ببنك في نفس دولتك.
2. اعمل ميزة License Key لكل تطبيق (3 ميزات)، ببادئة بحروف كبيرة (مثلاً WP107 وGISP وPMP)، من غير مدة انتهاء، ومن غير حد تفعيلات (الخادم هو اللي بيحدد الأجهزة)، وقفّل إن العميل يلغي التفعيل من البوابة.
3. اعمل منتج «مرة واحدة» لكل تطبيق بسعره، وربط بيه ميزته. واعمل منتج للتلات تطبيقات مربوط بالتلات ميزات.
4. ابعت للجلسة: Organization ID، ورقم كل ميزة (benefit id)، ورابط Checkout لكل منتج.
5. اعمل Organization Access Token بصلاحية `license_keys:write` (ده سر، يتحط في Cloudflare بس).
6. بعد ما العامل يتنشر: Webhook على `https://license.trigpointstudio.com/webhook/polar` بالأحداث `order.paid` و`order.refunded` و`benefit_grant.revoked`، وخد الـ secret (whsec_...).

### في Cloudflare (جلسة بمتصفحك أو إنت)
```
cd license
npx wrangler d1 create trigpoint-license        # حط الـ id في wrangler.toml
npx wrangler kv namespace create PACKS           # حط الـ id في wrangler.toml
npx wrangler d1 execute trigpoint-license --remote --file=schema.sql
npx wrangler secret put SERVER_KEY_JWK
npx wrangler secret put PACK_SECRET
npx wrangler secret put POLAR_TOKEN
npx wrangler secret put POLAR_WEBHOOK_SECRET
npx wrangler secret put ADMIN_TOKEN
npx wrangler deploy
```
- `SERVER_KEY_JWK`: المفتاح الخاص اللي نصّه العام موجود في التطبيق باسم `serverKeyJwk`. لو المفتاح الخاص بتاع PMP موجود عندك من أداة التراخيص بتاعة التطبيق، استخدمه. لو مش موجود: `node tools/make-keys.mjs` يعمل زوج جديد، والنص العام يتحط في التطبيق في الإصدار الجاي.
- كل المفاتيح دي تتحفظ نسخة منها بره الجهاز، ومتتحطش في GitHub.
- املأ في wrangler.toml: `POLAR_ORG_ID`، وأرقام الميزات في `APPS`.
- `/admin`: الأحسن تحطه ورا Cloudflare Access زي صفحة /review، غير كلمة `ADMIN_TOKEN`.

### المحتوى المدفوع لكل إصدار
محادثة التطبيق تطلّع ملف `full.json` بالشكل `{"ver":"2.7.4","data":{...}}` (نفس `data` اللي بيتحط في ملف الترخيص). بعدين:
```
node tools/make-pack.mjs baseline-pmp full.json
```
والأداة تطبع 3 أوامر رفع على KV. الملف ده فيه المحتوى المدفوع كله: ممنوع يتحط في GitHub أو الموقع.

لكل إصدار جديد: نفس الخطوة برقم الإصدار الجديد، و`current:<app>` يتغير، والتطبيقات المفعّلة تحمّل المحتوى الجديد في أول فحص.

### حدود الخطة المجانية
Workers المجاني: 10 مللي ثانية معالجة لكل طلب. بناء حزمة 1.3 ميجا أخد حوالي 3.5 مللي ثانية في الاختبار. لو المحتوى المضغوط بقى أكبر بكتير (أكتر من حوالي 3 ميجا)، ممكن نحتاج خطة Workers المدفوعة.
