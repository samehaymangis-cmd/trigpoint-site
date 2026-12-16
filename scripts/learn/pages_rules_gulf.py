# Drone rules in Kuwait, Qatar, Bahrain and Oman, plus a Gulf/Egypt/USA comparison page.
# Facts read 2026-12-15 on the regulators' own pages; news items are labelled as reported and linked.
from src import *
C = '2026-12-15'

QA_UA = ('QCAA — Unmanned aircraft (drones)', 'https://www.caa.gov.qa/ar/UA-Drones')
QA_LAW = ('QCAA — Drone law, Law No. 10 of 2026 (published 20 July 2026)', 'https://www.caa.gov.qa/ar/node/14343')
QA_PEN = ('The Peninsula — QCAA explains the new drone law (30 July 2026)', 'https://thepeninsulaqatar.com/article/30/07/2026/civil-aviation-authority-explains-key-provisions-of-new-law-regulating-drones')
QA_KT = ('Khaleej Times / Reuters — Qatar to allow drones in designated areas (30 September 2026)', 'https://www.khaleejtimes.com/gulf/qatar-allow-drones-use-designated-areas')
OM_CAA = ('Oman CAA — Unmanned aircraft systems (UAS/drone)', 'https://caa.gov.om/en/services/flight-safety/airworthiness-1/unmanned-aircraft-systems-uas-drone')
OM_101 = ('Oman CAA — CAR-101 Air Recreation Activities, Rev 02 (PDF)', 'https://www.caa.gov.om/upload/files/CAR%20101%20-%20Air%20Recreation%20Activities%20-%20FINAL%20v0.11%20-%20JNC%20-%20211121.pdf')
OM_TOO = ('Times of Oman — CAA resumes drone permits (25 May 2026)', 'https://timesofoman.com/article/172230-civil-aviation-authority-announces-resumption-of-drone-and-paragliding-permits')
OM_OBS = ('Oman Observer — CAA-approved training certificate for drone operators', 'https://www.omanobserver.om/article/1154006/oman/community/drone-operators-must-have-caa-approved-training-certificate')
BH_MTT = ('Bahrain Ministry of Transportation and Telecommunications — Civil aviation laws and regulations', 'https://www.mtt.gov.bh/caa-laws-and-regulations')
KW_DGCA = ('Kuwait civil aviation — Unmanned aircraft systems (drones)', 'https://kas2.dgca.gov.kw/kasd/aviation-safety-department/unmanned-aircraft-systems-drones/')
KW_LAW = ('Kuwait Times / KUNA — Civil aviation chief on Decree-Law 89 of 2026 (13 September 2026)', 'https://kuwaittimes.com/article/49708/kuwait/other-news/civil-aviation-chief-drone-law-a-step-to-boost-aviation-safety/')
KW_BAN = ('Kuwait Times — Interior ministry reaffirms the drone ban (15 September 2026)', 'https://kuwaittimes.com/article/49809/kuwait/moi-reiterates-nationwide-ban-on-drones-and-aerial-photography/')
GCAA_SD = ('GCAA — Safety Decision 2026-03, Issue 03 (PDF)', 'https://www.gcaa.gov.ae/en/epublication/EPublications/Safety%20Decisions/2026/2035-SAFETY%20DECISION%202026-03%20-%20TEMPORARY%20SUSPENSION%20OF%20UNMANNED%20AIRCRAFT%20SYSTEMS%20DRONES%20LIGHT%20SPORT%20AIRCRAFT%20AND%20BALLOON%20-%20ISSUE%2003.pdf')

GULF = ['drone-rules-gulf', 'drone-rules-saudi-arabia', 'drone-rules-uae', 'drone-rules-kuwait', 'drone-rules-qatar', 'drone-rules-bahrain', 'drone-rules-oman', 'drone-rules-egypt', 'drone-rules-usa', 'drone-practice-test']

def rel(me):
    return [s for s in GULF if s != me][:7]

def P(slug, title, crumb, desc, h1, eyebrow, lead, body, faq, src, img):
    return dict(title=title, crumb=crumb, desc=desc, h1=h1, eyebrow=eyebrow, lead=lead, body=body, faq=faq,
                app='waypoint', checked=C, sources=src, related=rel(slug), img=img)

WARN_AR = '<p class="lp-note"><b>تنبيه 2026:</b> عدد من دول الخليج أوقف الطيران بالدرون أو قيّده لأسباب أمنية منذ مارس 2026، وتتغير القرارات بسرعة. تأكد من الوضع الحالي لدى الجهة المختصة قبل أي رحلة.</p>'
WARN_EN = '<p class="lp-note"><b>2026 notice:</b> several Gulf states suspended or limited drone flying for security reasons from March 2026, and the decisions change quickly. Check the current position with the regulator before any flight.</p>'
WARN_UR = '<p class="lp-note"><b>2026 کی اطلاع:</b> مارچ 2026 سے کئی خلیجی ممالک نے سیکیورٹی کی وجہ سے ڈرون پرواز روک دی یا محدود کر دی، اور فیصلے جلدی بدلتے ہیں۔ پرواز سے پہلے متعلقہ ادارے سے موجودہ صورتحال ضرور معلوم کریں۔</p>'

