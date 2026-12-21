# GISP exam guide. Facts from the GISCI Exam Candidate Manual (Aug 2026) and GISCI pages, read 2026-12-15.
from src import *
C = '2026-12-15'
SRC = [GISCI_ECM, GISCI_INFO, GISCI_PORT, GISCI_APM]
# 2026 blueprint: in effect from January 2027, first exam window June 2027 (the 2019 blueprint ended with December 2026).
W = [('Conceptual Foundations', 11), ('Geospatial Data Fundamentals', 14), ('Cartography & Visualization', 11), ('Data Acquisition', 10), ('Data Manipulation', 12),
     ('Analytical Methods', 12), ('Database & Systems Design and Management', 7), ('Application Development', 7), ('Applied Geospatial Technologies', 8), ('Professional Practice', 8)]
WAR = ['الأسس المفاهيمية', 'أساسيات البيانات المكانية', 'الكارتوجرافيا والإظهار', 'جمع البيانات', 'معالجة البيانات', 'طرق التحليل', 'تصميم وإدارة قواعد البيانات والأنظمة', 'تطوير التطبيقات', 'التقنيات الجغرافية التطبيقية', 'الممارسة المهنية']

def Q(q, o, a, why):
    return dict(q=q, o=o, a=a, why=why)

QZ = {
'en': [Q('How many scored questions are on the GISCI exam?', ['60', '100', '150', '160'], 1, '100 scored questions plus up to 60 unscored pretest questions, in 4 hours.'),
       Q('Which knowledge area has the largest weight?', ['Analytical Methods', 'Geospatial Data Fundamentals', 'Cartography & Visualization', 'Professional Practice'], 1, 'Geospatial Data Fundamentals is 14% in the 2026 blueprint; Data Manipulation and Analytical Methods follow at 12% each.'),
       Q('How wide is a UTM zone in longitude?', ['3°', '6°', '10°', '15°'], 1, 'The 60 UTM zones are each 6° of longitude wide.'),
       Q('What is the EPSG code for WGS 84 geographic coordinates?', ['3857', '4326', '32638', '4269'], 1, 'EPSG:4326 is WGS 84 latitude/longitude; 3857 is Web Mercator.'),
       Q('A raster with 30 m cells covers 3 km × 3 km. How many cells is that?', ['1,000', '9,000', '10,000', '90,000'], 2, '3,000 ÷ 30 = 100 cells per side, so 100 × 100 = 10,000.'),
       Q('An Albers conic projection is chosen to preserve…', ['Shape', 'Area', 'Direction', 'Distance from one point'], 1, 'Albers is an equal-area projection, used for area statistics.'),
       Q('On a 1:50,000 map, 2 cm on the map equals…', ['100 m', '500 m', '1 km', '10 km'], 2, '2 cm × 50,000 = 100,000 cm = 1 km.'),
       Q('You fail the exam twice in a row. What happens?', ['You can retake the next day', 'You skip one exam session before reapplying', 'You wait two years', 'You must redo your portfolio'], 1, 'After two consecutive failures, GISCI requires you to skip one exam session.')],
'ar': [Q('كام سؤال محسوب في امتحان GISCI؟', ['60', '100', '150', '160'], 1, '100 سؤال محسوب وحتى 60 سؤال تجريبي مش محسوب، في 4 ساعات.'),
       Q('أي محور له أكبر وزن؟', ['طرق التحليل', 'أساسيات البيانات المكانية', 'الكارتوجرافيا والإظهار', 'الممارسة المهنية'], 1, 'أساسيات البيانات المكانية 14% في دليل 2026، وبعدها معالجة البيانات وطرق التحليل 12% لكل واحد.'),
       Q('عرض نطاق UTM الواحد بكام درجة طول؟', ['3°', '6°', '10°', '15°'], 1, 'نطاقات UTM الـ 60 كل واحد عرضه 6 درجات طول.'),
       Q('كود EPSG للإحداثيات الجغرافية WGS 84؟', ['3857', '4326', '32638', '4269'], 1, 'EPSG:4326 هو WGS 84 خطوط طول وعرض، و3857 هو Web Mercator.'),
       Q('راستر حجم الخلية فيه 30 م بيغطي 3 كم × 3 كم. كام خلية؟', ['1,000', '9,000', '10,000', '90,000'], 2, '3,000 ÷ 30 = 100 خلية في كل ضلع، يعني 100 × 100 = 10,000.'),
       Q('مسقط Albers المخروطي بنختاره عشان يحافظ على…', ['الشكل', 'المساحة', 'الاتجاه', 'المسافة من نقطة'], 1, 'Albers مسقط متساوي المساحات، بيستخدم في إحصائيات المساحة.'),
       Q('في خريطة مقياسها 1:50,000، 2 سم على الخريطة يساوي…', ['100 م', '500 م', '1 كم', '10 كم'], 2, '2 سم × 50,000 = 100,000 سم = 1 كم.'),
       Q('رسبت في الامتحان مرتين ورا بعض. إيه اللي بيحصل؟', ['تعيد تاني يوم', 'تفوّت دورة امتحان واحدة قبل ما تقدّم تاني', 'تستنى سنتين', 'تعيد ملف الخبرة'], 1, 'بعد رسوبين متتاليين لازم تفوّت دورة امتحان واحدة حسب GISCI.')],
}

