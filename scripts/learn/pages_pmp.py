# PMP exam 2026 + EVM calculator. Exam facts from PMI's "new exam" page and the 2026 ECO, read 2026-12-15.
# Note: no claim here that Baseline PMP follows the 2026 weights (not checked in the app).
from src import *
C = '2026-12-15'
SRC = [PMI_NEW, PMI_ECO]
L6 = ('ar', 'en', 'tr', 'fr', 'de', 'es')

def Q(q, o, a, why):
    return dict(q=q, o=o, a=a, why=why)

# one quiz per language: [question, options, answer index, why]
QZ = {
'en': [Q('How many questions are on the PMP exam?', ['150', '175', '180', '200'], 2, '180 questions in 240 minutes, with two 10-minute breaks.'),
       Q('Which domain has the largest weight in the exam from 9 July 2026?', ['People', 'Process', 'Business Environment', 'Agile'], 1, 'Process is 41%, People 33% and Business Environment 26%.'),
       Q('Which domain grew the most compared with the previous outline?', ['People', 'Process', 'Business Environment', 'They stayed the same'], 2, 'Business Environment went from 8% to 26%.'),
       Q('EV = 40,000 and AC = 50,000. What is the CPI and what does it mean?', ['1.25, under budget', '0.80, over budget', '0.80, behind schedule', '-10,000, ahead'], 1, 'CPI = EV / AC = 0.80. Below 1 means you get 80 cents of value for every dollar spent.'),
       Q('EV = 45,000 and PV = 50,000. What is the SPI?', ['0.90, behind schedule', '1.11, ahead of schedule', '0.90, over budget', '5,000'], 0, 'SPI = EV / PV = 0.90. Below 1 means less work was done than planned.'),
       Q('BAC = 100,000 and CPI = 0.80. What is the EAC if the current cost performance continues?', ['80,000', '100,000', '120,000', '125,000'], 3, 'EAC = BAC / CPI = 100,000 / 0.80 = 125,000.'),
       Q('EV = 30,000 and PV = 35,000. What is the schedule variance?', ['+5,000', '-5,000', '0.86', '65,000'], 1, 'SV = EV − PV = −5,000. Negative means behind schedule.'),
       Q('BAC = 100,000, EV = 40,000, AC = 50,000. What is the TCPI to finish on budget?', ['0.80', '1.00', '1.20', '1.50'], 2, 'TCPI = (BAC − EV) / (BAC − AC) = 60,000 / 50,000 = 1.20: the rest of the work must be done 20% more efficiently.')],
'ar': [Q('كام سؤال في امتحان PMP؟', ['150', '175', '180', '200'], 2, '180 سؤالًا في 240 دقيقة، مع استراحتين كل واحدة 10 دقائق.'),
       Q('أي محور له أكبر وزن في الامتحان من 9 يوليو 2026؟', ['الأشخاص People', 'العمليات Process', 'بيئة الأعمال Business Environment', 'الأجايل'], 1, 'العمليات 41%، والأشخاص 33%، وبيئة الأعمال 26%.'),
       Q('أي محور زاد وزنه أكتر مقارنة بالمخطط القديم؟', ['الأشخاص', 'العمليات', 'بيئة الأعمال', 'ما اتغيرش حاجة'], 2, 'بيئة الأعمال زادت من 8% لـ 26%.'),
       Q('EV = 40,000 وAC = 50,000. كام الـ CPI ومعناه إيه؟', ['1.25، تحت الميزانية', '0.80، فوق الميزانية', '0.80، متأخر عن الجدول', '-10,000، متقدم'], 1, 'CPI = EV ÷ AC = 0.80. أقل من 1 يعني كل دولار بتصرفه بيرجع 80 سنت قيمة بس.'),
       Q('EV = 45,000 وPV = 50,000. كام الـ SPI؟', ['0.90، متأخر عن الجدول', '1.11، متقدم عن الجدول', '0.90، فوق الميزانية', '5,000'], 0, 'SPI = EV ÷ PV = 0.90. أقل من 1 يعني الشغل المنجز أقل من المخطط.'),
       Q('BAC = 100,000 وCPI = 0.80. كام الـ EAC لو الأداء استمر كده؟', ['80,000', '100,000', '120,000', '125,000'], 3, 'EAC = BAC ÷ CPI = 100,000 ÷ 0.80 = 125,000.'),
       Q('EV = 30,000 وPV = 35,000. كام انحراف الجدول SV؟', ['+5,000', '-5,000', '0.86', '65,000'], 1, 'SV = EV − PV = −5,000، والسالب معناه تأخير.'),
       Q('BAC = 100,000 وEV = 40,000 وAC = 50,000. كام الـ TCPI عشان تخلص في الميزانية؟', ['0.80', '1.00', '1.20', '1.50'], 2, 'TCPI = (BAC − EV) ÷ (BAC − AC) = 60,000 ÷ 50,000 = 1.20، يعني الشغل الباقي لازم يتعمل بكفاءة أعلى 20%.')],
'tr': [Q('PMP sınavında kaç soru var?', ['150', '175', '180', '200'], 2, '240 dakikada 180 soru; iki adet 10 dakikalık mola.'),
       Q('9 Temmuz 2026’dan itibaren en büyük ağırlık hangi alanda?', ['İnsanlar (People)', 'Süreç (Process)', 'İş Ortamı (Business Environment)', 'Çevik'], 1, 'Süreç %41, İnsanlar %33, İş Ortamı %26.'),
       Q('Önceki plana göre en çok artan alan hangisi?', ['İnsanlar', 'Süreç', 'İş Ortamı', 'Değişmedi'], 2, 'İş Ortamı %8’den %26’ya çıktı.'),
       Q('EV = 40.000, AC = 50.000. CPI kaçtır ve ne anlama gelir?', ['1,25, bütçe altında', '0,80, bütçe üstünde', '0,80, takvimin gerisinde', '-10.000, önde'], 1, 'CPI = EV / AC = 0,80. 1’in altı, harcanan her liranın 80 kuruşluk değer ürettiği anlamına gelir.'),
       Q('EV = 45.000, PV = 50.000. SPI kaçtır?', ['0,90, takvimin gerisinde', '1,11, takvimin önünde', '0,90, bütçe üstünde', '5.000'], 0, 'SPI = EV / PV = 0,90.'),
       Q('BAC = 100.000 ve CPI = 0,80. EAC kaçtır?', ['80.000', '100.000', '120.000', '125.000'], 3, 'EAC = BAC / CPI = 125.000.'),
       Q('EV = 30.000, PV = 35.000. Takvim sapması (SV)?', ['+5.000', '-5.000', '0,86', '65.000'], 1, 'SV = EV − PV = −5.000; negatif, gecikme demektir.'),
       Q('BAC = 100.000, EV = 40.000, AC = 50.000. Bütçede bitirmek için TCPI?', ['0,80', '1,00', '1,20', '1,50'], 2, 'TCPI = (BAC − EV) / (BAC − AC) = 1,20.')],
'fr': [Q('Combien de questions compte l’examen PMP ?', ['150', '175', '180', '200'], 2, '180 questions en 240 minutes, avec deux pauses de 10 minutes.'),
       Q('Quel domaine pèse le plus à partir du 9 juillet 2026 ?', ['Personnes (People)', 'Processus (Process)', 'Environnement des affaires', 'Agile'], 1, 'Processus 41 %, Personnes 33 %, Environnement des affaires 26 %.'),
       Q('Quel domaine a le plus progressé par rapport à l’ancien référentiel ?', ['Personnes', 'Processus', 'Environnement des affaires', 'Aucun changement'], 2, 'L’Environnement des affaires passe de 8 % à 26 %.'),
       Q('EV = 40 000 et AC = 50 000. Quel est le CPI et que signifie-t-il ?', ['1,25, sous le budget', '0,80, au-dessus du budget', '0,80, en retard', '-10 000, en avance'], 1, 'CPI = EV / AC = 0,80 : chaque euro dépensé ne produit que 80 centimes de valeur.'),
       Q('EV = 45 000 et PV = 50 000. Quel est le SPI ?', ['0,90, en retard', '1,11, en avance', '0,90, au-dessus du budget', '5 000'], 0, 'SPI = EV / PV = 0,90.'),
       Q('BAC = 100 000 et CPI = 0,80. Quelle est l’EAC ?', ['80 000', '100 000', '120 000', '125 000'], 3, 'EAC = BAC / CPI = 125 000.'),
       Q('EV = 30 000 et PV = 35 000. Quel est l’écart de délai (SV) ?', ['+5 000', '-5 000', '0,86', '65 000'], 1, 'SV = EV − PV = −5 000 : négatif, donc en retard.'),
       Q('BAC = 100 000, EV = 40 000, AC = 50 000. Quel TCPI pour finir dans le budget ?', ['0,80', '1,00', '1,20', '1,50'], 2, 'TCPI = (BAC − EV) / (BAC − AC) = 1,20.')],
'de': [Q('Wie viele Fragen hat die PMP-Prüfung?', ['150', '175', '180', '200'], 2, '180 Fragen in 240 Minuten, mit zwei Pausen von je 10 Minuten.'),
       Q('Welche Domäne hat ab 9. Juli 2026 das größte Gewicht?', ['Menschen (People)', 'Prozess (Process)', 'Geschäftsumfeld', 'Agil'], 1, 'Prozess 41 %, Menschen 33 %, Geschäftsumfeld 26 %.'),
       Q('Welche Domäne ist gegenüber dem alten Outline am stärksten gewachsen?', ['Menschen', 'Prozess', 'Geschäftsumfeld', 'Keine Änderung'], 2, 'Das Geschäftsumfeld stieg von 8 % auf 26 %.'),
       Q('EV = 40.000 und AC = 50.000. Wie hoch ist der CPI und was bedeutet er?', ['1,25, unter Budget', '0,80, über Budget', '0,80, hinter dem Zeitplan', '-10.000, voraus'], 1, 'CPI = EV / AC = 0,80: Jeder ausgegebene Euro bringt nur 80 Cent Wert.'),
       Q('EV = 45.000 und PV = 50.000. Wie hoch ist der SPI?', ['0,90, hinter dem Zeitplan', '1,11, vor dem Zeitplan', '0,90, über Budget', '5.000'], 0, 'SPI = EV / PV = 0,90.'),
       Q('BAC = 100.000 und CPI = 0,80. Wie hoch ist der EAC?', ['80.000', '100.000', '120.000', '125.000'], 3, 'EAC = BAC / CPI = 125.000.'),
       Q('EV = 30.000 und PV = 35.000. Wie hoch ist die Terminabweichung (SV)?', ['+5.000', '-5.000', '0,86', '65.000'], 1, 'SV = EV − PV = −5.000: negativ heißt Verzug.'),
       Q('BAC = 100.000, EV = 40.000, AC = 50.000. Welcher TCPI ist nötig, um im Budget zu bleiben?', ['0,80', '1,00', '1,20', '1,50'], 2, 'TCPI = (BAC − EV) / (BAC − AC) = 1,20.')],
'es': [Q('¿Cuántas preguntas tiene el examen PMP?', ['150', '175', '180', '200'], 2, '180 preguntas en 240 minutos, con dos descansos de 10 minutos.'),
       Q('¿Qué dominio pesa más desde el 9 de julio de 2026?', ['Personas (People)', 'Proceso (Process)', 'Entorno empresarial', 'Ágil'], 1, 'Proceso 41 %, Personas 33 %, Entorno empresarial 26 %.'),
       Q('¿Qué dominio creció más respecto al esquema anterior?', ['Personas', 'Proceso', 'Entorno empresarial', 'No cambió'], 2, 'El Entorno empresarial pasó del 8 % al 26 %.'),
       Q('EV = 40.000 y AC = 50.000. ¿Cuál es el CPI y qué significa?', ['1,25, bajo presupuesto', '0,80, sobre presupuesto', '0,80, atrasado', '-10.000, adelantado'], 1, 'CPI = EV / AC = 0,80: cada dólar gastado produce solo 80 centavos de valor.'),
       Q('EV = 45.000 y PV = 50.000. ¿Cuál es el SPI?', ['0,90, atrasado', '1,11, adelantado', '0,90, sobre presupuesto', '5.000'], 0, 'SPI = EV / PV = 0,90.'),
       Q('BAC = 100.000 y CPI = 0,80. ¿Cuál es el EAC?', ['80.000', '100.000', '120.000', '125.000'], 3, 'EAC = BAC / CPI = 125.000.'),
       Q('EV = 30.000 y PV = 35.000. ¿Cuál es la variación del cronograma (SV)?', ['+5.000', '-5.000', '0,86', '65.000'], 1, 'SV = EV − PV = −5.000: negativo significa atraso.'),
       Q('BAC = 100.000, EV = 40.000, AC = 50.000. ¿Qué TCPI hace falta para terminar dentro del presupuesto?', ['0,80', '1,00', '1,20', '1,50'], 2, 'TCPI = (BAC − EV) / (BAC − AC) = 1,20.')],
}