# ---------------- Kuwait ----------------
KW_AR = WARN_AR + '''<p>في الكويت، الطيران بالدرون تنظمه <b>الهيئة العامة للطيران المدني</b>، ومنذ مارس 2026 تطبّق <b>وزارة الداخلية</b> حظرًا على تشغيل الدرون والتصوير الجوي في كل البلاد.</p>
<h2>هل الطيران بالدرون مسموح في الكويت الآن؟</h2>
<p>لا. في 15 سبتمبر 2026 أكدت وزارة الداخلية أن التصوير الجوي وتشغيل الطائرات بدون طيار <b>ما زالا ممنوعين في جميع أنحاء الكويت حتى إشعار آخر</b>، وأن المخالف تُتخذ ضده الإجراءات القانونية (كما نشرته Kuwait Times).</p>
<h2>المرسوم بقانون رقم 89 لسنة 2026</h2>
<p>بحسب ما نقلته كونا عن رئيس الهيئة العامة للطيران المدني (13 سبتمبر 2026)، المرسوم ينظم استخدام الطائرات بدون طيار والطائرات الرياضية الخفيفة والرياضات الجوية، ويعمل به من تاريخ نشره في الجريدة الرسمية «الكويت اليوم»، وأهم ما فيه:</p>
<ul><li>لا يجوز استخدام الطائرة قبل الحصول على <b>موافقة وزارة الداخلية</b>.</li>
<li>لا يجوز تشغيلها داخل الكويت بدون <b>ترخيص تشغيل من الهيئة العامة للطيران المدني</b>.</li>
<li>يُمنع قيادة الطائرة أو المساعدة في تشغيلها بدون <b>رخصة</b>.</li>
<li>نظام متكامل للتسجيل والترخيص والتصاريح، وعقوبات تشمل الحبس والغرامة.</li></ul>
<p>لم نتمكن من قراءة النص الرسمي للمرسوم، ولذلك لم نذكر أرقام الغرامات، لأن المصادر الإخبارية اختلفت فيها.</p>
<h2>اللائحة والنماذج على موقع الطيران المدني</h2>
<ul><li>اللائحة: <b>KCASR 22 (أنظمة الطائرات بدون طيار)</b>، صدرت 29/09/2019 وسارية من 05/01/2020.</li>
<li>نموذج رقم 1288: طلب تسجيل نظام طائرة بدون طيار.</li>
<li>نموذج رقم 1289: طلب تجديد شهادة مشغّل أنظمة الطائرات بدون طيار.</li>
<li>التسجيل الإلكتروني للدرون مكتوب عليه «قريبًا» على صفحة الهيئة، ومعها خريطة للمناطق المحظورة.</li></ul>
<p>بتجهز لرخصة طيار درون؟ جرّب <a href="/learn/ar/drone-practice-test">الاختبار التجريبي المجاني</a>، وشوف <a href="/learn/ar/drone-rules-gulf">مقارنة قوانين الدرون في الخليج</a>.</p>
{{CTA}}'''

KW_EN = WARN_EN + '''<p>Drones in Kuwait are regulated by the <b>Public Authority of Civil Aviation</b>, and since March 2026 the <b>Ministry of Interior</b> has banned drone operation and aerial photography nationwide.</p>
<h2>Can you fly a drone in Kuwait right now?</h2>
<p>No. On 15 September 2026 the Ministry of Interior reaffirmed that aerial photography and drone operation <b>remain banned across Kuwait until further notice</b>, with legal action against violators (as reported by Kuwait Times).</p>
<h2>Decree-Law No. 89 of 2026</h2>
<p>According to the civil aviation chief, quoted by KUNA on 13 September 2026, the decree-law regulates drones, light sport aircraft and air sports and took effect on publication in the official gazette, Kuwait Al-Youm. Its main points:</p>
<ul><li>No drone may be used before <b>Ministry of Interior approval</b>.</li>
<li>No drone may be operated in Kuwait without an <b>operating licence from the civil aviation authority</b>.</li>
<li>Flying a drone, or helping to operate one, without a <b>licence</b> is prohibited.</li>
<li>A single system for registration, licences and permits, with penalties that include prison and fines.</li></ul>
<p>We could not read the official text of the decree-law, so we give no fine amounts: news reports disagree on them.</p>
<h2>Regulation and forms on the civil aviation site</h2>
<ul><li>Regulation: <b>KCASR 22 (Unmanned Aircraft Systems)</b>, issued 29/09/2019, effective 05/01/2020.</li>
<li>Form 1288: application to register an unmanned aircraft system.</li>
<li>Form 1289: application to renew an unmanned aircraft systems operator certificate.</li>
<li>Online drone registration is marked “coming soon” on the authority’s page, next to a restricted-zones map.</li></ul>
<p>Studying for a drone licence? Try the <a href="/learn/en/drone-practice-test">free practice test</a>, or compare <a href="/learn/en/drone-rules-gulf">drone rules across the Gulf</a>.</p>
{{CTA}}'''

KW_UR = WARN_UR + '''<p>کویت میں ڈرون <b>پبلک اتھارٹی آف سول ایوی ایشن</b> کے قوانین کے تحت ہیں، اور مارچ 2026 سے <b>وزارتِ داخلہ</b> نے پورے ملک میں ڈرون اڑانے اور فضائی فوٹوگرافی پر پابندی لگا رکھی ہے۔</p>
<h2>کیا ابھی کویت میں ڈرون اڑا سکتے ہیں؟</h2>
<p>نہیں۔ 15 ستمبر 2026 کو وزارتِ داخلہ نے دوبارہ کہا کہ ڈرون اور فضائی فوٹوگرافی <b>اگلے اعلان تک پورے کویت میں ممنوع ہیں</b> (Kuwait Times کی رپورٹ)۔</p>
<h2>فرمان بقانون نمبر 89 سال 2026</h2>
<ul><li>ڈرون استعمال کرنے سے پہلے وزارتِ داخلہ کی منظوری ضروری ہے۔</li>
<li>سول ایوی ایشن کے آپریٹنگ لائسنس کے بغیر کویت میں ڈرون نہیں چلایا جا سکتا۔</li>
<li>لائسنس کے بغیر ڈرون اڑانا یا اس میں مدد کرنا منع ہے۔ سزاؤں میں قید اور جرمانہ شامل ہیں۔</li></ul>
<p>یہ نکات سول ایوی ایشن کے سربراہ کے بیان سے ہیں (KUNA، 13 ستمبر 2026)۔ سرکاری متن ہم نہیں پڑھ سکے، اس لیے جرمانے کی رقم نہیں لکھی۔</p>
<p>ضابطہ: KCASR 22، 29/09/2019 کو جاری، 05/01/2020 سے نافذ۔ رجسٹریشن فارم 1288 اور آپریٹر سرٹیفکیٹ کی تجدید فارم 1289۔</p>
{{CTA}}'''

