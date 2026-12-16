# Interface words for the guide pages, and the app boxes shown on them.
LANG_NAMES = {'ar': 'العربية', 'en': 'English', 'ur': 'اردو', 'tr': 'Türkçe', 'fr': 'Français', 'de': 'Deutsch', 'es': 'Español'}
RTL = {'ar', 'ur'}

def _js(score, ok, again, under, over, ahead, behind, need3, poly):
    return {'score': score, 'pass': ok, 'again': again, 'under': under, 'over': over, 'ahead': ahead,
            'behind': behind, 'need3': need3, 'polyOut': poly}

UI = {
 'ar': dict(locale='ar_SA', home='الرئيسية', hub='أدلة ومذاكرة مجانية', tools='أدوات مجانية', apps='التطبيقات', support='الدعم', about='من نحن',
            related='صفحات مرتبطة', sources='المصادر الرسمية', faq='أسئلة شائعة', answer='الإجابة', retry='ابدأ من جديد',
            allApps='كل التطبيقات', checked='راجعنا المعلومات من المصادر الرسمية في {d}.',
            disclaimer='Trigpoint Studio جهة مستقلة وغير تابعة لأي هيئة طيران أو لـ PMI أو GISCI. القوانين تتغير، فارجع دائمًا للمصدر الرسمي قبل الطيران أو حجز الاختبار.',
            js=_js('{r} من {n}', 'ممتاز، أنت جاهز للخطوة الجاية', 'راجع الشرح وجرّب تاني', 'المشروع تحت الميزانية،', 'المشروع فوق الميزانية،', 'ومتقدم عن الجدول.', 'ومتأخر عن الجدول.', 'اكتب 3 نقاط على الأقل', 'المساحة {a} م² · المحيط {p} م')),
 'en': dict(locale='en_US', home='Home', hub='Free study guides', tools='Free tools', apps='Apps', support='Support', about='About us',
            related='Related pages', sources='Official sources', faq='FAQ', answer='Answer', retry='Start again',
            allApps='All apps', checked='Checked against the official sources on {d}.',
            disclaimer='Trigpoint Studio is independent and not affiliated with any aviation authority, PMI or GISCI. Rules change, so always check the official source before you fly or book an exam.',
            js=_js('{r} of {n}', 'Nice, you are ready for the next step', 'Read the explanations and try again', 'Under budget', 'Over budget', 'and ahead of schedule.', 'and behind schedule.', 'Enter at least 3 points', 'Area {a} m² · perimeter {p} m')),
 'ur': dict(locale='ur_PK', home='ہوم', hub='مفت اسٹڈی گائیڈز', tools='مفت ٹولز', apps='ایپس', support='سپورٹ', about='ہمارے بارے میں',
            related='متعلقہ صفحات', sources='سرکاری ذرائع', faq='عام سوالات', answer='جواب', retry='دوبارہ شروع کریں',
            allApps='تمام ایپس', checked='ہم نے یہ معلومات {d} کو سرکاری ذرائع سے چیک کیں۔',
            disclaimer='Trigpoint Studio ایک آزاد ادارہ ہے اور کسی ایوی ایشن اتھارٹی سے وابستہ نہیں۔ قوانین بدلتے رہتے ہیں، اس لیے اڑانے یا امتحان بک کرنے سے پہلے سرکاری ذریعہ ضرور دیکھیں۔',
            js=_js('{n} میں سے {r}', 'بہت خوب، آپ اگلے قدم کے لیے تیار ہیں', 'وضاحت پڑھیں اور دوبارہ کوشش کریں', 'پروجیکٹ بجٹ سے کم میں', 'پروجیکٹ بجٹ سے زیادہ', 'اور شیڈول سے آگے۔', 'اور شیڈول سے پیچھے۔', 'کم از کم 3 پوائنٹس لکھیں', 'رقبہ {a} m² · احاطہ {p} m')),
 'tr': dict(locale='tr_TR', home='Ana sayfa', hub='Ücretsiz rehberler', tools='Ücretsiz araçlar', apps='Uygulamalar', support='Destek', about='Hakkımızda',
            related='İlgili sayfalar', sources='Resmî kaynaklar', faq='Sık sorulan sorular', answer='Cevap', retry='Baştan başla',
            allApps='Tüm uygulamalar', checked='Bilgiler {d} tarihinde resmî kaynaklardan kontrol edildi.',
            disclaimer='Trigpoint Studio bağımsızdır; hiçbir havacılık otoritesi, PMI veya GISCI ile bağlantısı yoktur. Kurallar değişebilir; uçmadan veya sınava kaydolmadan önce resmî kaynağı kontrol edin.',
            js=_js('{n} soruda {r} doğru', 'Harika, bir sonraki adıma hazırsınız', 'Açıklamaları okuyup tekrar deneyin', 'Proje bütçenin altında', 'Proje bütçenin üstünde', 've takvimin önünde.', 've takvimin gerisinde.', 'En az 3 nokta girin', 'Alan {a} m² · çevre {p} m')),
 'fr': dict(locale='fr_FR', home='Accueil', hub='Guides gratuits', tools='Outils gratuits', apps='Applications', support='Support', about='À propos',
            related='Pages liées', sources='Sources officielles', faq='Questions fréquentes', answer='Réponse', retry='Recommencer',
            allApps='Toutes les applications', checked='Informations vérifiées auprès des sources officielles le {d}.',
            disclaimer='Trigpoint Studio est indépendant et n’est affilié à aucune autorité aéronautique, ni au PMI ni au GISCI. Les règles changent : vérifiez toujours la source officielle avant de voler ou de réserver un examen.',
            js=_js('{r} sur {n}', 'Bravo, vous êtes prêt pour l’étape suivante', 'Relisez les explications et réessayez', 'Projet sous le budget', 'Projet au-dessus du budget', 'et en avance sur le planning.', 'et en retard sur le planning.', 'Saisissez au moins 3 points', 'Surface {a} m² · périmètre {p} m')),
 'de': dict(locale='de_DE', home='Startseite', hub='Kostenlose Lernhilfen', tools='Kostenlose Tools', apps='Apps', support='Support', about='Über uns',
            related='Verwandte Seiten', sources='Offizielle Quellen', faq='Häufige Fragen', answer='Antwort', retry='Neu starten',
            allApps='Alle Apps', checked='Am {d} mit den offiziellen Quellen abgeglichen.',
            disclaimer='Trigpoint Studio ist unabhängig und mit keiner Luftfahrtbehörde, dem PMI oder GISCI verbunden. Regeln ändern sich – prüfen Sie vor dem Flug oder der Prüfungsbuchung immer die offizielle Quelle.',
            js=_js('{r} von {n}', 'Super, Sie sind bereit für den nächsten Schritt', 'Lesen Sie die Erklärungen und versuchen Sie es erneut', 'Unter Budget', 'Über Budget', 'und vor dem Zeitplan.', 'und hinter dem Zeitplan.', 'Mindestens 3 Punkte eingeben', 'Fläche {a} m² · Umfang {p} m')),
 'es': dict(locale='es_ES', home='Inicio', hub='Guías gratuitas', tools='Herramientas gratis', apps='Apps', support='Soporte', about='Sobre nosotros',
            related='Páginas relacionadas', sources='Fuentes oficiales', faq='Preguntas frecuentes', answer='Respuesta', retry='Empezar de nuevo',
            allApps='Todas las apps', checked='Información verificada con las fuentes oficiales el {d}.',
            disclaimer='Trigpoint Studio es independiente y no está afiliado a ninguna autoridad de aviación, ni al PMI ni a GISCI. Las normas cambian: consulte siempre la fuente oficial antes de volar o reservar un examen.',
            js=_js('{r} de {n}', 'Muy bien, está listo para el siguiente paso', 'Lea las explicaciones e inténtelo de nuevo', 'Por debajo del presupuesto', 'Por encima del presupuesto', 'y adelantado al cronograma.', 'y atrasado respecto al cronograma.', 'Introduzca al menos 3 puntos', 'Área {a} m² · perímetro {p} m')),
}

