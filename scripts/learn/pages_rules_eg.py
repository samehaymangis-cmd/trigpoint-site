# Drones in Egypt. Facts from Law 216 of 2017, Cabinet Decision 931 of 2018 and UK travel advice (updated 4 Dec 2026), read 2026-12-15.
# Not used: claims about an ECAA "ECAR Part 106" (not verified at an official source).
from src import *
C = '2026-12-15'
SRC = [EG_LAW, EG_REG, UK_EG]
REL = ['drone-practice-test', 'drone-rules-gulf', 'drone-rules-saudi-arabia', 'drone-rules-uae', 'drone-rules-usa']

AR = '''<p class="lp-note lp-warn"><b>الخلاصة:</b> في مصر ممنوع تستورد أو تشتري أو تمتلك أو تطير درون من غير <b>تصريح مسبق من وزارة الدفاع</b>. ده مش مجرد تسجيل؛ ده قانون عليه حبس.</p>
<h2>القانون بيقول إيه؟</h2>
<p>القانون رقم 216 لسنة 2017 بتنظيم استخدام الطائرات المحركة آليًا أو لاسلكيًا (صدر 24 ديسمبر 2017):</p>
<ul><li><b>الجهة المختصة:</b> وزارة الدفاع <cite>(المادة 1)</cite>.</li>
<li><b>الممنوع من غير تصريح:</b> الاستيراد والتصنيع والتجميع والتداول والاتجار والحيازة والاستخدام <cite>(المادة 2)</cite>.</li>
<li><b>العقوبة:</b> الحبس من سنة لـ 7 سنين و/أو غرامة من 5,000 لـ 50,000 جنيه، وتتضاعف لو اتكررت، وبتوصل للمؤبد لو الغرض إرهابي وللإعدام لو اتسببت في وفاة، والطائرة بتتصادر في كل الأحوال <cite>(المادة 3)</cite>.</li></ul>
<h2>التصريح بيتطلب إزاي؟</h2>
<p>اللائحة التنفيذية (قرار مجلس الوزراء رقم 931 لسنة 2018):</p>
<ul><li>الطلب بيتقدم لـ <b>هيئة عمليات القوات المسلحة</b> بالمستندات وعدد الطائرات ومواصفاتها ومصدرها <cite>(المادة 2)</cite>.</li>
<li>الرد خلال 30 يوم، ولو مفيش رد يبقى الطلب مرفوض. التصريح ساري لحد 3 سنين، والتجديد قبلها بـ 3 شهور.</li>
<li>اللائحة بتحدد 3 أنواع تصاريح: <b>تجاري</b> للشركات (سجل تجاري وبطاقة ضريبية وموافقات أمنية وموافقة الطيران المدني)، و<b>رياضي</b> للأندية والهيئات الرياضية، و<b>علمي</b> للجامعات ومراكز البحث <cite>(المواد 3 إلى 5)</cite>.</li>
<li>لو اترفضت تقدر تتظلم خلال 15 يوم <cite>(المادة 7)</cite>.</li></ul>
<h2>طب والدرون اللعبة؟</h2>
<p>اللائحة استثنت الطائرات اللي بتحقق <b>كل</b> الشروط دي مع بعض: وزنها 150 جرام أو أقل، ومن غير GPS أو طيار آلي، ومن غير أي كاميرا، وما تطيرش أبعد من 100 متر ولا أعلى من 5 متر، ومن غير أي حمولة. وده بيحتاج تقرير جمركي بالمواصفات وفحص <cite>(المادة 11)</cite>. يعني أي درون عادي بكاميرا مش داخل في الاستثناء ده.</p>
<h2>لو انت جاي مصر سياحة</h2>
<p>الحكومة البريطانية بتنصح المسافرين صراحةً: ما تدخلش أو تستخدم درون في مصر من غير إذن وزارة الدفاع مقدمًا، وممنوع التصوير قرب المواقع العسكرية والحساسة زي قناة السويس.</p>
<h2>بتشتغل بالدرون في المساحة والتصوير؟</h2>
<p>الطريق القانوني هو التصريح التجاري من خلال شركة. ولو ناوي تشتغل برة مصر، دول زي السعودية والإمارات عندها رخصة طيار عن بعد باختبار نظري؛ شوف <a href="/learn/ar/drone-rules-saudi-arabia">قوانين السعودية</a> و<a href="/learn/ar/drone-practice-test">الاختبار التجريبي</a>.</p>
{{CTA}}'''

