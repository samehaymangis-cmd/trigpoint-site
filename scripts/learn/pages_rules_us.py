# Drone rules in the USA (FAA). Facts from 14 CFR Part 107 (eCFR, current 11 Dec 2026) and FAA pages, read 2026-12-15.
from src import *
C = '2026-12-15'
SRC = [ECFR107, FAA_RPC, FAA_MATRIX, FAA_REC]
REL = ['drone-practice-test', 'drone-part-108-bvlos', 'drone-rules-saudi-arabia', 'drone-rules-gulf', 'drone-rules-uae', 'drone-rules-egypt']

EN = '''<p>In the United States the <b>FAA</b> sets two paths: fly for fun under the recreational exception, or fly for any other purpose (paid work, real estate, survey, inspection) under <b>Part 107</b> with a Remote Pilot Certificate.</p>
<h2>Flying for fun (recreational)</h2>
<ul><li>Pass <b>TRUST</b>, the free recreational safety test, and carry proof.</li>
<li><b>Register</b> drones of 250 g (0.55 lb) or more on FAA DroneZone and mark the registration number.</li>
<li>Stay at or below <b>400 ft</b> in uncontrolled (Class G) airspace; controlled airspace needs authorization through LAANC or DroneZone.</li>
<li>Registered drones need <b>Remote ID</b>, unless flown at an FAA-recognized identification area (FRIA).</li>
<li>Follow the safety guidelines of a community-based organization.</li></ul>
<h2>Part 107 operating rules</h2>
<table><tr><th>Rule</th><th>Limit</th></tr>
<tr><td>Weight</td><td>Less than 55 lb at takeoff <cite>(107.3)</cite></td></tr>
<tr><td>Altitude</td><td>400 ft AGL, or within 400 ft of a structure <cite>(107.51(b))</cite></td></tr>
<tr><td>Speed</td><td>87 knots (100 mph) <cite>(107.51(a))</cite></td></tr>
<tr><td>Visibility</td><td>3 statute miles <cite>(107.51(c))</cite></td></tr>
<tr><td>Clouds</td><td>500 ft below, 2,000 ft horizontally <cite>(107.51(d))</cite></td></tr>
<tr><td>Line of sight</td><td>Visual line of sight <cite>(107.31)</cite></td></tr>
<tr><td>Night and twilight</td><td>Anti-collision lights visible 3 statute miles <cite>(107.29)</cite></td></tr>
<tr><td>Airspace</td><td>Class B, C, D and surface Class E need ATC authorization <cite>(107.41)</cite></td></tr>
<tr><td>One drone at a time</td><td><cite>(107.35)</cite>; yield right of way to crewed aircraft <cite>(107.37)</cite></td></tr>
<tr><td>Accidents</td><td>Report within 10 days: serious injury or property damage over $500 <cite>(107.9)</cite></td></tr></table>
<h2>How to get the Part 107 licence</h2>
<ol><li>Be at least 16 to hold the certificate <cite>(107.61)</cite>; you can sit the test from 14.</li>
<li>Get an FAA Tracking Number (FTN) in IACRA.</li>
<li>Book the <b>Unmanned Aircraft General – Small (UAG)</b> test at an FAA-approved Knowledge Testing Center: 60 questions, 2 hours, 70% to pass.</li>
<li>Fill in FAA Form 8710-13 in IACRA; a TSA security check follows, then you get the certificate.</li>
<li>Stay current with the free online recurrent training every 24 calendar months <cite>(107.65)</cite>. If you fail the test, wait 14 days to retake it <cite>(107.71)</cite>.</li></ol>
<p>Practise with our free <a href="/learn/en/drone-practice-test">Part 107 practice test</a>.</p>
{{CTA}}'''

