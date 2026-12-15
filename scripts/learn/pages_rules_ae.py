# Drone rules in the UAE (GCAA). Facts from CAR-UAR Issue 04 and the u.ae portal (updated 2 Sep 2026), read 2026-12-15.
from src import *
C = '2026-12-15'
SRC = [GCAA_UAR, UAE_PORTAL, ('GCAA — Safety Decision 2026-03, Issue 03 (PDF)', 'https://www.gcaa.gov.ae/en/epublication/EPublications/Safety%20Decisions/2026/2035-SAFETY%20DECISION%202026-03%20-%20TEMPORARY%20SUSPENSION%20OF%20UNMANNED%20AIRCRAFT%20SYSTEMS%20DRONES%20LIGHT%20SPORT%20AIRCRAFT%20AND%20BALLOON%20-%20ISSUE%2003.pdf')]
REL = ['drone-practice-test', 'drone-rules-gulf', 'drone-rules-saudi-arabia', 'drone-rules-qatar', 'drone-rules-oman', 'drone-rules-egypt', 'drone-rules-usa']

AR = '''<p class="lp-note"><b>تنبيه مهم:</b> الهيئة العامة للطيران المدني علّقت مؤقتًا كل تصاريح وأنشطة الدرون التجارية والترفيهية بقرار السلامة 2026-03، وآخر إصدار منشور منه (الإصدار 03) بتاريخ 27 أبريل 2026، ولم نجد إصدارًا أحدث منشورًا يلغيه. القواعد التالية هي اللائحة الأساسية لما يُستأنف الطيران، فتأكد من الهيئة قبل أي رحلة.</p><p>في الإمارات، الطيران بالدرون للهواية تنظمه <b>الهيئة العامة للطيران المدني (GCAA)</b> في لائحة CAR-UAR (الإصدار 04)، والتسجيل والتصاريح كلها على <b>منصة UAE Drones</b>. دي أهم القواعد من نص اللائحة وبوابة حكومة الإمارات.</p>
<h2>مين يقدر يطير درون للهواية؟</h2>
<ul><li><b>السن والإقامة:</b> 18 سنة على الأقل ومقيم في الإمارات <cite>(UAR.ORG.005(b))</cite>.</li>
<li><b>التسجيل:</b> على منصة UAE Drones بالدخول عبر الهوية الرقمية UAE PASS <cite>(UAR.ORG.005(a))</cite>.</li>
<li><b>شهادة تدريب:</b> من جهة تدريب معتمدة من الهيئة <cite>(UAR.ORG.010)</cite>.</li>
<li><b>الطائرة نفسها:</b> لازم يكون لها بيان حالة المنتج (Product Status Statement) من وزارة الصناعة والتكنولوجيا المتقدمة <cite>(UAR.ORG.015(a))</cite>، وتدعم التعريف عن بعد Remote ID <cite>(UAR.ORG.015(c))</cite>.</li></ul>
<h2>قواعد الطيران</h2>
<table><tr><th>القاعدة</th><th>الحد</th></tr>
<tr><td>الوزن</td><td>5 كجم أو أقل <cite>(UAR.ORG.020(b)(1))</cite></td></tr>
<tr><td>الارتفاع</td><td>400 قدم (120 م) فوق سطح الأرض <cite>(UAR.ORG.020(b)(4))</cite></td></tr>
<tr><td>الوقت والرؤية</td><td>نهارًا فقط وفي مدى الرؤية البصرية <cite>(UAR.ORG.020(a)(6))</cite></td></tr>
<tr><td>المكان</td><td>المناطق المعتمدة (المنطقة الخضراء) بعد موافقة على المنصة <cite>(UAR.ORG.020)</cite></td></tr>
<tr><td>المطارات</td><td>بعيد 5 كم على الأقل عن السور الخارجي لأي مطار (بوابة u.ae)</td></tr></table>
<h2>الممنوعات</h2>
<ul><li>الطيران في المناطق المحظورة.</li><li>تعديل الطائرة أو تركيب كاميرات أو أجهزة تسجيل إضافية أو حمل بضائع <cite>(UAR.ORG.030)</cite>.</li>
<li>استخدام الكاميرا خارج مناطق الطيران أو بما يخالف قوانين الخصوصية (بوابة u.ae).</li></ul>
<p>المخالفات عليها جزاءات إدارية، بالإضافة للعقوبات في المرسوم بقانون اتحادي رقم 26 لسنة 2022.</p>
<h2>للشركات والتصوير التجاري</h2>
<p>التشغيل التجاري يحتاج تفويض مشغل طائرات بدون طيار (UOA) رسومه 1,200 درهم، وتصريح قبل كل رحلة في المناطق الحمراء، وموافقة أمنية لو الرحلة فيها كاميرا أو بث فيديو (بوابة u.ae).</p>
<p class="lp-note">للاستفسار: drones@gcaa.gov.ae أو 8004466. ولو حصل حادث أو فقدت السيطرة على الطائرة بلّغ الهيئة فورًا.</p>
<p>بتجهز لرخصة طيار درون محترف؟ جرّب <a href="/learn/ar/drone-practice-test">الاختبار التجريبي المجاني</a>.</p>
{{CTA}}'''