EN = '''<p class="lp-note lp-warn"><b>Short answer:</b> in Egypt you may not import, buy, own or fly a drone without <b>prior permission from the Ministry of Defence</b>. Breaking this is a criminal offence.</p>
<h2>What the law says</h2>
<p>Law No. 216 of 2017 on remotely or automatically piloted aircraft (issued 24 December 2017):</p>
<ul><li><b>Competent authority:</b> the Ministry of Defence <cite>(Art. 1)</cite>.</li>
<li><b>Banned without a permit:</b> importing, making, assembling, trading, possessing and using drones <cite>(Art. 2)</cite>.</li>
<li><b>Penalty:</b> 1 to 7 years in prison and/or a fine of EGP 5,000–50,000, doubled for a repeat offence, far heavier where there is a terrorist purpose or a death, and the drone is always confiscated <cite>(Art. 3)</cite>.</li></ul>
<h2>How a permit is requested</h2>
<p>The executive regulation (Cabinet Decision No. 931 of 2018):</p>
<ul><li>Applications go to the <b>Armed Forces Operations Authority</b> with the documents and the number, specifications and source of the aircraft <cite>(Art. 2)</cite>.</li>
<li>A decision is due within 30 days, and no answer counts as a refusal. Permits last up to 3 years.</li>
<li>Three permit types: <b>commercial</b> for companies, <b>sports</b> for clubs, and <b>scientific</b> for universities and research bodies <cite>(Arts. 3–5)</cite>.</li>
<li>Appeals within 15 days <cite>(Art. 7)</cite>.</li></ul>
<h2>What about toy drones?</h2>
<p>Only aircraft that meet <b>all</b> of these are outside the law: 150 g or less, no GPS or autopilot, no camera of any kind, cannot fly beyond 100 m or above 5 m, and no payload, confirmed by a customs report and inspection <cite>(Art. 11)</cite>. A normal camera drone does not qualify.</p>
<h2>Travelling to Egypt with a drone</h2>
<p>UK travel advice tells visitors not to import or use a drone without the Ministry of Defence’s permission beforehand, and warns that photographing near military or sensitive sites, including the Suez Canal, is illegal. Leave the drone at home unless you hold the permit before you travel.</p>
{{CTA}}'''

def short(lead, law, permit, toy, travel):
    return (f'<p class="lp-note lp-warn">{lead}</p><h2>{law[0]}</h2><ul>' + ''.join(f'<li>{x}</li>' for x in law[1]) +
            f'</ul><h2>{permit[0]}</h2><p>{permit[1]}</p><h2>{toy[0]}</h2><p>{toy[1]}</p><h2>{travel[0]}</h2><p>{travel[1]}</p>{{{{CTA}}}}')