# --- PMP exam 2026 page ----------------------------------------------------
T = {  # per-language words for the exam page
'en': dict(title='PMP Exam 2026: New Content Outline, Domain Weights and Free Practice Quiz', crumb='PMP exam 2026',
  desc='What changed in the PMP exam from 9 July 2026: People 33%, Process 41%, Business Environment 26%, 180 questions in 240 minutes, plus a free 8-question PMP practice quiz with EVM questions.',
  h1='PMP exam 2026: what changed and how to prepare', eyebrow='PMI · PMP 2026', lead='The new domain weights, the exam format and a free practice quiz, checked against PMI’s own pages.',
  intro='PMI launched a new PMP exam on <b>9 July 2026</b>, based on a new Examination Content Outline (ECO). The format stays at <b>180 questions in 240 minutes</b> with two 10-minute breaks, but the weight of each domain changed a lot.',
  h_w='New domain weights', th=('Domain', 'Before', 'From 9 July 2026'), rows=(('People', '42%', '33%'), ('Process', '50%', '41%'), ('Business Environment', '8%', '26%')),
  after_w='The new outline also brings in topics such as <b>AI</b>, <b>sustainability</b> and <b>stakeholder engagement</b>. In practice, about one question in four is now about the business environment.',
  h_s='How to adjust your study plan', steps=['Read the official ECO (link below) and map your notes to the three new domains.', 'Give Business Environment real study time; it is now a quarter of the exam.', 'Keep EVM and scheduling sharp: they are fast points once the formulas are automatic.', 'Practise full 180-question timed mocks to build stamina for 4 hours.'],
  h_q='Free PMP practice quiz', q_lead='Eight questions on the 2026 exam and on earned value. Try our <a href="/learn/en/pmp-evm-calculator">EVM calculator</a> for the formulas.',
  faq=[('When does the new PMP exam start?', 'On 9 July 2026, according to PMI.'), ('How many questions are on the PMP exam in 2026?', '180 questions in 240 minutes, with two 10-minute breaks.'), ('What are the PMP domain weights in 2026?', 'People 33%, Process 41% and Business Environment 26%.')]),
'ar': dict(title='امتحان PMP 2026: المخطط الجديد وأوزان المحاور واختبار تجريبي مجاني', crumb='امتحان PMP 2026',
  desc='إيه اللي اتغير في امتحان PMP من 9 يوليو 2026: الأشخاص 33% والعمليات 41% وبيئة الأعمال 26%، و180 سؤالًا في 240 دقيقة، مع اختبار PMP تجريبي مجاني من 8 أسئلة بالشرح.',
  h1='امتحان PMP 2026: إيه اللي اتغير وإزاي تذاكر', eyebrow='PMI · PMP 2026', lead='أوزان المحاور الجديدة وشكل الامتحان واختبار تجريبي مجاني، كله متراجع من صفحات PMI الرسمية.',
  intro='PMI أطلق امتحان PMP الجديد في <b>9 يوليو 2026</b> على أساس مخطط محتوى جديد (ECO). عدد الأسئلة زي ما هو <b>180 سؤالًا في 240 دقيقة</b> مع استراحتين كل واحدة 10 دقائق، لكن وزن كل محور اتغير كتير.',
  h_w='أوزان المحاور الجديدة', th=('المحور', 'قبل', 'من 9 يوليو 2026'), rows=(('الأشخاص People', '42%', '33%'), ('العمليات Process', '50%', '41%'), ('بيئة الأعمال Business Environment', '8%', '26%')),
  after_w='المخطط الجديد كمان دخّل مواضيع زي <b>الذكاء الاصطناعي</b> و<b>الاستدامة</b> و<b>إشراك أصحاب المصلحة</b>. يعني تقريبًا سؤال من كل 4 بقى عن بيئة الأعمال.',
  h_s='إزاي تعدّل خطة المذاكرة', steps=['اقرأ مخطط المحتوى الرسمي (الرابط تحت) ورتّب ملخصاتك على المحاور التلاتة الجديدة.', 'ادّي بيئة الأعمال وقت حقيقي، لأنها بقت ربع الامتحان.', 'خلّي حسابات القيمة المكتسبة EVM والجدول الزمني في إيدك، دي درجات سريعة لو حافظ القوانين.', 'امتحن نفسك امتحانات كاملة 180 سؤال بالوقت عشان تتعود على 4 ساعات.'],
  h_q='اختبار PMP تجريبي مجاني', q_lead='8 أسئلة عن امتحان 2026 والقيمة المكتسبة. القوانين كلها في <a href="/learn/ar/pmp-evm-calculator">حاسبة EVM</a>.',
  faq=[('امتحان PMP الجديد بيبدأ إمتى؟', 'من 9 يوليو 2026 حسب PMI.'), ('كام سؤال في امتحان PMP 2026؟', '180 سؤالًا في 240 دقيقة، مع استراحتين 10 دقائق.'), ('إيه أوزان محاور PMP الجديدة؟', 'الأشخاص 33%، والعمليات 41%، وبيئة الأعمال 26%.')]),
'tr': dict(title='PMP Sınavı 2026: Yeni İçerik Planı, Alan Ağırlıkları ve Ücretsiz Deneme', crumb='PMP sınavı 2026',
  desc='9 Temmuz 2026’dan itibaren PMP sınavında ne değişti: İnsanlar %33, Süreç %41, İş Ortamı %26; 240 dakikada 180 soru. Ücretsiz 8 soruluk PMP deneme testi.',
  h1='PMP sınavı 2026: ne değişti, nasıl hazırlanılır?', eyebrow='PMI · PMP 2026', lead='Yeni alan ağırlıkları, sınav formatı ve ücretsiz deneme testi; PMI’ın resmî sayfalarından kontrol edildi.',
  intro='PMI, <b>9 Temmuz 2026</b>’da yeni bir Sınav İçerik Planı’na (ECO) dayanan yeni PMP sınavını başlattı. Format aynı: <b>240 dakikada 180 soru</b> ve iki adet 10 dakikalık mola. Ancak alan ağırlıkları büyük ölçüde değişti.',
  h_w='Yeni alan ağırlıkları', th=('Alan', 'Önce', '9 Temmuz 2026’dan itibaren'), rows=(('İnsanlar', '%42', '%33'), ('Süreç', '%50', '%41'), ('İş Ortamı', '%8', '%26')),
  after_w='Yeni plan <b>yapay zekâ</b>, <b>sürdürülebilirlik</b> ve <b>paydaş katılımı</b> gibi konuları da ekliyor. Artık yaklaşık her dört sorudan biri iş ortamıyla ilgili.',
  h_s='Çalışma planınızı nasıl uyarlarsınız?', steps=['Resmî ECO’yu okuyun ve notlarınızı üç yeni alana göre düzenleyin.', 'İş Ortamı’na gerçek zaman ayırın; artık sınavın dörtte biri.', 'EVM ve takvim hesaplarında hızlanın.', '180 soruluk süreli denemelerle 4 saatlik dayanıklılık kazanın.'],
  h_q='Ücretsiz PMP deneme testi', q_lead='2026 sınavı ve kazanılmış değer üzerine 8 soru. Formüller için <a href="/learn/tr/pmp-evm-calculator">EVM hesaplayıcı</a>.',
  faq=[('Yeni PMP sınavı ne zaman başladı?', 'PMI’a göre 9 Temmuz 2026’da.'), ('2026 PMP sınavında kaç soru var?', '240 dakikada 180 soru, iki adet 10 dakikalık mola ile.'), ('PMP 2026 alan ağırlıkları nedir?', 'İnsanlar %33, Süreç %41, İş Ortamı %26.')]),
'fr': dict(title='Examen PMP 2026 : nouveau référentiel, pondérations et quiz gratuit', crumb='Examen PMP 2026',
  desc='Ce qui change à l’examen PMP depuis le 9 juillet 2026 : Personnes 33 %, Processus 41 %, Environnement des affaires 26 %, 180 questions en 240 minutes. Quiz PMP gratuit de 8 questions.',
  h1='Examen PMP 2026 : ce qui change et comment se préparer', eyebrow='PMI · PMP 2026', lead='Nouvelles pondérations, format de l’examen et quiz gratuit, vérifiés sur les pages officielles du PMI.',
  intro='Le PMI a lancé un nouvel examen PMP le <b>9 juillet 2026</b>, fondé sur un nouveau référentiel (ECO). Le format reste de <b>180 questions en 240 minutes</b> avec deux pauses de 10 minutes, mais le poids des domaines change nettement.',
  h_w='Nouvelles pondérations', th=('Domaine', 'Avant', 'Depuis le 9 juillet 2026'), rows=(('Personnes', '42 %', '33 %'), ('Processus', '50 %', '41 %'), ('Environnement des affaires', '8 %', '26 %')),
  after_w='Le référentiel ajoute aussi l’<b>IA</b>, la <b>durabilité</b> et l’<b>engagement des parties prenantes</b>. Environ une question sur quatre porte désormais sur l’environnement des affaires.',
  h_s='Adapter votre plan de révision', steps=['Lisez l’ECO officiel et classez vos notes selon les trois nouveaux domaines.', 'Accordez du vrai temps à l’environnement des affaires : un quart de l’examen.', 'Automatisez les formules de valeur acquise (EVM).', 'Entraînez-vous sur des examens blancs complets de 180 questions chronométrés.'],
  h_q='Quiz PMP gratuit', q_lead='Huit questions sur l’examen 2026 et la valeur acquise. Formules dans notre <a href="/learn/fr/pmp-evm-calculator">calculateur EVM</a>.',
  faq=[('Quand commence le nouvel examen PMP ?', 'Le 9 juillet 2026, selon le PMI.'), ('Combien de questions à l’examen PMP 2026 ?', '180 questions en 240 minutes, avec deux pauses de 10 minutes.'), ('Quelles sont les pondérations PMP 2026 ?', 'Personnes 33 %, Processus 41 %, Environnement des affaires 26 %.')]),
'de': dict(title='PMP-Prüfung 2026: neues Content Outline, Gewichtung und kostenloses Quiz', crumb='PMP-Prüfung 2026',
  desc='Was sich in der PMP-Prüfung ab 9. Juli 2026 ändert: Menschen 33 %, Prozess 41 %, Geschäftsumfeld 26 %, 180 Fragen in 240 Minuten. Kostenloses PMP-Quiz mit 8 Fragen.',
  h1='PMP-Prüfung 2026: was sich ändert und wie Sie sich vorbereiten', eyebrow='PMI · PMP 2026', lead='Neue Gewichtung, Prüfungsformat und ein kostenloses Übungsquiz – geprüft an den offiziellen PMI-Seiten.',
  intro='Das PMI hat am <b>9. Juli 2026</b> eine neue PMP-Prüfung auf Basis eines neuen Examination Content Outline (ECO) gestartet. Das Format bleibt bei <b>180 Fragen in 240 Minuten</b> mit zwei 10-minütigen Pausen, aber die Gewichtung der Domänen ändert sich deutlich.',
  h_w='Neue Gewichtung', th=('Domäne', 'Vorher', 'Ab 9. Juli 2026'), rows=(('Menschen (People)', '42 %', '33 %'), ('Prozess (Process)', '50 %', '41 %'), ('Geschäftsumfeld', '8 %', '26 %')),
  after_w='Neu sind auch Themen wie <b>KI</b>, <b>Nachhaltigkeit</b> und <b>Stakeholder-Engagement</b>. Etwa jede vierte Frage betrifft jetzt das Geschäftsumfeld.',
  h_s='So passen Sie Ihren Lernplan an', steps=['Lesen Sie das offizielle ECO und ordnen Sie Ihre Notizen den drei neuen Domänen zu.', 'Planen Sie echte Lernzeit für das Geschäftsumfeld ein – ein Viertel der Prüfung.', 'Üben Sie die Earned-Value-Formeln (EVM), bis sie sitzen.', 'Machen Sie vollständige 180-Fragen-Probeprüfungen auf Zeit.'],
  h_q='Kostenloses PMP-Quiz', q_lead='Acht Fragen zur Prüfung 2026 und zum Earned Value. Formeln im <a href="/learn/de/pmp-evm-calculator">EVM-Rechner</a>.',
  faq=[('Wann startet die neue PMP-Prüfung?', 'Laut PMI am 9. Juli 2026.'), ('Wie viele Fragen hat die PMP-Prüfung 2026?', '180 Fragen in 240 Minuten mit zwei 10-minütigen Pausen.'), ('Wie ist die PMP-Gewichtung 2026?', 'Menschen 33 %, Prozess 41 %, Geschäftsumfeld 26 %.')]),
'es': dict(title='Examen PMP 2026: nuevo esquema, pesos por dominio y quiz gratis', crumb='Examen PMP 2026',
  desc='Qué cambia en el examen PMP desde el 9 de julio de 2026: Personas 33 %, Proceso 41 %, Entorno empresarial 26 %, 180 preguntas en 240 minutos. Quiz PMP gratis de 8 preguntas.',
  h1='Examen PMP 2026: qué cambió y cómo prepararse', eyebrow='PMI · PMP 2026', lead='Los nuevos pesos, el formato del examen y un quiz gratuito, verificados en las páginas oficiales del PMI.',
  intro='El PMI lanzó un nuevo examen PMP el <b>9 de julio de 2026</b>, basado en un nuevo esquema de contenidos (ECO). El formato sigue siendo de <b>180 preguntas en 240 minutos</b> con dos descansos de 10 minutos, pero el peso de cada dominio cambió mucho.',
  h_w='Nuevos pesos por dominio', th=('Dominio', 'Antes', 'Desde el 9 de julio de 2026'), rows=(('Personas', '42 %', '33 %'), ('Proceso', '50 %', '41 %'), ('Entorno empresarial', '8 %', '26 %')),
  after_w='El esquema también incorpora temas como <b>IA</b>, <b>sostenibilidad</b> y <b>participación de los interesados</b>. Ahora cerca de una de cada cuatro preguntas trata del entorno empresarial.',
  h_s='Cómo ajustar su plan de estudio', steps=['Lea el ECO oficial y ordene sus apuntes según los tres nuevos dominios.', 'Dedique tiempo real al entorno empresarial: es una cuarta parte del examen.', 'Domine las fórmulas de valor ganado (EVM).', 'Haga simulacros completos de 180 preguntas con tiempo.'],
  h_q='Quiz PMP gratis', q_lead='Ocho preguntas sobre el examen 2026 y el valor ganado. Fórmulas en nuestra <a href="/learn/es/pmp-evm-calculator">calculadora EVM</a>.',
  faq=[('¿Cuándo empieza el nuevo examen PMP?', 'El 9 de julio de 2026, según el PMI.'), ('¿Cuántas preguntas tiene el examen PMP 2026?', '180 preguntas en 240 minutos, con dos descansos de 10 minutos.'), ('¿Cuáles son los pesos del PMP 2026?', 'Personas 33 %, Proceso 41 % y Entorno empresarial 26 %.')]),
}