def table(lang):
    names = [n for n, _ in W] if lang == 'en' else [f'{a} <span dir="ltr">({e})</span>' for a, (e, _) in zip(WAR, W)]
    th = ('Knowledge area', 'Weight') if lang == 'en' else ('المحور', 'الوزن')
    return f'<table><tr><th>{th[0]}</th><th>{th[1]}</th></tr>' + ''.join(f'<tr><td>{n}</td><td>{w}%</td></tr>' for n, (_, w) in zip(names, W)) + '</table>'

EN = f'''<p>The <b>GISP</b> (Certified GIS Professional) from the GIS Certification Institute (GISCI) has two parts: a <b>portfolio</b> of education, experience and contributions, and the <b>Geospatial Core Technical Knowledge Exam</b>.</p>
<h2>The exam at a glance</h2>
<ul><li><b>Questions:</b> 100 scored plus up to 60 unscored pretest questions.</li><li><b>Time:</b> 4 hours, including a short tutorial and survey.</li>
<li><b>Delivery:</b> computer-based, proctored by Pearson VUE.</li><li><b>Fee:</b> US$250 per attempt, the same in every country, non-refundable.</li><li><b>Pass mark:</b> a scaled score of 73. Results are pass/fail only; if you fail you get a performance report by knowledge area.</li>
<li><b>Windows:</b> twice a year, in June and December. The next one is 5–13 June 2027; registration opens on 1 February 2027.</li>
<li><b>Retakes:</b> the next session; after two failures in a row, skip one session.</li></ul>
<h2>Knowledge areas and weights (2026 blueprint)</h2>{table('en')}
<p>Every exam from the June 2027 window follows the 2026 blueprint; the 2019 blueprint ended with December 2026. Geospatial Data Fundamentals is the largest area at 14%: coordinate systems, datums, projections, data models and accuracy. The new Applied Geospatial Technologies area (8%) covers cloud GIS and GeoAI.</p>
<h2>The portfolio</h2>
<p>You need <b>150 points</b>: at least 30 for education, 60 for professional experience and 8 for contributions to the profession, plus 52 from any category. Experience needs at least four years. You have up to six years to complete the certification, counted from your first step: submitting the portfolio or taking the exam, whichever comes first.</p>
<h2>Quick knowledge check</h2><p>Eight questions in the style of the exam topics. Try the UTM and datum questions with our free <a href="/tools/geoconvert">GeoConvert</a> tool.</p>
{{{{QUIZ:main}}}}
<h2>A study plan that works</h2>
<ol><li>Start with Geospatial Data Fundamentals and Data Manipulation: together they are over a quarter of the exam.</li>
<li>Do one timed mock early to find your weak areas, then study by weight.</li>
<li>Do not skip Professional Practice: ethics and standards questions are quick points.</li></ol>
{{{{CTA}}}}'''