EN = '''<p class="lp-note"><b>Important:</b> the GCAA temporarily suspended all commercial and recreational drone authorisations and flights under Safety Decision 2026-03. The latest published issue (Issue 03) is dated 27 April 2026, and we found no later issue published that cancels it. The rules below are the standing regulation for when flying resumes, so check with the GCAA before any flight.</p><p>Recreational drone flying in the UAE is governed by the <b>General Civil Aviation Authority (GCAA)</b> under CAR-UAR Issue 04, and registration and flight approvals run through the <b>UAE Drones platform</b>. Here are the key rules from the regulation and the UAE government portal.</p>
<h2>Who can fly for fun?</h2>
<ul><li><b>Age and residency:</b> 18 or over and a UAE resident <cite>(UAR.ORG.005(b))</cite>.</li>
<li><b>Registration</b> on UAE Drones, signing in with UAE PASS <cite>(UAR.ORG.005(a))</cite>.</li>
<li><b>Training certificate</b> from a GCAA-accredited training organisation <cite>(UAR.ORG.010)</cite>.</li>
<li><b>The drone</b> needs a Product Status Statement from the Ministry of Industry and Advanced Technology <cite>(UAR.ORG.015(a))</cite> and Remote ID <cite>(UAR.ORG.015(c))</cite>.</li></ul>
<h2>Flight rules</h2>
<table><tr><th>Rule</th><th>Limit</th></tr>
<tr><td>Weight</td><td>5 kg or less <cite>(UAR.ORG.020(b)(1))</cite></td></tr>
<tr><td>Height</td><td>400 ft (120 m) above ground <cite>(UAR.ORG.020(b)(4))</cite></td></tr>
<tr><td>Time and sight</td><td>Daylight only, within visual line of sight <cite>(UAR.ORG.020(a)(6))</cite></td></tr>
<tr><td>Where</td><td>Approved (green) zones, with an approval on the platform <cite>(UAR.ORG.020)</cite></td></tr>
<tr><td>Airports</td><td>At least 5 km from any airport’s outer fence (u.ae)</td></tr></table>
<h2>Not allowed</h2>
<ul><li>Flying in restricted areas.</li><li>Modifying the drone, fitting extra cameras or recording devices, or carrying goods <cite>(UAR.ORG.030)</cite>.</li>
<li>Using the camera outside flying zones or against privacy laws (u.ae).</li></ul>
<p>Breaches carry administrative penalties as well as those in Federal Decree-Law No. 26 of 2022.</p>
<h2>Can tourists fly a drone in Dubai or Abu Dhabi?</h2>
<p>The recreational rules tie registration to UAE residents aged 18 or over, so a visitor cannot simply register and fly. If you plan to bring a drone, ask the GCAA first at drones@gcaa.gov.ae.</p>
<h2>Commercial work</h2>
<p>Operators need an Unmanned Aircraft Operator Authorisation (UOA, AED 1,200), a permission before each flight in a red zone, and a security clearance when the flight uses a camera or video stream (u.ae).</p>
<p class="lp-note">Questions: drones@gcaa.gov.ae or 8004466. Report an accident or loss of control to the GCAA straight away.</p>
{{CTA}}'''