KW_FAQ = {
'ar': [('هل الدرون ممنوع في الكويت؟', 'نعم حاليًا. وزارة الداخلية أكدت في 15 سبتمبر 2026 أن تشغيل الدرون والتصوير الجوي ممنوعان في كل الكويت حتى إشعار آخر.'),
       ('كيف أطلع تصريح درون في الكويت؟', 'المرسوم بقانون 89 لسنة 2026 يشترط موافقة وزارة الداخلية وترخيص تشغيل من الهيئة العامة للطيران المدني ورخصة للطيار. التسجيل الإلكتروني لم يُفتح بعد على صفحة الهيئة، فتواصل معها مباشرة.')],
'en': [('Are drones banned in Kuwait?', 'Yes, for now. On 15 September 2026 the Ministry of Interior said drone operation and aerial photography remain banned nationwide until further notice.'),
       ('How do I get a drone permit in Kuwait?', 'Decree-Law 89 of 2026 requires Ministry of Interior approval, an operating licence from the civil aviation authority and a pilot licence. Online registration is not open yet on the authority’s page, so contact it directly.')],
'ur': [('کیا کویت میں ڈرون ممنوع ہے؟', 'جی ہاں، فی الحال۔ وزارتِ داخلہ نے 15 ستمبر 2026 کو کہا کہ اگلے اعلان تک پورے کویت میں ڈرون اور فضائی فوٹوگرافی ممنوع ہے۔')],
}
KW_SRC = [KW_DGCA, KW_LAW, KW_BAN]

# ---------------- Qatar ----------------
QA_AR = WARN_AR + '''<p>في قطر، الطيران بالدرون تنظمه <b>الهيئة العامة للطيران المدني</b>، وصدر في 2026 <b>القانون رقم 10 لسنة 2026</b> بشأن الطائرات بدون طيار، ونشرته الهيئة على موقعها في 20 يوليو 2026.</p>
<h2>هل الطيران بالدرون مسموح في قطر الآن؟</h2>
<p>وزارة الداخلية حظرت استخدام الدرون في كل قطر في مارس 2026. وفي 30 سبتمبر 2026 نقلت رويترز عن الوزارة أنها ستسمح باستخدامه <b>في مناطق محددة وأوقات محددة</b>، بدون تفاصيل منشورة عن هذه المناطق. اسأل الجهات المختصة قبل الطيران.</p>
<h2>القانون رقم 10 لسنة 2026</h2>
<p>بحسب شرح الهيئة للقانون (The Peninsula، 30 يوليو 2026):</p>
<ul><li><b>تسجيل</b> كل الطائرات بدون طيار المشمولة بالقانون.</li>
<li>الأفراد: الحصول على <b>الترخيص وتصريح التشغيل</b> قبل الطيران.</li>
<li>الشركات: تراخيص وموافقات من الهيئة ومن الجهة الحكومية المسؤولة عن القطاع، و<b>تأمين</b> يغطي الأضرار.</li>
<li>الجهات الحكومية: تنسّق مع الهيئة للحصول على الموافقات.</li>
<li>اللائحة التنفيذية تُعلن لاحقًا عبر قنوات الهيئة.</li></ul>
<h2>شروط الهيئة على صفحة الطائرات بدون طيار</h2>
<ul><li>عمر المشغّل 18 سنة على الأقل.</li>
<li>الجهة المختصة تتقدم بخطاب تفويض، والشركة مسجلة في قطر.</li>
<li>حد أقصى 5 طائرات لكل جهة.</li>
<li>ممنوع تركيب قطع أو أجهزة إضافية على الطائرة.</li>
<li>وثيقة تأمين قبل التشغيل.</li>
<li>التقديم إلكترونيًا عبر بوابة الهيئة RPAS، وللاستفسار: UAS@caa.gov.qa أو 44557229.</li></ul>
<p>لم نتمكن من قراءة نص القانون نفسه (ملف PDF غير قابل للقراءة آليًا)، لذلك لم نذكر العقوبات.</p>
<p>تجهز لرخصة طيار؟ جرّب <a href="/learn/ar/drone-practice-test">الاختبار التجريبي المجاني</a>، وشوف <a href="/learn/ar/drone-rules-gulf">مقارنة قوانين الدرون في الخليج</a>.</p>
{{CTA}}'''

QA_EN = WARN_EN + '''<p>Drones in Qatar are regulated by the <b>Civil Aviation Authority (QCAA)</b>. In 2026 Qatar issued <b>Law No. 10 of 2026</b> on unmanned aircraft, which the QCAA published on its site on 20 July 2026.</p>
<h2>Can you fly a drone in Qatar right now?</h2>
<p>The Ministry of Interior banned drone use nationwide in March 2026. On 30 September 2026 Reuters reported that the ministry would allow drones <b>in designated areas and at set times</b>; the areas were not published. Ask the authorities before you fly.</p>
<h2>Law No. 10 of 2026</h2>
<p>As explained by the QCAA (The Peninsula, 30 July 2026):</p>
<ul><li>Every drone covered by the law must be <b>registered</b>.</li>
<li>Individuals need the <b>licence and operating permit</b> before flying.</li>
<li>Companies need licences and approvals from the QCAA and from the government body for their sector, plus <b>insurance</b> for damage.</li>
<li>Government bodies coordinate with the QCAA for approvals.</li>
<li>Executive regulations will be announced through QCAA channels.</li></ul>
<h2>QCAA requirements on its drone page</h2>
<ul><li>Operator aged 18 or over.</li>
<li>The applying entity sends an authorisation letter; companies must be registered in Qatar.</li>
<li>Up to 5 drones per entity.</li>
<li>No extra parts or devices fitted to the drone.</li>
<li>An insurance policy before operating.</li>
<li>Apply online through the QCAA RPAS portal; questions to UAS@caa.gov.qa or 44557229.</li></ul>
<p>We could not read the law’s own text (its PDF is not machine-readable), so penalties are not listed here.</p>
<p>Studying for a drone licence? Try the <a href="/learn/en/drone-practice-test">free practice test</a>, or compare <a href="/learn/en/drone-rules-gulf">drone rules across the Gulf</a>.</p>
{{CTA}}'''

QA_UR = WARN_UR + '''<p>قطر میں ڈرون <b>سول ایوی ایشن اتھارٹی (QCAA)</b> کے تحت ہیں، اور 2026 میں ڈرون کا <b>قانون نمبر 10 سال 2026</b> جاری ہوا (QCAA کی ویب سائٹ پر 20 جولائی 2026)۔</p>
<h2>کیا ابھی قطر میں ڈرون اڑا سکتے ہیں؟</h2>
<p>مارچ 2026 میں وزارتِ داخلہ نے ڈرون پر ملک گیر پابندی لگائی۔ 30 ستمبر 2026 کو Reuters کے مطابق وزارت نے <b>مخصوص علاقوں اور اوقات</b> میں اجازت دینے کا کہا۔ پرواز سے پہلے متعلقہ ادارے سے پوچھیں۔</p>
<h2>QCAA کی شرائط</h2>
<ul><li>ہر ڈرون کی رجسٹریشن، اور پرواز سے پہلے لائسنس اور اجازت نامہ۔</li>
<li>آپریٹر کی عمر کم از کم 18 سال۔</li>
<li>ہر ادارے کے لیے زیادہ سے زیادہ 5 ڈرون، اضافی پرزے لگانا منع۔</li>
<li>پرواز سے پہلے انشورنس۔ درخواست QCAA کے RPAS پورٹل پر؛ رابطہ: UAS@caa.gov.qa، 44557229۔</li></ul>
{{CTA}}'''

