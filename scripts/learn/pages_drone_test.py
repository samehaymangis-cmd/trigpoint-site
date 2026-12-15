# Free drone licence practice test (US FAA Part 107, Saudi GACA, UAE GCAA).
# Every question is built from the regulation text it cites. They are practice questions, not official exam questions.
C = '2026-12-15'
REL = ['drone-rules-saudi-arabia', 'drone-rules-gulf', 'drone-rules-uae', 'drone-rules-egypt', 'drone-rules-usa', 'drone-part-108-bvlos', 'gsd-calculator']
from src import *
SRC = [ECFR107, FAA_RPC, FAA_MATRIX, GACAR107, GACA_AC, GCAA_UAR]

def Q(q, o, a, why, cite):
    return dict(q=q, o=o, a=a, why=why, cite=cite)

QS = {
'en': [
 Q('<b>USA.</b> Under Part 107, what is the maximum altitude for a small drone, unless you stay within 400 ft of a structure?', ['200 ft above ground level', '400 ft above ground level', '500 ft above ground level', '1,200 ft above mean sea level'], 1,
   'You may not fly higher than 400 ft AGL, except within a 400 ft radius of a structure and no higher than 400 ft above its top.', '14 CFR 107.51(b)'),
 Q('<b>USA.</b> What is the maximum groundspeed allowed?', ['60 knots', '87 knots (100 mph)', '100 knots', '120 knots'], 1, 'The limit is 87 knots, which is 100 miles per hour.', '14 CFR 107.51(a)'),
 Q('<b>USA.</b> What is the minimum flight visibility from the control station?', ['1 statute mile', '3 statute miles', '5 statute miles', '3 nautical miles'], 1, 'Flight visibility must be at least 3 statute miles from the control station.', '14 CFR 107.51(c)'),
 Q('<b>USA.</b> How far must the drone stay from clouds?', ['500 ft below and 2,000 ft horizontally', '1,000 ft below and 1 mile horizontally', '500 ft below and 1,000 ft horizontally', 'Clear of clouds only'], 0, 'Keep at least 500 ft below the cloud and 2,000 ft horizontally from it.', '14 CFR 107.51(d)'),
 Q('<b>USA.</b> An operation causes property damage of $650 (not counting the drone). By when must you report it to the FAA?', ['Within 24 hours', 'Within 10 days', 'Within 30 days', 'No report is needed'], 1, 'Report within 10 days any serious injury, loss of consciousness, or damage to property other than the drone above $500.', '14 CFR 107.9'),
 Q('<b>USA.</b> To fly at night you must have anti-collision lighting visible for at least…', ['1 statute mile', '2 statute miles', '3 statute miles', '5 statute miles'], 2, 'Night operations need lighting visible for at least 3 statute miles with a flash rate that avoids a collision.', '14 CFR 107.29'),
 Q('<b>USA.</b> How often must a remote pilot complete recurrent training to stay current?', ['Every 12 calendar months', 'Every 24 calendar months', 'Every 36 calendar months', 'Never'], 1, 'Recurrent training (free online on FAA Safety) is due within the previous 24 calendar months.', '14 CFR 107.65'),
 Q('<b>USA.</b> Part 107 covers drones that weigh…', ['Less than 25 kg', 'Less than 55 lb', 'Less than 250 g', 'Up to 150 kg'], 1, 'A small unmanned aircraft weighs less than 55 pounds on takeoff, including everything on board.', '14 CFR 107.3'),
 Q('<b>Saudi Arabia.</b> Which weight limit applies to the Open category under GACAR Part 107?', ['Below 5 kg', 'Below 25 kg', 'Below 55 lb', 'Below 150 kg'], 1, 'The Open category covers aircraft below 25 kg. From 25 to 150 kg you are in the Specific category.', 'GACAR 107.10(a)(1)'),
 Q('<b>Saudi Arabia.</b> What is the maximum height above ground in the Open category?', ['60 m', '90 m', '120 m (400 ft)', '150 m'], 2, 'Do not fly higher than 120 m (400 ft) above ground level.', 'GACAR 107.59(b)'),
 Q('<b>Saudi Arabia.</b> What score do you need to pass the GACA remote pilot knowledge test?', ['60%', '70%', '75%', '80%'], 2, 'The test has 60 questions and the pass mark is 75%.', 'GACA AC 107-02; GACAR 107.73'),
 Q('<b>Saudi Arabia.</b> In the Open category, how far must you stay from a controlled aerodrome?', ['At least 2 km', 'At least 5 km', 'At least 8 km', 'At least 15 km'], 2, 'Open-category flights must not take place within 8 km of a controlled aerodrome.', 'GACAR 107.10(a)(3)(iv)'),
 Q('<b>Saudi Arabia.</b> You failed the knowledge test. When can you sit it again?', ['The next day', 'After 7 days', 'After 14 days', 'After 6 months'], 2, 'A retest is allowed after 14 days, and it is taken in person.', 'GACA AC 107-02'),
 Q('<b>Saudi Arabia.</b> What is the minimum age for a GACA remote pilot certificate?', ['16', '17', '18', '21'], 2, 'An applicant must be at least 18 years old, pass a security check and read and speak English.', 'GACAR 107.65'),
 Q('<b>UAE.</b> What is the maximum weight of a recreational drone under the GCAA rules?', ['250 g', '2 kg', '5 kg', '25 kg'], 2, 'Recreational flying is for unmanned aircraft up to 5 kg.', 'GCAA CAR-UAR, UAR.ORG.020(b)(1)'),
 Q('<b>UAE.</b> Where do residents register a drone?', ['At the airport', 'On the UAE Drones platform with UAE PASS', 'At any police station', 'Registration is not needed'], 1, 'Registration and flight approvals go through the UAE Drones platform, signing in with UAE PASS.', 'GCAA CAR-UAR, UAR.ORG.005(a)'),
 Q('<b>UAE.</b> When may a recreational drone fly?', ['Day or night with lights', 'In daylight and within visual line of sight', 'Anytime below 400 ft', 'Only at night'], 1, 'Recreational flights are in daylight only, within visual line of sight, in approved zones.', 'GCAA CAR-UAR, UAR.ORG.020(a)(6)'),
],
'ar': [
 Q('<b>أمريكا.</b> حسب Part 107، ما أقصى ارتفاع للدرون الصغير ما لم تكن داخل 400 قدم من منشأة؟', ['200 قدم فوق سطح الأرض', '400 قدم فوق سطح الأرض', '500 قدم فوق سطح الأرض', '1,200 قدم فوق سطح البحر'], 1,
   'لا تطير أعلى من 400 قدم فوق سطح الأرض، إلا داخل دائرة نصف قطرها 400 قدم من منشأة وبما لا يزيد عن 400 قدم فوق أعلى نقطة فيها.', '14 CFR 107.51(b)'),
 Q('<b>أمريكا.</b> ما أقصى سرعة أرضية مسموحة؟', ['60 عقدة', '87 عقدة (100 ميل/ساعة)', '100 عقدة', '120 عقدة'], 1, 'الحد 87 عقدة، أي 100 ميل في الساعة.', '14 CFR 107.51(a)'),
 Q('<b>أمريكا.</b> ما أقل مدى رؤية مسموح من محطة التحكم؟', ['1 ميل', '3 أميال', '5 أميال', '3 أميال بحرية'], 1, 'لازم مدى الرؤية يكون 3 أميال (statute miles) على الأقل.', '14 CFR 107.51(c)'),
 Q('<b>أمريكا.</b> ما المسافة المطلوبة من السحب؟', ['500 قدم تحتها و2,000 قدم أفقيًا', '1,000 قدم تحتها وميل أفقيًا', '500 قدم تحتها و1,000 قدم أفقيًا', 'يكفي ألا تدخل السحابة'], 0, 'ابقَ 500 قدم على الأقل تحت السحابة و2,000 قدم أفقيًا منها.', '14 CFR 107.51(d)'),
 Q('<b>أمريكا.</b> رحلة تسببت في تلفيات بـ 650 دولارًا (غير الدرون نفسه). خلال كم يومًا لازم تبلّغ FAA؟', ['خلال 24 ساعة', 'خلال 10 أيام', 'خلال 30 يومًا', 'لا يلزم إبلاغ'], 1, 'التبليغ خلال 10 أيام عن أي إصابة خطيرة أو فقدان وعي أو تلفيات لممتلكات غير الدرون تزيد عن 500 دولار.', '14 CFR 107.9'),
 Q('<b>أمريكا.</b> للطيران ليلًا لازم إضاءة مانعة للتصادم تُرى من مسافة…', ['ميل واحد', 'ميلين', '3 أميال', '5 أميال'], 2, 'الطيران الليلي يتطلب إضاءة تُرى من 3 أميال على الأقل.', '14 CFR 107.29'),
 Q('<b>أمريكا.</b> كل قد إيه لازم تجدد التدريب الدوري عشان رخصتك تفضل سارية؟', ['كل 12 شهرًا', 'كل 24 شهرًا', 'كل 36 شهرًا', 'لا يلزم'], 1, 'التدريب الدوري (مجاني أونلاين على موقع FAA Safety) لازم يكون خلال آخر 24 شهرًا.', '14 CFR 107.65'),
 Q('<b>أمريكا.</b> Part 107 يغطي الدرونات التي وزنها…', ['أقل من 25 كجم', 'أقل من 55 رطلًا', 'أقل من 250 جرامًا', 'حتى 150 كجم'], 1, 'الطائرة الصغيرة بدون طيار وزنها عند الإقلاع أقل من 55 رطلًا بكل ما عليها.', '14 CFR 107.3'),
 Q('<b>السعودية.</b> ما حد الوزن لفئة الطيران المفتوح (Open) في اللائحة 107 للهيئة العامة للطيران المدني؟', ['أقل من 5 كجم', 'أقل من 25 كجم', 'أقل من 55 رطلًا', 'أقل من 150 كجم'], 1, 'الفئة المفتوحة للطائرات أقل من 25 كجم، ومن 25 إلى 150 كجم تدخل في الفئة المحددة (Specific).', 'GACAR 107.10(a)(1)'),
 Q('<b>السعودية.</b> ما أقصى ارتفاع فوق سطح الأرض في الفئة المفتوحة؟', ['60 م', '90 م', '120 م (400 قدم)', '150 م'], 2, 'لا تطير أعلى من 120 مترًا (400 قدم) فوق سطح الأرض.', 'GACAR 107.59(b)'),
 Q('<b>السعودية.</b> كم درجة النجاح في اختبار رخصة الطيار عن بعد من الهيئة؟', ['60%', '70%', '75%', '80%'], 2, 'الاختبار 60 سؤالًا بالإنجليزي ودرجة النجاح 75%.', 'GACA AC 107-02؛ GACAR 107.73'),
 Q('<b>السعودية.</b> في الفئة المفتوحة، ما أقل مسافة عن مطار خاضع للمراقبة؟', ['2 كم', '5 كم', '8 كم', '15 كم'], 2, 'ممنوع الطيران في الفئة المفتوحة داخل 8 كم من مطار خاضع للمراقبة.', 'GACAR 107.10(a)(3)(iv)'),
 Q('<b>السعودية.</b> رسبت في الاختبار. متى تقدر تعيده؟', ['تاني يوم', 'بعد 7 أيام', 'بعد 14 يومًا', 'بعد 6 شهور'], 2, 'إعادة الاختبار بعد 14 يومًا، وتكون حضوريًا.', 'GACA AC 107-02'),
 Q('<b>السعودية.</b> ما أقل سن للحصول على شهادة طيار عن بعد من الهيئة؟', ['16', '17', '18', '21'], 2, 'لازم يكون عمرك 18 سنة على الأقل، وتجتاز الفحص الأمني، وتقرأ وتتكلم الإنجليزي.', 'GACAR 107.65'),
 Q('<b>الإمارات.</b> ما أقصى وزن للدرون الترفيهي حسب لوائح الهيئة العامة للطيران المدني (GCAA)؟', ['250 جرامًا', '2 كجم', '5 كجم', '25 كجم'], 2, 'الطيران الترفيهي مسموح للطائرات حتى 5 كجم.', 'GCAA CAR-UAR, UAR.ORG.020(b)(1)'),
 Q('<b>الإمارات.</b> أين يسجّل المقيم الدرون؟', ['في المطار', 'على منصة UAE Drones بالهوية الرقمية UAE PASS', 'في أي مركز شرطة', 'التسجيل غير مطلوب'], 1, 'التسجيل وتصاريح الطيران من خلال منصة UAE Drones بالدخول عبر UAE PASS.', 'GCAA CAR-UAR, UAR.ORG.005(a)'),
 Q('<b>الإمارات.</b> متى يُسمح بطيران الدرون الترفيهي؟', ['ليلًا ونهارًا بالإضاءة', 'نهارًا وفي مدى الرؤية البصرية', 'في أي وقت تحت 400 قدم', 'ليلًا فقط'], 1, 'الطيران الترفيهي نهارًا فقط، وفي مدى الرؤية البصرية، وفي المناطق المعتمدة.', 'GCAA CAR-UAR, UAR.ORG.020(a)(6)'),
],
'ur': [
 Q('<b>امریکہ.</b> Part 107 کے تحت چھوٹے ڈرون کی زیادہ سے زیادہ اونچائی کیا ہے (اگر کسی عمارت کے 400 فٹ کے اندر نہ ہوں)؟', ['زمین سے 200 فٹ', 'زمین سے 400 فٹ', 'زمین سے 500 فٹ', 'سطح سمندر سے 1,200 فٹ'], 1, 'زمین سے 400 فٹ سے اوپر نہ اڑائیں، سوائے کسی عمارت کے 400 فٹ کے دائرے میں۔', '14 CFR 107.51(b)'),
 Q('<b>امریکہ.</b> زیادہ سے زیادہ رفتار کیا ہے؟', ['60 ناٹ', '87 ناٹ (100 میل فی گھنٹہ)', '100 ناٹ', '120 ناٹ'], 1, 'حد 87 ناٹ یعنی 100 میل فی گھنٹہ ہے۔', '14 CFR 107.51(a)'),
 Q('<b>امریکہ.</b> کنٹرول اسٹیشن سے کم از کم حدِ نگاہ کتنی ہونی چاہیے؟', ['1 میل', '3 میل', '5 میل', '3 بحری میل'], 1, 'حدِ نگاہ کم از کم 3 میل (statute miles) ہونی چاہیے۔', '14 CFR 107.51(c)'),
 Q('<b>امریکہ.</b> اگر نقصان 500 ڈالر سے زیادہ ہو تو FAA کو کتنے دن میں رپورٹ کرنی ہے؟', ['24 گھنٹے', '10 دن', '30 دن', 'رپورٹ ضروری نہیں'], 1, 'سنگین چوٹ یا ڈرون کے علاوہ 500 ڈالر سے زیادہ نقصان کی رپورٹ 10 دن کے اندر۔', '14 CFR 107.9'),
 Q('<b>امریکہ.</b> لائسنس برقرار رکھنے کے لیے ریکرنٹ ٹریننگ کتنے عرصے بعد ضروری ہے؟', ['ہر 12 ماہ', 'ہر 24 ماہ', 'ہر 36 ماہ', 'کبھی نہیں'], 1, 'ریکرنٹ ٹریننگ (FAA Safety پر مفت آن لائن) پچھلے 24 ماہ کے اندر ہونی چاہیے۔', '14 CFR 107.65'),
 Q('<b>سعودی عرب.</b> GACAR Part 107 میں اوپن کیٹیگری کی وزن کی حد کیا ہے؟', ['5 کلو سے کم', '25 کلو سے کم', '55 پاؤنڈ سے کم', '150 کلو سے کم'], 1, 'اوپن کیٹیگری 25 کلو سے کم کے لیے ہے؛ 25 سے 150 کلو اسپیسیفک کیٹیگری ہے۔', 'GACAR 107.10(a)(1)'),
 Q('<b>سعودی عرب.</b> اوپن کیٹیگری میں زمین سے زیادہ سے زیادہ اونچائی؟', ['60 میٹر', '90 میٹر', '120 میٹر (400 فٹ)', '150 میٹر'], 2, 'زمین سے 120 میٹر (400 فٹ) سے اوپر نہ اڑائیں۔', 'GACAR 107.59(b)'),
 Q('<b>سعودی عرب.</b> GACA کے ریموٹ پائلٹ امتحان میں پاس ہونے کے لیے کتنے نمبر چاہییں؟', ['60%', '70%', '75%', '80%'], 2, 'امتحان میں 60 انگریزی سوالات ہوتے ہیں اور پاسنگ مارکس 75% ہیں۔', 'GACA AC 107-02; GACAR 107.73'),
 Q('<b>سعودی عرب.</b> اوپن کیٹیگری میں کنٹرولڈ ایئرپورٹ سے کم از کم کتنا فاصلہ؟', ['2 کلومیٹر', '5 کلومیٹر', '8 کلومیٹر', '15 کلومیٹر'], 2, 'کنٹرولڈ ایئرپورٹ کے 8 کلومیٹر کے اندر اوپن کیٹیگری میں اڑانا منع ہے۔', 'GACAR 107.10(a)(3)(iv)'),
 Q('<b>سعودی عرب.</b> فیل ہونے کے بعد دوبارہ امتحان کب دے سکتے ہیں؟', ['اگلے دن', '7 دن بعد', '14 دن بعد', '6 ماہ بعد'], 2, 'دوبارہ امتحان 14 دن بعد، اور وہ مرکز میں حاضر ہو کر دیا جاتا ہے۔', 'GACA AC 107-02'),
 Q('<b>سعودی عرب.</b> GACA ریموٹ پائلٹ سرٹیفکیٹ کے لیے کم از کم عمر؟', ['16', '17', '18', '21'], 2, 'عمر کم از کم 18 سال، سیکیورٹی کلیئرنس اور انگریزی پڑھنا اور بولنا ضروری ہے۔', 'GACAR 107.65'),
 Q('<b>امارات.</b> تفریحی ڈرون کا زیادہ سے زیادہ وزن کتنا ہو سکتا ہے؟', ['250 گرام', '2 کلو', '5 کلو', '25 کلو'], 2, 'تفریحی پرواز 5 کلو تک کے ڈرون کے لیے ہے۔', 'GCAA CAR-UAR, UAR.ORG.020(b)(1)'),
 Q('<b>امارات.</b> رہائشی ڈرون کہاں رجسٹر کرتے ہیں؟', ['ایئرپورٹ پر', 'UAE PASS کے ساتھ UAE Drones پلیٹ فارم پر', 'کسی بھی تھانے میں', 'رجسٹریشن ضروری نہیں'], 1, 'رجسٹریشن اور پرواز کی منظوری UAE Drones پلیٹ فارم پر UAE PASS سے ہوتی ہے۔', 'GCAA CAR-UAR, UAR.ORG.005(a)'),
 Q('<b>امارات.</b> تفریحی ڈرون کب اڑا سکتے ہیں؟', ['دن یا رات روشنی کے ساتھ', 'دن میں اور نظر کی حد کے اندر', 'کسی بھی وقت 400 فٹ سے نیچے', 'صرف رات کو'], 1, 'تفریحی پرواز صرف دن میں، نظر کی حد کے اندر اور منظور شدہ علاقوں میں۔', 'GCAA CAR-UAR, UAR.ORG.020(a)(6)'),
],
}

