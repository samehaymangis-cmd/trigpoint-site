# Drone rules in Saudi Arabia (GACA). Facts from GACAR Part 107, AC 107-02 and Volume 18, read 2026-12-15.
from src import *
C = '2026-12-15'
SRC = [GACAR107, GACA_AC, GACA_V18, GACA_UAS]
REL = ['drone-practice-test', 'drone-rules-gulf', 'drone-rules-uae', 'drone-rules-kuwait', 'drone-rules-qatar', 'drone-rules-oman', 'drone-rules-egypt']

AR = '''<p>لو عندك درون في السعودية، سواء للتصوير أو للمساحة أو للهواية، فالجهة المسؤولة هي <b>الهيئة العامة للطيران المدني (GACA)</b>، والقواعد في اللائحة 107 الخاصة بأنظمة الطائرات بدون طيار. جمعنا لك المهم من نص اللائحة نفسها، وكل نقطة معاها رقم المادة.</p>
<h2>فئات الطيران حسب الوزن</h2>
<table><tr><th>الفئة</th><th>الوزن</th><th>ملاحظات</th></tr>
<tr><td>المفتوحة (Open)</td><td>أقل من 25 كجم</td><td>أقل مخاطر، وبشروط ثابتة <cite>(107.10)</cite></td></tr>
<tr><td>المحددة (Specific)</td><td>من 25 إلى 150 كجم، أو أي تشغيل خارج شروط المفتوحة</td><td>تحتاج موافقة وتقييم مخاطر، وتأمين لا يقل عن مليون ريال حسب المجلد 18</td></tr>
<tr><td>إقرار مطابقة</td><td>من 15 إلى 25 كجم</td><td>تحتاج إقرار مطابقة (Declaration of Compliance) <cite>(107.203)</cite></td></tr></table>
<h2>قواعد الطيران في الفئة المفتوحة</h2>
<ul>
<li><b>الارتفاع:</b> 120 مترًا (400 قدم) فوق سطح الأرض كحد أقصى <cite>(107.59(b))</cite>.</li>
<li><b>السرعة:</b> 160 كم/ساعة (87 عقدة) كحد أقصى <cite>(107.59(a))</cite>.</li>
<li><b>مدى الرؤية:</b> الطائرة لازم تفضل في مدى نظرك المباشر طول الرحلة <cite>(107.10، 107.37)</cite>.</li>
<li><b>الطقس:</b> مدى رؤية 5 كم على الأقل، وتبعد عن السحب 150 مترًا رأسيًا و600 متر أفقيًا.</li>
<li><b>الليل:</b> ممنوع الطيران ليلًا في الفئة المفتوحة، ووقت الشفق لازم إضاءة تُرى من 5 كم <cite>(107.35)</cite>.</li>
<li><b>المطارات:</b> ممنوع داخل 8 كم من مطار خاضع للمراقبة <cite>(107.10(a)(3)(iv))</cite>.</li>
<li><b>الناس:</b> 30 مترًا على الأقل من أي شخص غير مشارك في التشغيل، وممنوع فوق التجمعات والمناطق المأهولة <cite>(107.10)</cite>.</li>
<li><b>التصوير والمسح:</b> التصوير الجوي والفيديو والمسح يحتاج موافقة مسبقة <cite>(107.8)</cite>.</li>
<li><b>التعريف عن بعد (Remote ID):</b> مطلوب من 1 يناير 2026 <cite>(الجزء F، 107.302)</cite>.</li>
<li><b>الحوادث:</b> التبليغ خلال 10 أيام <cite>(107.9)</cite>.</li></ul>
<h2>التسجيل وتصريح التشغيل</h2>
<p>الطائرة لازم تتسجل حسب اللائحة 48 <cite>(107.15)</cite>، والتشغيل يحتاج تصريح تشغيل (Permit to Operate) <cite>(107.17)</cite>. كل ده بيتم من <b>منصة الطائرات بدون طيار</b> التابعة للهيئة: uas.gaca.gov.sa.</p>
<h2>رخصة الطيار عن بعد: خطوة بخطوة</h2>
<ol><li><b>الشروط:</b> العمر 18 سنة على الأقل، واجتياز الفحص الأمني، وتقرأ وتتكلم الإنجليزي <cite>(107.65)</cite>.</li>
<li><b>التقديم:</b> من منصة uas.gaca.gov.sa، وبعدها الفحص الأمني <cite>(AC 107-02)</cite>.</li>
<li><b>الاختبار النظري:</b> 60 سؤالًا بالإنجليزي، ودرجة النجاح 75% <cite>(107.73، AC 107-02)</cite>. فيه شهادتين: RPC-O للفئة المفتوحة وRPC-S للفئة المحددة.</li>
<li><b>لو رسبت:</b> تعيد الاختبار حضوريًا بعد 14 يومًا.</li>
<li><b>الفئة المحددة:</b> فوقها اختبار عملي مع مختبِر معتمد من الهيئة، والدراسة النظرية لا تقل عن 16 ساعة.</li>
<li><b>استمرار الرخصة:</b> تحديث المعرفة كل 24 شهرًا <cite>(107.71)</cite>.</li></ol>
<p>عايز تختبر نفسك قبل الاختبار؟ جرّب <a href="/learn/ar/drone-practice-test">اختبار رخصة الدرون التجريبي</a> المجاني.</p>
{{CTA}}'''