QA_FAQ = {
'ar': [('هل الدرون مسموح في قطر؟', 'حظرته وزارة الداخلية في مارس 2026، ثم أعلنت في سبتمبر 2026 السماح به في مناطق وأوقات محددة. القانون رقم 10 لسنة 2026 يشترط التسجيل والترخيص قبل الطيران.'),
       ('كيف أسجل الدرون في قطر؟', 'التقديم إلكترونيًا عبر بوابة RPAS في موقع الهيئة العامة للطيران المدني، ويشترط عمر 18 سنة ووثيقة تأمين. للاستفسار UAS@caa.gov.qa.')],
'en': [('Can I fly a drone in Qatar?', 'The Ministry of Interior banned drones in March 2026 and said in September 2026 it would allow them in designated areas at set times. Law No. 10 of 2026 requires registration and a licence before flying.'),
       ('How do I register a drone in Qatar?', 'Apply online through the QCAA RPAS portal. The operator must be 18 or over and hold insurance. Questions: UAS@caa.gov.qa.')],
'ur': [('کیا قطر میں ڈرون اڑانا جائز ہے؟', 'مارچ 2026 میں پابندی لگی، ستمبر 2026 میں مخصوص علاقوں اور اوقات میں اجازت کا اعلان ہوا۔ قانون 10 سال 2026 کے تحت رجسٹریشن اور لائسنس ضروری ہیں۔')],
}
QA_SRC = [QA_UA, QA_LAW, QA_PEN, QA_KT]

# ---------------- Bahrain ----------------
BH_AR = '''<p>في البحرين، الطيران المدني تابع لـ<b>وزارة المواصلات والاتصالات</b>، ولوائح الدرون فيها التوجيه رقم 1/17 «تشغيل الطائرات بدون طيار» ولائحة CAR006.</p>
<h2>هل الطيران بالدرون مسموح في البحرين الآن؟</h2>
<p><b>لا.</b> صفحة اللوائح في وزارة المواصلات والاتصالات تنص على أن <b>جميع أنشطة الطائرات بدون طيار والموافقات المتعلقة بها في المملكة معلّقة حتى إشعار آخر</b>، ويشمل ذلك تشغيل الدرون واستقبال طلبات التصاريح والموافقات.</p>
<ul><li>لا يمكن حاليًا التقديم على تصريح درون.</li>
<li>للاستفسار: drone.team@mtt.gov.bh.</li></ul>
<p>سنحدّث الصفحة عندما تعلن الوزارة استئناف الأنشطة.</p>
<p>تجهز لرخصة طيار؟ جرّب <a href="/learn/ar/drone-practice-test">الاختبار التجريبي المجاني</a>، وشوف <a href="/learn/ar/drone-rules-gulf">مقارنة قوانين الدرون في الخليج</a>.</p>
{{CTA}}'''

BH_EN = '''<p>Civil aviation in Bahrain sits under the <b>Ministry of Transportation and Telecommunications</b>. Its drone rules are Directive 1/17, “Operation of Unmanned Aerial Vehicles (UAV)”, and CAR006.</p>
<h2>Can you fly a drone in Bahrain right now?</h2>
<p><b>No.</b> The ministry’s regulations page says that <b>all drone activities and related approvals in the Kingdom of Bahrain are suspended until further notice</b>, including drone operations and the processing of permit and approval applications.</p>
<ul><li>You cannot apply for a drone permit at the moment.</li>
<li>Questions: drone.team@mtt.gov.bh.</li></ul>
<p>We will update this page when the ministry announces that activities have resumed.</p>
<p>Studying for a drone licence? Try the <a href="/learn/en/drone-practice-test">free practice test</a>, or compare <a href="/learn/en/drone-rules-gulf">drone rules across the Gulf</a>.</p>
{{CTA}}'''

BH_UR = '''<p>بحرین میں سول ایوی ایشن <b>وزارتِ ٹرانسپورٹیشن و ٹیلی کمیونیکیشن</b> کے تحت ہے۔</p>
<h2>کیا ابھی بحرین میں ڈرون اڑا سکتے ہیں؟</h2>
<p><b>نہیں۔</b> وزارت کے صفحے کے مطابق <b>اگلے اعلان تک بحرین میں ڈرون کی تمام سرگرمیاں اور منظوریاں معطل ہیں</b>، جن میں ڈرون اڑانا اور اجازت ناموں کی درخواستیں شامل ہیں۔</p>
<p>رابطہ: drone.team@mtt.gov.bh</p>
{{CTA}}'''

BH_FAQ = {
'ar': [('هل الدرون مسموح في البحرين؟', 'لا حاليًا. وزارة المواصلات والاتصالات علّقت جميع أنشطة الطائرات بدون طيار والموافقات حتى إشعار آخر.'),
       ('كيف أطلع تصريح درون في البحرين؟', 'استقبال طلبات التصاريح معلّق حاليًا. للاستفسار راسل drone.team@mtt.gov.bh.')],
'en': [('Are drones allowed in Bahrain?', 'Not at the moment. The Ministry of Transportation and Telecommunications has suspended all drone activities and approvals until further notice.'),
       ('How do I get a drone permit in Bahrain?', 'Permit applications are suspended for now. Contact drone.team@mtt.gov.bh for updates.')],
'ur': [('کیا بحرین میں ڈرون کی اجازت ہے؟', 'فی الحال نہیں۔ اگلے اعلان تک تمام سرگرمیاں اور منظوریاں معطل ہیں۔')],
}
BH_SRC = [BH_MTT]