AR = '''<p>في أمريكا، <b>FAA</b> عاملة طريقين: تطير للهواية تحت استثناء الطيران الترفيهي، أو تطير لأي غرض تاني (شغل بفلوس، تصوير عقارات، مساحة، فحص منشآت) تحت <b>Part 107</b> بشهادة طيار عن بعد.</p>
<h2>الطيران للهواية</h2>
<ul><li>اجتاز اختبار <b>TRUST</b> المجاني للسلامة وخلّي إثباته معاك.</li>
<li><b>سجّل</b> أي درون وزنه 250 جرامًا أو أكتر على FAA DroneZone واكتب رقم التسجيل عليه.</li>
<li>ما تعلاش عن <b>400 قدم</b> في المجال الجوي غير الخاضع للمراقبة (Class G)، والمجال الخاضع للمراقبة محتاج تصريح من LAANC أو DroneZone.</li>
<li>الدرونات المسجلة محتاجة <b>Remote ID</b>، إلا لو بتطير في منطقة معتمدة من FAA (FRIA).</li></ul>
<h2>قواعد Part 107</h2>
<table><tr><th>القاعدة</th><th>الحد</th></tr>
<tr><td>الوزن</td><td>أقل من 55 رطلًا <cite>(107.3)</cite></td></tr>
<tr><td>الارتفاع</td><td>400 قدم فوق سطح الأرض، أو داخل 400 قدم من منشأة <cite>(107.51(b))</cite></td></tr>
<tr><td>السرعة</td><td>87 عقدة (100 ميل/ساعة) <cite>(107.51(a))</cite></td></tr>
<tr><td>مدى الرؤية</td><td>3 أميال <cite>(107.51(c))</cite></td></tr>
<tr><td>السحب</td><td>500 قدم تحتها و2,000 قدم أفقيًا <cite>(107.51(d))</cite></td></tr>
<tr><td>الليل</td><td>إضاءة مانعة للتصادم تُرى من 3 أميال <cite>(107.29)</cite></td></tr>
<tr><td>المجال الجوي</td><td>Class B وC وD وE السطحي محتاجين تصريح من المراقبة الجوية <cite>(107.41)</cite></td></tr>
<tr><td>الحوادث</td><td>تبليغ خلال 10 أيام عن إصابة خطيرة أو تلفيات فوق 500 دولار <cite>(107.9)</cite></td></tr></table>
<h2>خطوات رخصة Part 107</h2>
<ol><li>السن 16 سنة للرخصة <cite>(107.61)</cite>، وتقدر تدخل الاختبار من 14.</li>
<li>اعمل رقم تتبع FTN على IACRA.</li>
<li>احجز اختبار <b>UAG</b> في مركز اختبار معتمد من FAA: 60 سؤالًا في ساعتين، والنجاح 70%.</li>
<li>املأ نموذج 8710-13 على IACRA، وبعد الفحص الأمني من TSA بتستلم الرخصة.</li>
<li>جدّد بالتدريب الدوري المجاني أونلاين كل 24 شهرًا <cite>(107.65)</cite>. ولو رسبت تستنى 14 يومًا قبل الإعادة <cite>(107.71)</cite>.</li></ol>
<p>جرّب <a href="/learn/ar/drone-practice-test">الاختبار التجريبي المجاني</a> قبل ما تحجز.</p>
{{CTA}}'''

ES = '''<p>En Estados Unidos la <b>FAA</b> distingue dos caminos: volar por diversión bajo la excepción recreativa, o volar con cualquier otro fin (trabajo pagado, bienes raíces, topografía, inspección) bajo la <b>Parte 107</b> con un certificado de piloto remoto.</p>
<h2>Vuelo recreativo</h2>
<ul><li>Aprobar <b>TRUST</b>, el test de seguridad gratuito, y llevar el comprobante.</li>
<li><b>Registrar</b> en FAA DroneZone los drones de 250 g (0,55 lb) o más y marcar el número.</li>
<li>No superar <b>400 ft</b> en espacio aéreo no controlado (Clase G); el espacio controlado requiere autorización por LAANC o DroneZone.</li>
<li>Los drones registrados necesitan <b>Remote ID</b>, salvo en una zona reconocida por la FAA (FRIA).</li></ul>
<h2>Reglas de la Parte 107</h2>
<table><tr><th>Regla</th><th>Límite</th></tr>
<tr><td>Peso</td><td>Menos de 55 lb <cite>(107.3)</cite></td></tr>
<tr><td>Altitud</td><td>400 ft sobre el suelo <cite>(107.51(b))</cite></td></tr>
<tr><td>Velocidad</td><td>87 nudos (100 mph) <cite>(107.51(a))</cite></td></tr>
<tr><td>Visibilidad</td><td>3 millas terrestres <cite>(107.51(c))</cite></td></tr>
<tr><td>Nubes</td><td>500 ft por debajo y 2.000 ft en horizontal <cite>(107.51(d))</cite></td></tr>
<tr><td>Noche</td><td>Luces anticolisión visibles a 3 millas <cite>(107.29)</cite></td></tr>
<tr><td>Accidentes</td><td>Reportar en 10 días si hay lesión grave o daños de más de 500 USD <cite>(107.9)</cite></td></tr></table>
<h2>Cómo sacar la licencia de dron Parte 107</h2>
<ol><li>Tener 16 años para el certificado <cite>(107.61)</cite>; el examen se puede hacer desde los 14.</li>
<li>Obtener un FTN en IACRA.</li>
<li>Reservar el examen <b>UAG</b> en un centro autorizado por la FAA: 60 preguntas, 2 horas, aprobado con 70%. El examen es en inglés.</li>
<li>Completar el formulario 8710-13 en IACRA; tras la verificación de la TSA recibe el certificado.</li>
<li>Formación periódica gratuita en línea cada 24 meses <cite>(107.65)</cite>; si suspende, espere 14 días para repetir <cite>(107.71)</cite>.</li></ol>
{{CTA}}'''