BODY = {
'en': '''<p>These questions are written from the regulation text itself and each answer cites the exact section, so you learn the rule and where it lives. They are <b>practice questions, not official exam questions</b>; FAA and GACA do not publish their live test banks.</p>
<h2>The test at a glance</h2>
<table><tr><th>Country</th><th>Test</th><th>Format</th><th>Pass mark</th></tr>
<tr><td>USA (FAA)</td><td>Unmanned Aircraft General – Small (UAG) at an FAA-approved Knowledge Testing Center</td><td>60 questions, 2 hours; minimum age 14 to test, 16 for the certificate</td><td>70%</td></tr>
<tr><td>Saudi Arabia (GACA)</td><td>Remote pilot knowledge test; apply on uas.gaca.gov.sa</td><td>60 questions in English; age 18; security check</td><td>75%</td></tr>
<tr><td>UAE (GCAA)</td><td>Training certificate from a GCAA-accredited training organisation, then registration on UAE Drones</td><td>Set by the training organisation</td><td>—</td></tr>
<tr><td>Egypt</td><td>Ministry of Defence permit comes first (Law 216 of 2017)</td><td colspan="2">See the <a href="/learn/en/drone-rules-egypt">Egypt page</a></td></tr></table>
<h2>Practice test: 17 questions</h2><p>Pick an answer to see the explanation and the source. Aim for 75%, the Saudi pass mark.</p>
{{QUIZ:main}}
<h2>How to study for the drone licence</h2>
<ol><li><b>Learn the numbers by heart:</b> altitude, speed, visibility, cloud distance and reporting deadlines come up in every version of the test.</li>
<li><b>Practise sectional charts and weather reports:</b> the US test leans hard on reading airspace on a chart and decoding METAR and TAF.</li>
<li><b>Take full timed tests:</b> 60 questions in 2 hours feels different from a 10-question quiz.</li>
<li><b>Read the rules for where you will fly:</b> see our pages for <a href="/learn/en/drone-rules-saudi-arabia">Saudi Arabia</a>, <a href="/learn/en/drone-rules-uae">the UAE</a>, <a href="/learn/en/drone-rules-egypt">Egypt</a> and <a href="/learn/en/drone-rules-usa">the USA</a>.</li></ol>
{{CTA}}''',
'ar': '''<p>الأسئلة دي مكتوبة من نص اللوائح نفسها، وكل إجابة معاها رقم المادة بالظبط، عشان تفهم القاعدة وتعرف مكانها. دي <b>أسئلة تدريبية مش أسئلة الاختبار الرسمي</b>؛ لا FAA ولا الهيئة العامة للطيران المدني بينشروا بنك الأسئلة الحقيقي.</p>
<h2>اختبار رخصة الدرون في سطور</h2>
<table><tr><th>الدولة</th><th>الاختبار</th><th>الشكل</th><th>درجة النجاح</th></tr>
<tr><td>السعودية (الهيئة العامة للطيران المدني GACA)</td><td>اختبار رخصة الطيار عن بعد، والتقديم على منصة uas.gaca.gov.sa</td><td>60 سؤالًا بالإنجليزي، السن 18، وفحص أمني</td><td>75%</td></tr>
<tr><td>أمريكا (FAA)</td><td>اختبار UAG في مركز اختبار معتمد من FAA</td><td>60 سؤالًا في ساعتين؛ أقل سن للاختبار 14 وللرخصة 16</td><td>70%</td></tr>
<tr><td>الإمارات (GCAA)</td><td>شهادة تدريب من جهة تدريب معتمدة من الهيئة، ثم التسجيل على منصة UAE Drones</td><td>حسب جهة التدريب</td><td>—</td></tr>
<tr><td>مصر</td><td>تصريح وزارة الدفاع أولًا (القانون 216 لسنة 2017)</td><td colspan="2">شوف <a href="/learn/ar/drone-rules-egypt">صفحة مصر</a></td></tr></table>
<h2>اختبار تجريبي: 17 سؤالًا</h2><p>اختار إجابة وهيظهر لك الشرح والمصدر. هدفك 75%، درجة النجاح في السعودية.</p>
{{QUIZ:main}}
<h2>إزاي تذاكر لرخصة الدرون؟</h2>
<ol><li><b>احفظ الأرقام:</b> الارتفاع والسرعة ومدى الرؤية والمسافة من السحب ومواعيد التبليغ بتيجي في كل نسخة من الاختبار.</li>
<li><b>اتدرب على خرائط الطيران وتقارير الطقس:</b> الاختبار الأمريكي بيركز جدًا على قراءة المجال الجوي من الخريطة وفك رموز METAR وTAF.</li>
<li><b>امتحن نفسك امتحان كامل بالوقت:</b> 60 سؤال في ساعتين إحساسهم مختلف عن 10 أسئلة.</li>
<li><b>اقرأ قوانين البلد اللي هتطير فيه:</b> عندنا صفحات <a href="/learn/ar/drone-rules-saudi-arabia">السعودية</a> و<a href="/learn/ar/drone-rules-uae">الإمارات</a> و<a href="/learn/ar/drone-rules-egypt">مصر</a> و<a href="/learn/ar/drone-rules-usa">أمريكا</a>.</li></ol>
{{CTA}}''',
'ur': '''<p>یہ سوالات خود قوانین کے متن سے بنائے گئے ہیں اور ہر جواب کے ساتھ متعلقہ دفعہ لکھی ہے۔ یہ <b>پریکٹس سوالات ہیں، سرکاری امتحان کے سوالات نہیں</b>۔</p>
<h2>امتحان ایک نظر میں</h2>
<table><tr><th>ملک</th><th>امتحان</th><th>پاسنگ</th></tr>
<tr><td>سعودی عرب (GACA)</td><td>60 انگریزی سوالات، عمر 18 سال، سیکیورٹی کلیئرنس، درخواست uas.gaca.gov.sa پر</td><td>75%</td></tr>
<tr><td>امریکہ (FAA)</td><td>UAG امتحان، 60 سوالات، 2 گھنٹے</td><td>70%</td></tr>
<tr><td>امارات (GCAA)</td><td>منظور شدہ ٹریننگ ادارے سے سرٹیفکیٹ، پھر UAE Drones پر رجسٹریشن</td><td>—</td></tr></table>
<h2>پریکٹس ٹیسٹ: 14 سوالات</h2><p>جواب چنیں، وضاحت اور حوالہ سامنے آ جائے گا۔ ہدف 75% رکھیں۔</p>
{{QUIZ:main}}
<h2>تیاری کیسے کریں؟</h2>
<ol><li>اونچائی، رفتار، حدِ نگاہ اور رپورٹنگ کی مدت جیسے اعداد یاد کریں۔</li><li>پورا 60 سوالات کا ٹیسٹ وقت کے ساتھ دیں۔</li>
<li>جہاں اڑانا ہے وہاں کے قوانین پڑھیں: <a href="/learn/ur/drone-rules-saudi-arabia">سعودی عرب</a> اور <a href="/learn/ur/drone-rules-uae">امارات</a>۔</li></ol>
{{CTA}}''',
}