# ---------------- Oman ----------------
OM_AR = WARN_AR + '''<p>في سلطنة عُمان، الطيران بالدرون تنظمه <b>هيئة الطيران المدني</b>. الهيئة أوقفت التصاريح في 2026 ثم أعلنت في 25 مايو 2026 <b>استئناف إصدار تصاريح تشغيل الطائرات بدون طيار</b> للاستخدام الحكومي والتجاري والترفيهي، <b>في المناطق الخضراء المحددة على منصة «سرب» فقط</b>، والقرار ساري حتى إشعار آخر (كما نشرته Times of Oman).</p>
<h2>إصدار موافقة تشغيل درون في الأجواء العُمانية</h2>
<p>بحسب صفحة الخدمة في الهيئة:</p>
<ul><li>الخدمة للجهات الحكومية والشركات، وللأفراد «مستقبلًا».</li>
<li>عمر المشغّل 18 سنة على الأقل (صورة جواز أو بطاقة).</li>
<li>نموذج الطلب AWR 033، مع خطاب من الجهة الراعية أو المتعاقدة، وخطاب من مقدم الطلب، ودليل التشغيل أو مواصفات الطائرة، وإحداثيات الموقع ومستوى الطيران.</li>
<li>دفع الرسوم قبل صدور الموافقة.</li>
<li>تعتمد مدة المعالجة على عدم ممانعة شرطة عُمان السلطانية وجهاز الأمن الداخلي وسلاح الجو السلطاني العُماني، ووزارة الإعلام عند التصوير.</li>
<li>اللائحة المرجعية: لائحة الطيران المدني CAR107.</li></ul>
<p>ونشرت Oman Observer تعميمًا للهيئة بأن مشغلي الدرون في المشاريع التجارية والحكومية يحتاجون <b>شهادة تدريب من جهة تدريب معتمدة من الهيئة</b> منذ 1 ديسمبر 2024.</p>
<h2>طائرات الهواة (موديل) حسب CAR-101</h2>
<ul><li>تشمل الطائرات من 100 جرام إلى 25 كجم (الجزء J).</li>
<li>كل الأنشطة الجوية الترفيهية تحتاج تصريحًا عسكريًا وأمنيًا (CAR 101.015).</li>
<li>الابتعاد 5.5 كم (3 أميال بحرية) على الأقل عن حدود أي مطار إلا بموافقة (101.211).</li>
<li>أقصى ارتفاع 400 قدم فوق سطح الأرض، وفي مدى الرؤية البصرية (101.223).</li>
<li>ممنوع الطيران ليلًا (101.217)، والرؤية 5.5 كم على الأقل (101.215).</li>
<li>من 15 إلى 25 كجم تحتاج اعتماد جمعية معتمدة (101.221).</li></ul>
<p>تجهز لرخصة طيار؟ جرّب <a href="/learn/ar/drone-practice-test">الاختبار التجريبي المجاني</a>، وشوف <a href="/learn/ar/drone-rules-gulf">مقارنة قوانين الدرون في الخليج</a>.</p>
{{CTA}}'''

OM_EN = WARN_EN + '''<p>Drones in Oman are regulated by the <b>Civil Aviation Authority (CAA)</b>. Permits were suspended in 2026; on 25 May 2026 the CAA announced it had <b>resumed drone operating permits</b> for government, commercial and recreational use, <b>only in the green zones shown on the “Serb” platform</b>, until further notice (as reported by Times of Oman).</p>
<h2>Approval to operate a drone in Omani airspace</h2>
<p>From the CAA service page:</p>
<ul><li>Open to government bodies and companies, and to individuals “in future”.</li>
<li>Operator aged 18 or over (passport or ID copy).</li>
<li>Form AWR 033, with a sponsor or contractor letter, an applicant letter, the operations manual or drone specifications, site coordinates and flight level.</li>
<li>Fees are paid before approval is issued.</li>
<li>Processing depends on no-objection letters from the Royal Oman Police, the Internal Security Service and the Royal Air Force of Oman, plus the Ministry of Information for filming.</li>
<li>Reference regulation: CAR107.</li></ul>
<p>Oman Observer reported a CAA circular requiring operators on commercial and government projects to hold a <b>training certificate from a CAA-approved training organisation</b> from 1 December 2024.</p>
<h2>Model aircraft for fun under CAR-101</h2>
<ul><li>Covers model aircraft from 100 g to 25 kg (Subpart J).</li>
<li>All air recreation needs military and security clearance (CAR 101.015).</li>
<li>Stay at least 5.5 km (3 nm) from any aerodrome boundary unless approved (101.211).</li>
<li>400 ft above ground at most, within visual line of sight (101.223).</li>
<li>No night flying (101.217); visibility at least 5.5 km (101.215).</li>
<li>15–25 kg needs approval from an approved association (101.221).</li></ul>
<p>Studying for a drone licence? Try the <a href="/learn/en/drone-practice-test">free practice test</a>, or compare <a href="/learn/en/drone-rules-gulf">drone rules across the Gulf</a>.</p>
{{CTA}}'''

OM_UR = WARN_UR + '''<p>عمان میں ڈرون <b>سول ایوی ایشن اتھارٹی</b> کے تحت ہیں۔ 25 مئی 2026 کو اتھارٹی نے حکومتی، تجارتی اور تفریحی ڈرون کے اجازت نامے <b>دوبارہ شروع</b> کیے، <b>صرف «سرب» پلیٹ فارم پر دکھائے گئے گرین زون میں</b> (Times of Oman کی رپورٹ)۔</p>
<h2>اہم شرائط</h2>
<ul><li>آپریٹر کی عمر کم از کم 18 سال؛ درخواست فارم AWR 033 پر، فیس منظوری سے پہلے۔</li>
<li>پولیس، داخلی سیکیورٹی اور فضائیہ کی عدم اعتراض ضروری؛ فلم بندی کے لیے وزارتِ اطلاعات بھی۔</li>
<li>تفریحی ماڈل طیارے (CAR-101): 400 فٹ تک، نظر کی حد میں، رات میں ممنوع، ایئرپورٹ سے کم از کم 5.5 کلومیٹر دور۔</li></ul>
{{CTA}}'''