TR = short('<b>Kısa cevap:</b> Mısır’da Savunma Bakanlığı’nın önceden izni olmadan drone ithal etmek, satın almak, bulundurmak veya uçurmak yasaktır.',
 ('Kanun ne diyor?', ['216 sayılı 2017 Kanunu: yetkili makam Savunma Bakanlığı <cite>(Md. 1)</cite>.', 'İzinsiz ithalat, üretim, ticaret, bulundurma ve kullanım yasak <cite>(Md. 2)</cite>.', 'Ceza: 1–7 yıl hapis ve/veya 5.000–50.000 Mısır lirası para cezası; drone her durumda müsadere edilir <cite>(Md. 3)</cite>.']),
 ('İzin nasıl alınır?', '931 sayılı 2018 Bakanlar Kurulu Kararı’na göre başvuru Silahlı Kuvvetler Harekât Kurumu’na yapılır. Karar 30 gün içinde verilir; cevap gelmezse ret sayılır. İzin türleri şirketler (ticari), spor kulüpleri ve araştırma kurumları içindir.'),
 ('Oyuncak drone’lar', 'Sadece şu şartların hepsini taşıyanlar kanun dışında kalır: 150 g veya daha hafif, GPS ve kamera yok, 100 m’den uzağa ve 5 m’den yükseğe uçamıyor, yük taşımıyor <cite>(Md. 11)</cite>.'),
 ('Mısır’a drone götürmek yasak mı?', 'İzniniz yoksa evet. İngiltere’nin seyahat uyarısı da ziyaretçilere Savunma Bakanlığı izni olmadan drone sokmamalarını ve askerî ya da hassas alanların (Süveyş Kanalı dahil) yakınında fotoğraf çekmemelerini söyler.'))
FR = short('<b>En bref :</b> en Égypte, importer, acheter, détenir ou faire voler un drone sans <b>autorisation préalable du ministère de la Défense</b> est interdit et puni de prison.',
 ('Ce que dit la loi', ['Loi n° 216 de 2017 : autorité compétente, le ministère de la Défense <cite>(art. 1)</cite>.', 'Interdits sans permis : importation, fabrication, commerce, détention et utilisation <cite>(art. 2)</cite>.', 'Peine : 1 à 7 ans de prison et/ou 5 000 à 50 000 livres égyptiennes d’amende ; le drone est toujours confisqué <cite>(art. 3)</cite>.']),
 ('Comment demander un permis ?', 'Selon le décret n° 931 de 2018, la demande se fait auprès de l’Autorité des opérations des forces armées. Réponse sous 30 jours ; sans réponse, la demande est refusée. Les permis visent les entreprises, les clubs sportifs et les organismes de recherche.'),
 ('Et les drones jouets ?', 'Seuls échappent à la loi les appareils qui remplissent toutes ces conditions : 150 g maximum, sans GPS ni caméra, incapables de voler au-delà de 100 m ou au-dessus de 5 m, sans charge <cite>(art. 11)</cite>.'),
 ('Peut-on emporter un drone en Égypte en vacances ?', 'Pas sans permis. Les conseils aux voyageurs du Royaume-Uni demandent de ne pas importer ni utiliser de drone sans l’accord préalable du ministère de la Défense, et rappellent qu’il est illégal de photographier près des sites militaires ou sensibles, dont le canal de Suez.'))
DE = short('<b>Kurz gesagt:</b> In Ägypten ist es verboten, ohne <b>vorherige Genehmigung des Verteidigungsministeriums</b> eine Drohne einzuführen, zu kaufen, zu besitzen oder zu fliegen. Es drohen Haftstrafen.',
 ('Was das Gesetz sagt', ['Gesetz Nr. 216 von 2017: zuständig ist das Verteidigungsministerium <cite>(Art. 1)</cite>.', 'Ohne Genehmigung verboten: Einfuhr, Herstellung, Handel, Besitz und Nutzung <cite>(Art. 2)</cite>.', 'Strafe: 1 bis 7 Jahre Haft und/oder 5.000–50.000 Ägyptische Pfund; die Drohne wird immer eingezogen <cite>(Art. 3)</cite>.']),
 ('Wie beantragt man eine Genehmigung?', 'Nach dem Kabinettsbeschluss Nr. 931 von 2018 geht der Antrag an die Einsatzbehörde der Streitkräfte. Entscheidung innerhalb von 30 Tagen; ohne Antwort gilt der Antrag als abgelehnt. Genehmigungen gibt es für Unternehmen, Sportvereine und Forschungseinrichtungen.'),
 ('Und Spielzeugdrohnen?', 'Nur Geräte, die alle Bedingungen erfüllen, fallen nicht unter das Gesetz: höchstens 150 g, kein GPS, keine Kamera, nicht weiter als 100 m und nicht höher als 5 m, keine Nutzlast <cite>(Art. 11)</cite>.'),
 ('Drohne mit nach Ägypten nehmen?', 'Nur mit Genehmigung. Die britischen Reisehinweise raten, ohne vorherige Erlaubnis des Verteidigungsministeriums keine Drohne einzuführen oder zu nutzen, und warnen, dass Fotos in der Nähe militärischer oder sensibler Orte, auch am Suezkanal, verboten sind.'))