def exam_page(lang):
    t = T[lang]
    rows = ''.join(f'<tr><td>{a}</td><td>{b}</td><td><b>{c}</b></td></tr>' for a, b, c in t['rows'])
    body = (f'<p>{t["intro"]}</p><h2>{t["h_w"]}</h2><table><tr><th>{t["th"][0]}</th><th>{t["th"][1]}</th><th>{t["th"][2]}</th></tr>{rows}</table>'
            f'<p>{t["after_w"]}</p><h2>{t["h_s"]}</h2><ol>' + ''.join(f'<li>{s}</li>' for s in t['steps']) +
            f'</ol><h2>{t["h_q"]}</h2><p>{t["q_lead"]}</p>{{{{QUIZ:main}}}}{{{{CTA}}}}')
    return dict(title=t['title'], crumb=t['crumb'], desc=t['desc'], h1=t['h1'], eyebrow=t['eyebrow'], lead=t['lead'], body=body,
                quizzes={'main': QZ[lang]}, faq=t['faq'], app='pmp', checked=C, sources=SRC, related=['pmp-evm-calculator', 'pmp-pert-calculator'], img='/assets/share/sa-pmp.jpg')

# --- EVM calculator page ----------------------------------------------------
E = {
'en': dict(title='Earned Value (EVM) Calculator: CPI, SPI, EAC, TCPI with Formulas', crumb='EVM calculator',
  desc='Free earned value calculator for PMP: enter BAC, PV, EV and AC to get CV, SV, CPI, SPI, EAC, ETC, VAC and TCPI instantly, with every formula and how to read the result.',
  h1='Earned value (EVM) calculator with formulas', eyebrow='PMP · Cost & schedule', lead='Type four numbers and get every EVM metric the PMP exam asks about, with what each one means.',
  labels=('BAC (budget at completion)', 'PV (planned value)', 'EV (earned value)', 'AC (actual cost)'),
  out=('CV', 'SV', 'CPI', 'SPI', 'EAC', 'ETC', 'VAC', 'TCPI'),
  h_f='The formulas', fh=('Metric', 'Formula', 'How to read it'),
  f=(('CV, cost variance', 'EV − AC', 'Negative = over budget'), ('SV, schedule variance', 'EV − PV', 'Negative = behind schedule'),
     ('CPI', 'EV ÷ AC', 'Below 1 = over budget'), ('SPI', 'EV ÷ PV', 'Below 1 = behind schedule'),
     ('EAC', 'BAC ÷ CPI', 'Forecast total cost if cost performance continues'), ('ETC', 'EAC − AC', 'Cost still to spend'),
     ('VAC', 'BAC − EAC', 'Negative = expected overrun'), ('TCPI', '(BAC − EV) ÷ (BAC − AC)', 'Efficiency needed on the rest to finish on budget')),
  h_x='Worked example', ex='A project has BAC = 100,000. By now you planned to finish work worth PV = 50,000, you actually finished EV = 40,000 and spent AC = 50,000. Then CPI = 0.80, SPI = 0.80, EAC = 125,000, VAC = −25,000 and TCPI = 1.20. The calculator above is pre-filled with these numbers.',
  note='The exam also uses other EAC formulas, for example AC + (BAC − EV) when the variance is not expected to continue. Read the question for which assumption it gives.',
  faq=[('What does a CPI of 0.8 mean?', 'You get 0.80 of value for every 1 spent, so the project is over budget.'), ('Which EAC formula should I use on the PMP exam?', 'BAC ÷ CPI when current cost performance is expected to continue; AC + (BAC − EV) when the variance was a one-off.')]),
'ar': dict(title='حاسبة القيمة المكتسبة EVM: CPI وSPI وEAC وTCPI بالقوانين', crumb='حاسبة القيمة المكتسبة EVM',
  desc='حاسبة القيمة المكتسبة EVM مجانًا لطلاب PMP: اكتب BAC وPV وEV وAC وتطلعلك CV وSV وCPI وSPI وEAC وETC وVAC وTCPI فورًا، مع القوانين وشرح معنى كل رقم.',
  h1='حاسبة القيمة المكتسبة (EVM) بالقوانين', eyebrow='PMP · التكلفة والجدول الزمني', lead='اكتب 4 أرقام وتطلع لك كل مؤشرات القيمة المكتسبة اللي بتيجي في امتحان PMP، ومعنى كل واحد.',
  labels=('BAC (الميزانية عند الإنجاز)', 'PV (القيمة المخططة)', 'EV (القيمة المكتسبة)', 'AC (التكلفة الفعلية)'),
  out=('CV', 'SV', 'CPI', 'SPI', 'EAC', 'ETC', 'VAC', 'TCPI'),
  h_f='القوانين', fh=('المؤشر', 'القانون', 'معناه'),
  f=(('CV انحراف التكلفة', 'EV − AC', 'سالب = فوق الميزانية'), ('SV انحراف الجدول', 'EV − PV', 'سالب = متأخر'),
     ('CPI', 'EV ÷ AC', 'أقل من 1 = فوق الميزانية'), ('SPI', 'EV ÷ PV', 'أقل من 1 = متأخر'),
     ('EAC', 'BAC ÷ CPI', 'التكلفة المتوقعة لو الأداء استمر كده'), ('ETC', 'EAC − AC', 'الباقي اللي هيتصرف'),
     ('VAC', 'BAC − EAC', 'سالب = تجاوز متوقع'), ('TCPI', '(BAC − EV) ÷ (BAC − AC)', 'الكفاءة المطلوبة في الباقي عشان تخلص في الميزانية')),
  h_x='مثال محلول', ex='مشروع ميزانيته BAC = 100,000. لحد النهارده كان المخطط تخلص شغل بقيمة PV = 50,000، وخلصت فعلًا EV = 40,000، وصرفت AC = 50,000. يبقى CPI = 0.80 وSPI = 0.80 وEAC = 125,000 وVAC = −25,000 وTCPI = 1.20. الحاسبة فوق متعبية بالأرقام دي.',
  note='الامتحان بيستخدم كمان قوانين تانية للـ EAC، زي AC + (BAC − EV) لو الانحراف مش متوقع يتكرر. اقرا السؤال كويس وشوف هو بيفترض إيه.',
  faq=[('يعني إيه CPI = 0.8؟', 'كل 1 بتصرفه بيرجع 0.80 قيمة بس، يعني المشروع فوق الميزانية.'), ('أستخدم أنهي قانون للـ EAC في امتحان PMP؟', 'BAC ÷ CPI لو الأداء الحالي هيستمر، وAC + (BAC − EV) لو الانحراف كان مرة واحدة.')]),
'tr': dict(title='Kazanılmış Değer (EVM) Hesaplayıcı: CPI, SPI, EAC, TCPI ve Formüller', crumb='EVM hesaplayıcı',
  desc='PMP için ücretsiz kazanılmış değer hesaplayıcı: BAC, PV, EV ve AC girin; CV, SV, CPI, SPI, EAC, ETC, VAC ve TCPI anında hesaplansın. Tüm formüller ve yorumları.',
  h1='Kazanılmış değer (EVM) hesaplayıcı ve formüller', eyebrow='PMP · Maliyet ve takvim', lead='Dört sayı girin, PMP sınavında sorulan tüm EVM göstergelerini anlamlarıyla birlikte görün.',
  labels=('BAC (tamamlanmadaki bütçe)', 'PV (planlanan değer)', 'EV (kazanılmış değer)', 'AC (gerçekleşen maliyet)'), out=('CV', 'SV', 'CPI', 'SPI', 'EAC', 'ETC', 'VAC', 'TCPI'),
  h_f='Formüller', fh=('Gösterge', 'Formül', 'Yorum'),
  f=(('CV, maliyet sapması', 'EV − AC', 'Negatif = bütçe aşımı'), ('SV, takvim sapması', 'EV − PV', 'Negatif = gecikme'), ('CPI', 'EV ÷ AC', '1’in altı = bütçe aşımı'), ('SPI', 'EV ÷ PV', '1’in altı = gecikme'),
     ('EAC', 'BAC ÷ CPI', 'Performans sürerse tahmini toplam maliyet'), ('ETC', 'EAC − AC', 'Harcanacak kalan maliyet'), ('VAC', 'BAC − EAC', 'Negatif = beklenen aşım'), ('TCPI', '(BAC − EV) ÷ (BAC − AC)', 'Bütçede bitirmek için gereken verimlilik')),
  h_x='Çözümlü örnek', ex='BAC = 100.000; PV = 50.000, EV = 40.000, AC = 50.000. Sonuç: CPI = 0,80, SPI = 0,80, EAC = 125.000, VAC = −25.000, TCPI = 1,20. Yukarıdaki hesaplayıcı bu değerlerle dolu.',
  note='Sınavda başka EAC formülleri de vardır; örneğin sapmanın tekrarlanmayacağı varsayılırsa AC + (BAC − EV).', faq=[('CPI 0,8 ne demek?', 'Harcanan her 1 birim için 0,80 değer üretiliyor; proje bütçeyi aşıyor.')]),
'fr': dict(title='Calculateur de valeur acquise (EVM) : CPI, SPI, EAC, TCPI et formules', crumb='Calculateur EVM',
  desc='Calculateur gratuit de valeur acquise pour le PMP : saisissez BAC, PV, EV et AC pour obtenir CV, SV, CPI, SPI, EAC, ETC, VAC et TCPI, avec chaque formule et son interprétation.',
  h1='Calculateur de valeur acquise (EVM) avec formules', eyebrow='PMP · Coûts et délais', lead='Saisissez quatre nombres et obtenez tous les indicateurs EVM de l’examen PMP, avec leur signification.',
  labels=('BAC (budget à l’achèvement)', 'PV (valeur planifiée)', 'EV (valeur acquise)', 'AC (coût réel)'), out=('CV', 'SV', 'CPI', 'SPI', 'EAC', 'ETC', 'VAC', 'TCPI'),
  h_f='Les formules', fh=('Indicateur', 'Formule', 'Lecture'),
  f=(('CV, écart de coût', 'EV − AC', 'Négatif = dépassement'), ('SV, écart de délai', 'EV − PV', 'Négatif = retard'), ('CPI', 'EV ÷ AC', 'Moins de 1 = dépassement'), ('SPI', 'EV ÷ PV', 'Moins de 1 = retard'),
     ('EAC', 'BAC ÷ CPI', 'Coût final prévu si la performance continue'), ('ETC', 'EAC − AC', 'Reste à dépenser'), ('VAC', 'BAC − EAC', 'Négatif = dépassement prévu'), ('TCPI', '(BAC − EV) ÷ (BAC − AC)', 'Efficacité nécessaire pour finir dans le budget')),
  h_x='Exemple corrigé', ex='BAC = 100 000 ; PV = 50 000, EV = 40 000, AC = 50 000. Résultat : CPI = 0,80, SPI = 0,80, EAC = 125 000, VAC = −25 000, TCPI = 1,20. Le calculateur ci-dessus est prérempli avec ces valeurs.',
  note='L’examen utilise aussi d’autres formules d’EAC, par exemple AC + (BAC − EV) si l’écart ne doit pas se reproduire.', faq=[('Que signifie un CPI de 0,8 ?', 'Chaque unité dépensée ne produit que 0,80 de valeur : le projet dépasse son budget.')]),
'de': dict(title='Earned-Value-Rechner (EVM): CPI, SPI, EAC, TCPI mit Formeln', crumb='EVM-Rechner',
  desc='Kostenloser Earned-Value-Rechner für die PMP-Prüfung: BAC, PV, EV und AC eingeben und sofort CV, SV, CPI, SPI, EAC, ETC, VAC und TCPI erhalten, mit allen Formeln und Deutung.',
  h1='Earned-Value-Rechner (EVM) mit Formeln', eyebrow='PMP · Kosten & Termine', lead='Vier Zahlen eingeben und alle EVM-Kennzahlen der PMP-Prüfung mit Bedeutung erhalten.',
  labels=('BAC (Gesamtbudget)', 'PV (Planwert)', 'EV (Fertigstellungswert)', 'AC (Istkosten)'), out=('CV', 'SV', 'CPI', 'SPI', 'EAC', 'ETC', 'VAC', 'TCPI'),
  h_f='Die Formeln', fh=('Kennzahl', 'Formel', 'Bedeutung'),
  f=(('CV, Kostenabweichung', 'EV − AC', 'Negativ = über Budget'), ('SV, Terminabweichung', 'EV − PV', 'Negativ = Verzug'), ('CPI', 'EV ÷ AC', 'Unter 1 = über Budget'), ('SPI', 'EV ÷ PV', 'Unter 1 = Verzug'),
     ('EAC', 'BAC ÷ CPI', 'Prognose der Gesamtkosten bei gleicher Leistung'), ('ETC', 'EAC − AC', 'Noch anfallende Kosten'), ('VAC', 'BAC − EAC', 'Negativ = erwartete Überschreitung'), ('TCPI', '(BAC − EV) ÷ (BAC − AC)', 'Nötige Effizienz, um im Budget zu bleiben')),
  h_x='Rechenbeispiel', ex='BAC = 100.000; PV = 50.000, EV = 40.000, AC = 50.000. Ergebnis: CPI = 0,80, SPI = 0,80, EAC = 125.000, VAC = −25.000, TCPI = 1,20. Der Rechner oben ist mit diesen Werten vorbelegt.',
  note='In der Prüfung kommen auch andere EAC-Formeln vor, etwa AC + (BAC − EV), wenn die Abweichung einmalig war.', faq=[('Was bedeutet ein CPI von 0,8?', 'Pro ausgegebener Einheit entstehen nur 0,80 Wert – das Projekt liegt über Budget.')]),
'es': dict(title='Calculadora de valor ganado (EVM): CPI, SPI, EAC, TCPI con fórmulas', crumb='Calculadora EVM',
  desc='Calculadora gratuita de valor ganado para el PMP: introduzca BAC, PV, EV y AC y obtenga CV, SV, CPI, SPI, EAC, ETC, VAC y TCPI al instante, con cada fórmula y su lectura.',
  h1='Calculadora de valor ganado (EVM) con fórmulas', eyebrow='PMP · Costes y cronograma', lead='Escriba cuatro números y obtenga todos los indicadores EVM del examen PMP, con su significado.',
  labels=('BAC (presupuesto hasta la conclusión)', 'PV (valor planificado)', 'EV (valor ganado)', 'AC (costo real)'), out=('CV', 'SV', 'CPI', 'SPI', 'EAC', 'ETC', 'VAC', 'TCPI'),
  h_f='Las fórmulas', fh=('Indicador', 'Fórmula', 'Lectura'),
  f=(('CV, variación del costo', 'EV − AC', 'Negativo = sobre presupuesto'), ('SV, variación del cronograma', 'EV − PV', 'Negativo = atraso'), ('CPI', 'EV ÷ AC', 'Menor que 1 = sobre presupuesto'), ('SPI', 'EV ÷ PV', 'Menor que 1 = atraso'),
     ('EAC', 'BAC ÷ CPI', 'Costo total previsto si el desempeño continúa'), ('ETC', 'EAC − AC', 'Costo pendiente'), ('VAC', 'BAC − EAC', 'Negativo = sobrecosto previsto'), ('TCPI', '(BAC − EV) ÷ (BAC − AC)', 'Eficiencia necesaria para terminar en presupuesto')),
  h_x='Ejemplo resuelto', ex='BAC = 100.000; PV = 50.000, EV = 40.000, AC = 50.000. Resultado: CPI = 0,80, SPI = 0,80, EAC = 125.000, VAC = −25.000, TCPI = 1,20. La calculadora de arriba viene con estos valores.',
  note='El examen también usa otras fórmulas de EAC, por ejemplo AC + (BAC − EV) si la variación no se repetirá.', faq=[('¿Qué significa un CPI de 0,8?', 'Por cada unidad gastada se obtiene 0,80 de valor: el proyecto va sobre presupuesto.')]),
}