OM_FAQ = {
'ar': [('هل الدرون مسموح في عُمان؟', 'نعم بتصريح. هيئة الطيران المدني استأنفت إصدار التصاريح في 25 مايو 2026، والطيران مسموح فقط في المناطق الخضراء على منصة سرب.'),
       ('ما شروط تصريح الدرون في عُمان؟', 'عمر 18 سنة، نموذج AWR 033 والمستندات، دفع الرسوم، وعدم ممانعة الجهات الأمنية. والمشغلون في المشاريع التجارية والحكومية يحتاجون شهادة تدريب معتمدة.')],
'en': [('Are drones allowed in Oman?', 'Yes, with a permit. The CAA resumed drone permits on 25 May 2026, and flying is allowed only in the green zones on the Serb platform.'),
       ('What do I need for a drone permit in Oman?', 'Be 18 or over, file form AWR 033 with the documents, pay the fees and get the security no-objections. Commercial and government operators also need a CAA-approved training certificate.')],
'ur': [('کیا عمان میں ڈرون کی اجازت ہے؟', 'جی ہاں، اجازت نامے کے ساتھ اور صرف «سرب» پلیٹ فارم کے گرین زون میں (25 مئی 2026 سے)۔')],
}
OM_SRC = [OM_CAA, OM_101, OM_TOO, OM_OBS]

# ---------------- Comparison ----------------
def row(cells):
    return '<tr>' + ''.join(f'<td>{c}</td>' for c in cells) + '</tr>'

def table(head, rows):
    return '<table><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr>' + ''.join(row(r) for r in rows) + '</table>'

def L(lang, slug, text):
    return f'<a href="/learn/{lang}/{slug}">{text}</a>'

GL_AR = WARN_AR + '<p>مقارنة سريعة لقوانين الدرون في دول الخليج ومصر وأمريكا، من صفحات الجهات الرسمية. اضغط اسم الدولة للتفاصيل والمصادر.</p>' + table(
 ['الدولة', 'الجهة', 'الوضع في ديسمبر 2026', 'أهم الشروط'], [
 [L('ar', 'drone-rules-saudi-arabia', 'السعودية'), 'الهيئة العامة للطيران المدني (GACA)', 'مسموح بالتسجيل والتصريح', 'منصة uas.gaca.gov.sa، 120 م، 8 كم من المطارات، رخصة RPC باختبار 60 سؤال'],
 [L('ar', 'drone-rules-uae', 'الإمارات'), 'الهيئة العامة للطيران المدني (GCAA)', 'تعليق مؤقت بقرار السلامة 2026-03 (آخر إصدار منشور 27 أبريل 2026)', 'منصة UAE Drones، مقيم 18+، 5 كجم، 400 قدم'],
 [L('ar', 'drone-rules-kuwait', 'الكويت'), 'الهيئة العامة للطيران المدني + وزارة الداخلية', 'ممنوع حتى إشعار آخر', 'مرسوم بقانون 89/2026: موافقة الداخلية وترخيص تشغيل ورخصة'],
 [L('ar', 'drone-rules-qatar', 'قطر'), 'الهيئة العامة للطيران المدني + وزارة الداخلية', 'مسموح في مناطق وأوقات محددة (سبتمبر 2026)', 'قانون 10/2026: تسجيل وترخيص، 18+، تأمين'],
 [L('ar', 'drone-rules-bahrain', 'البحرين'), 'وزارة المواصلات والاتصالات', 'معلّق حتى إشعار آخر', 'لا تُستقبل طلبات تصاريح حاليًا'],
 [L('ar', 'drone-rules-oman', 'عُمان'), 'هيئة الطيران المدني', 'التصاريح مستأنفة منذ 25 مايو 2026', 'المناطق الخضراء على منصة سرب، 18+، نموذج AWR 033'],
 [L('ar', 'drone-rules-egypt', 'مصر'), 'وزارة الدفاع', 'ممنوع بدون تصريح مسبق', 'قانون 216/2017: الحبس من سنة إلى 7 سنوات'],
 [L('ar', 'drone-rules-usa', 'أمريكا'), 'إدارة الطيران الفيدرالية (FAA)', 'مسموح', 'TRUST للهواة، Part 107 للعمل، 400 قدم، تسجيل من 250 جم'],
]) + '<p>بتجهز لرخصة طيار درون؟ جرّب <a href="/learn/ar/drone-practice-test">الاختبار التجريبي المجاني</a>.</p>{{CTA}}'

GL_EN = WARN_EN + '<p>A quick comparison of drone rules in the Gulf states, Egypt and the USA, from the regulators’ own pages. Tap a country for the details and sources.</p>' + table(
 ['Country', 'Regulator', 'Status, December 2026', 'Key requirements'], [
 [L('en', 'drone-rules-saudi-arabia', 'Saudi Arabia'), 'GACA', 'Allowed with registration and a permit', 'uas.gaca.gov.sa, 120 m, 8 km from airports, RPC licence with a 60-question test'],
 [L('en', 'drone-rules-uae', 'UAE'), 'GCAA', 'Temporary suspension under Safety Decision 2026-03 (latest published issue 27 April 2026)', 'UAE Drones platform, residents 18+, 5 kg, 400 ft'],
 [L('en', 'drone-rules-kuwait', 'Kuwait'), 'Civil aviation authority + Ministry of Interior', 'Banned until further notice', 'Decree-Law 89/2026: interior approval, operating licence, pilot licence'],
 [L('en', 'drone-rules-qatar', 'Qatar'), 'QCAA + Ministry of Interior', 'Allowed in designated areas at set times (Sept 2026)', 'Law 10/2026: registration and licence, 18+, insurance'],
 [L('en', 'drone-rules-bahrain', 'Bahrain'), 'Ministry of Transportation and Telecommunications', 'Suspended until further notice', 'No permit applications accepted for now'],
 [L('en', 'drone-rules-oman', 'Oman'), 'Civil Aviation Authority', 'Permits resumed 25 May 2026', 'Green zones on the Serb platform, 18+, form AWR 033'],
 [L('en', 'drone-rules-egypt', 'Egypt'), 'Ministry of Defence', 'Banned without prior permit', 'Law 216/2017: 1 to 7 years in prison'],
 [L('en', 'drone-rules-usa', 'USA'), 'FAA', 'Allowed', 'TRUST for fun, Part 107 for work, 400 ft, register from 250 g'],
]) + '<p>Studying for a drone licence? Try the <a href="/learn/en/drone-practice-test">free practice test</a>.</p>{{CTA}}'