FAQ = {
'en': [('Are these the real FAA or GACA exam questions?', 'No. The live test banks are not public. These questions are written from the regulation text and cite the section, so they teach the same rules.'),
       ('How many questions are on the Part 107 test and what is the pass mark?', 'The FAA UAG test has 60 questions in 2 hours, and you need 70% to pass.'),
       ('What is the pass mark for the Saudi GACA drone licence test?', 'The GACA remote pilot knowledge test has 60 questions in English and the pass mark is 75%. If you fail, you can retake it after 14 days.'),
       ('Do I need a licence to fly a drone for fun in the UAE?', 'Residents register on the UAE Drones platform with UAE PASS and need a training certificate from a GCAA-accredited training organisation; recreational drones are limited to 5 kg.')],
'ar': [('هل دي أسئلة اختبار الهيئة أو FAA الحقيقية؟', 'لا. بنك الأسئلة الحقيقي مش منشور. الأسئلة دي مكتوبة من نص اللوائح ومعاها رقم المادة، فبتعلمك نفس القواعد اللي بيتسأل فيها.'),
       ('كام سؤال في اختبار رخصة الدرون في السعودية وكام درجة النجاح؟', 'اختبار الهيئة العامة للطيران المدني 60 سؤالًا بالإنجليزي ودرجة النجاح 75%. لو رسبت تقدر تعيده بعد 14 يومًا حضوريًا.'),
       ('أقدّم على رخصة الدرون في السعودية منين؟', 'التقديم من منصة الطائرات بدون طيار التابعة للهيئة uas.gaca.gov.sa، وبعدها الفحص الأمني ثم الاختبار.'),
       ('هل الاختبار باللغة العربية؟', 'اختبار الهيئة في السعودية واختبار FAA في أمريكا بالإنجليزي، عشان كده لازم تذاكر المصطلحات الإنجليزية مع فهمها بالعربي.')],
'ur': [('کیا یہ GACA یا FAA کے اصل سوالات ہیں؟', 'نہیں، اصل سوالات شائع نہیں ہوتے۔ یہ سوالات قوانین کے متن سے بنائے گئے ہیں اور ہر ایک کا حوالہ دیا گیا ہے۔'),
       ('سعودی عرب میں ڈرون لائسنس کے امتحان میں کتنے سوالات ہوتے ہیں؟', '60 انگریزی سوالات، پاسنگ مارکس 75%۔ فیل ہونے پر 14 دن بعد دوبارہ دے سکتے ہیں۔'),
       ('کیا امتحان اردو میں ہوتا ہے؟', 'نہیں، GACA کا امتحان انگریزی میں ہوتا ہے، اس لیے انگریزی اصطلاحات اردو وضاحت کے ساتھ سمجھنا ضروری ہے۔')],
}