def _t(kicker, title, lead, points, button):
    return dict(kicker=kicker, title=title, lead=lead, points=points, button=button)

APPS = {
 'waypoint': dict(name='Waypoint 107', url='/products/waypoint107', icon='/assets/icons/waypoint107.png', share='/assets/share/sa-drone.jpg', paid=True, text={
   'ar': _t('Waypoint 107 · من Trigpoint Studio', 'جاهز تذاكر للرخصة بجد؟',
            'Waypoint 107 تطبيق يجهزك لاختبار رخصة طيار الدرون في 7 دول: السعودية والإمارات ومصر وأمريكا وقطر والكويت والبحرين. الأسئلة بالإنجليزي زي الاختبار الحقيقي، والشرح بالعربي.',
            ['محاكاة كاملة للاختبار بنفس عدد الأسئلة والوقت', 'شرح عربي لكل سؤال وسجل لأخطائك وبطاقات مراجعة', 'أدوات خرائط الطيران وقراءة METAR وTAF', 'يشتغل بدون إنترنت على أندرويد وويندوز، ونسخة مجانية تجرب بيها'],
            'جرّب Waypoint 107 مجانًا'),
   'en': _t('Waypoint 107 · by Trigpoint Studio', 'Ready to study for the real test?',
            'Waypoint 107 prepares you for the remote pilot knowledge test in 7 countries, including FAA Part 107 and GACA in Saudi Arabia. Questions are in English, as in the real exam.',
            ['Full timed exam simulation', 'An explanation for every question, a mistakes log and flashcards', 'Sectional chart, METAR and TAF practice', 'Works offline on Android and Windows, with a free version to try'],
            'Try Waypoint 107 free'),
   'ur': _t('Waypoint 107 · Trigpoint Studio', 'لائسنس کی اصل تیاری شروع کریں',
            'Waypoint 107 سعودی عرب، امارات اور 5 دیگر ممالک میں ڈرون پائلٹ لائسنس کے امتحان کی تیاری کراتی ہے۔ سوالات انگریزی میں ہیں جیسے اصل امتحان میں، اور ہر سوال کی وضاحت اردو میں۔',
            ['اصل امتحان جیسا مکمل ٹیسٹ', 'ہر سوال کی اردو وضاحت اور غلطیوں کا ریکارڈ', 'انٹرنیٹ کے بغیر اینڈرائیڈ اور ونڈوز پر', 'مفت ورژن سے آزمائیں'],
            'Waypoint 107 مفت آزمائیں'),
   'tr': _t('Waypoint 107 · Trigpoint Studio', 'Ticari drone lisansı mı düşünüyorsunuz?',
            'Waypoint 107, ABD (FAA Part 107), Suudi Arabistan, BAE ve Mısır dahil 7 ülkede uzaktan pilot sınavına hazırlar. Uygulama İngilizce, Arapça ve Urduca.',
            ['Gerçek sınav simülasyonu', 'Her sorunun açıklaması', 'Android ve Windows’ta çevrimdışı'], 'Waypoint 107’yi inceleyin'),
   'fr': _t('Waypoint 107 · Trigpoint Studio', 'Vous voulez piloter de façon professionnelle ?',
            'Waypoint 107 prépare à l’examen de télépilote dans 7 pays, dont les États-Unis (FAA Part 107), l’Arabie saoudite, les Émirats et l’Égypte. Application en anglais, arabe et ourdou.',
            ['Simulation complète de l’examen', 'Une explication pour chaque question', 'Hors ligne sur Android et Windows'], 'Découvrir Waypoint 107'),
   'de': _t('Waypoint 107 · Trigpoint Studio', 'Gewerblich fliegen?',
            'Waypoint 107 bereitet auf die Fernpiloten-Prüfung in 7 Ländern vor, darunter USA (FAA Part 107), Saudi-Arabien, VAE und Ägypten. App auf Englisch, Arabisch und Urdu.',
            ['Vollständige Prüfungssimulation', 'Erklärung zu jeder Frage', 'Offline auf Android und Windows'], 'Waypoint 107 ansehen'),
   'es': _t('Waypoint 107 · Trigpoint Studio', '¿Quiere volar de forma profesional?',
            'Waypoint 107 prepara el examen de piloto a distancia en 7 países, incluido EE. UU. (FAA Part 107), Arabia Saudí, Emiratos y Egipto. App en inglés, árabe y urdu.',
            ['Simulacro completo del examen', 'Explicación de cada pregunta', 'Sin conexión en Android y Windows'], 'Ver Waypoint 107'),
 }),
 'pmp': dict(name='Baseline PMP', url='/products/baseline-pmp', icon='/assets/icons/baseline-pmp.png', share='/assets/share/sa-pmp.jpg', paid=True, text={
   'ar': _t('Baseline PMP · من Trigpoint Studio', 'ذاكر الـ PMP وطبّقه على مشروع حقيقي',
            'Baseline PMP بيجمع التحضير لامتحان PMP مع أدوات إدارة مشاريع حقيقية في تطبيق واحد يشتغل بدون إنترنت.',
            ['أسئلة تدريبية وامتحانات تجريبية بالتوقيت', 'أدوات WBS وجدول زمني وسجل مخاطر وحساب التكلفة والقيمة المكتسبة EVM', 'شرح بالعربي، والتطبيق بـ 6 لغات', 'نسخة مجانية فيها 3 دروس و100 سؤال وامتحان مصغر من 30 سؤال'],
            'جرّب Baseline PMP مجانًا'),
   'en': _t('Baseline PMP · by Trigpoint Studio', 'Study PMP and use it on a real project',
            'Baseline PMP combines PMP exam prep with real project tools in one offline app.',
            ['Practice questions and timed mock exams', 'WBS, schedule, risk log and cost / EVM tools', 'Six languages: English, Arabic, French, Spanish, Turkish, German', 'Free version: 3 lessons, 100 questions and a 30-question mini mock'],
            'Try Baseline PMP free'),
   'tr': _t('Baseline PMP · Trigpoint Studio', 'PMP’ye çalışın, gerçek projede uygulayın',
            'Baseline PMP, PMP sınav hazırlığını gerçek proje araçlarıyla tek bir çevrimdışı uygulamada birleştirir. Uygulama Türkçe dahil 6 dilde.',
            ['Pratik sorular ve süreli deneme sınavları', 'WBS, takvim, risk kaydı ve maliyet / EVM araçları', 'Ücretsiz sürüm: 3 ders, 100 soru, 30 soruluk mini deneme'],
            'Baseline PMP’yi ücretsiz deneyin'),
   'fr': _t('Baseline PMP · Trigpoint Studio', 'Préparez le PMP et appliquez-le à un vrai projet',
            'Baseline PMP réunit la préparation à l’examen PMP et de vrais outils de gestion de projet dans une application hors ligne, disponible en français.',
            ['Questions d’entraînement et examens blancs chronométrés', 'Outils WBS, planning, registre des risques et coûts / EVM', 'Version gratuite : 3 leçons, 100 questions et un mini-examen de 30 questions'],
            'Essayer Baseline PMP gratuitement'),
   'de': _t('Baseline PMP · Trigpoint Studio', 'PMP lernen und im echten Projekt anwenden',
            'Baseline PMP verbindet die PMP-Prüfungsvorbereitung mit echten Projektwerkzeugen in einer Offline-App, auch auf Deutsch.',
            ['Übungsfragen und zeitgesteuerte Probeprüfungen', 'PSP/WBS, Terminplan, Risikoregister und Kosten / EVM', 'Gratisversion: 3 Lektionen, 100 Fragen und eine Mini-Probeprüfung mit 30 Fragen'],
            'Baseline PMP gratis testen'),
   'es': _t('Baseline PMP · Trigpoint Studio', 'Prepare el PMP y aplíquelo a un proyecto real',
            'Baseline PMP une la preparación del examen PMP con herramientas reales de gestión de proyectos en una app sin conexión, también en español.',
            ['Preguntas de práctica y simulacros cronometrados', 'EDT/WBS, cronograma, registro de riesgos y costes / EVM', 'Versión gratuita: 3 lecciones, 100 preguntas y un mini simulacro de 30 preguntas'],
            'Probar Baseline PMP gratis'),
 }),
 'gisp': dict(name='Benchmark GISP', url='/products/benchmark-gisp', icon='/assets/icons/benchmark-gisp.png', share='/assets/share/sa-gisp.jpg', paid=True, text={
   'ar': _t('Benchmark GISP · من Trigpoint Studio', 'حضّر لامتحان GISP بشرح عربي',
            'Benchmark GISP مسار تعليمي من 54 درسًا وأكثر من 1,200 سؤال أصلي بالإنجليزي مع ترجمة وشرح عربي، وامتحانات تجريبية موزونة على أوزان الامتحان.',
            ['امتحانات تجريبية بأوزان المحاور العشرة', '7 أدوات تفاعلية للمساقط والداتم', 'حاسبة تقديرية لنقاط ملف الخبرة (Portfolio)', 'نسخة مجانية فيها اختبار قصير من 10 أسئلة'],
            'جرّب Benchmark GISP مجانًا'),
   'en': _t('Benchmark GISP · by Trigpoint Studio', 'Prepare for the GISP exam',
            'Benchmark GISP is a 54-lesson path with 1,200+ original exam-style questions and mock exams weighted to the GISCI blueprint.',
            ['Mock exams weighted to the 10 knowledge areas', '7 interactive tools for projections and datums', 'Portfolio points estimator', 'Free version with a 10-question timed test'],
            'Try Benchmark GISP free'),
 }),
 'geoconvert': dict(name='GeoConvert', url='/tools/geoconvert', icon='/favicon.svg', share='/assets/share/sa-home.jpg', paid=False, text={
   'ar': _t('أداة مجانية · بدون تسجيل', 'حوّل نقاطك كلها مرة واحدة في GeoConvert',
            'الصق إحداثياتك من Excel أو ارفع ملف، واختار النظام: WGS 84 وUTM وأحزمة مصر وKSA-GRF17 وعين العبد وDLTM وغيرها.',
            ['التحويل في متصفحك، وملفك ما بيترفعش لأي سيرفر', 'تصدير Excel وKML وDXF'], 'افتح GeoConvert'),
   'en': _t('Free tool · no sign-up', 'Convert all your points at once in GeoConvert',
            'Paste coordinates from Excel or upload a file and pick the systems: WGS 84, UTM, Egypt belts, KSA-GRF17, Ain el Abd, DLTM and more.',
            ['Runs in your browser; your file is never uploaded', 'Export to Excel, KML and DXF'], 'Open GeoConvert'),
   'tr': _t('Ücretsiz araç · kayıt yok', 'Tüm noktalarınızı GeoConvert ile tek seferde dönüştürün',
            'Excel’den koordinat yapıştırın veya dosya yükleyin; WGS 84, UTM ve daha fazla sistem arasında dönüştürün.',
            ['Tarayıcınızda çalışır; dosyanız yüklenmez', 'Excel, KML ve DXF olarak dışa aktarın'], 'GeoConvert’i açın'),
 }),
}