UR = '''<p class="lp-note"><b>اہم:</b> GCAA نے سیفٹی فیصلہ 2026-03 کے تحت تمام تجارتی اور تفریحی ڈرون پروازیں اور اجازت نامے عارضی طور پر معطل کیے ہیں (آخری شائع شدہ ایشو 03، 27 اپریل 2026)۔ پرواز سے پہلے GCAA سے تصدیق کریں۔</p><p>امارات میں تفریحی ڈرون کے قوانین <b>GCAA</b> کی CAR-UAR (ایشو 04) میں ہیں، اور رجسٹریشن <b>UAE Drones پلیٹ فارم</b> پر ہوتی ہے۔</p>
<h2>کون اڑا سکتا ہے؟</h2>
<ul><li>عمر 18 سال اور امارات کا رہائشی <cite>(UAR.ORG.005(b))</cite>۔</li>
<li>UAE PASS کے ساتھ UAE Drones پر رجسٹریشن <cite>(UAR.ORG.005(a))</cite>۔</li>
<li>GCAA سے منظور شدہ ادارے کا ٹریننگ سرٹیفکیٹ <cite>(UAR.ORG.010)</cite>۔</li></ul>
<h2>پرواز کے قوانین</h2>
<ul><li><b>وزن:</b> 5 کلو یا کم <cite>(UAR.ORG.020(b)(1))</cite>۔</li><li><b>اونچائی:</b> زمین سے 400 فٹ (120 میٹر) <cite>(UAR.ORG.020(b)(4))</cite>۔</li>
<li><b>وقت:</b> صرف دن میں، نظر کی حد کے اندر <cite>(UAR.ORG.020(a)(6))</cite>۔</li><li><b>جگہ:</b> صرف منظور شدہ (گرین) زون میں۔</li>
<li><b>ایئرپورٹ:</b> ایئرپورٹ کی بیرونی باڑ سے کم از کم 5 کلومیٹر دور (u.ae)۔</li></ul>
<h2>منع ہے</h2><ul><li>ممنوعہ علاقوں میں پرواز۔</li><li>ڈرون میں تبدیلی، اضافی کیمرہ یا ریکارڈنگ ڈیوائس لگانا، یا سامان لے جانا <cite>(UAR.ORG.030)</cite>۔</li></ul>
<p class="lp-note">سوالات کے لیے: drones@gcaa.gov.ae یا 8004466۔</p>
{{CTA}}'''

def short(intro, who, rules, tourist, contact):
    return (f'<p>{intro}</p><h2>{who[0]}</h2><ul>' + ''.join(f'<li>{x}</li>' for x in who[1]) + f'</ul><h2>{rules[0]}</h2><ul>'
            + ''.join(f'<li>{x}</li>' for x in rules[1]) + f'</ul><h2>{tourist[0]}</h2><p>{tourist[1]}</p><p class="lp-note">{contact}</p>{{{{CTA}}}}')