PAGES = {'drone-practice-test': {
 'en': dict(title='Free Drone Licence Practice Test (FAA Part 107, GACA, UAE)', crumb='Drone licence practice test',
            desc='Free drone pilot practice test with 17 questions from FAA Part 107, Saudi GACA and UAE GCAA rules. Each answer is explained with its regulation section.',
            h1='Free drone licence practice test', eyebrow='Part 107 · GACA · GCAA', lead='17 questions on the rules every remote pilot test asks about, each explained with the section it comes from.',
            body=BODY['en'], quizzes={'main': QS['en']}, faq=FAQ['en'], app='waypoint', checked=C, sources=SRC, related=REL, **{'pass': 0.75}),
 'ar': dict(title='اختبار تجريبي لرخصة الدرون مجانًا: أسئلة الهيئة العامة للطيران المدني وPart 107', crumb='اختبار رخصة الدرون التجريبي',
            desc='اختبار تجريبي مجاني لرخصة الطائرات بدون طيار: 17 سؤالًا من لوائح الهيئة العامة للطيران المدني في السعودية وFAA Part 107 والإمارات، مع شرح عربي لكل إجابة ورقم المادة.',
            h1='اختبار رخصة الدرون التجريبي مجانًا', eyebrow='الهيئة العامة للطيران المدني · FAA · GCAA', lead='17 سؤالًا عن القواعد اللي بتيجي في كل اختبار لرخصة الطيار عن بعد، وكل إجابة مشروحة بالعربي ومعاها رقم المادة.',
            body=BODY['ar'], quizzes={'main': QS['ar']}, faq=FAQ['ar'], app='waypoint', checked=C, sources=SRC, related=REL, **{'pass': 0.75}),
 'ur': dict(title='ڈرون لائسنس کا مفت پریکٹس ٹیسٹ: سعودی عرب GACA اور امارات', crumb='ڈرون لائسنس پریکٹس ٹیسٹ',
            desc='سعودی عرب (GACA)، امارات اور امریکہ کے قوانین سے ڈرون لائسنس کے 14 مفت پریکٹس سوالات، ہر جواب کی اردو وضاحت اور حوالے کے ساتھ۔',
            h1='ڈرون لائسنس کا مفت پریکٹس ٹیسٹ', eyebrow='GACA · GCAA · FAA', lead='وہ قوانین جن پر ہر ریموٹ پائلٹ امتحان میں سوال آتا ہے، 14 سوالات اور ہر جواب کا حوالہ۔',
            body=BODY['ur'], quizzes={'main': QS['ur']}, faq=FAQ['ur'], app='waypoint', checked=C, sources=SRC, related=['drone-rules-saudi-arabia', 'drone-rules-uae'], **{'pass': 0.75}),
}}
for _p in PAGES['drone-practice-test'].values():
    _p['pass'] = 0.75