# Baseline follows PMI's new PMP exam outline (in effect from July 2026). Approved by the owner 2026-12-15.
_PMP_NEW = {
    'ar': 'متوافق مع مخطط امتحان PMP الجديد من PMI (يوليو 2026): الأشخاص 33% والعمليات 41% وبيئة الأعمال 26%',
    'en': "Follows PMI's new PMP exam outline (July 2026): People 33%, Process 41%, Business Environment 26%",
    'tr': "PMI'nın yeni PMP sınav çerçevesine uygun (Temmuz 2026): İnsanlar %33, Süreç %41, İş Ortamı %26",
    'fr': "Conforme au nouveau référentiel de l’examen PMP de PMI (juillet 2026) : Personnes 33 %, Processus 41 %, Environnement d’affaires 26 %",
    'de': "Entspricht dem neuen PMP-Prüfungsinhalt von PMI (Juli 2026): Menschen 33 %, Prozess 41 %, Geschäftsumfeld 26 %",
    'es': "Sigue el nuevo esquema del examen PMP de PMI (julio de 2026): Personas 33 %, Procesos 41 %, Entorno empresarial 26 %",
}
for _l, _v in APPS['pmp']['text'].items():
    _v['points'].insert(0, _PMP_NEW.get(_l, _PMP_NEW['en']))