def evm_page(lang):
    e = E[lang]
    ids = ('bac', 'pv', 'ev', 'ac'); vals = (100000, 50000, 40000, 50000)
    ins = ''.join(f'<label>{l}<input id="{i}" type="text" inputmode="decimal" value="{v}"></label>' for l, i, v in zip(e['labels'], ids, vals))
    outs = ''.join(f'<div>{o}<output data-o="{o.lower()}"></output></div>' for o in e['out'])
    calc = f'<div class="lc" id="evm"><div class="lc-in">{ins}</div><div class="lc-out">{outs}</div><p class="lc-say" data-o="say"></p></div>'
    frows = ''.join(f'<tr><td>{a}</td><td dir="ltr"><code>{b}</code></td><td>{c}</td></tr>' for a, b, c in e['f'])
    body = (calc + f'<h2>{e["h_f"]}</h2><table><tr><th>{e["fh"][0]}</th><th>{e["fh"][1]}</th><th>{e["fh"][2]}</th></tr>{frows}</table>'
            f'<p class="lp-note">{e["note"]}</p><h2>{e["h_x"]}</h2><p>{e["ex"]}</p>{{{{CTA}}}}')
    return dict(title=e['title'], crumb=e['crumb'], desc=e['desc'], h1=e['h1'], eyebrow=e['eyebrow'], lead=e['lead'], body=body,
                faq=e['faq'], app='pmp', related=['pmp-exam-2026', 'pmp-pert-calculator'], img='/assets/share/sa-pmp.jpg')