TR = short('<b>Önemli:</b> GCAA, 2026-03 sayılı Güvenlik Kararı ile tüm ticari ve hobi drone izinlerini ve uçuşlarını geçici olarak askıya aldı (son yayımlanan sayı 27 Nisan 2026). Uçmadan önce GCAA’ya danışın.</p><p>BAE’de hobi amaçlı drone uçuşlarını <b>Genel Sivil Havacılık Otoritesi (GCAA)</b>, CAR-UAR Issue 04 yönetmeliğiyle düzenler. Kayıt ve uçuş izinleri <b>UAE Drones</b> platformundan yapılır.',
 ('Kimler uçurabilir?', ['18 yaşında veya daha büyük ve BAE’de ikamet eden kişiler <cite>(UAR.ORG.005(b))</cite>.', 'UAE PASS ile UAE Drones platformuna kayıt <cite>(UAR.ORG.005(a))</cite>.', 'GCAA onaylı bir eğitim kurumundan eğitim sertifikası <cite>(UAR.ORG.010)</cite>.']),
 ('Uçuş kuralları', ['Ağırlık en fazla 5 kg <cite>(UAR.ORG.020(b)(1))</cite>.', 'Yerden en fazla 400 ft (120 m) <cite>(UAR.ORG.020(b)(4))</cite>.', 'Sadece gündüz ve görüş mesafesi içinde <cite>(UAR.ORG.020(a)(6))</cite>.', 'Yalnızca onaylı (yeşil) bölgelerde.', 'Havalimanı dış çitinden en az 5 km uzakta (u.ae).', 'Drone’u değiştirmek, ek kamera veya kayıt cihazı takmak ve yük taşımak yasaktır <cite>(UAR.ORG.030)</cite>.']),
 ('Turist olarak Dubai’de drone uçurabilir miyim?', 'Hobi kuralları kaydı BAE’de ikamet eden 18 yaş üstü kişilere bağlar; bu yüzden turistler doğrudan kayıt olup uçamaz. Drone götürmeden önce GCAA’ya sorun: drones@gcaa.gov.ae.'),
 'İletişim: drones@gcaa.gov.ae · 8004466.')
FR = short('<b>Important :</b> la GCAA a suspendu temporairement toutes les autorisations et tous les vols de drones, commerciaux et de loisir, par la décision de sécurité 2026-03 (dernière édition publiée le 27 avril 2026). Renseignez-vous auprès de la GCAA avant tout vol.</p><p>Aux Émirats arabes unis, le drone de loisir est encadré par l’<b>Autorité générale de l’aviation civile (GCAA)</b> dans le règlement CAR-UAR, édition 04. L’enregistrement et les autorisations passent par la plateforme <b>UAE Drones</b>.',
 ('Qui peut voler ?', ['Les résidents des Émirats âgés d’au moins 18 ans <cite>(UAR.ORG.005(b))</cite>.', 'Enregistrement sur UAE Drones avec UAE PASS <cite>(UAR.ORG.005(a))</cite>.', 'Un certificat de formation d’un organisme agréé par la GCAA <cite>(UAR.ORG.010)</cite>.']),
 ('Règles de vol', ['5 kg maximum <cite>(UAR.ORG.020(b)(1))</cite>.', '400 ft (120 m) au-dessus du sol maximum <cite>(UAR.ORG.020(b)(4))</cite>.', 'De jour uniquement et à vue <cite>(UAR.ORG.020(a)(6))</cite>.', 'Seulement dans les zones autorisées (vertes).', 'À au moins 5 km de la clôture de tout aéroport (u.ae).', 'Interdit de modifier le drone, d’ajouter caméras ou enregistreurs, ou de transporter des marchandises <cite>(UAR.ORG.030)</cite>.']),
 ('Peut-on faire voler un drone à Dubaï en touriste ?', 'Les règles de loisir réservent l’enregistrement aux résidents de 18 ans et plus : un visiteur ne peut pas simplement s’enregistrer et voler. Avant d’emporter un drone, interrogez la GCAA : drones@gcaa.gov.ae.'),
 'Contact : drones@gcaa.gov.ae · 8004466.')