ES = short('<b>En resumen:</b> en Egipto está prohibido importar, comprar, poseer o volar un dron sin <b>permiso previo del Ministerio de Defensa</b>, con penas de cárcel.',
 ('Lo que dice la ley', ['Ley n.º 216 de 2017: la autoridad competente es el Ministerio de Defensa <cite>(art. 1)</cite>.', 'Prohibido sin permiso: importar, fabricar, comerciar, poseer y usar <cite>(art. 2)</cite>.', 'Pena: de 1 a 7 años de prisión y/o multa de 5.000 a 50.000 libras egipcias; el dron se confisca siempre <cite>(art. 3)</cite>.']),
 ('¿Cómo se pide el permiso?', 'Según el Decreto n.º 931 de 2018, la solicitud se presenta a la Autoridad de Operaciones de las Fuerzas Armadas. Respuesta en 30 días; sin respuesta, se entiende rechazada. Hay permisos para empresas, clubes deportivos e instituciones de investigación.'),
 ('¿Y los drones de juguete?', 'Solo quedan fuera de la ley los que cumplen todo esto: 150 g o menos, sin GPS ni cámara, sin poder volar a más de 100 m ni por encima de 5 m, y sin carga <cite>(art. 11)</cite>.'),
 ('¿Puedo llevar un dron a Egipto de viaje?', 'No sin permiso. Los consejos de viaje del Reino Unido piden no importar ni usar drones sin el permiso previo del Ministerio de Defensa y advierten que es ilegal fotografiar cerca de zonas militares o sensibles, incluido el canal de Suez.'))

UR = short('<b>مختصر جواب:</b> مصر میں <b>وزارتِ دفاع کی پیشگی اجازت</b> کے بغیر ڈرون درآمد کرنا، خریدنا، رکھنا یا اڑانا ممنوع ہے اور اس پر قید کی سزا ہے۔',
 ('قانون کیا کہتا ہے؟', ['2017 کا قانون نمبر 216: مجاز ادارہ وزارتِ دفاع ہے <cite>(دفعہ 1)</cite>۔', 'اجازت کے بغیر درآمد، تیاری، تجارت، رکھنا اور استعمال ممنوع ہے <cite>(دفعہ 2)</cite>۔', 'سزا: 1 سے 7 سال قید اور/یا 5,000 سے 50,000 مصری پاؤنڈ جرمانہ؛ ڈرون ہر صورت ضبط ہوتا ہے <cite>(دفعہ 3)</cite>۔']),
 ('اجازت نامہ کیسے لیں؟', '2018 کے کابینہ فیصلے نمبر 931 کے مطابق درخواست مسلح افواج کی آپریشنز اتھارٹی کو دی جاتی ہے۔ فیصلہ 30 دن میں ہوتا ہے؛ جواب نہ آئے تو درخواست مسترد سمجھی جاتی ہے۔ اجازت نامے کمپنیوں، کھیلوں کے کلبوں اور تحقیقی اداروں کے لیے ہیں۔'),
 ('کھلونا ڈرون کا کیا؟', 'صرف وہی آلات قانون سے باہر ہیں جو یہ سب شرطیں پوری کریں: 150 گرام یا کم، GPS اور کیمرا نہ ہو، 100 میٹر سے دور اور 5 میٹر سے اونچا نہ اڑ سکے، اور کوئی بوجھ نہ اٹھائے <cite>(دفعہ 11)</cite>۔'),
 ('کیا سیاحت میں ڈرون مصر لے جا سکتے ہیں؟', 'اجازت نامے کے بغیر نہیں۔ برطانیہ کی سفری ہدایات بھی کہتی ہیں کہ وزارتِ دفاع کی پیشگی اجازت کے بغیر ڈرون نہ لائیں اور نہ استعمال کریں، اور خبردار کرتی ہیں کہ فوجی یا حساس مقامات، بشمول نہرِ سویز، کے قریب تصویر کشی غیر قانونی ہے۔'))