# ---- Urdu (added 2026-12-16; same facts and figures as the other languages) ----
QZ['ur'] = [Q('PMP امتحان میں کتنے سوال ہیں؟', ['150', '175', '180', '200'], 2, '240 منٹ میں 180 سوال، اور 10 منٹ کے دو وقفے۔'),
       Q('9 جولائی 2026 سے کس شعبے کا وزن سب سے زیادہ ہے؟', ['لوگ (People)', 'عمل (Process)', 'کاروباری ماحول (Business Environment)', 'ایجائل'], 1, 'عمل 41%، لوگ 33%، کاروباری ماحول 26%۔'),
       Q('پچھلے خاکے کے مقابلے میں کس شعبے کا وزن سب سے زیادہ بڑھا؟', ['لوگ', 'عمل', 'کاروباری ماحول', 'کوئی تبدیلی نہیں'], 2, 'کاروباری ماحول 8% سے 26% ہو گیا۔'),
       Q('EV = 40,000 اور AC = 50,000۔ CPI کتنا ہے اور اس کا مطلب کیا ہے؟', ['1.25، بجٹ سے کم', '0.80، بجٹ سے زیادہ', '0.80، شیڈول سے پیچھے', '-10,000، آگے'], 1, 'CPI = EV / AC = 0.80۔ 1 سے کم کا مطلب ہے کہ ہر خرچ شدہ اکائی سے صرف 0.80 کی قدر بنی۔'),
       Q('EV = 45,000 اور PV = 50,000۔ SPI کتنا ہے؟', ['0.90، شیڈول سے پیچھے', '1.11، شیڈول سے آگے', '0.90، بجٹ سے زیادہ', '5,000'], 0, 'SPI = EV / PV = 0.90۔'),
       Q('BAC = 100,000 اور CPI = 0.80۔ EAC کتنا ہے؟', ['80,000', '100,000', '120,000', '125,000'], 3, 'EAC = BAC / CPI = 125,000۔'),
       Q('EV = 30,000 اور PV = 35,000۔ شیڈول کا فرق (SV)؟', ['+5,000', '-5,000', '0.86', '65,000'], 1, 'SV = EV − PV = −5,000؛ منفی کا مطلب تاخیر ہے۔'),
       Q('BAC = 100,000، EV = 40,000، AC = 50,000۔ بجٹ میں مکمل کرنے کے لیے TCPI؟', ['0.80', '1.00', '1.20', '1.50'], 2, 'TCPI = (BAC − EV) / (BAC − AC) = 1.20۔')]