DE = short('<b>Wichtig:</b> Die GCAA hat mit der Sicherheitsentscheidung 2026-03 alle gewerblichen und privaten Drohnengenehmigungen und -flüge vorübergehend ausgesetzt (letzte veröffentlichte Ausgabe vom 27. April 2026). Fragen Sie vor jedem Flug bei der GCAA nach.</p><p>In den Vereinigten Arabischen Emiraten regelt die <b>Generalbehörde für Zivilluftfahrt (GCAA)</b> das Hobbyfliegen mit Drohnen in der Verordnung CAR-UAR, Ausgabe 04. Registrierung und Fluggenehmigungen laufen über die Plattform <b>UAE Drones</b>.',
 ('Wer darf fliegen?', ['Einwohner der VAE ab 18 Jahren <cite>(UAR.ORG.005(b))</cite>.', 'Registrierung auf UAE Drones mit UAE PASS <cite>(UAR.ORG.005(a))</cite>.', 'Ein Schulungszertifikat einer von der GCAA anerkannten Ausbildungsorganisation <cite>(UAR.ORG.010)</cite>.']),
 ('Flugregeln', ['Höchstens 5 kg <cite>(UAR.ORG.020(b)(1))</cite>.', 'Höchstens 400 ft (120 m) über Grund <cite>(UAR.ORG.020(b)(4))</cite>.', 'Nur bei Tageslicht und in Sichtweite <cite>(UAR.ORG.020(a)(6))</cite>.', 'Nur in genehmigten (grünen) Zonen.', 'Mindestens 5 km vom Außenzaun jedes Flughafens (u.ae).', 'Verboten: die Drohne umbauen, zusätzliche Kameras oder Aufzeichnungsgeräte anbringen, Fracht transportieren <cite>(UAR.ORG.030)</cite>.']),
 ('Darf ich als Tourist in Dubai eine Drohne fliegen?', 'Die Hobby-Regeln binden die Registrierung an Einwohner ab 18 Jahren; Besucher können sich also nicht einfach registrieren und fliegen. Fragen Sie vor der Reise bei der GCAA nach: drones@gcaa.gov.ae.'),
 'Kontakt: drones@gcaa.gov.ae · 8004466.')
ES = short('<b>Importante:</b> la GCAA suspendió temporalmente todas las autorizaciones y vuelos de drones, comerciales y recreativos, con la decisión de seguridad 2026-03 (última edición publicada el 27 de abril de 2026). Consulte a la GCAA antes de volar.</p><p>En los Emiratos Árabes Unidos, el vuelo recreativo con drones lo regula la <b>Autoridad General de Aviación Civil (GCAA)</b> en el reglamento CAR-UAR, edición 04. El registro y los permisos se tramitan en la plataforma <b>UAE Drones</b>.',
 ('¿Quién puede volar?', ['Residentes en los Emiratos de 18 años o más <cite>(UAR.ORG.005(b))</cite>.', 'Registro en UAE Drones con UAE PASS <cite>(UAR.ORG.005(a))</cite>.', 'Certificado de formación de una organización acreditada por la GCAA <cite>(UAR.ORG.010)</cite>.']),
 ('Normas de vuelo', ['Máximo 5 kg <cite>(UAR.ORG.020(b)(1))</cite>.', 'Máximo 400 ft (120 m) sobre el suelo <cite>(UAR.ORG.020(b)(4))</cite>.', 'Solo de día y con contacto visual <cite>(UAR.ORG.020(a)(6))</cite>.', 'Solo en zonas autorizadas (verdes).', 'Al menos a 5 km de la valla exterior de cualquier aeropuerto (u.ae).', 'Prohibido modificar el dron, añadir cámaras o grabadoras, o transportar carga <cite>(UAR.ORG.030)</cite>.']),
 ('¿Puedo volar un dron en Dubái como turista?', 'Las normas recreativas vinculan el registro a residentes de 18 años o más, así que un visitante no puede registrarse y volar sin más. Antes de llevar un dron, consulte a la GCAA: drones@gcaa.gov.ae.'),
 'Contacto: drones@gcaa.gov.ae · 8004466.')

