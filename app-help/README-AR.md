# مساعد المساعدة جوه التطبيقات + التقييمات

نفس مساعد الموقع، بس جوه Baseline PMP وWaypoint 107 وBenchmark GISP. بيشتغل من غير نت، ومابيقولش أسعار ولا عروض ولا أرقام محافظ (زي قاعدة 23 ديسمبر 2026: التطبيق بيعرض السعر الأصلي بس في صفحة الشراء).

## الملفات

| الملف | وظيفته |
| --- | --- |
| `tp-help.js` | الواجهة والبحث والتقييم. ملف واحد، والتنسيق جواه. |
| `minisearch.min.js` | مكتبة البحث (مفتوحة المصدر، رخصة MIT، ومعاها `minisearch-LICENSE.txt`). |
| `dist/<app>/tp-help-data.js` | الأسئلة والإجابات بتاعة التطبيق ده، متولّدة من `kb.js` و`guides.js` بتوع الموقع. |
| `build.py` | يعيد توليد `dist/` بعد أي تعديل في أسئلة الموقع: `python3 app-help/build.py` |
| `demo.html` | تجربة على الكمبيوتر: `app-help/demo.html?app=waypoint107&lang=ar` |
| `test/` | اختبارات المساعد (`node test/app-help.test.js`، محتاج `npm i jsdom`) وخادم التقييمات (`node test/feedback-worker.test.mjs`). |

## التركيب في كل تطبيق (3 خطوات)

1. انسخ محتوى `dist/<app>/` (4 ملفات) جوه فولدر `www` بتاع التطبيق.
2. في `index.html` ضيف قبل `app.js`:

   ```html
   <script src="minisearch.min.js"></script>
   <script src="tp-help-data.js"></script>
   <script src="tp-help.js"></script>
   ```

3. في صفحة الدعم (في Baseline 2.7.4 اسمها `contactPanel()` في `app.js`) ضيف زرار:

   ```js
   `<button class="btn primary" data-act="tp-help">${t("ask_assistant")}</button>`
   ```

   وفي مكان التعامل مع الضغطات:

   ```js
   TPHelp.open({
     lang: S.uiLang,                        // لغة الواجهة
     version: REL.version,                  // 1.0.0
     platform: window.NativeBridge ? NativeBridge.platform : "windows",
     deviceId: DEVICE,                      // بيتحط في رسالة واتساب بس لو العميل سابها متعلّمة
     whatsapp: C.support.whatsapp,
     email: "info@trigpointstudio.com",
     onBuy: () => { location.hash = "#support"; },   // صفحة الشراء والتفعيل
     hideBuy: PLAY                          // نسخة Google Play: من غير إجابة الشراء
   });
   ```

   الأسماء دي (`S.uiLang` و`REL` و`DEVICE` و`PLAY` و`contactPanel`) من كود Baseline 2.7.4. في نسخ 1.0.0 وفي Waypoint وGISP ممكن تختلف شوية، وهظبطها لما أشوف الكود.

## التقييمات

- في آخر المحادثة (وبعد 3 أسئلة) المساعد بيطلب تقييم 1–5 نجوم + ملاحظة + وسيلة تواصل اختيارية + الأسئلة اللي مالقاش لها إجابة (بموافقة العميل).
- لو مفيش نت بيتحفظ على الجهاز، ويتبعت أول ما النت يرجع.
- بيوصل لـ`POST https://count.trigpointstudio.com/feedback` (خادم counter، ملف `counter/src/feedback.js`) ويتحفظ في نفس قاعدة D1.
- تشوفه في `https://count.trigpointstudio.com/review/feedback`، ودي محمية بنفس Cloudflare Access بتاع صفحة المراجعة.
- مابيتخزنش IP ولا رقم الجهاز. بيتخزن بس اسم التطبيق ونسخته والمنصة واللغة والتقييم والنص.

## النشر (خطوتك، مش متعمل)

بعد ما توافق: `cd counter && npx wrangler deploy` (نفس الأمر اللي بتنشر بيه خادم counter). الجدول بيتعمل لوحده أول مرة.