T['ur'] = dict(title='PMP امتحان 2026: نیا خاکہ، شعبوں کا وزن اور مفت پریکٹس ٹیسٹ', crumb='PMP امتحان 2026',
  desc='9 جولائی 2026 سے PMP امتحان میں کیا بدلا: لوگ 33%، عمل 41%، کاروباری ماحول 26%؛ 240 منٹ میں 180 سوال۔ ساتھ میں 8 سوالوں کا مفت PMP پریکٹس ٹیسٹ۔',
  h1='PMP امتحان 2026: کیا بدلا اور تیاری کیسے کریں؟', eyebrow='PMI · PMP 2026', lead='شعبوں کا نیا وزن، امتحان کی ترتیب اور مفت پریکٹس ٹیسٹ، PMI کے سرکاری صفحات سے چیک شدہ۔',
  intro='PMI نے <b>9 جولائی 2026</b> کو نئے امتحانی خاکے (ECO) پر مبنی نیا PMP امتحان شروع کیا۔ ترتیب وہی ہے: <b>240 منٹ میں 180 سوال</b> اور 10 منٹ کے دو وقفے۔ لیکن شعبوں کا وزن کافی بدل گیا ہے۔',
  h_w='شعبوں کا نیا وزن', th=('شعبہ', 'پہلے', '9 جولائی 2026 سے'), rows=(('لوگ', '42%', '33%'), ('عمل', '50%', '41%'), ('کاروباری ماحول', '8%', '26%')),
  after_w='نئے خاکے میں <b>مصنوعی ذہانت</b>، <b>پائیداری</b> اور <b>اسٹیک ہولڈرز کی شمولیت</b> جیسے موضوعات بھی شامل ہیں۔ اب تقریباً ہر چار میں سے ایک سوال کاروباری ماحول کے بارے میں ہے۔',
  h_s='اپنا مطالعہ پلان کیسے بدلیں؟', steps=['سرکاری ECO پڑھیں اور اپنے نوٹس تین نئے شعبوں کے مطابق ترتیب دیں۔', 'کاروباری ماحول کو اصل وقت دیں؛ اب یہ امتحان کا چوتھائی حصہ ہے۔', 'EVM اور شیڈول کے حسابات میں تیزی لائیں۔', '180 سوالوں کے وقت والے مکمل ٹیسٹ دے کر 4 گھنٹے کی برداشت بنائیں۔'],
  h_q='مفت PMP پریکٹس ٹیسٹ', q_lead='2026 کے امتحان اور کمائی ہوئی قدر (EVM) پر 8 سوال۔ فارمولوں کے لیے <a href="/learn/ur/pmp-evm-calculator">EVM کیلکولیٹر</a> دیکھیں۔',
  faq=[('نیا PMP امتحان کب شروع ہوا؟', 'PMI کے مطابق 9 جولائی 2026 کو۔'), ('PMP 2026 امتحان میں کتنے سوال ہیں؟', '240 منٹ میں 180 سوال، 10 منٹ کے دو وقفوں کے ساتھ۔'), ('PMP 2026 میں شعبوں کا وزن کیا ہے؟', 'لوگ 33%، عمل 41%، کاروباری ماحول 26%۔')])