FAQ = {
'ar': [('هل الدرون ممنوع في مصر؟', 'من غير تصريح مسبق من وزارة الدفاع أيوة، ممنوع استيراده أو حيازته أو استخدامه حسب القانون 216 لسنة 2017.'),
       ('إيه عقوبة الدرون بدون تصريح في مصر؟', 'الحبس من سنة لـ 7 سنين و/أو غرامة من 5,000 لـ 50,000 جنيه، والطائرة بتتصادر، والعقوبة بتشتد جدًا في الحالات الخطيرة.'),
       ('إزاي أطلع تصريح درون في مصر؟', 'الطلب بيتقدم لهيئة عمليات القوات المسلحة، واللائحة بتحدد تصاريح للشركات والأندية الرياضية والجهات البحثية، والرد خلال 30 يوم.')],
'en': [('Are drones legal in Egypt?', 'Only with prior permission from the Ministry of Defence. Without it, importing, owning or flying a drone is a crime under Law 216 of 2017.'),
       ('What is the penalty for flying a drone in Egypt without a permit?', '1 to 7 years in prison and/or a fine of EGP 5,000–50,000, with confiscation of the drone; penalties are far heavier in grave cases.'),
       ('Can I bring my drone to Egypt as a tourist?', 'Not without a Ministry of Defence permit obtained before you travel.')],
'ur': [('کیا مصر میں ڈرون ممنوع ہے؟', 'وزارتِ دفاع کی پیشگی اجازت کے بغیر ہاں؛ 2017 کے قانون 216 کے تحت قید اور جرمانہ ہو سکتا ہے۔'), ('مصر میں بغیر اجازت ڈرون اڑانے کی سزا کیا ہے؟', '1 سے 7 سال قید اور/یا 5,000 سے 50,000 مصری پاؤنڈ جرمانہ، اور ڈرون ضبط۔')],
'tr': [('Mısır’a drone götürmek yasak mı?', 'Savunma Bakanlığı’ndan önceden izin almadıysanız evet; 216 sayılı Kanun’a göre hapis ve para cezası vardır.')],
'fr': [('Le drone est-il interdit en Égypte ?', 'Sans autorisation préalable du ministère de la Défense, oui : c’est un délit selon la loi 216 de 2017.')],
'de': [('Sind Drohnen in Ägypten verboten?', 'Ohne vorherige Genehmigung des Verteidigungsministeriums ja; nach Gesetz 216 von 2017 drohen Haft und Geldstrafe.')],
'es': [('¿Está prohibido el dron en Egipto?', 'Sin permiso previo del Ministerio de Defensa, sí: es un delito según la Ley 216 de 2017.')],
}

def P(title, crumb, desc, h1, eyebrow, lead, body, lang):
    rel = REL if lang in ('ar', 'en') else ['drone-rules-uae']
    return dict(title=title, crumb=crumb, desc=desc, h1=h1, eyebrow=eyebrow, lead=lead, body=body, faq=FAQ[lang], app='waypoint', checked=C, sources=SRC, related=rel, img='/assets/share/eg-drone.jpg')