GL_UR = WARN_UR + '<p>خلیجی ممالک، مصر اور امریکہ میں ڈرون قوانین کا مختصر موازنہ۔ تفصیل کے لیے ملک کے نام پر کلک کریں۔</p>' + table(
 ['ملک', 'ادارہ', 'دسمبر 2026 کی صورتحال'], [
 [L('ur', 'drone-rules-saudi-arabia', 'سعودی عرب'), 'GACA', 'رجسٹریشن اور اجازت نامے کے ساتھ اجازت'],
 [L('ur', 'drone-rules-uae', 'امارات'), 'GCAA', 'سیفٹی فیصلہ 2026-03 کے تحت عارضی معطلی'],
 [L('ur', 'drone-rules-kuwait', 'کویت'), 'سول ایوی ایشن + وزارتِ داخلہ', 'اگلے اعلان تک ممنوع'],
 [L('ur', 'drone-rules-qatar', 'قطر'), 'QCAA + وزارتِ داخلہ', 'مخصوص علاقوں اور اوقات میں اجازت'],
 [L('ur', 'drone-rules-bahrain', 'بحرین'), 'وزارتِ ٹرانسپورٹیشن', 'اگلے اعلان تک معطل'],
 [L('ur', 'drone-rules-oman', 'عمان'), 'سول ایوی ایشن اتھارٹی', '25 مئی 2026 سے اجازت نامے بحال'],
 [L('ur', 'drone-rules-egypt', 'مصر'), 'وزارتِ دفاع', 'پیشگی اجازت کے بغیر ممنوع'],
 [L('ur', 'drone-rules-usa', 'امریکہ'), 'FAA', 'اجازت'],
]) + '{{CTA}}'

GL_FAQ = {
'ar': [('في أي دول الخليج مسموح الطيران بالدرون الآن؟', 'في ديسمبر 2026: السعودية بالتسجيل والتصريح، وعُمان في المناطق الخضراء على منصة سرب، وقطر في مناطق وأوقات محددة. الكويت والبحرين أوقفتا الأنشطة، والإمارات علّقت التصاريح مؤقتًا. تأكد من الجهة المختصة قبل الطيران.')],
'en': [('Where in the Gulf can I fly a drone now?', 'As of December 2026: Saudi Arabia with registration and a permit, Oman in the green zones on the Serb platform, and Qatar in designated areas at set times. Kuwait and Bahrain have stopped drone activity, and the UAE has a temporary suspension. Check with the regulator before flying.')],
'ur': [('ابھی خلیج میں کہاں ڈرون اڑا سکتے ہیں؟', 'دسمبر 2026 تک: سعودی عرب (اجازت نامے کے ساتھ)، عمان (گرین زون میں)، قطر (مخصوص علاقوں اور اوقات میں)۔ پرواز سے پہلے متعلقہ ادارے سے تصدیق کریں۔')],
}
GL_SRC = [GACA_UAS, GCAA_SD, KW_BAN, KW_LAW, QA_LAW, QA_KT, BH_MTT, OM_TOO, EG_LAW, FAA_REC]