FAQ = {
'en': [('Do I need a licence to fly a drone in the US?', 'For fun, you need the free TRUST certificate and registration for drones of 250 g or more. For any other purpose you need a Part 107 Remote Pilot Certificate.'),
       ('How hard is the Part 107 test?', 'It has 60 questions in 2 hours and you need 70%.'),
       ('How often do I renew Part 107?', 'Complete the free online recurrent training every 24 calendar months.')],
'ar': [('هل محتاج رخصة عشان أطير درون في أمريكا؟', 'للهواية محتاج شهادة TRUST المجانية وتسجيل الدرون لو 250 جرامًا أو أكتر. لأي غرض تاني محتاج رخصة Part 107.'),
       ('اختبار Part 107 كام سؤال؟', '60 سؤالًا في ساعتين، والنجاح 70%، والاختبار بالإنجليزي.')],
'es': [('¿El examen Parte 107 está en español?', 'El examen UAG de la FAA se hace en inglés: 60 preguntas en 2 horas, con 70% para aprobar.'),
       ('¿Necesito licencia para volar un dron en EE. UU.?', 'Para uso recreativo basta TRUST y el registro si el dron pesa 250 g o más; para cualquier otro uso necesita el certificado de la Parte 107.')],
}

PAGES = {'drone-rules-usa': {
 'en': dict(title='FAA Drone Rules 2026: Part 107 Licence vs Recreational Flying', crumb='Drone rules in the USA',
            desc='US drone rules in one page: recreational TRUST and registration, Part 107 limits (400 ft, 87 knots, 3 miles), and the steps to get your Part 107 licence (60 questions, 70%).',
            h1='FAA drone rules and the Part 107 licence', eyebrow='FAA · 14 CFR Part 107', lead='Recreational vs commercial, the operating limits, and how to get certified, with the CFR section for each rule.',
            body=EN, faq=FAQ['en'], app='waypoint', checked=C, sources=SRC, related=REL, img='/assets/share/us-drone.jpg'),
 'ar': dict(title='رخصة الدرون في أمريكا Part 107: قواعد FAA وخطوات الاختبار 2026', crumb='قوانين الدرون في أمريكا',
            desc='قوانين الدرون في أمريكا: الطيران للهواية بشهادة TRUST، وقواعد Part 107 (400 قدم و87 عقدة)، وخطوات رخصة FAA واختبار 60 سؤالًا بنسبة نجاح 70%.',
            h1='قوانين الدرون في أمريكا ورخصة Part 107', eyebrow='FAA · Part 107', lead='الهواية ولا الشغل؟ الحدود المسموحة وخطوات الرخصة، مع رقم المادة لكل قاعدة.',
            body=AR, faq=FAQ['ar'], app='waypoint', checked=C, sources=SRC, related=REL, img='/assets/share/us-drone.jpg'),
 'es': dict(title='Licencia de dron Parte 107 de la FAA 2026: reglas y examen', crumb='Normas de drones en EE. UU.',
            desc='Licencia de dron en EE. UU.: TRUST y registro para uso recreativo, reglas de la Parte 107 (400 ft, 87 nudos) y pasos para el examen UAG de la FAA (60 preguntas, 70%).',
            h1='Normas de la FAA y licencia de dron Parte 107', eyebrow='FAA · Parte 107', lead='Recreativo o profesional, los límites y cómo certificarse, con la sección de cada regla.',
            body=ES, faq=FAQ['es'], app='waypoint', checked=C, sources=SRC, related=['drone-rules-uae', 'drone-rules-egypt'], img='/assets/share/us-drone.jpg'),
}}