PAGES = {'drone-rules-egypt': {
 'ar': P('هل الدرون ممنوع في مصر؟ تصريح الدرون وعقوبة الاستخدام بدون تصريح 2026', 'قوانين الدرون في مصر',
         'الدرون في مصر محتاج تصريح مسبق من وزارة الدفاع حسب القانون 216 لسنة 2017. اعرف إزاي تطلب التصريح، والعقوبة من سنة لـ 7 سنين، واستثناء الدرون اللعبة.',
         'تصريح الدرون في مصر: القانون والعقوبة', 'القانون 216 لسنة 2017 · وزارة الدفاع', 'هل الدرون ممنوع؟ إزاي تطلع تصريح؟ وإيه العقوبة؟ من نص القانون ولائحته التنفيذية.', AR, 'ar'),
 'en': P('Drones in Egypt 2026: Are They Legal? Permit and Penalties', 'Drone rules in Egypt',
         'Drones in Egypt need prior Ministry of Defence permission under Law 216 of 2017. How permits work, the 1–7 year penalty, the toy-drone exception and advice for tourists.',
         'Drones in Egypt: the law, permits and penalties', 'Law 216 of 2017 · Ministry of Defence', 'Can you bring or fly a drone in Egypt? What the law and its regulation actually say.', EN, 'en'),
 'ur': P('کیا مصر میں ڈرون ممنوع ہے؟ 2026 کے قوانین، اجازت نامہ اور سزائیں', 'مصر میں ڈرون کے قوانین',
         'مصر میں ڈرون کے لیے 2017 کے قانون 216 کے تحت وزارتِ دفاع کی پیشگی اجازت ضروری ہے۔ اجازت نامہ، 1 سے 7 سال کی سزا، کھلونا ڈرون کی چھوٹ اور سیاحوں کے لیے ہدایات۔',
         'مصر میں ڈرون: قانون، اجازت نامہ اور سزائیں', 'قانون 216، 2017 · وزارتِ دفاع', 'کیا آپ مصر میں ڈرون لے جا یا اڑا سکتے ہیں؟ قانون اور اس کے ضابطے کی روشنی میں جواب۔', UR, 'ur'),
 'tr': P('Mısır’a Drone Götürmek Yasak mı? 2026 Kuralları ve Cezalar', 'Mısır drone kuralları',
         'Mısır’a drone götürmek yasak mı? 216 sayılı Kanun’a göre Savunma Bakanlığı izni şart; ceza 1–7 yıl hapis. Turistler için bilmeniz gerekenler.',
         'Mısır’da drone: kanun, izin ve cezalar', 'Kanun 216/2017', 'Mısır’a drone götürebilir misiniz? Kanun ve yönetmeliğe göre cevap.', TR, 'tr'),
 'fr': P('Drone en Égypte 2026 : interdit ? Permis et sanctions', 'Règles drones en Égypte',
         'Drone en Égypte interdit ? Selon la loi 216 de 2017, il faut l’autorisation préalable du ministère de la Défense ; jusqu’à 7 ans de prison. Ce que les touristes doivent savoir.',
         'Drone en Égypte : loi, permis et sanctions', 'Loi 216 de 2017', 'Peut-on emporter ou faire voler un drone en Égypte ? Réponse d’après la loi.', FR, 'fr'),
 'de': P('Drohne in Ägypten 2026: Verboten? Genehmigung und Strafen', 'Drohnenregeln Ägypten',
         'Drohne nach Ägypten mitnehmen? Nach Gesetz 216 von 2017 braucht es eine Genehmigung des Verteidigungsministeriums; bis zu 7 Jahre Haft. Was Reisende wissen sollten.',
         'Drohne in Ägypten: Gesetz, Genehmigung und Strafen', 'Gesetz 216 von 2017', 'Darf man in Ägypten eine Drohne mitnehmen oder fliegen? Die Antwort aus dem Gesetz.', DE, 'de'),
 'es': P('Dron en Egipto 2026: ¿prohibido? Permiso y sanciones', 'Normas de drones en Egipto',
         '¿Llevar un dron a Egipto? Según la Ley 216 de 2017 hace falta permiso previo del Ministerio de Defensa; hasta 7 años de prisión. Lo que deben saber los viajeros.',
         'Dron en Egipto: ley, permiso y sanciones', 'Ley 216 de 2017', '¿Se puede llevar o volar un dron en Egipto? Lo que dice la ley.', ES, 'es'),
}}