PAGES = {
'drone-rules-kuwait': {
 'ar': P('drone-rules-kuwait', 'قوانين الدرون في الكويت 2026: هل الطيران مسموح؟ وتصريح الطيران المدني', 'قوانين الدرون في الكويت',
         'هل الدرون ممنوع في الكويت؟ قرار وزارة الداخلية بالحظر حتى إشعار آخر، والمرسوم بقانون 89 لسنة 2026: موافقة الداخلية وترخيص التشغيل من الطيران المدني ورخصة الطيار.',
         'قوانين الدرون في الكويت 2026', 'الهيئة العامة للطيران المدني · وزارة الداخلية', 'الوضع الحالي للحظر، وما يشترطه المرسوم بقانون 89 لسنة 2026، ونماذج التسجيل.', KW_AR, KW_FAQ['ar'], KW_SRC, '/assets/share/kw-drone.jpg'),
 'en': P('drone-rules-kuwait', 'Kuwait Drone Rules 2026: Is Flying Allowed? Permits and Decree-Law 89', 'Drone rules in Kuwait',
         'Are drones banned in Kuwait? The Interior Ministry ban until further notice, and Decree-Law 89 of 2026: interior approval, a civil aviation operating licence and a pilot licence.',
         'Drone rules in Kuwait, 2026', 'Civil aviation · Ministry of Interior', 'The current ban, what Decree-Law 89 of 2026 requires, and the registration forms.', KW_EN, KW_FAQ['en'], KW_SRC, '/assets/share/kw-drone.jpg'),
 'ur': P('drone-rules-kuwait', 'کویت میں ڈرون کے قوانین 2026: کیا اجازت ہے؟', 'کویت میں ڈرون قوانین',
         'کیا کویت میں ڈرون ممنوع ہے؟ وزارتِ داخلہ کی پابندی اور فرمان بقانون 89 سال 2026 کی شرائط۔',
         'کویت میں ڈرون کے قوانین 2026', 'سول ایوی ایشن · وزارتِ داخلہ', 'موجودہ پابندی اور نئے قانون کی شرائط۔', KW_UR, KW_FAQ['ur'], KW_SRC, '/assets/share/kw-drone.jpg'),
},
'drone-rules-qatar': {
 'ar': P('drone-rules-qatar', 'قوانين الدرون في قطر 2026: القانون رقم 10 وتسجيل الطائرة بدون طيار', 'قوانين الدرون في قطر',
         'هل الدرون مسموح في قطر؟ القانون رقم 10 لسنة 2026، التسجيل والترخيص عبر بوابة RPAS، شرط 18 سنة والتأمين، ومناطق وأوقات الطيران المسموحة.',
         'قوانين الدرون في قطر 2026', 'الهيئة العامة للطيران المدني · قطر', 'الوضع الحالي، وما يشترطه القانون رقم 10 لسنة 2026، وطريقة التقديم.', QA_AR, QA_FAQ['ar'], QA_SRC, '/assets/share/qa-drone.jpg'),
 'en': P('drone-rules-qatar', 'Qatar Drone Rules 2026: Law No. 10, Registration and Permits', 'Drone rules in Qatar',
         'Can you fly a drone in Qatar? Law No. 10 of 2026, registration and licences through the QCAA RPAS portal, the 18+ and insurance rules, and the designated flying areas.',
         'Drone rules in Qatar, 2026', 'QCAA · Qatar', 'The current position, what Law No. 10 of 2026 requires, and how to apply.', QA_EN, QA_FAQ['en'], QA_SRC, '/assets/share/qa-drone.jpg'),
 'ur': P('drone-rules-qatar', 'قطر میں ڈرون کے قوانین 2026: قانون نمبر 10 اور رجسٹریشن', 'قطر میں ڈرون قوانین',
         'کیا قطر میں ڈرون اڑانا جائز ہے؟ قانون 10 سال 2026، RPAS پورٹل پر رجسٹریشن، 18 سال اور انشورنس کی شرط۔',
         'قطر میں ڈرون کے قوانین 2026', 'QCAA · قطر', 'موجودہ صورتحال اور درخواست کا طریقہ۔', QA_UR, QA_FAQ['ur'], QA_SRC, '/assets/share/qa-drone.jpg'),
},
'drone-rules-bahrain': {
 'ar': P('drone-rules-bahrain', 'قوانين الدرون في البحرين 2026: هل الطيران مسموح؟', 'قوانين الدرون في البحرين',
         'هل الدرون مسموح في البحرين؟ وزارة المواصلات والاتصالات علّقت جميع أنشطة الطائرات بدون طيار وطلبات التصاريح حتى إشعار آخر.',
         'قوانين الدرون في البحرين 2026', 'وزارة المواصلات والاتصالات', 'الوضع الحالي لأنشطة الدرون والتصاريح، من صفحة الوزارة.', BH_AR, BH_FAQ['ar'], BH_SRC, '/assets/share/bh-drone.jpg'),
 'en': P('drone-rules-bahrain', 'Bahrain Drone Rules 2026: Are Drones Allowed?', 'Drone rules in Bahrain',
         'Can you fly a drone in Bahrain? The Ministry of Transportation and Telecommunications has suspended all drone activities and permit applications until further notice.',
         'Drone rules in Bahrain, 2026', 'Ministry of Transportation and Telecommunications', 'Where drone activity and permits stand, from the ministry’s own page.', BH_EN, BH_FAQ['en'], BH_SRC, '/assets/share/bh-drone.jpg'),
 'ur': P('drone-rules-bahrain', 'بحرین میں ڈرون کے قوانین 2026: کیا اجازت ہے؟', 'بحرین میں ڈرون قوانین',
         'کیا بحرین میں ڈرون اڑا سکتے ہیں؟ اگلے اعلان تک تمام سرگرمیاں اور اجازت نامے معطل ہیں۔',
         'بحرین میں ڈرون کے قوانین 2026', 'وزارتِ ٹرانسپورٹیشن', 'موجودہ صورتحال، وزارت کے صفحے سے۔', BH_UR, BH_FAQ['ur'], BH_SRC, '/assets/share/bh-drone.jpg'),
},
'drone-rules-oman': {
 'ar': P('drone-rules-oman', 'قوانين الدرون في عُمان 2026: تصريح الطيران المدني ومنصة سرب', 'قوانين الدرون في عُمان',
         'تصريح الدرون في سلطنة عُمان 2026: استئناف التصاريح في المناطق الخضراء على منصة سرب، شروط الهيئة (18 سنة، نموذج AWR 033، الرسوم) وقواعد CAR-101 للهواة.',
         'قوانين الدرون في سلطنة عُمان 2026', 'هيئة الطيران المدني · عُمان', 'استئناف التصاريح، وشروط الموافقة، وقواعد طيران الهواة.', OM_AR, OM_FAQ['ar'], OM_SRC, '/assets/share/sa-drone.jpg'),
 'en': P('drone-rules-oman', 'Oman Drone Rules 2026: CAA Permits and the Serb Platform', 'Drone rules in Oman',
         'Drone permits in Oman 2026: permits resumed in the Serb platform’s green zones, the CAA requirements (18+, form AWR 033, fees) and the CAR-101 model aircraft rules.',
         'Drone rules in Oman, 2026', 'Civil Aviation Authority · Oman', 'Resumed permits, approval requirements and model aircraft rules.', OM_EN, OM_FAQ['en'], OM_SRC, '/assets/share/sa-drone.jpg'),
 'ur': P('drone-rules-oman', 'عمان میں ڈرون کے قوانین 2026: اجازت نامہ اور «سرب» پلیٹ فارم', 'عمان میں ڈرون قوانین',
         'عمان میں ڈرون اجازت نامہ 2026: گرین زون، 18 سال، فارم AWR 033 اور CAR-101 کے قوانین۔',
         'عمان میں ڈرون کے قوانین 2026', 'سول ایوی ایشن اتھارٹی · عمان', 'اجازت نامے اور شرائط۔', OM_UR, OM_FAQ['ur'], OM_SRC, '/assets/share/sa-drone.jpg'),
},
'drone-rules-gulf': {
 'ar': P('drone-rules-gulf', 'قوانين الدرون في الخليج ومصر 2026: جدول مقارنة لكل دولة', 'قوانين الدرون في الخليج',
         'جدول مقارنة قوانين الدرون 2026 في السعودية والإمارات والكويت وقطر والبحرين وعُمان ومصر وأمريكا: الجهة المختصة، هل الطيران مسموح الآن، وأهم الشروط.',
         'قوانين الدرون في الخليج ومصر وأمريكا 2026', 'جدول مقارنة · ديسمبر 2026', 'أين الطيران مسموح الآن، ومن الجهة المختصة، وأهم الشروط في كل دولة.', GL_AR, GL_FAQ['ar'], GL_SRC, '/assets/share/sa-drone.jpg'),
 'en': P('drone-rules-gulf', 'Gulf Drone Rules 2026: Saudi, UAE, Kuwait, Qatar, Bahrain, Oman Compared', 'Drone rules in the Gulf',
         'Drone rules 2026 compared for Saudi Arabia, the UAE, Kuwait, Qatar, Bahrain, Oman, Egypt and the USA: the regulator, whether you can fly now, and the key requirements.',
         'Drone rules in the Gulf, Egypt and the USA, 2026', 'Comparison table · December 2026', 'Where you can fly now, who regulates it and the key requirements in each country.', GL_EN, GL_FAQ['en'], GL_SRC, '/assets/share/us-drone.jpg'),
 'ur': P('drone-rules-gulf', 'خلیجی ممالک میں ڈرون قوانین 2026: موازنہ', 'خلیج میں ڈرون قوانین',
         'سعودی عرب، امارات، کویت، قطر، بحرین، عمان، مصر اور امریکہ میں ڈرون قوانین 2026 کا موازنہ۔',
         'خلیج، مصر اور امریکہ میں ڈرون قوانین 2026', 'موازنہ · دسمبر 2026', 'کہاں اڑا سکتے ہیں اور کون سا ادارہ ذمہ دار ہے۔', GL_UR, GL_FAQ['ur'], GL_SRC, '/assets/share/sa-drone.jpg'),
},
}