E['ur'] = dict(title='ارنڈ ویلیو (EVM) کیلکولیٹر: CPI، SPI، EAC، TCPI اور فارمولے', crumb='EVM کیلکولیٹر',
  desc='PMP کے لیے مفت ارنڈ ویلیو کیلکولیٹر: BAC، PV، EV اور AC لکھیں اور CV، SV، CPI، SPI، EAC، ETC، VAC اور TCPI فوراً دیکھیں، ہر فارمولے اور اس کے مطلب کے ساتھ۔',
  h1='ارنڈ ویلیو (EVM) کیلکولیٹر اور فارمولے', eyebrow='PMP · لاگت اور شیڈول', lead='چار نمبر لکھیں اور PMP امتحان میں پوچھے جانے والے تمام EVM اشاریے ان کے مطلب کے ساتھ دیکھیں۔',
  labels=('BAC (مکمل ہونے پر بجٹ)', 'PV (منصوبہ بند قدر)', 'EV (کمائی ہوئی قدر)', 'AC (اصل لاگت)'), out=('CV', 'SV', 'CPI', 'SPI', 'EAC', 'ETC', 'VAC', 'TCPI'),
  h_f='فارمولے', fh=('اشاریہ', 'فارمولا', 'مطلب'),
  f=(('CV، لاگت کا فرق', 'EV − AC', 'منفی = بجٹ سے زیادہ'), ('SV، شیڈول کا فرق', 'EV − PV', 'منفی = تاخیر'), ('CPI', 'EV ÷ AC', '1 سے کم = بجٹ سے زیادہ'), ('SPI', 'EV ÷ PV', '1 سے کم = تاخیر'),
     ('EAC', 'BAC ÷ CPI', 'کارکردگی یہی رہی تو کل متوقع لاگت'), ('ETC', 'EAC − AC', 'باقی خرچ'), ('VAC', 'BAC − EAC', 'منفی = متوقع اضافی خرچ'), ('TCPI', '(BAC − EV) ÷ (BAC − AC)', 'بجٹ میں ختم کرنے کے لیے درکار کارکردگی')),
  h_x='حل شدہ مثال', ex='BAC = 100,000؛ PV = 50,000، EV = 40,000، AC = 50,000۔ نتیجہ: CPI = 0.80، SPI = 0.80، EAC = 125,000، VAC = −25,000، TCPI = 1.20۔ اوپر والا کیلکولیٹر انہی قدروں سے بھرا ہوا ہے۔',
  note='امتحان میں EAC کے اور فارمولے بھی آتے ہیں، مثلاً اگر فرق دوبارہ نہ ہو تو AC + (BAC − EV)۔', faq=[('CPI 0.8 کا کیا مطلب ہے؟', 'ہر خرچ شدہ 1 اکائی سے 0.80 کی قدر بن رہی ہے، یعنی پروجیکٹ بجٹ سے زیادہ خرچ کر رہا ہے۔')])
L6 = L6 + ('ur',)

PAGES = {'pmp-exam-2026': {l: exam_page(l) for l in L6}, 'pmp-evm-calculator': {l: evm_page(l) for l in L6}}