EN = '''<p>In Saudi Arabia, drones are regulated by the <b>General Authority of Civil Aviation (GACA)</b> under GACAR Part 107. This page sums up the rules from the regulation text, with the section for each point.</p>
<h2>Categories by weight</h2>
<table><tr><th>Category</th><th>Weight</th><th>Notes</th></tr>
<tr><td>Open</td><td>Below 25 kg</td><td>Lowest risk, fixed conditions <cite>(107.10)</cite></td></tr>
<tr><td>Specific</td><td>25–150 kg, or any flight outside the Open limits</td><td>Needs approval and a risk assessment; insurance of at least SAR 1,000,000 under Volume 18</td></tr>
<tr><td>Declaration of Compliance</td><td>15–25 kg</td><td><cite>(107.203)</cite></td></tr></table>
<h2>Open-category flight rules</h2>
<ul>
<li><b>Height:</b> 120 m (400 ft) above ground at most <cite>(107.59(b))</cite>.</li>
<li><b>Speed:</b> 160 km/h (87 kn) at most <cite>(107.59(a))</cite>.</li>
<li><b>Visual line of sight</b> for the whole flight <cite>(107.10, 107.37)</cite>.</li>
<li><b>Weather:</b> visibility of at least 5 km; stay 150 m below and 600 m horizontally from cloud.</li>
<li><b>Night:</b> no Open-category flights at night; in twilight, lights visible for 5 km <cite>(107.35)</cite>.</li>
<li><b>Airports:</b> not within 8 km of a controlled aerodrome <cite>(107.10(a)(3)(iv))</cite>.</li>
<li><b>People:</b> 30 m from uninvolved persons and not over populated areas <cite>(107.10)</cite>.</li>
<li><b>Photo, video and survey work</b> needs approval <cite>(107.8)</cite>.</li>
<li><b>Remote ID</b> is required from 1 January 2026 <cite>(Subpart F, 107.302)</cite>.</li>
<li><b>Accidents:</b> report within 10 days <cite>(107.9)</cite>.</li></ul>
<h2>Registration and permit to operate</h2>
<p>Register the aircraft under GACAR Part 48 <cite>(107.15)</cite> and hold a Permit to Operate <cite>(107.17)</cite>. Both are handled on GACA's unmanned aircraft platform, uas.gaca.gov.sa.</p>
<h2>Getting a GACA remote pilot certificate</h2>
<ol><li><b>Eligibility:</b> age 18 or over, a security clearance, and able to read and speak English <cite>(107.65)</cite>.</li>
<li><b>Apply</b> on uas.gaca.gov.sa, then complete the security check <cite>(AC 107-02)</cite>.</li>
<li><b>Knowledge test:</b> 60 questions in English, pass mark 75% <cite>(107.73, AC 107-02)</cite>. Certificates: RPC-O (Open) and RPC-S (Specific).</li>
<li><b>Failed?</b> Retake in person after 14 days.</li>
<li><b>Specific category:</b> add a practical test with a GACA-designated examiner, after at least 16 hours of theory.</li>
<li><b>Recency:</b> keep your knowledge current every 24 months <cite>(107.71)</cite>.</li></ol>
<p>Test yourself first with our free <a href="/learn/en/drone-practice-test">drone licence practice test</a>.</p>
{{CTA}}'''