AR = f'''<p>شهادة <b>GISP</b> (محترف نظم معلومات جغرافية معتمد) من معهد GISCI ليها جزئين: <b>ملف خبرة (Portfolio)</b> بالتعليم والخبرة والمساهمات، و<b>امتحان المعرفة التقنية الأساسية</b> (Geospatial Core Technical Knowledge Exam).</p>
<h2>الامتحان في سطور</h2>
<ul><li><b>الأسئلة:</b> 100 سؤال محسوب وحتى 60 سؤال تجريبي مش محسوب.</li><li><b>الوقت:</b> 4 ساعات شاملة شرح قصير واستبيان.</li>
<li><b>طريقة الامتحان:</b> على الكمبيوتر في مراكز Pearson VUE.</li><li><b>الرسوم:</b> 250 دولارًا لكل محاولة، نفس السعر في كل الدول، وما بترجعش.</li><li><b>درجة النجاح:</b> 73 درجة موزونة (Scaled). النتيجة نجاح أو رسوب بس، ولو ما نجحتش بيجيلك تقرير أداء لكل محور.</li>
<li><b>المواعيد:</b> مرتين في السنة، يونيو وديسمبر. الدورة الجاية من 5 لـ 13 يونيو 2027، والتسجيل بيفتح 1 فبراير 2027.</li>
<li><b>الإعادة:</b> في الدورة اللي بعدها، ولو رسبت مرتين ورا بعض لازم تفوّت دورة.</li></ul>
<h2>المحاور وأوزانها (دليل 2026)</h2>{table('ar')}
<p>كل الامتحانات من دورة يونيو 2027 ماشية على دليل 2026، ودليل 2019 انتهى مع دورة ديسمبر 2026. أساسيات البيانات المكانية أكبر محور بـ 14%: أنظمة الإحداثيات والداتم والمساقط ونماذج البيانات والدقة. والمحور الجديد التقنيات الجغرافية التطبيقية (8%) بيغطي الـ GIS السحابي والذكاء الاصطناعي الجغرافي.</p>
<h2>ملف الخبرة (Portfolio)</h2>
<p>محتاج <b>150 نقطة</b>: 30 على الأقل للتعليم، و60 للخبرة المهنية، و8 للمساهمات في المهنة، و52 من أي فئة. الخبرة لازم 4 سنين على الأقل. وقدامك لحد 6 سنين تكمّل الشهادة، محسوبة من أول خطوة: تقديم الملف أو دخول الامتحان، أيهما الأول.</p>
<h2>اختبر معلوماتك بسرعة</h2><p>8 أسئلة على مواضيع الامتحان. أسئلة UTM والداتم جرّبها عمليًا في أداة <a href="/tools/geoconvert">GeoConvert</a> المجانية.</p>
{{{{QUIZ:main}}}}
<h2>خطة مذاكرة عملية</h2>
<ol><li>ابدأ بأساسيات البيانات المكانية ومعالجة البيانات، مع بعض أكتر من ربع الامتحان.</li>
<li>امتحن نفسك امتحان تجريبي كامل بدري عشان تعرف نقط ضعفك، وبعدها ذاكر حسب الأوزان.</li>
<li>ما تسيبش الممارسة المهنية: أسئلة الأخلاقيات والمعايير درجات سريعة.</li></ol>
{{{{CTA}}}}'''

PAGES = {'gisp-exam-guide': {
 'en': dict(title='GISP Exam Guide 2027: Format, Knowledge Areas and Practice Questions', crumb='GISP exam guide',
            desc='Everything about the GISCI GISP exam: 100 scored questions in 4 hours, $250, the 10 knowledge areas and weights, the 150-point portfolio, next window June 2027, and free practice questions.',
            h1='GISP exam guide: format, weights and practice questions', eyebrow='GISCI · GISP', lead='The exam, the portfolio and a quick knowledge check, from the GISCI candidate manual (August 2026).',
            body=EN, quizzes={'main': QZ['en']}, faq=[('How many questions are on the GISP exam?', '100 scored questions plus up to 60 unscored pretest questions, in 4 hours.'), ('How much does the GISP exam cost?', 'US$250 per attempt, the same in every country, non-refundable.'), ('What is the GISP passing score?', 'A scaled score of 73; results are reported as pass or fail only.'), ('When is the next GISP exam?', '5–13 June 2027, with registration opening on 1 February 2027.')],
            app='gisp', checked=C, sources=SRC, related=['gisp-practice-test', 'land-area-calculator', 'convert-wgs84-to-utm'], img='/assets/share/sa-gisp.jpg'),
 'ar': dict(title='دليل امتحان GISP 2027: الشكل والمحاور العشرة وأسئلة تجريبية', crumb='دليل امتحان GISP',
            desc='كل حاجة عن امتحان GISP من GISCI: 100 سؤال محسوب في 4 ساعات، 250 دولارًا، المحاور العشرة وأوزانها، ملف الخبرة 150 نقطة، موعد يونيو 2027، وأسئلة تجريبية مجانية بالشرح العربي.',
            h1='دليل امتحان GISP: الشكل والأوزان وأسئلة تجريبية', eyebrow='GISCI · شهادة GISP', lead='الامتحان وملف الخبرة واختبار سريع لمعلوماتك، من دليل المتقدمين الرسمي من GISCI (أغسطس 2026).',
            body=AR, quizzes={'main': QZ['ar']}, faq=[('كام سؤال في امتحان GISP؟', '100 سؤال محسوب وحتى 60 سؤال تجريبي مش محسوب، في 4 ساعات.'), ('رسوم امتحان GISP كام؟', '250 دولارًا لكل محاولة، نفس السعر في كل الدول.'), ('درجة النجاح في GISP كام؟', '73 درجة موزونة، والنتيجة نجاح أو رسوب بس.'), ('امتحان GISP الجاي إمتى؟', 'من 5 لـ 13 يونيو 2027، والتسجيل بيفتح 1 فبراير 2027.')],
            app='gisp', checked=C, sources=SRC, related=['gisp-practice-test', 'land-area-calculator', 'convert-wgs84-to-utm'], img='/assets/share/sa-gisp.jpg'),
}}
PAGES['gisp-exam-guide']['en']['body'] = EN.replace('/tools/geoconvert', '/en/tools/geoconvert')