FAQ = {
'ar': [('هل مسموح الطيران بالدرون في الإمارات؟', 'التصاريح معلّقة مؤقتًا حاليًا بقرار السلامة 2026-03. وفي الوضع العادي: مسموح للمقيمين بعد التسجيل على منصة UAE Drones عبر UAE PASS وشهادة تدريب معتمدة، وللطائرات 5 كجم أو أقل، نهارًا وفي المناطق المعتمدة.'),
       ('إزاي أسجل الدرون في الإمارات؟', 'من منصة UAE Drones بالدخول عبر الهوية الرقمية UAE PASS، والطائرة لازم يكون لها بيان حالة منتج من وزارة الصناعة والتكنولوجيا المتقدمة.'),
       ('هل أقدر أطير درون في دبي وأنا سائح؟', 'قواعد الطيران الترفيهي بتشترط إنك مقيم في الإمارات وعمرك 18 سنة، فاسأل الهيئة قبل ما تجيب الدرون معاك: drones@gcaa.gov.ae.')],
'en': [('Is drone flying allowed in the UAE?', 'Drone permits are temporarily suspended under Safety Decision 2026-03. Normally: yes for residents who register on UAE Drones with UAE PASS and hold a training certificate, with drones of 5 kg or less, in daylight and in approved zones.'),
       ('How do I register my drone in the UAE?', 'On the UAE Drones platform, signing in with UAE PASS. The drone needs a Product Status Statement from the Ministry of Industry and Advanced Technology.'),
       ('Can I fly a drone in Dubai as a tourist?', 'The recreational rules require the pilot to be a UAE resident aged 18 or over. Ask the GCAA before you travel: drones@gcaa.gov.ae.')],
'ur': [('کیا امارات میں ڈرون اڑانا جائز ہے؟', 'فی الحال سیفٹی فیصلہ 2026-03 کے تحت عارضی معطلی ہے۔ عام حالات میں رہائشیوں کے لیے، UAE Drones پر رجسٹریشن اور ٹریننگ سرٹیفکیٹ کے بعد، 5 کلو تک، دن میں اور منظور شدہ زون میں۔')],
'tr': [('Dubai’ye drone götürebilir miyim?', 'Hobi uçuşu için kayıt BAE’de ikamet eden 18 yaş üstü kişilere bağlıdır. Seyahatten önce GCAA’ya sorun: drones@gcaa.gov.ae.')],
'fr': [('Puis-je emporter mon drone à Dubaï ?', 'L’enregistrement de loisir est réservé aux résidents de 18 ans et plus. Renseignez-vous auprès de la GCAA avant le voyage : drones@gcaa.gov.ae.')],
'de': [('Darf ich meine Drohne nach Dubai mitnehmen?', 'Die Hobby-Registrierung ist Einwohnern ab 18 vorbehalten. Fragen Sie vor der Reise bei der GCAA nach: drones@gcaa.gov.ae.')],
'es': [('¿Puedo llevar mi dron a Dubái?', 'El registro recreativo está reservado a residentes de 18 años o más. Consulte a la GCAA antes del viaje: drones@gcaa.gov.ae.')],
}

def P(title, crumb, desc, h1, eyebrow, lead, body, lang):
    rel = REL if lang in ('ar', 'en') else ['drone-rules-egypt', 'drone-practice-test', 'drone-rules-saudi-arabia']
    return dict(title=title, crumb=crumb, desc=desc, h1=h1, eyebrow=eyebrow, lead=lead, body=body, faq=FAQ[lang], app='waypoint', checked=C, sources=SRC, related=rel, img='/assets/share/ae-drone.jpg')