UR = '''<p>سعودی عرب میں ڈرون کے قوانین <b>جنرل اتھارٹی آف سول ایوی ایشن (GACA)</b> بناتی ہے، اور یہ GACAR Part 107 میں ہیں۔ یہاں اہم نکات حوالے کے ساتھ ہیں۔</p>
<h2>اوپن کیٹیگری کے اہم قوانین</h2>
<ul><li><b>وزن:</b> 25 کلو سے کم <cite>(107.10)</cite>؛ 25 سے 150 کلو اسپیسیفک کیٹیگری۔</li>
<li><b>اونچائی:</b> زمین سے زیادہ سے زیادہ 120 میٹر (400 فٹ) <cite>(107.59(b))</cite>۔</li>
<li><b>نظر کی حد:</b> ڈرون پوری پرواز میں آپ کی نظر میں رہے <cite>(107.37)</cite>۔</li>
<li><b>رات:</b> اوپن کیٹیگری میں رات کو پرواز منع ہے <cite>(107.35)</cite>۔</li>
<li><b>ایئرپورٹ:</b> کنٹرولڈ ایئرپورٹ سے 8 کلومیٹر کے اندر منع <cite>(107.10)</cite>۔</li>
<li><b>لوگ:</b> غیر متعلقہ افراد سے 30 میٹر دور، آبادی کے اوپر نہیں <cite>(107.10)</cite>۔</li>
<li><b>تصویر اور سروے:</b> پہلے منظوری ضروری <cite>(107.8)</cite>۔</li>
<li><b>Remote ID:</b> یکم جنوری 2026 سے ضروری <cite>(107.302)</cite>۔</li></ul>
<h2>رجسٹریشن</h2><p>ڈرون کی رجسٹریشن <cite>(107.15)</cite> اور پرمٹ ٹو آپریٹ <cite>(107.17)</cite> GACA کے پلیٹ فارم uas.gaca.gov.sa پر ہوتے ہیں۔</p>
<h2>سعودی ڈرون لائسنس کیسے لیں؟</h2>
<ol><li>عمر 18 سال، سیکیورٹی کلیئرنس، انگریزی پڑھنا اور بولنا <cite>(107.65)</cite>۔</li>
<li>uas.gaca.gov.sa پر درخواست، پھر سیکیورٹی چیک۔</li>
<li>60 انگریزی سوالات کا امتحان، پاسنگ 75% <cite>(107.73)</cite>۔</li>
<li>فیل ہونے پر 14 دن بعد حاضر ہو کر دوبارہ امتحان۔</li>
<li>ہر 24 ماہ بعد معلومات کی تجدید <cite>(107.71)</cite>۔</li></ol>
<p>پہلے ہمارا مفت <a href="/learn/ur/drone-practice-test">ڈرون لائسنس پریکٹس ٹیسٹ</a> دیں۔</p>
{{CTA}}'''

FAQ = {
'ar': [('هل محتاج رخصة عشان أطير درون في السعودية؟', 'التشغيل يحتاج تسجيل الطائرة وتصريح تشغيل من منصة uas.gaca.gov.sa، والطيار يحتاج شهادة طيار عن بعد من الهيئة بعد اجتياز الاختبار (60 سؤالًا، 75%).'),
       ('كام أقصى ارتفاع للدرون في السعودية؟', '120 مترًا (400 قدم) فوق سطح الأرض في الفئة المفتوحة (المادة 107.59).'),
       ('هل ينفع أطير الدرون بالليل في السعودية؟', 'لا، الطيران الليلي ممنوع في الفئة المفتوحة، ووقت الشفق لازم إضاءة تُرى من 5 كم.'),
       ('هل أقدر أصور بالدرون في السعودية؟', 'التصوير الجوي والفيديو والمسح يحتاج موافقة مسبقة من الهيئة (المادة 107.8).')],
'en': [('Do I need a licence to fly a drone in Saudi Arabia?', 'You register the drone and get a Permit to Operate on uas.gaca.gov.sa, and the pilot needs a GACA remote pilot certificate after passing the 60-question test (75% to pass).'),
       ('What is the maximum drone altitude in Saudi Arabia?', '120 m (400 ft) above ground level in the Open category (GACAR 107.59).'),
       ('Can I fly a drone at night in Saudi Arabia?', 'Not in the Open category. In twilight you need lights visible for 5 km.'),
       ('Can I take photos with a drone in Saudi Arabia?', 'Aerial photography, video and survey work need GACA approval first (GACAR 107.8).')],
'ur': [('کیا سعودی عرب میں ڈرون اڑانے کے لیے لائسنس چاہیے؟', 'جی ہاں، ڈرون کی رجسٹریشن اور پرمٹ uas.gaca.gov.sa پر، اور پائلٹ کے لیے GACA کا سرٹیفکیٹ امتحان پاس کرنے کے بعد۔'),
       ('سعودی ڈرون امتحان کس زبان میں ہے؟', 'انگریزی میں، 60 سوالات، پاسنگ 75%۔')],
}

PAGES = {'drone-rules-saudi-arabia': {
 'ar': dict(title='رخصة الدرون في السعودية 2026: شروط الهيئة العامة للطيران المدني والتسجيل والاختبار', crumb='قوانين الدرون في السعودية',
            desc='كل ما تحتاجه عن رخصة الدرون وتصريح الطائرات بدون طيار في السعودية: فئات الوزن، الارتفاع المسموح، التسجيل على منصة الهيئة، واختبار 60 سؤالًا بدرجة نجاح 75%.',
            h1='قوانين الدرون في السعودية ورخصة الطيار عن بعد', eyebrow='الهيئة العامة للطيران المدني · اللائحة 107', lead='الفئات والارتفاع والتسجيل والتصريح والاختبار، من نص لائحة الهيئة مع رقم كل مادة.',
            body=AR, faq=FAQ['ar'], app='waypoint', checked=C, sources=SRC, related=REL, img='/assets/share/sa-drone.jpg'),
 'en': dict(title='Drone Rules in Saudi Arabia 2026: GACA Licence, Registration and Test', crumb='Drone rules in Saudi Arabia',
            desc='Saudi drone rules from GACAR Part 107: weight categories, 120 m height limit, registration and permit on uas.gaca.gov.sa, and the 60-question GACA test with a 75% pass mark.',
            h1='Drone rules in Saudi Arabia and the GACA licence', eyebrow='GACA · GACAR Part 107', lead='Categories, limits, registration, permits and the remote pilot test, taken from the regulation text.',
            body=EN, faq=FAQ['en'], app='waypoint', checked=C, sources=SRC, related=REL, img='/assets/share/sa-drone.jpg'),
 'ur': dict(title='سعودی عرب ڈرون لائسنس 2026: GACA کے قوانین، رجسٹریشن اور امتحان', crumb='سعودی عرب میں ڈرون قوانین',
            desc='سعودی عرب میں ڈرون لائسنس اور قوانین: وزن کی کیٹیگریز، 120 میٹر اونچائی، uas.gaca.gov.sa پر رجسٹریشن، اور 60 سوالات کا امتحان (75% پاسنگ)۔',
            h1='سعودی عرب میں ڈرون کے قوانین اور لائسنس', eyebrow='GACA · GACAR Part 107', lead='قوانین، رجسٹریشن اور امتحان، حوالوں کے ساتھ۔',
            body=UR, faq=FAQ['ur'], app='waypoint', checked=C, sources=SRC, related=['drone-practice-test', 'drone-rules-uae'], img='/assets/share/sa-drone.jpg'),
}}