PAGES = {'drone-rules-uae': {
 'ar': P('قوانين الدرون في الإمارات 2026: التسجيل على منصة UAE Drones وشروط الهيئة', 'قوانين الدرون في الإمارات',
         'تسجيل الدرون في الإمارات على منصة UAE Drones عبر UAE PASS: الوزن المسموح 5 كجم، الارتفاع 400 قدم، الطيران نهارًا في المناطق الخضراء، والممنوعات والعقوبات حسب لائحة GCAA.',
         'قوانين الدرون في الإمارات وطريقة التسجيل', 'الهيئة العامة للطيران المدني · CAR-UAR', 'مين يقدر يطير، وفين، وإزاي تسجل على منصة UAE Drones، من نص لائحة الهيئة وبوابة حكومة الإمارات.', AR, 'ar'),
 'en': P('UAE Drone Rules 2026: Registering on UAE Drones and GCAA Limits', 'Drone rules in the UAE',
         'How to fly a drone legally in the UAE: register on the UAE Drones platform with UAE PASS, 5 kg limit, 400 ft, daylight only in green zones, banned modifications, and what tourists should know.',
         'Drone rules in the UAE and how to register', 'GCAA · CAR-UAR Issue 04', 'Who can fly, where, and how to register on UAE Drones, from the GCAA regulation and the UAE government portal.', EN, 'en'),
 'ur': P('امارات میں ڈرون کے قوانین 2026: UAE Drones پر رجسٹریشن', 'امارات میں ڈرون قوانین',
         'امارات میں ڈرون کیسے قانونی طور پر اڑائیں: UAE PASS کے ساتھ UAE Drones پر رجسٹریشن، 5 کلو کی حد، 400 فٹ، صرف دن میں گرین زون میں۔',
         'امارات میں ڈرون کے قوانین اور رجسٹریشن', 'GCAA · CAR-UAR', 'کون، کہاں اور کیسے، GCAA کے قوانین سے۔', UR, 'ur'),
 'tr': P('Dubai ve BAE’de Drone Kuralları 2026: Turistler Drone Uçurabilir mi?', 'BAE drone kuralları',
         'Dubai’de drone uçurmak serbest mi? BAE GCAA kuralları: UAE Drones kaydı, 5 kg sınırı, 400 ft, sadece gündüz ve yeşil bölgeler, turistler için bilinmesi gerekenler.',
         'BAE ve Dubai’de drone kuralları', 'GCAA · CAR-UAR', 'Kimler, nerede ve nasıl uçurabilir; GCAA yönetmeliğine göre.', TR, 'tr'),
 'fr': P('Drone à Dubaï et aux Émirats 2026 : règles GCAA et touristes', 'Règles drones aux Émirats',
         'Drone à Dubaï autorisé ? Règles de la GCAA : enregistrement sur UAE Drones, 5 kg maximum, 400 ft, de jour en zone verte, et ce que les touristes doivent savoir.',
         'Règles des drones aux Émirats et à Dubaï', 'GCAA · CAR-UAR', 'Qui peut voler, où et comment s’enregistrer, d’après le règlement de la GCAA.', FR, 'fr'),
 'de': P('Drohne in Dubai und den VAE 2026: GCAA-Regeln für Touristen', 'Drohnenregeln VAE',
         'Ist eine Drohne in Dubai erlaubt? GCAA-Regeln: Registrierung auf UAE Drones, maximal 5 kg, 400 ft, nur tagsüber in grünen Zonen, und was Touristen wissen sollten.',
         'Drohnenregeln in den VAE und in Dubai', 'GCAA · CAR-UAR', 'Wer fliegen darf, wo und wie die Registrierung läuft – nach der GCAA-Verordnung.', DE, 'de'),
 'es': P('Dron en Dubái y Emiratos 2026: normas GCAA y turistas', 'Normas de drones en Emiratos',
         '¿Se puede volar un dron en Dubái? Normas de la GCAA: registro en UAE Drones, máximo 5 kg, 400 ft, solo de día en zonas verdes, y qué deben saber los turistas.',
         'Normas de drones en Emiratos y Dubái', 'GCAA · CAR-UAR', 'Quién puede volar, dónde y cómo registrarse, según el reglamento de la GCAA.', ES, 'es'),
}}
