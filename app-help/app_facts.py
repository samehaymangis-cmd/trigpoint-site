"""Answers that must match each app as it ships (version 1.0.0), not the site.
build.py lays these over the site's answers (kb.js): same question and keywords, new short [2] and detailed [3] text.
{name}, {usd} and {egp} are filled per app.

Sources:
- Baseline PMP: the review of in-app-assistant 1.1 against Baseline 1.0.0 (25 Dec 2026): free version contents, Polar codes
  (PMP-...) and WhatsApp codes (TS-...), .baseline license file, self-service transfer, no general progress backup,
  10 templates, Microsoft Store build ready but not published, no price in pounds inside the app.
- Waypoint 107 and Benchmark GISP 1.0.0: their code was not available here. Their answers below stay general where
  1.0.0 may differ (activation path, transfer button, free version share), and the trial figures come from 2.9.1 and 1.9.16.
Arabic is simple Fusha, like the apps."""

PRICE_USD = {'baseline-pmp': 32, 'waypoint107': 35, 'benchmark-gisp': 39}
EGP_RATE = 50

COMMON = {
 'transfer': {
  'ar': ['يمكنك نقله بنفسك: أزل الترخيص من الجهاز القديم، ثم فعّل على الجهاز الجديد بنفس الكود. النقل مجاني حتى مرتين في السنة.',
         'نقل الترخيص إلى جهاز جديد:\n1. في الجهاز القديم اختر «إزالة من هذا الجهاز».\n2. على الجهاز الجديد فعّل بنفس الكود.\nالنقل مجاني حتى مرتين في السنة، ويستبدل جهازاً بجهاز من النوع نفسه، وليس نسخة إضافية. إذا ضاع الجهاز القديم أو تعطّل، راسلنا برقم الجهاز الجديد ونساعدك.'],
  'en': ['You can move it yourself: remove the license from the old device, then activate the new one with the same code. Moving is free up to twice a year.',
         'Moving your license to a new device:\n1. On the old device, remove the license from this device.\n2. On the new device, activate with the same code.\nMoving is free up to twice a year. It replaces one device with another of the same type and is not an extra copy. If the old device is lost or broken, message us with the new device ID and we will help.'],
  'ur': ['آپ خود منتقل کر سکتے ہیں: پرانے آلے سے لائسنس ہٹائیں، پھر نئے آلے پر اسی کوڈ سے ایکٹیویٹ کریں۔ سال میں دو بار تک منتقلی مفت ہے۔',
         'نئے آلے پر لائسنس منتقل کرنا:\n1. پرانے آلے پر لائسنس اس آلے سے ہٹائیں۔\n2. نئے آلے پر اسی کوڈ سے ایکٹیویٹ کریں۔\nسال میں دو بار تک منتقلی مفت ہے۔ یہ ایک آلے کی جگہ اسی قسم کا دوسرا آلہ ہے، اضافی کاپی نہیں۔ اگر پرانا آلہ گم یا خراب ہو جائے تو نئے آلے کی ID کے ساتھ ہمیں پیغام بھیجیں۔'],
  'fr': ['Vous pouvez le transférer vous-même : retirez la licence de l’ancien appareil, puis activez le nouveau avec le même code. Gratuit jusqu’à deux fois par an.',
         'Transférer la licence vers un nouvel appareil :\n1. Sur l’ancien appareil, retirez la licence de cet appareil.\n2. Sur le nouvel appareil, activez avec le même code.\nLe transfert est gratuit jusqu’à deux fois par an. Il remplace un appareil par un autre du même type et n’est pas une copie de plus. Si l’ancien appareil est perdu ou en panne, écrivez-nous avec l’identifiant du nouvel appareil.'],
  'es': ['Puedes trasladarla tú mismo: quita la licencia del dispositivo antiguo y activa el nuevo con el mismo código. Es gratis hasta dos veces al año.',
         'Trasladar la licencia a un dispositivo nuevo:\n1. En el dispositivo antiguo, quita la licencia de ese dispositivo.\n2. En el nuevo, activa con el mismo código.\nEl traslado es gratis hasta dos veces al año. Sustituye un dispositivo por otro del mismo tipo y no es una copia adicional. Si perdiste el antiguo o se averió, escríbenos con el ID del nuevo dispositivo.'],
  'tr': ['Kendiniz taşıyabilirsiniz: lisansı eski cihazdan kaldırın, sonra yeni cihazı aynı kodla etkinleştirin. Yılda iki kereye kadar ücretsizdir.',
         'Lisansı yeni cihaza taşıma:\n1. Eski cihazda lisansı bu cihazdan kaldırın.\n2. Yeni cihazda aynı kodla etkinleştirin.\nTaşıma yılda iki kereye kadar ücretsizdir. Bir cihazın yerine aynı türden başka bir cihaz geçer, ek kopya değildir. Eski cihaz kaybolduysa veya bozulduysa yeni cihaz kimliğiyle bize yazın.'],
  'de': ['Sie können sie selbst umziehen: Lizenz auf dem alten Gerät entfernen, dann das neue mit demselben Code aktivieren. Bis zu zweimal im Jahr kostenlos.',
         'Lizenz auf ein neues Gerät umziehen:\n1. Auf dem alten Gerät die Lizenz von diesem Gerät entfernen.\n2. Auf dem neuen Gerät mit demselben Code aktivieren.\nDer Umzug ist bis zu zweimal im Jahr kostenlos. Er ersetzt ein Gerät durch ein anderes desselben Typs und ist keine zusätzliche Kopie. Ist das alte Gerät verloren oder defekt, schreiben Sie uns mit der ID des neuen Geräts.'],
 },
 'store': {
  'ar': ['حالياً تحمّل التطبيق من موقعنا trigpointstudio.com لنسختي Android وWindows، ونسخة متجر مايكروسوفت قريباً. لا توجد نسخة iPhone أو Mac.',
         'التحميل الرسمي حالياً من موقعنا trigpointstudio.com: ملف APK لأندرويد وملف تثبيت لويندوز. نسخة متجر مايكروسوفت قريباً، وGoogle Play لاحقاً. لا توجد نسخة iPhone أو Mac بعد. حمّل فقط من موقعنا أو من الروابط التي نرسلها لك.'],
  'en': ['For now you download the app from our website trigpointstudio.com, for Android and Windows. A Microsoft Store version is coming soon. There is no iPhone or Mac version.',
         'The official downloads are on our website trigpointstudio.com: an APK for Android and an installer for Windows. A Microsoft Store version is coming soon, and Google Play later. There is no iPhone or Mac version yet. Download only from our website or from links we send you.'],
  'ur': ['فی الحال ایپ ہماری ویب سائٹ trigpointstudio.com سے Android اور Windows کے لیے ڈاؤن لوڈ کریں۔ Microsoft Store ورژن جلد آ رہا ہے۔ iPhone یا Mac ورژن نہیں ہے۔',
         'سرکاری ڈاؤن لوڈ ہماری ویب سائٹ trigpointstudio.com پر ہیں: Android کے لیے APK اور Windows کے لیے انسٹالر۔ Microsoft Store ورژن جلد اور Google Play بعد میں۔ iPhone یا Mac ورژن ابھی نہیں ہے۔ صرف ہماری ویب سائٹ یا ہمارے بھیجے ہوئے لنکس سے ڈاؤن لوڈ کریں۔'],
  'fr': ['Pour l’instant, l’appli se télécharge sur notre site trigpointstudio.com, pour Android et Windows. Une version Microsoft Store arrive bientôt. Pas de version iPhone ni Mac.',
         'Les téléchargements officiels sont sur notre site trigpointstudio.com : un APK pour Android et un installateur pour Windows. Une version Microsoft Store arrive bientôt, Google Play plus tard. Pas encore de version iPhone ni Mac. Téléchargez uniquement depuis notre site ou nos liens.'],
  'es': ['Por ahora la app se descarga en nuestra web trigpointstudio.com, para Android y Windows. Pronto habrá versión en Microsoft Store. No hay versión para iPhone ni Mac.',
         'Las descargas oficiales están en nuestra web trigpointstudio.com: un APK para Android y un instalador para Windows. Pronto habrá versión en Microsoft Store y, más adelante, en Google Play. Aún no hay versión para iPhone ni Mac. Descarga solo desde nuestra web o los enlaces que te enviemos.'],
  'tr': ['Şimdilik uygulamayı Android ve Windows için sitemiz trigpointstudio.com’dan indirirsiniz. Microsoft Store sürümü yakında. iPhone veya Mac sürümü yok.',
         'Resmî indirmeler sitemiz trigpointstudio.com’da: Android için APK, Windows için kurulum dosyası. Microsoft Store sürümü yakında, Google Play daha sonra. Henüz iPhone veya Mac sürümü yok. Yalnızca sitemizden veya gönderdiğimiz bağlantılardan indirin.'],
  'de': ['Derzeit laden Sie die App auf unserer Website trigpointstudio.com für Android und Windows. Eine Microsoft-Store-Version kommt bald. Keine iPhone- oder Mac-Version.',
         'Die offiziellen Downloads finden Sie auf unserer Website trigpointstudio.com: eine APK für Android und ein Installer für Windows. Eine Microsoft-Store-Version kommt bald, Google Play später. Noch keine iPhone- oder Mac-Version. Laden Sie nur von unserer Website oder über unsere Links.'],
 },
 'android': {
  'ar': ['نزّل ملف APK من صفحة التطبيق على موقعنا، وافتحه. إذا طلب الهاتف السماح بالتثبيت من هذا المصدر فوافق، ثم افتح التطبيق.',
         'تثبيت Android (ملف APK من خارج Google Play):\n1. نزّل الملف من صفحة التطبيق على موقعنا.\n2. افتحه، وإذا ظهر طلب ففعّل «تثبيت تطبيقات غير معروفة» للمتصفح أو مدير الملفات.\n3. ثبّت وافتح. التحديثات تُثبّت فوق القديم دون فقد التقدم أو التفعيل.\nحجم الملف مكتوب في صفحة التطبيق.'],
  'en': ['Download the APK from the app’s page on our website and open it. If your phone asks to allow installs from this source, allow it, then open the app.',
         'Installing on Android (APK from outside Google Play):\n1. Download the file from the app’s page on our website.\n2. Open it; if asked, enable «Install unknown apps» for your browser or file manager.\n3. Install and open. Updates install over the old version without losing progress or activation.\nThe file size is shown on the app’s page.'],
  'ur': ['ہماری ویب سائٹ پر ایپ کے صفحے سے APK ڈاؤن لوڈ کر کے کھولیں۔ اگر فون اس ذریعے سے انسٹال کی اجازت مانگے تو دے دیں، پھر ایپ کھولیں۔',
         'Android پر انسٹال (Google Play کے باہر سے APK):\n1. ہماری ویب سائٹ پر ایپ کے صفحے سے فائل ڈاؤن لوڈ کریں۔\n2. کھولیں؛ پوچھا جائے تو براؤزر یا فائل مینیجر کے لیے «نامعلوم ایپس انسٹال کریں» آن کریں۔\n3. انسٹال کر کے کھولیں۔ اپ ڈیٹس پرانے ورژن پر انسٹال ہوتی ہیں، پیش رفت اور ایکٹیویشن برقرار رہتی ہے۔\nفائل کا سائز ایپ کے صفحے پر لکھا ہے۔'],
  'fr': ['Téléchargez l’APK depuis la page de l’appli sur notre site et ouvrez-le. Si le téléphone demande d’autoriser cette source, acceptez, puis ouvrez l’appli.',
         'Installer sur Android (APK hors Google Play) :\n1. Téléchargez le fichier depuis la page de l’appli sur notre site.\n2. Ouvrez-le ; si demandé, activez « Installer des applis inconnues » pour le navigateur ou le gestionnaire de fichiers.\n3. Installez et ouvrez. Les mises à jour s’installent par-dessus sans perdre la progression ni l’activation.\nLa taille du fichier est indiquée sur la page de l’appli.'],
  'es': ['Descarga el APK desde la página de la app en nuestra web y ábrelo. Si el teléfono pide permitir esta fuente, acepta y abre la app.',
         'Instalar en Android (APK fuera de Google Play):\n1. Descarga el archivo desde la página de la app en nuestra web.\n2. Ábrelo; si te lo pide, activa «Instalar apps desconocidas» para el navegador o el gestor de archivos.\n3. Instala y abre. Las actualizaciones se instalan encima sin perder el progreso ni la activación.\nEl tamaño del archivo aparece en la página de la app.'],
  'tr': ['APK’yı sitemizdeki uygulama sayfasından indirip açın. Telefon bu kaynaktan yüklemeye izin isterse izin verin, sonra uygulamayı açın.',
         'Android’e kurulum (Google Play dışından APK):\n1. Dosyayı sitemizdeki uygulama sayfasından indirin.\n2. Açın; istenirse tarayıcı veya dosya yöneticisi için «Bilinmeyen uygulamaları yükle»yi açın.\n3. Kurun ve açın. Güncellemeler ilerleme ve etkinleştirme kaybolmadan eski sürümün üzerine kurulur.\nDosya boyutu uygulama sayfasında yazar.'],
  'de': ['Laden Sie die APK von der App-Seite auf unserer Website und öffnen Sie sie. Fragt das Handy nach der Erlaubnis für diese Quelle, erlauben Sie sie und öffnen dann die App.',
         'Installation auf Android (APK außerhalb von Google Play):\n1. Laden Sie die Datei von der App-Seite auf unserer Website.\n2. Öffnen Sie sie; falls nötig «Unbekannte Apps installieren» für Browser oder Dateimanager erlauben.\n3. Installieren und öffnen. Updates werden darüber installiert, ohne Fortschritt oder Aktivierung zu verlieren.\nDie Dateigröße steht auf der App-Seite.'],
 },
 'windows': {
  'ar': ['نزّل ملف ويندوز من صفحة التطبيق، واضغط عليه مرتين واتبع خطوات التثبيت. إذا ظهرت رسالة زرقاء فاضغط «مزيد من المعلومات» ثم «تشغيل على أي حال».',
         'تثبيت Windows: نزّل ملف Setup ‏.exe من صفحة التطبيق على موقعنا، وشغّله واتبع المثبّت. إذا ظهرت نافذة Microsoft Defender SmartScreen «Windows protected your PC» فاختر More info ثم Run anyway. نسخة Windows لها تفعيل خاص بها تحت الشراء نفسه، وحجم الملف مكتوب في صفحة التطبيق.'],
  'en': ['Download the Windows file from the app’s page, double-click it and follow the installer. If a blue warning appears, choose «More info» then «Run anyway».',
         'Installing on Windows: download the Setup .exe from the app’s page on our website, run it and follow the installer. If Microsoft Defender SmartScreen shows «Windows protected your PC», choose More info then Run anyway. The Windows copy has its own activation under the same purchase, and the file size is on the app’s page.'],
  'ur': ['ایپ کے صفحے سے Windows فائل ڈاؤن لوڈ کریں، دو بار کلک کریں اور انسٹالر کے مراحل پر عمل کریں۔ نیلی وارننگ آئے تو «More info» پھر «Run anyway» دبائیں۔',
         'Windows پر انسٹال: ہماری ویب سائٹ پر ایپ کے صفحے سے Setup .exe ڈاؤن لوڈ کر کے چلائیں۔ اگر Microsoft Defender SmartScreen میں «Windows protected your PC» آئے تو More info پھر Run anyway منتخب کریں۔ Windows کاپی کا ایکٹیویشن اسی خریداری کے تحت الگ ہے، اور فائل کا سائز ایپ کے صفحے پر ہے۔'],
  'fr': ['Téléchargez le fichier Windows depuis la page de l’appli, double-cliquez et suivez l’installateur. Si un avertissement bleu apparaît, choisissez « Informations complémentaires » puis « Exécuter quand même ».',
         'Installer sur Windows : téléchargez le Setup .exe depuis la page de l’appli sur notre site, lancez-le et suivez l’installateur. Si Microsoft Defender SmartScreen affiche « Windows a protégé votre ordinateur », choisissez Informations complémentaires puis Exécuter quand même. La copie Windows a sa propre activation sous le même achat ; la taille du fichier est sur la page de l’appli.'],
  'es': ['Descarga el archivo de Windows desde la página de la app, haz doble clic y sigue el instalador. Si aparece un aviso azul, elige «Más información» y luego «Ejecutar de todas formas».',
         'Instalar en Windows: descarga el Setup .exe desde la página de la app en nuestra web, ejecútalo y sigue el instalador. Si Microsoft Defender SmartScreen muestra «Windows protegió su PC», elige Más información y luego Ejecutar de todas formas. La copia de Windows tiene su propia activación con la misma compra; el tamaño del archivo está en la página de la app.'],
  'tr': ['Windows dosyasını uygulama sayfasından indirin, çift tıklayın ve kurulumu izleyin. Mavi bir uyarı çıkarsa «Ek bilgi», sonra «Yine de çalıştır»ı seçin.',
         'Windows’a kurulum: Setup .exe dosyasını sitemizdeki uygulama sayfasından indirip çalıştırın ve kurulumu izleyin. Microsoft Defender SmartScreen «Windows bilgisayarınızı korudu» derse Ek bilgi, sonra Yine de çalıştır’ı seçin. Windows kopyasının aynı satın alma altında kendi etkinleştirmesi vardır; dosya boyutu uygulama sayfasında yazar.'],
  'de': ['Laden Sie die Windows-Datei von der App-Seite, doppelklicken Sie und folgen Sie dem Installer. Erscheint eine blaue Warnung, wählen Sie «Weitere Informationen» und dann «Trotzdem ausführen».',
         'Installation auf Windows: Laden Sie die Setup-.exe von der App-Seite auf unserer Website, starten Sie sie und folgen Sie dem Installer. Zeigt Microsoft Defender SmartScreen «Der Computer wurde durch Windows geschützt», wählen Sie Weitere Informationen und dann Trotzdem ausführen. Die Windows-Kopie hat unter demselben Kauf eine eigene Aktivierung; die Dateigröße steht auf der App-Seite.'],
 },
 'privacy': {
  'ar': ['تقدمك وإعداداتك وأسئلتك للمساعد تبقى على جهازك. لا إعلانات ولا تتبّع، ولا يصلنا إلا ما ترسله بنفسك.',
         'الخصوصية في التطبيق:\n• لا إعلانات ولا تتبّع ولا تحليلات.\n• تقدمك وإعداداتك على جهازك، وأسئلتك للمساعد تبقى على جهازك.\n• لا يصلنا إلا ما ترسله بنفسك: طلب الشراء ورقم الجهاز ورسائل الدعم، ونستخدمها لإصدار الترخيص والرد عليك.\n• عند إرسال تقييم يصلنا عدد النجوم وملاحظتك، وما تختار إضافته (بريدك أو رقمك، والأسئلة التي لم يجد المساعد إجابتها)، مع اسم التطبيق ونسخته ونوع الجهاز ولغة الواجهة، دون رقم الجهاز.\nيمكنك طلب حذف بياناتك في أي وقت.'],
  'en': ['Your progress, settings and questions to the assistant stay on your device. No ads and no tracking; we only receive what you send us yourself.',
         'Privacy in the app:\n• No ads, tracking or analytics.\n• Your progress and settings are on your device, and your questions to the assistant stay on your device.\n• We only receive what you send yourself: your order, device ID and support messages, used to issue your license and reply to you.\n• When you send a rating we receive the stars and your note, anything you choose to add (your email or number, and the questions the assistant couldn’t answer), plus the app’s name and version, device type and interface language, without your device ID.\nYou can ask us to delete your data at any time.'],
  'ur': ['آپ کی پیش رفت، ترتیبات اور اسسٹنٹ سے سوالات آپ کے آلے پر رہتے ہیں۔ نہ اشتہارات نہ ٹریکنگ؛ ہمیں صرف وہی ملتا ہے جو آپ خود بھیجیں۔',
         'ایپ میں رازداری:\n• نہ اشتہارات، نہ ٹریکنگ، نہ اینالیٹکس۔\n• پیش رفت اور ترتیبات آپ کے آلے پر ہیں، اور اسسٹنٹ سے سوالات بھی آلے پر رہتے ہیں۔\n• ہمیں صرف وہی ملتا ہے جو آپ خود بھیجیں: آرڈر، ڈیوائس ID اور سپورٹ پیغامات۔\n• ریٹنگ بھیجنے پر ہمیں ستارے اور آپ کا نوٹ، جو آپ شامل کریں (ای میل یا نمبر، بغیر جواب کے سوالات)، اور ایپ کا نام، ورژن، آلے کی قسم اور زبان ملتی ہے، ڈیوائس ID کے بغیر۔\nآپ کسی بھی وقت اپنا ڈیٹا حذف کرنے کی درخواست کر سکتے ہیں۔'],
  'fr': ['Votre progression, vos réglages et vos questions à l’assistant restent sur votre appareil. Ni publicité ni suivi ; nous ne recevons que ce que vous nous envoyez.',
         'Confidentialité dans l’appli :\n• Ni publicité, ni suivi, ni statistiques.\n• Progression et réglages sur votre appareil ; vos questions à l’assistant y restent aussi.\n• Nous ne recevons que ce que vous envoyez : commande, identifiant de l’appareil et messages au support.\n• Si vous envoyez une note, nous recevons les étoiles et votre commentaire, ce que vous choisissez d’ajouter (e-mail ou numéro, questions restées sans réponse), le nom et la version de l’appli, le type d’appareil et la langue, sans l’identifiant de l’appareil.\nVous pouvez demander la suppression de vos données à tout moment.'],
  'es': ['Tu progreso, ajustes y preguntas al asistente se quedan en tu dispositivo. Sin anuncios ni rastreo; solo recibimos lo que tú nos envías.',
         'Privacidad en la app:\n• Sin anuncios, rastreo ni analíticas.\n• Progreso y ajustes en tu dispositivo; tus preguntas al asistente también se quedan ahí.\n• Solo recibimos lo que envías: pedido, ID del dispositivo y mensajes al soporte.\n• Si envías una valoración recibimos las estrellas y tu comentario, lo que elijas añadir (correo o número y preguntas sin respuesta), el nombre y la versión de la app, el tipo de dispositivo y el idioma, sin el ID del dispositivo.\nPuedes pedir que borremos tus datos en cualquier momento.'],
  'tr': ['İlerlemeniz, ayarlarınız ve asistana sorularınız cihazınızda kalır. Reklam ve izleme yok; yalnızca sizin gönderdiklerinizi alırız.',
         'Uygulamada gizlilik:\n• Reklam, izleme veya analiz yok.\n• İlerleme ve ayarlar cihazınızda; asistana sorularınız da orada kalır.\n• Yalnızca gönderdiklerinizi alırız: sipariş, cihaz kimliği ve destek mesajları.\n• Değerlendirme gönderirseniz yıldızları ve notunuzu, eklemeyi seçtiklerinizi (e-posta veya numara, yanıtsız sorular), uygulamanın adı ve sürümünü, cihaz türünü ve arayüz dilini alırız; cihaz kimliği gönderilmez.\nVerilerinizin silinmesini istediğiniz zaman isteyebilirsiniz.'],
  'de': ['Ihr Fortschritt, Ihre Einstellungen und Ihre Fragen an den Assistenten bleiben auf Ihrem Gerät. Keine Werbung, kein Tracking; wir erhalten nur, was Sie selbst senden.',
         'Datenschutz in der App:\n• Keine Werbung, kein Tracking, keine Analyse.\n• Fortschritt und Einstellungen auf Ihrem Gerät; Ihre Fragen an den Assistenten bleiben ebenfalls dort.\n• Wir erhalten nur, was Sie senden: Bestellung, Geräte-ID und Support-Nachrichten.\n• Wenn Sie eine Bewertung senden, erhalten wir die Sterne und Ihre Notiz, was Sie hinzufügen (E-Mail oder Nummer, unbeantwortete Fragen) sowie Name und Version der App, Gerätetyp und Sprache, ohne Geräte-ID.\nSie können jederzeit die Löschung Ihrer Daten verlangen.'],
 },
 'pay_eg': {
  'ar': ['نعم 🇪🇬 إذا كنت في مصر يمكنك الدفع بالجنيه المصري عبر فودافون كاش أو إنستاباي. سعر {name} بالجنيه {egp} جنيه. راسلنا على واتساب ونرسل لك طريقة الدفع.',
         'الدفع من مصر بالجنيه:\n1. سعر {name} بالجنيه {egp} جنيه (السعر بالدولار {usd} دولاراً × 50).\n2. راسلنا على واتساب ونرسل لك طريقة الدفع بفودافون كاش أو إنستاباي.\n3. بعد التحويل أرسل صورة الإيصال ورقم جهازك في المحادثة نفسها، ونرسل لك كود التفعيل.\nإذا لم يعمل التطبيق على جهازك ولم نستطع إصلاحه، تسترد المبلغ كاملاً خلال 7 أيام.'],
  'en': ['Yes 🇪🇬 If you are in Egypt you can pay in Egyptian pounds by Vodafone Cash or InstaPay. {name} costs EGP {egp}. Message us on WhatsApp and we send you the payment details.',
         'Paying from Egypt in pounds:\n1. {name} costs EGP {egp} (the ${usd} price × 50).\n2. Message us on WhatsApp and we send you the Vodafone Cash or InstaPay details.\n3. After paying, send the receipt and your device ID in the same chat and we send your activation code.\nIf the app doesn’t work on your device and we can’t fix it, you get a full refund within 7 days.'],
  'ur': ['جی ہاں 🇪🇬 مصر میں ہوں تو Vodafone Cash یا InstaPay سے مصری پاؤنڈ میں ادائیگی کر سکتے ہیں۔ {name} کی قیمت {egp} مصری پاؤنڈ ہے۔ WhatsApp پر لکھیں، ہم ادائیگی کی تفصیل بھیج دیں گے۔',
         'مصر سے پاؤنڈ میں ادائیگی:\n1. {name} کی قیمت {egp} مصری پاؤنڈ ہے ({usd} ڈالر × 50)۔\n2. WhatsApp پر لکھیں، ہم Vodafone Cash یا InstaPay کی تفصیل بھیجیں گے۔\n3. ادائیگی کے بعد رسید اور ڈیوائس ID اسی چیٹ میں بھیجیں، ہم ایکٹیویشن کوڈ بھیج دیں گے۔'],
  'fr': ['Oui 🇪🇬 En Égypte, vous pouvez payer en livres égyptiennes par Vodafone Cash ou InstaPay. {name} coûte {egp} EGP. Écrivez-nous sur WhatsApp et nous vous envoyons les moyens de paiement.',
         'Payer depuis l’Égypte en livres :\n1. {name} coûte {egp} EGP (le prix de {usd} $ × 50).\n2. Écrivez-nous sur WhatsApp et nous vous envoyons les coordonnées Vodafone Cash ou InstaPay.\n3. Après le paiement, envoyez le reçu et l’identifiant de l’appareil dans la même conversation et nous vous envoyons le code d’activation.'],
  'es': ['Sí 🇪🇬 Si estás en Egipto puedes pagar en libras egipcias con Vodafone Cash o InstaPay. {name} cuesta {egp} EGP. Escríbenos por WhatsApp y te enviamos los datos de pago.',
         'Pagar desde Egipto en libras:\n1. {name} cuesta {egp} EGP (el precio de {usd} $ × 50).\n2. Escríbenos por WhatsApp y te enviamos los datos de Vodafone Cash o InstaPay.\n3. Después de pagar, envía el comprobante y el ID del dispositivo en el mismo chat y te enviamos el código de activación.'],
  'tr': ['Evet 🇪🇬 Mısır’daysanız Vodafone Cash veya InstaPay ile Mısır lirasıyla ödeyebilirsiniz. {name} fiyatı {egp} EGP. WhatsApp’tan yazın, ödeme bilgilerini gönderelim.',
         'Mısır’dan lirayla ödeme:\n1. {name} fiyatı {egp} EGP ({usd} $ × 50).\n2. WhatsApp’tan yazın, Vodafone Cash veya InstaPay bilgilerini gönderelim.\n3. Ödemeden sonra dekontu ve cihaz kimliğinizi aynı sohbette gönderin, etkinleştirme kodunu gönderelim.'],
  'de': ['Ja 🇪🇬 In Ägypten können Sie in ägyptischen Pfund per Vodafone Cash oder InstaPay zahlen. {name} kostet {egp} EGP. Schreiben Sie uns auf WhatsApp, wir senden Ihnen die Zahlungsdaten.',
         'Zahlen aus Ägypten in Pfund:\n1. {name} kostet {egp} EGP (der Preis von {usd} $ × 50).\n2. Schreiben Sie uns auf WhatsApp, wir senden die Daten für Vodafone Cash oder InstaPay.\n3. Senden Sie nach der Zahlung Beleg und Geräte-ID im selben Chat, dann senden wir Ihren Aktivierungscode.'],
 },
}

# Waypoint 107 and Benchmark GISP 1.0.0 (code not seen here: kept general)
GENERAL = {
 'activate': {
  'ar': ['ادفع من صفحة «الشراء والتفعيل» فيصلك كود التفعيل على بريدك، أو اطلب على واتساب ونرسل لك الكود بعد تأكيد الدفع. اكتب الكود في التطبيق واضغط «تفعيل».',
         'التفعيل في {name}:\n1. افتح «الشراء والتفعيل» في التطبيق.\n2. ادفع من هناك فيصلك كود التفعيل على بريدك، أو اطلب على واتساب (يُضاف رقم جهازك للرسالة) ونرسل لك الكود بعد تأكيد الدفع.\n3. اكتب الكود واضغط «تفعيل». يحتاج ذلك إنترنت مرة واحدة، ثم يعمل التطبيق دون إنترنت.\nالشراء الواحد يفعّل هاتف Android واحداً وكمبيوتر Windows واحداً. إذا واجهتك مشكلة فراسلنا.'],
  'en': ['Pay from the «Purchase & activation» page and your activation code arrives by email, or order on WhatsApp and we send the code once payment is confirmed. Enter the code in the app and tap «Activate».',
         'Activating {name}:\n1. Open «Purchase & activation» in the app.\n2. Pay there and your activation code arrives by email, or order on WhatsApp (your device ID is added to the message) and we send the code once payment is confirmed.\n3. Enter the code and tap «Activate». This needs the internet once; after that the app works offline.\nOne purchase activates one Android phone and one Windows computer. If anything goes wrong, message us.'],
  'ur': ['«خریداری اور ایکٹیویشن» صفحے سے ادائیگی کریں تو ایکٹیویشن کوڈ ای میل پر آ جاتا ہے، یا WhatsApp پر آرڈر کریں اور ادائیگی کی تصدیق کے بعد ہم کوڈ بھیج دیں گے۔ ایپ میں کوڈ لکھ کر «ایکٹیویٹ» دبائیں۔',
         '{name} کو ایکٹیویٹ کرنا:\n1. ایپ میں «خریداری اور ایکٹیویشن» کھولیں۔\n2. وہاں سے ادائیگی کریں تو کوڈ ای میل پر آتا ہے، یا WhatsApp پر آرڈر کریں (ڈیوائس ID پیغام میں شامل ہوتی ہے) اور تصدیق کے بعد ہم کوڈ بھیجیں گے۔\n3. کوڈ لکھ کر «ایکٹیویٹ» دبائیں۔ ایک بار انٹرنیٹ چاہیے، پھر ایپ آف لائن چلتی ہے۔\nایک خریداری ایک Android فون اور ایک Windows کمپیوٹر کے لیے ہے۔'],
 },
 'howlong': {
  'ar': ['إذا دفعت من التطبيق يصلك الكود على بريدك تلقائياً بعد الدفع. وعبر واتساب نرسله بعد تأكيد الدفع، والدعم متاح يومياً من 10 صباحاً حتى 10 مساءً بتوقيت مكة.',
         'متى يصل كود التفعيل؟\n• الدفع من التطبيق: يصل الكود على بريدك تلقائياً بعد الدفع. إذا لم تجده فراجع مجلد الرسائل غير المرغوب فيها، أو راسلنا.\n• الطلب عبر واتساب: نرسل الكود في المحادثة نفسها بعد تأكيد الدفع. الدعم متاح يومياً من 10 صباحاً حتى 10 مساءً بتوقيت مكة، والرد عادة خلال 24 ساعة.\nإذا لم نستطع تشغيل التطبيق على جهازك تسترد المبلغ كاملاً خلال 7 أيام.'],
  'en': ['If you pay in the app, the code arrives by email automatically after payment. On WhatsApp we send it once payment is confirmed; support is available daily, 10:00–22:00 Makkah time.',
         'When does the activation code arrive?\n• Paying in the app: the code reaches your email automatically after payment. If you can’t find it, check your spam folder or message us.\n• Ordering on WhatsApp: we send the code in the same chat once payment is confirmed. Support is available daily, 10:00–22:00 Makkah time, usually replying within 24 hours.\nIf we can’t get the app working on your device, you get a full refund within 7 days.'],
  'ur': ['ایپ سے ادائیگی پر کوڈ خود بخود ای میل پر آ جاتا ہے۔ WhatsApp پر ادائیگی کی تصدیق کے بعد بھیجتے ہیں؛ سپورٹ روزانہ صبح 10 سے رات 10 بجے (مکہ وقت)۔',
         'ایکٹیویشن کوڈ کب آتا ہے؟\n• ایپ سے ادائیگی: کوڈ ادائیگی کے بعد خود بخود ای میل پر آتا ہے۔ نہ ملے تو اسپام فولڈر دیکھیں یا ہمیں لکھیں۔\n• WhatsApp آرڈر: ادائیگی کی تصدیق کے بعد اسی چیٹ میں کوڈ بھیجتے ہیں۔ سپورٹ روزانہ صبح 10 سے رات 10 بجے (مکہ وقت)، عموماً 24 گھنٹے میں جواب۔'],
 },
 'trial': {
  'ar': ['نعم، التطبيق مجاني للتحميل والتجربة. النسخة المجانية فيها عينة من كل الأقسام واختبار قصير من 10 أسئلة، وتفتح الباقي بالنسخة الكاملة.',
         'النسخة المجانية من {name} فيها عينة من المحتوى موزعة على كل الأقسام، واختبار قصير من 10 أسئلة بوقت محدد، لتحكم على الطريقة قبل الدفع. النسخة الكاملة تفتح كل الأسئلة والاختبارات والأقسام.'],
  'en': ['Yes, the app is free to download and try. The free version has a sample from every section and a short 10-question test; the full version opens the rest.',
         'The free version of {name} has a sample of the content across every section and a short timed 10-question test, so you can judge the method before paying. The full version opens all questions, tests and sections.'],
  'ur': ['جی ہاں، ایپ مفت ڈاؤن لوڈ اور آزمائش کے لیے ہے۔ مفت ورژن میں ہر حصے کا نمونہ اور 10 سوالوں کا مختصر ٹیسٹ ہے؛ مکمل ورژن باقی کھول دیتا ہے۔',
         '{name} کے مفت ورژن میں ہر حصے سے مواد کا نمونہ اور وقت کی حد کے ساتھ 10 سوالوں کا مختصر ٹیسٹ ہے، تاکہ ادائیگی سے پہلے طریقہ پرکھ سکیں۔ مکمل ورژن تمام سوالات، ٹیسٹ اور حصے کھول دیتا ہے۔'],
 },
}

# Baseline PMP 1.0.0 (from the review of 25 Dec 2026)
PMP = {
 'trial': {
  'ar': ['نعم، التطبيق مجاني للتحميل والتجربة. النسخة المجانية فيها درس كامل (إدارة النزاعات) و64 سؤالاً وامتحان مصغّر من 30 سؤالاً، وأدوات المشروع بحدود.',
         'النسخة المجانية من Baseline PMP:\n• درس كامل: إدارة النزاعات، ومعه 10 بطاقات.\n• 64 سؤالاً تدريبياً، وامتحان مصغّر من 30 سؤالاً.\n• أدوات المشروع بحدود: WBS حتى 8 بنود، وGantt حتى 6 أنشطة، والسجل حتى 5 بنود.\n• 3 نماذج.\nالنسخة الكاملة تفتح كل الدروس والأسئلة والامتحانات والأدوات والنماذج دون حدود.'],
  'en': ['Yes, the app is free to download and try. The free version has one full lesson (conflict management), 64 questions, a 30-question mini exam and the project tools with limits.',
         'The free version of Baseline PMP:\n• One full lesson: Conflict management, with 10 flashcards.\n• 64 practice questions and a 30-question mini exam.\n• Project tools with limits: WBS up to 8 items, Gantt up to 6 activities, the log up to 5 items.\n• 3 templates.\nThe full version opens every lesson, question, exam, tool and template without limits.'],
  'fr': ['Oui, l’appli est gratuite à télécharger et à essayer. La version gratuite contient une leçon complète (gestion des conflits), 64 questions, un mini-examen de 30 questions et les outils projet avec limites.',
         'La version gratuite de Baseline PMP :\n• Une leçon complète : gestion des conflits, avec 10 cartes.\n• 64 questions d’entraînement et un mini-examen de 30 questions.\n• Outils projet limités : WBS jusqu’à 8 éléments, Gantt jusqu’à 6 activités, registre jusqu’à 5 éléments.\n• 3 modèles.\nLa version complète ouvre toutes les leçons, questions, examens, outils et modèles sans limite.'],
  'es': ['Sí, la app es gratis para descargar y probar. La versión gratuita tiene una lección completa (gestión de conflictos), 64 preguntas, un miniexamen de 30 preguntas y las herramientas del proyecto con límites.',
         'La versión gratuita de Baseline PMP:\n• Una lección completa: gestión de conflictos, con 10 tarjetas.\n• 64 preguntas de práctica y un miniexamen de 30 preguntas.\n• Herramientas del proyecto con límites: WBS hasta 8 elementos, Gantt hasta 6 actividades, registro hasta 5 elementos.\n• 3 plantillas.\nLa versión completa abre todas las lecciones, preguntas, exámenes, herramientas y plantillas sin límites.'],
  'tr': ['Evet, uygulama ücretsiz indirilip denenebilir. Ücretsiz sürümde tam bir ders (çatışma yönetimi), 64 soru, 30 soruluk mini sınav ve sınırlı proje araçları var.',
         'Baseline PMP ücretsiz sürümü:\n• Tam bir ders: Çatışma yönetimi, 10 kartla birlikte.\n• 64 alıştırma sorusu ve 30 soruluk mini sınav.\n• Sınırlı proje araçları: WBS en fazla 8 öğe, Gantt en fazla 6 etkinlik, kayıt en fazla 5 öğe.\n• 3 şablon.\nTam sürüm tüm dersleri, soruları, sınavları, araçları ve şablonları sınırsız açar.'],
  'de': ['Ja, die App ist kostenlos zum Herunterladen und Testen. Die Gratisversion enthält eine vollständige Lektion (Konfliktmanagement), 64 Fragen, eine Mini-Prüfung mit 30 Fragen und die Projektwerkzeuge mit Grenzen.',
         'Die Gratisversion von Baseline PMP:\n• Eine vollständige Lektion: Konfliktmanagement, mit 10 Karten.\n• 64 Übungsfragen und eine Mini-Prüfung mit 30 Fragen.\n• Projektwerkzeuge mit Grenzen: WBS bis 8 Einträge, Gantt bis 6 Aktivitäten, Register bis 5 Einträge.\n• 3 Vorlagen.\nDie Vollversion öffnet alle Lektionen, Fragen, Prüfungen, Werkzeuge und Vorlagen ohne Grenzen.'],
 },
 'activate': {
  'ar': ['طريقتان: ادفع أونلاين من صفحة «الشراء والتفعيل» فيصلك كود التفعيل على بريدك تلقائياً، أو اطلب على واتساب ونرسل لك الكود بعد تأكيد الدفع. اكتب الكود في التطبيق واضغط «تفعيل».',
         'التفعيل في Baseline PMP:\n1. الدفع أونلاين: من صفحة «الشراء والتفعيل» ادفع، فيصلك على بريدك تلقائياً كود يبدأ بـ PMP-.\n2. أو عبر واتساب: أرسل طلبك (يُضاف رقم جهازك للرسالة)، وبعد تأكيد الدفع نرسل لك كوداً يبدأ بـ TS-.\n3. اكتب الكود في «الشراء والتفعيل» واضغط «تفعيل». يحتاج ذلك إنترنت مرة واحدة، ثم يعمل التطبيق دون إنترنت.\nويمكن أيضاً التفعيل بملف ترخيص ‎.baseline نرسله لك. الكود الواحد يفعّل هاتف Android واحداً وكمبيوتر Windows واحداً.'],
  'en': ['Two ways: pay online on the «Purchase & activation» page and your activation code arrives by email automatically, or order on WhatsApp and we send the code once payment is confirmed. Enter the code in the app and tap «Activate».',
         'Activating Baseline PMP:\n1. Online: pay on the «Purchase & activation» page and a code starting with PMP- reaches your email automatically.\n2. Or on WhatsApp: send your order (your device ID is added to the message); once payment is confirmed we send a code starting with TS-.\n3. Enter the code on «Purchase & activation» and tap «Activate». This needs the internet once; after that the app works offline.\nYou can also activate with a .baseline license file we send you. One code activates one Android phone and one Windows computer.'],
  'fr': ['Deux façons : payez en ligne sur la page « Achat et activation » et le code arrive automatiquement par e-mail, ou commandez sur WhatsApp et nous envoyons le code après confirmation du paiement. Saisissez le code dans l’appli et touchez « Activer ».',
         'Activer Baseline PMP :\n1. En ligne : payez sur la page « Achat et activation » ; un code commençant par PMP- arrive automatiquement par e-mail.\n2. Ou sur WhatsApp : envoyez votre commande (l’identifiant de l’appareil est ajouté) ; après confirmation du paiement nous envoyons un code commençant par TS-.\n3. Saisissez le code dans « Achat et activation » et touchez « Activer ». Internet est nécessaire une fois, puis l’appli fonctionne hors ligne.\nActivation possible aussi par un fichier de licence .baseline. Un code active un téléphone Android et un ordinateur Windows.'],
  'es': ['Dos formas: paga en línea en la página «Compra y activación» y el código llega solo a tu correo, o pide por WhatsApp y te enviamos el código al confirmar el pago. Escribe el código en la app y toca «Activar».',
         'Activar Baseline PMP:\n1. En línea: paga en la página «Compra y activación» y te llega al correo un código que empieza por PMP-.\n2. O por WhatsApp: envía tu pedido (se añade el ID del dispositivo); al confirmar el pago te enviamos un código que empieza por TS-.\n3. Escribe el código en «Compra y activación» y toca «Activar». Necesita internet una vez; después la app funciona sin conexión.\nTambién puedes activar con un archivo de licencia .baseline que te enviamos. Un código activa un teléfono Android y un ordenador Windows.'],
  'tr': ['İki yol: «Satın alma ve etkinleştirme» sayfasından çevrim içi ödeyin, kod e-postanıza otomatik gelsin; ya da WhatsApp’tan sipariş verin, ödeme onaylanınca kodu gönderelim. Kodu uygulamaya yazıp «Etkinleştir»e dokunun.',
         'Baseline PMP etkinleştirme:\n1. Çevrim içi: «Satın alma ve etkinleştirme» sayfasından ödeyin; PMP- ile başlayan kod e-postanıza otomatik gelir.\n2. Ya da WhatsApp: siparişinizi gönderin (cihaz kimliği mesaja eklenir); ödeme onaylanınca TS- ile başlayan kodu göndeririz.\n3. Kodu «Satın alma ve etkinleştirme»ye yazıp «Etkinleştir»e dokunun. Bir kez internet gerekir, sonra uygulama çevrim dışı çalışır.\nGönderdiğimiz .baseline lisans dosyasıyla da etkinleştirebilirsiniz. Bir kod bir Android telefon ve bir Windows bilgisayarı etkinleştirir.'],
  'de': ['Zwei Wege: Online auf der Seite «Kauf und Aktivierung» bezahlen, der Code kommt automatisch per E-Mail; oder über WhatsApp bestellen, wir senden den Code nach Zahlungsbestätigung. Code in der App eingeben und «Aktivieren» tippen.',
         'Baseline PMP aktivieren:\n1. Online: auf der Seite «Kauf und Aktivierung» bezahlen; ein Code mit PMP- kommt automatisch per E-Mail.\n2. Oder über WhatsApp: Bestellung senden (die Geräte-ID wird angefügt); nach Zahlungsbestätigung senden wir einen Code mit TS-.\n3. Code unter «Kauf und Aktivierung» eingeben und «Aktivieren» tippen. Einmal Internet nötig, danach läuft die App offline.\nAuch eine .baseline-Lizenzdatei von uns ist möglich. Ein Code aktiviert ein Android-Handy und einen Windows-Computer.'],
 },
 'transfer_note': {
  'ar': '\nملاحظة: تقدمك في الدراسة محفوظ على الجهاز ولا يُنقل معه. ويمكنك تصدير مشاريعك من «مشاريعي» واستيرادها على الجهاز الجديد.',
  'en': '\nNote: your study progress is saved on the device and does not move with the license. You can export your projects from «My projects» and import them on the new device.',
  'fr': '\nÀ noter : votre progression d’étude reste sur l’appareil et ne suit pas la licence. Vous pouvez exporter vos projets depuis « Mes projets » et les importer sur le nouvel appareil.',
  'es': '\nNota: tu progreso de estudio se guarda en el dispositivo y no se traslada con la licencia. Puedes exportar tus proyectos desde «Mis proyectos» e importarlos en el nuevo.',
  'tr': '\nNot: çalışma ilerlemeniz cihazda kalır ve lisansla taşınmaz. Projelerinizi «Projelerim»den dışa aktarıp yeni cihazda içe aktarabilirsiniz.',
  'de': '\nHinweis: Ihr Lernfortschritt bleibt auf dem Gerät und zieht nicht mit der Lizenz um. Ihre Projekte können Sie unter «Meine Projekte» exportieren und auf dem neuen Gerät importieren.',
 },
 'g8': {
  'ar': 'افتح نموذجاً من النماذج العشرة: ميثاق المشروع، سجل المخاطر، سجل أصحاب المصلحة، الدروس المستفادة، التقرير الأسبوعي، مصفوفة RACI، طلب التغيير، خطة التواصل، محضر الاجتماع، تقرير الإغلاق. املأ الحقول أو أضف صفوفاً، وتُحفظ مدخلاتك على هذا الجهاز. اطبعه أو احفظه PDF أو صدّره CSV أو انسخه إلى وثائقك.',
  'en': 'Open one of the 10 templates: project charter, risk register, stakeholder register, lessons learned, weekly report, RACI matrix, change request, communication plan, meeting minutes, closure report. Fill in the fields or add rows; your entries are saved on this device. Print it, save it as PDF, export CSV or copy it into your documents.',
  'fr': 'Ouvrez l’un des 10 modèles : charte du projet, registre des risques, registre des parties prenantes, retours d’expérience, rapport hebdomadaire, matrice RACI, demande de changement, plan de communication, compte rendu de réunion, rapport de clôture. Remplissez les champs ou ajoutez des lignes ; vos saisies restent sur cet appareil. Imprimez, enregistrez en PDF, exportez en CSV ou copiez dans vos documents.',
  'es': 'Abre una de las 10 plantillas: acta de constitución, registro de riesgos, registro de interesados, lecciones aprendidas, informe semanal, matriz RACI, solicitud de cambio, plan de comunicaciones, acta de reunión, informe de cierre. Rellena los campos o añade filas; lo que escribas se guarda en este dispositivo. Imprímela, guárdala en PDF, expórtala a CSV o cópiala a tus documentos.',
  'tr': '10 şablondan birini açın: proje başlatma belgesi, risk kaydı, paydaş kaydı, öğrenilen dersler, haftalık rapor, RACI matrisi, değişiklik talebi, iletişim planı, toplantı tutanağı, kapanış raporu. Alanları doldurun veya satır ekleyin; girdileriniz bu cihazda kaydedilir. Yazdırın, PDF olarak kaydedin, CSV dışa aktarın veya belgelerinize kopyalayın.',
  'de': 'Öffnen Sie eine der 10 Vorlagen: Projektauftrag, Risikoregister, Stakeholder-Register, Lessons Learned, Wochenbericht, RACI-Matrix, Änderungsantrag, Kommunikationsplan, Besprechungsprotokoll, Abschlussbericht. Felder ausfüllen oder Zeilen hinzufügen; Ihre Eingaben bleiben auf diesem Gerät. Drucken, als PDF speichern, als CSV exportieren oder in Ihre Dokumente kopieren.',
 },
}
PMP['howlong'] = GENERAL['howlong']   # same paths: email right after online payment, or WhatsApp after confirmation

# phrases from the site that read wrong inside an app
SITE_WORDS = {'ar': [('في هذا الموقع', 'على موقعنا'), ('من هذا الموقع', 'من موقعنا')],
              'en': [('on this site', 'on our website'), ('this website', 'our website')]}


def apply(app, name, items, lang):
    """Lays the 1.0.0 answers over items[lang] (dict id -> [q, keywords, short, detailed])."""
    usd = PRICE_USD[app]
    fill = lambda s: s.replace('{name}', name).replace('{usd}', str(usd)).replace('{egp}', '{:,}'.format(usd * EGP_RATE))
    def put(k, pair):
        if k in items and pair:
            items[k][2], items[k][3] = fill(pair[0]), fill(pair[1])
    for k, by in COMMON.items():
        put(k, by.get(lang) or by.get('en'))
    special = PMP if app == 'baseline-pmp' else GENERAL
    for k in ('trial', 'activate', 'howlong'):
        put(k, special[k].get(lang) or special[k].get('en'))
    if app == 'baseline-pmp':
        if 'transfer' in items:
            items['transfer'][3] += PMP['transfer_note'].get(lang, PMP['transfer_note']['en'])
        if 'g8' in items and lang in PMP['g8']:
            items['g8'][2] = items['g8'][3] = PMP['g8'][lang]
    elif 'transfer' in items and lang == 'ar':   # the button's name is known for Baseline 1.0.0 only
        items['transfer'][3] = items['transfer'][3].replace('اختر «إزالة من هذا الجهاز»', 'أزل الترخيص من داخل التطبيق')
    for a, b in SITE_WORDS.get(lang, []):
        for v in items.values():
            v[2], v[3] = v[2].replace(a, b), v[3].replace(a, b)


# ---------------------------------------------------------------------------------------------------
# 1.3 (25 Dec 2026, evening): fixes sent from the Baseline PMP chat (Assistant-edits-for-Baseline_AR.txt)
# and the Benchmark GISP chat (two exact button names). Owner's word in the GISP chat: keep the Egypt payment
# and online activation answers as they are there.

PMP_PAGE = {   # «الشراء والتفعيل» is not a page in Baseline 1.0.0: the menu calls it this
 'ar': ('«الشراء والتفعيل»', '«الدعم والشراء»'), 'en': ('«Purchase & activation»', '«Support & purchase»'),
 'fr': ('« Achat et activation »', '« Support et achat »'), 'es': ('«Compra y activación»', '«Soporte y compra»'),
 'tr': ('«Satın alma ve etkinleştirme»', '«Destek ve satın alma»'), 'de': ('«Kauf und Aktivierung»', '«Support & Kauf»')}
PMP_PAGE_PLAY = {'ar': '«الدعم والتفعيل»', 'en': '«Support & activation»', 'fr': '« Assistance et activation »',
                 'es': '«Soporte y activación»', 'tr': '«Destek ve etkinleştirme»', 'de': '«Support & Aktivierung»'}

# The site's support answer now names the support page in general words (site 26 Dec 2026). Turn it back into the
# old wording first, so each app's own page name below still replaces it.
SITE_SUPPORT_NOW = {'ar': 'صفحة الدعم والشكاوى داخل كل تطبيق ترفق', 'en': 'The support page inside each app attaches',
 'ur': 'ہر ایپ کا سپورٹ صفحہ ورژن اور حالت خود منسلک کرتا ہے۔', 'tr': 'Her uygulamanın destek sayfası sürüm ve durumu otomatik ekler',
 'fr': 'La page d’assistance de chaque appli joint', 'de': 'Die Support-Seite jeder App fügt', 'es': 'La página de soporte de cada app adjunta'}
def _support_back(text, lang, old):
    now = SITE_SUPPORT_NOW.get(lang)
    return text.replace(now, old) if now and old else text

PMP_HELPDESK = {   # the support answer's button name -> the menu page in 1.0.0
 'ar': ('زر «بلاغ للدعم» داخل التطبيق يرفق', 'صفحة «الشكاوى والدعم الفني» داخل التطبيق ترفق'),
 'en': ('In-app "Report a problem" attaches', 'The in-app «Help desk» page attaches'),
 'fr': ('« Signaler un problème » dans l’appli joint', 'La page « Assistance et réclamations » de l’appli joint'),
 'es': ('«Informar un problema» en la app adjunta', 'La página «Soporte y reclamaciones» de la app adjunta'),
 'tr': ('Uygulamadaki "Sorun bildir" sürüm ve durumu otomatik ekler', 'Uygulamadaki «Destek ve şikâyetler» sayfası sürüm ve durumu otomatik ekler'),
 'de': ('„Problem melden“ in der App fügt', 'Die Seite «Hilfe und Beschwerden» in der App fügt')}
PMP_LOCK = {   # study guide (g2): four free lessons are partly open now
 'ar': ('علامة القفل تعني أن الدرس متاح في النسخة الكاملة.', 'الدروس المقفلة تعرض معاينة: أول نقطة وعدد ما فيها. وفي النسخة المجانية أربعة دروس مفتوح منها جزء، وباقيها في النسخة الكاملة.'),
 'en': ('A lock means the lesson is in the full version.', 'Locked lessons show a preview: the first point and how much they contain. In the free version four lessons are partly open, and the rest is in the full version.'),
 'fr': ('Un cadenas signifie que la leçon fait partie de la version complète.', 'Les leçons verrouillées montrent un aperçu : le premier point et leur contenu. Dans la version gratuite, quatre leçons sont en partie ouvertes ; le reste est dans la version complète.'),
 'es': ('Un candado indica que la lección está en la versión completa.', 'Las lecciones bloqueadas muestran una vista previa: el primer punto y cuánto contienen. En la versión gratuita hay cuatro lecciones abiertas en parte; el resto está en la versión completa.'),
 'tr': ('Kilit, dersin tam sürümde olduğunu gösterir.', 'Kilitli dersler bir önizleme gösterir: ilk nokta ve içerdikleri. Ücretsiz sürümde dört dersin bir kısmı açıktır; gerisi tam sürümdedir.'),
 'de': ('Ein Schloss bedeutet, dass die Lektion zur Vollversion gehört.', 'Gesperrte Lektionen zeigen eine Vorschau: den ersten Punkt und ihren Umfang. In der Gratisversion sind vier Lektionen teilweise offen, der Rest ist in der Vollversion.')}

PMP13 = {
 'trial': {
  'ar': ['نعم، التطبيق مجاني للتحميل والتجربة. النسخة المجانية فيها أجزاء من 4 دروس من الأقسام الثلاثة، و82 سؤالاً، و20 بطاقة، وامتحان مصغّر من 30 سؤالاً، وأدوات المشاريع بحدود. ويبقى تقدمك كما هو عند الانتقال إلى النسخة الكاملة.',
         'النسخة المجانية من Baseline PMP:\n• أجزاء من 4 دروس من الأقسام الثلاثة: إدارة النزاعات، والتسليم القائم على القيمة، وتخطيط الجدول الزمني، وتخطيط المخاطر. في كل درس نقطتان من 4 مع الملخص المرئي، و5 بطاقات، و12 سؤالاً.\n• الإجمالي 82 سؤالاً و20 بطاقة، ودراسة حالة كاملة، وامتحان مصغّر من 30 سؤالاً في 40 دقيقة.\n• أدوات المشاريع الأربع بحدود: WBS حتى 8 بنود، وGantt حتى 6 أنشطة، والسجل حتى 5 بنود. والطباعة وPDF وCSV في النسخة الكاملة.\n• 3 نماذج للتعبئة: الميثاق، وسجل المخاطر، والتقرير الأسبوعي.\n• مفتوح بالكامل: القاموس (254 مصطلحاً)، ومساعد الذكاء الاصطناعي، والمصادر، و«عن PMI».\nوعلى الرئيسية قائمة «جرّب التطبيق في 10 دقائق». ويبقى تقدمك كما هو عند الانتقال إلى النسخة الكاملة.'],
  'en': ['Yes, the app is free to download and try. The free version has parts of 4 lessons across the three domains, 82 questions, 20 flashcards, a 30-question mini exam and the project tools with limits. Your progress stays when you upgrade to the full version.',
         'The free version of Baseline PMP:\n• Parts of 4 lessons across the three domains: Conflict management, Value-based delivery, Schedule planning and Risk planning. Each has 2 of its 4 points with the visual summary, 5 flashcards and 12 questions.\n• In total 82 questions and 20 flashcards, a full case study and a 30-question mini exam in 40 minutes.\n• The four project tools with limits: WBS up to 8 items, Gantt up to 6 activities, the log up to 5 items. Printing, PDF and CSV are in the full version.\n• 3 templates to fill in: charter, risk register and weekly report.\n• Fully open: the glossary (254 terms), the AI assistant, resources and «About PMI».\nThe home page has a «Try the app in 10 minutes» list. Your progress stays when you upgrade to the full version.'],
  'fr': ['Oui, l’appli est gratuite à télécharger et à essayer. La version gratuite contient une partie de 4 leçons des trois domaines, 82 questions, 20 fiches, un mini-examen de 30 questions et les outils de projet avec des limites. Votre progression est conservée lors du passage à la version complète.',
         'La version gratuite de Baseline PMP :\n• Une partie de 4 leçons des trois domaines : gestion des conflits, livraison axée sur la valeur, planification de l’échéancier et planification des risques. Chacune offre 2 de ses 4 points avec le résumé visuel, 5 fiches et 12 questions.\n• Au total 82 questions et 20 fiches, une étude de cas complète et un mini-examen de 30 questions en 40 minutes.\n• Les quatre outils de projet avec limites : WBS jusqu’à 8 éléments, Gantt jusqu’à 6 activités, registre jusqu’à 5 éléments. Impression, PDF et CSV dans la version complète.\n• 3 modèles à remplir : charte, registre des risques et rapport hebdomadaire.\n• Entièrement ouverts : le glossaire (254 termes), l’assistant IA, les ressources et « Le PMI et le PMP ».\nL’accueil propose une liste « Essayez l’appli en 10 minutes ». Votre progression est conservée lors du passage à la version complète.'],
  'es': ['Sí, la app es gratis para descargar y probar. La versión gratuita incluye parte de 4 lecciones de los tres dominios, 82 preguntas, 20 tarjetas, un miniexamen de 30 preguntas y las herramientas de proyecto con límites. Tu progreso se mantiene al pasar a la versión completa.',
         'La versión gratuita de Baseline PMP:\n• Parte de 4 lecciones de los tres dominios: gestión de conflictos, entrega basada en valor, planificación del cronograma y planificación de riesgos. Cada una trae 2 de sus 4 puntos con el resumen visual, 5 tarjetas y 12 preguntas.\n• En total 82 preguntas y 20 tarjetas, un caso de estudio completo y un miniexamen de 30 preguntas en 40 minutos.\n• Las cuatro herramientas de proyecto con límites: WBS hasta 8 elementos, Gantt hasta 6 actividades, registro hasta 5 elementos. Imprimir, PDF y CSV en la versión completa.\n• 3 plantillas para rellenar: acta, registro de riesgos e informe semanal.\n• Abiertos por completo: el glosario (254 términos), el asistente de IA, los recursos y «Sobre PMI y PMP».\nLa pantalla de inicio tiene la lista «Prueba la app en 10 minutos». Tu progreso se mantiene al pasar a la versión completa.'],
  'tr': ['Evet, uygulamayı ücretsiz indirip deneyebilirsiniz. Ücretsiz sürümde üç alandan 4 dersin bir bölümü, 82 soru, 20 kart, 30 soruluk bir mini sınav ve sınırlı proje araçları var. Tam sürüme geçtiğinizde ilerlemeniz korunur.',
         'Baseline PMP ücretsiz sürümü:\n• Üç alandan 4 dersin bir bölümü: çatışma yönetimi, değer odaklı teslimat, takvim planlama ve risk planlama. Her birinde 4 noktadan 2’si görsel özetle, 5 kart ve 12 soru.\n• Toplam 82 soru ve 20 kart, tam bir vaka çalışması ve 40 dakikada 30 soruluk mini sınav.\n• Dört proje aracı sınırlı: WBS en fazla 8 öğe, Gantt en fazla 6 etkinlik, kayıt en fazla 5 öğe. Yazdırma, PDF ve CSV tam sürümde.\n• Doldurulacak 3 şablon: başlatma belgesi, risk kaydı ve haftalık rapor.\n• Tamamen açık: sözlük (254 terim), yapay zekâ asistanı, kaynaklar ve «PMI ve PMP hakkında».\nAna sayfada «Uygulamayı 10 dakikada deneyin» listesi var. Tam sürüme geçtiğinizde ilerlemeniz korunur.'],
  'de': ['Ja, die App ist kostenlos zum Herunterladen und Ausprobieren. Die Gratisversion enthält Teile von 4 Lektionen aus allen drei Bereichen, 82 Fragen, 20 Lernkarten, eine Mini-Prüfung mit 30 Fragen und die Projektwerkzeuge mit Grenzen. Ihr Fortschritt bleibt beim Wechsel zur Vollversion erhalten.',
         'Die Gratisversion von Baseline PMP:\n• Teile von 4 Lektionen aus allen drei Bereichen: Konfliktmanagement, wertorientierte Lieferung, Terminplanung und Risikoplanung. Jede mit 2 ihrer 4 Punkte samt visueller Zusammenfassung, 5 Karten und 12 Fragen.\n• Insgesamt 82 Fragen und 20 Karten, eine vollständige Fallstudie und eine Mini-Prüfung mit 30 Fragen in 40 Minuten.\n• Die vier Projektwerkzeuge mit Grenzen: WBS bis 8 Einträge, Gantt bis 6 Aktivitäten, Register bis 5 Einträge. Drucken, PDF und CSV in der Vollversion.\n• 3 Vorlagen zum Ausfüllen: Projektauftrag, Risikoregister und Wochenbericht.\n• Ganz offen: das Glossar (254 Begriffe), der KI-Assistent, die Ressourcen und «Über PMI».\nAuf der Startseite steht die Liste «Die App in 10 Minuten ausprobieren». Ihr Fortschritt bleibt beim Wechsel zur Vollversion erhalten.'],
 },
 # online payment (Polar) shows in the app only once its link is set: for now WhatsApp or email, then a TS- code
 'activate': {
  'ar': ['اطلب من صفحة «الدعم والشراء» عبر واتساب أو البريد، وبعد تأكيد الدفع نرسل لك كوداً يبدأ بـ TS-. اكتبه في الصفحة نفسها واضغط «تفعيل» (يحتاج إنترنت مرة واحدة).',
         'التفعيل في Baseline PMP:\n1. من صفحة «الدعم والشراء» أرسل طلبك عبر واتساب أو البريد (يُضاف رقم جهازك للرسالة).\n2. بعد تأكيد الدفع نرسل لك كوداً يبدأ بـ TS-.\n3. اكتب الكود في الصفحة نفسها واضغط «تفعيل». يحتاج ذلك إنترنت مرة واحدة، ثم يعمل التطبيق دون إنترنت.\nويمكن أيضاً التفعيل بملف ترخيص ‎.baseline نرسله لك. الكود الواحد يفعّل هاتف Android واحداً وكمبيوتر Windows واحداً.'],
  'en': ['Order from the «Support & purchase» page by WhatsApp or email; once payment is confirmed we send a code starting with TS-. Enter it on the same page and tap «Activate» (needs the internet once).',
         'Activating Baseline PMP:\n1. On the «Support & purchase» page, send your order by WhatsApp or email (your device ID is added to the message).\n2. Once payment is confirmed we send a code starting with TS-.\n3. Enter the code on the same page and tap «Activate». This needs the internet once; after that the app works offline.\nYou can also activate with a .baseline license file we send you. One code activates one Android phone and one Windows computer.'],
  'fr': ['Commandez depuis la page « Support et achat » par WhatsApp ou e-mail ; après confirmation du paiement nous envoyons un code commençant par TS-. Saisissez-le sur la même page et touchez « Activer » (Internet une fois).',
         'Activer Baseline PMP :\n1. Sur la page « Support et achat », envoyez votre commande par WhatsApp ou e-mail (l’identifiant de l’appareil est ajouté).\n2. Après confirmation du paiement nous envoyons un code commençant par TS-.\n3. Saisissez le code sur la même page et touchez « Activer ». Internet est nécessaire une fois, puis l’appli fonctionne hors ligne.\nActivation possible aussi par un fichier de licence .baseline. Un code active un téléphone Android et un ordinateur Windows.'],
  'es': ['Pide desde la página «Soporte y compra» por WhatsApp o correo; al confirmar el pago te enviamos un código que empieza por TS-. Escríbelo en la misma página y toca «Activar» (necesita internet una vez).',
         'Activar Baseline PMP:\n1. En la página «Soporte y compra», envía tu pedido por WhatsApp o correo (se añade el ID del dispositivo).\n2. Al confirmar el pago te enviamos un código que empieza por TS-.\n3. Escribe el código en la misma página y toca «Activar». Necesita internet una vez; después la app funciona sin conexión.\nTambién puedes activar con un archivo de licencia .baseline que te enviamos. Un código activa un teléfono Android y un ordenador Windows.'],
  'tr': ['«Destek ve satın alma» sayfasından WhatsApp veya e-postayla sipariş verin; ödeme onaylanınca TS- ile başlayan bir kod göndeririz. Kodu aynı sayfaya yazıp «Etkinleştir»e dokunun (bir kez internet gerekir).',
         'Baseline PMP etkinleştirme:\n1. «Destek ve satın alma» sayfasından siparişinizi WhatsApp veya e-postayla gönderin (cihaz kimliği mesaja eklenir).\n2. Ödeme onaylanınca TS- ile başlayan bir kod göndeririz.\n3. Kodu aynı sayfaya yazıp «Etkinleştir»e dokunun. Bir kez internet gerekir, sonra uygulama çevrim dışı çalışır.\nGönderdiğimiz .baseline lisans dosyasıyla da etkinleştirebilirsiniz. Bir kod bir Android telefon ve bir Windows bilgisayarı etkinleştirir.'],
  'de': ['Bestellen Sie auf der Seite «Support & Kauf» per WhatsApp oder E-Mail; nach Zahlungsbestätigung senden wir einen Code mit TS-. Geben Sie ihn auf derselben Seite ein und tippen Sie auf «Aktivieren» (einmal Internet nötig).',
         'Baseline PMP aktivieren:\n1. Auf der Seite «Support & Kauf» die Bestellung per WhatsApp oder E-Mail senden (die Geräte-ID wird angefügt).\n2. Nach Zahlungsbestätigung senden wir einen Code mit TS-.\n3. Code auf derselben Seite eingeben und «Aktivieren» tippen. Einmal Internet nötig, danach läuft die App offline.\nAuch eine .baseline-Lizenzdatei von uns ist möglich. Ein Code aktiviert ein Android-Handy und einen Windows-Computer.'],
 },
 'howlong': {
  'ar': ['نرسل لك الكود في المحادثة نفسها بعد تأكيد الدفع. الدعم متاح يومياً من 10 صباحاً حتى 10 مساءً بتوقيت مكة، والرد عادة خلال 24 ساعة.',
         'متى يصل كود التفعيل؟\nبعد أن ترسل طلبك عبر واتساب أو البريد ويتأكد الدفع، نرسل لك الكود في المحادثة نفسها. الدعم متاح يومياً من 10 صباحاً حتى 10 مساءً بتوقيت مكة، والرد عادة خلال 24 ساعة.\nإذا لم يعمل التفعيل فراسلنا في المحادثة نفسها، وإذا لم نستطع تشغيل التطبيق على جهازك تسترد المبلغ كاملاً خلال 7 أيام.'],
  'en': ['We send the code in the same chat once payment is confirmed. Support is available daily, 10:00–22:00 Makkah time, usually replying within 24 hours.',
         'When does the activation code arrive?\nAfter you send your order by WhatsApp or email and the payment is confirmed, we send the code in the same chat. Support is available daily, 10:00–22:00 Makkah time, usually replying within 24 hours.\nIf activation doesn’t work, message us in the same chat; if we can’t get the app working on your device, you get a full refund within 7 days.'],
  'fr': ['Nous envoyons le code dans la même conversation après confirmation du paiement. Support tous les jours de 10 h à 22 h (heure de La Mecque), réponse généralement sous 24 h.',
         'Quand arrive le code d’activation ?\nAprès l’envoi de votre commande par WhatsApp ou e-mail et la confirmation du paiement, nous envoyons le code dans la même conversation. Support tous les jours de 10 h à 22 h (heure de La Mecque), réponse généralement sous 24 h.\nSi l’activation échoue, écrivez-nous dans la même conversation ; si l’appli ne peut pas fonctionner sur votre appareil, vous êtes remboursé intégralement sous 7 jours.'],
  'es': ['Te enviamos el código en el mismo chat al confirmar el pago. Soporte todos los días de 10:00 a 22:00 (hora de La Meca), normalmente en menos de 24 horas.',
         '¿Cuándo llega el código de activación?\nTras enviar tu pedido por WhatsApp o correo y confirmarse el pago, te enviamos el código en el mismo chat. Soporte todos los días de 10:00 a 22:00 (hora de La Meca), normalmente en menos de 24 horas.\nSi la activación falla, escríbenos en el mismo chat; si no logramos que la app funcione en tu dispositivo, te devolvemos todo el importe en 7 días.'],
  'tr': ['Ödeme onaylanınca kodu aynı sohbette göndeririz. Destek her gün 10:00–22:00 (Mekke saati), genellikle 24 saat içinde yanıt.',
         'Etkinleştirme kodu ne zaman gelir?\nSiparişinizi WhatsApp veya e-postayla gönderip ödeme onaylanınca kodu aynı sohbette göndeririz. Destek her gün 10:00–22:00 (Mekke saati), genellikle 24 saat içinde yanıt.\nEtkinleştirme çalışmazsa aynı sohbetten yazın; uygulamayı cihazınızda çalıştıramazsak 7 gün içinde tam iade alırsınız.'],
  'de': ['Wir senden den Code nach Zahlungsbestätigung im selben Chat. Support täglich 10–22 Uhr (Mekka-Zeit), meist Antwort innerhalb von 24 Stunden.',
         'Wann kommt der Aktivierungscode?\nNachdem Sie per WhatsApp oder E-Mail bestellt haben und die Zahlung bestätigt ist, senden wir den Code im selben Chat. Support täglich 10–22 Uhr (Mekka-Zeit), meist Antwort innerhalb von 24 Stunden.\nKlappt die Aktivierung nicht, schreiben Sie im selben Chat; läuft die App auf Ihrem Gerät nicht, erhalten Sie innerhalb von 7 Tagen den vollen Betrag zurück.'],
 },
 'transfer': {
  'ar': ['يمكنك نقله بنفسك: في الجهاز القديم اضغط «إزالة من هذا الجهاز» ثم اضغط مرة ثانية للتأكيد، وبعدها فعّل على الجهاز الجديد بنفس الكود. النقل مجاني حتى مرتين في السنة.',
         'نقل الترخيص إلى جهاز جديد:\n1. في الجهاز القديم اضغط «إزالة من هذا الجهاز»، ثم اضغط مرة ثانية للتأكيد (التطبيق يطلب ضغطتين حتى لا تتم الإزالة بالخطأ).\n2. على الجهاز الجديد فعّل بنفس الكود.\nالنقل مجاني حتى مرتين في السنة، ويستبدل جهازاً بجهاز من النوع نفسه، وليس نسخة إضافية. إذا ضاع الجهاز القديم أو تعطّل، راسلنا برقم الجهاز الجديد ونساعدك.'],
  'en': ['You can move it yourself: on the old device tap «Remove from this device», then tap again to confirm, and activate the new device with the same code. Moving is free up to twice a year.',
         'Moving your license to a new device:\n1. On the old device tap «Remove from this device», then tap again to confirm (the app asks twice so it isn’t removed by mistake).\n2. On the new device, activate with the same code.\nMoving is free up to twice a year. It replaces one device with another of the same type and is not an extra copy. If the old device is lost or broken, message us with the new device ID and we will help.'],
  'fr': ['Vous pouvez la transférer vous-même : sur l’ancien appareil touchez « Retirer de cet appareil », puis touchez à nouveau pour confirmer, et activez le nouveau avec le même code. Gratuit jusqu’à deux fois par an.',
         'Transférer la licence vers un nouvel appareil :\n1. Sur l’ancien appareil, touchez « Retirer de cet appareil », puis touchez à nouveau pour confirmer (l’appli demande deux fois pour éviter une erreur).\n2. Sur le nouvel appareil, activez avec le même code.\nLe transfert est gratuit jusqu’à deux fois par an. Il remplace un appareil par un autre du même type et n’est pas une copie de plus. Si l’ancien appareil est perdu ou en panne, écrivez-nous avec l’identifiant du nouvel appareil.'],
  'es': ['Puedes trasladarla tú mismo: en el dispositivo antiguo toca «Quitar de este dispositivo» y vuelve a tocar para confirmar; después activa el nuevo con el mismo código. Es gratis hasta dos veces al año.',
         'Trasladar la licencia a un dispositivo nuevo:\n1. En el dispositivo antiguo toca «Quitar de este dispositivo» y vuelve a tocar para confirmar (la app lo pide dos veces para evitar errores).\n2. En el nuevo, activa con el mismo código.\nEl traslado es gratis hasta dos veces al año. Sustituye un dispositivo por otro del mismo tipo y no es una copia adicional. Si perdiste el antiguo o se averió, escríbenos con el ID del nuevo dispositivo.'],
  'tr': ['Kendiniz taşıyabilirsiniz: eski cihazda «Bu cihazdan kaldır»a dokunun, onaylamak için bir kez daha dokunun, sonra yeni cihazı aynı kodla etkinleştirin. Yılda iki kereye kadar ücretsizdir.',
         'Lisansı yeni cihaza taşıma:\n1. Eski cihazda «Bu cihazdan kaldır»a dokunun, onaylamak için bir kez daha dokunun (uygulama yanlışlıkla kaldırılmasın diye iki kez sorar).\n2. Yeni cihazda aynı kodla etkinleştirin.\nTaşıma yılda iki kereye kadar ücretsizdir. Bir cihazın yerine aynı türden başka bir cihaz geçer, ek kopya değildir. Eski cihaz kaybolduysa veya bozulduysa yeni cihaz kimliğiyle bize yazın.'],
  'de': ['Sie können sie selbst umziehen: auf dem alten Gerät «Von diesem Gerät entfernen» tippen, zur Bestätigung erneut tippen, dann das neue Gerät mit demselben Code aktivieren. Bis zu zweimal im Jahr kostenlos.',
         'Lizenz auf ein neues Gerät umziehen:\n1. Auf dem alten Gerät «Von diesem Gerät entfernen» tippen, dann zur Bestätigung erneut tippen (die App fragt zweimal, damit nichts aus Versehen entfernt wird).\n2. Auf dem neuen Gerät mit demselben Code aktivieren.\nDer Umzug ist bis zu zweimal im Jahr kostenlos. Er ersetzt ein Gerät durch ein anderes desselben Typs und ist keine zusätzliche Kopie. Ist das alte Gerät verloren oder defekt, schreiben Sie uns mit der ID des neuen Geräts.'],
 },
}
# Google Play build: activation without any word about paying, ordering or WhatsApp
PMP_PLAY_ACTIVATE = {
 'ar': 'اكتب كود التفعيل في صفحة «الدعم والتفعيل» واضغط «تفعيل». يحتاج التفعيل إنترنت مرة واحدة، وبعده يعمل التطبيق دون إنترنت.',
 'en': 'Enter your activation code on the «Support & activation» page and tap «Activate». This needs the internet once; after that the app works offline.',
 'fr': 'Saisissez votre code d’activation sur la page « Assistance et activation » et touchez « Activer ». Internet est nécessaire une fois ; ensuite l’appli fonctionne hors ligne.',
 'es': 'Escribe tu código de activación en la página «Soporte y activación» y toca «Activar». Necesita internet una vez; después la app funciona sin conexión.',
 'tr': 'Etkinleştirme kodunuzu «Destek ve etkinleştirme» sayfasına yazıp «Etkinleştir»e dokunun. Bir kez internet gerekir; sonra uygulama çevrim dışı çalışır.',
 'de': 'Geben Sie Ihren Aktivierungscode auf der Seite «Support & Aktivierung» ein und tippen Sie auf «Aktivieren». Einmal Internet nötig, danach läuft die App offline.'}
GENERAL_PLAY_ACTIVATE = {
 'ar': 'اكتب كود التفعيل في صفحة التفعيل داخل التطبيق واضغط «{btn}». يحتاج التفعيل إنترنت مرة واحدة، وبعده يعمل التطبيق دون إنترنت.',
 'en': 'Enter your activation code on the app’s activation page and tap «{btn}». This needs the internet once; after that the app works offline.',
 'ur': 'ایپ کے ایکٹیویشن صفحے پر کوڈ لکھ کر «{btn}» دبائیں۔ ایک بار انٹرنیٹ چاہیے، پھر ایپ آف لائن چلتی ہے۔'}
GISP_BUTTONS = {   # Benchmark GISP 1.0.0 names, from its chat
 'ar': {'activate': ('«تفعيل»', '«فعّل بالكود»'),
        'transfer': [('أزل الترخيص من الجهاز القديم، ثم', 'على الجهاز القديم اضغط «إلغاء التفعيل على هذا الجهاز» من داخل التطبيق، ثم'),
                     ('اختر «إزالة من هذا الجهاز»', 'اضغط «إلغاء التفعيل على هذا الجهاز» من داخل التطبيق'),
                     ('أزل الترخيص من داخل التطبيق', 'اضغط «إلغاء التفعيل على هذا الجهاز» من داخل التطبيق')]},
 'en': {'activate': ('«Activate»', '«Activate with code»'),
        'transfer': [('remove the license from the old device, then', 'on the old device tap «Deactivate on this device» in the app, then'),
                     ('1. On the old device, remove the license from this device.', '1. On the old device, tap «Deactivate on this device» in the app.')]}}


def apply13(app, name, items, lang):
    """1.3 fixes, laid over apply(). Returns this language's Google Play answers {id: [short, detailed]}."""
    play = {}
    if app == 'baseline-pmp':
        for k in ('trial', 'activate', 'howlong', 'transfer'):
            pair = PMP13[k].get(lang) or PMP13[k]['en']
            if k in items:
                items[k][2], items[k][3] = pair[0], pair[1]
        if 'transfer' in items:
            items['transfer'][3] += PMP['transfer_note'].get(lang, PMP['transfer_note']['en'])
        old, new = PMP_PAGE.get(lang, PMP_PAGE['en'])
        a, b = PMP_HELPDESK.get(lang, ('', ''))
        if 'support' in items: items['support'][3] = _support_back(items['support'][3], lang, a)
        lo, ln = PMP_LOCK.get(lang, ('', ''))
        for v in items.values():
            for i in (2, 3):
                v[i] = v[i].replace(old, new)
                if a: v[i] = v[i].replace(a, b)
                if lo: v[i] = v[i].replace(lo, ln)
        t = PMP_PLAY_ACTIVATE.get(lang, PMP_PLAY_ACTIVATE['en'])
        play['activate'] = [t, t + '\n' + ('الكود الواحد يفعّل هاتف Android واحداً وكمبيوتر Windows واحداً.' if lang == 'ar' else 'One code activates one Android phone and one Windows computer.' if lang == 'en' else '')]
        play['howlong'] = play['activate']
    else:
        btn = {'ar': 'تفعيل', 'en': 'Activate', 'ur': 'ایکٹیویٹ'}.get(lang, 'Activate')
        if app == 'benchmark-gisp' and lang in GISP_BUTTONS:
            fix = GISP_BUTTONS[lang]
            for k in ('activate', 'howlong'):
                if k in items:
                    for i in (2, 3): items[k][i] = items[k][i].replace(*fix['activate'])
            if 'transfer' in items:
                for a, b in fix['transfer']:
                    for i in (2, 3): items['transfer'][i] = items['transfer'][i].replace(a, b)
            btn = fix['activate'][1].strip('«»')
        t = GENERAL_PLAY_ACTIVATE.get(lang, GENERAL_PLAY_ACTIVATE['en']).replace('{btn}', btn)
        play['activate'] = [t, t]
        play['howlong'] = [t, t]
    for k in play:
        play[k][1] = play[k][1].strip()
    return play


# ---------------------------------------------------------------------------------------------------
# Online payment (Polar): the in-app pay button shows only once its link (buyUrl) is set. One switch per app:
# False = answers name only ordering by WhatsApp or email and a TS- code; True = they also name paying in the app
# with the code by email. Benchmark GISP stays True: its owner said in the GISP chat (25 Dec) to leave that answer as it is.
POLAR_LIVE = {'baseline-pmp': False, 'waypoint107': False, 'benchmark-gisp': True}

PMP_POLAR_SENTENCE = {   # added to the activation answer once Polar is live in Baseline
 'ar': 'ويمكنك أيضاً الدفع أونلاين من الصفحة نفسها، فيصلك على بريدك تلقائياً كود يبدأ بـ PMP-.',
 'en': 'You can also pay online on the same page; a code starting with PMP- then reaches your email automatically.',
 'fr': 'Vous pouvez aussi payer en ligne sur la même page ; un code commençant par PMP- arrive alors automatiquement par e-mail.',
 'es': 'También puedes pagar en línea en la misma página; te llega al correo un código que empieza por PMP-.',
 'tr': 'Aynı sayfadan çevrim içi de ödeyebilirsiniz; PMP- ile başlayan kod e-postanıza otomatik gelir.',
 'de': 'Sie können auch auf derselben Seite online bezahlen; ein Code mit PMP- kommt dann automatisch per E-Mail.'}

# Waypoint 107 1.0.0 (from its chat, 25 Dec): page and button names, TS- codes, offline «ملف التفعيل» (.w107lic)
WP = {
 'activate': {
  'ar': ['اطلب من صفحة «الشراء والتفعيل» عبر واتساب أو البريد، وبعد تأكيد الدفع نرسل لك كوداً يبدأ بـ TS-. اكتب الكود في خانة «كود التفعيل» واضغط «فعّل».',
         'التفعيل في Waypoint 107:\n1. من صفحة «الشراء والتفعيل» أرسل طلب الشراء عبر واتساب أو البريد (يُضاف رقم جهازك للرسالة)، فنرسل لك وسائل الدفع المناسبة لبلدك.\n2. بعد تأكيد الدفع نرسل لك كوداً يبدأ بـ TS-.\n3. اكتب الكود في خانة «كود التفعيل» واضغط «فعّل». يحتاج التفعيل إنترنت مرة واحدة فقط، ثم يعمل التطبيق دون إنترنت.\nويمكن أيضاً التفعيل بـ«ملف التفعيل» دون إنترنت. الشراء الواحد يفعّل هاتف Android واحداً وكمبيوتر Windows واحداً.'],
  'en': ['Order from the «Purchase & activation» page by WhatsApp or email; once payment is confirmed we send a code starting with TS-. Type it in the «Activation code» box and tap «Activate».',
         'Activating Waypoint 107:\n1. On the «Purchase & activation» page, send your order by WhatsApp or email (your device ID is added) and we send the payment methods for your country.\n2. Once payment is confirmed we send a code starting with TS-.\n3. Type the code in the «Activation code» box and tap «Activate». Activation needs the internet once, then the app works offline.\nYou can also activate offline with an activation file. One purchase activates one Android phone and one Windows computer.'],
  'ur': ['«خریداری اور ایکٹیویشن» صفحے سے WhatsApp یا ای میل پر آرڈر کریں؛ ادائیگی کی تصدیق کے بعد ہم TS- سے شروع ہونے والا کوڈ بھیجیں گے۔ کوڈ «ایکٹیویشن کوڈ» کے خانے میں لکھ کر «ایکٹیویٹ کریں» دبائیں۔',
         'Waypoint 107 کو ایکٹیویٹ کرنا:\n1. «خریداری اور ایکٹیویشن» صفحے سے WhatsApp یا ای میل پر آرڈر بھیجیں (ڈیوائس ID شامل ہوتی ہے)، ہم آپ کے ملک کے ادائیگی کے طریقے بھیجیں گے۔\n2. ادائیگی کی تصدیق کے بعد ہم TS- سے شروع ہونے والا کوڈ بھیجیں گے۔\n3. کوڈ «ایکٹیویشن کوڈ» کے خانے میں لکھ کر «ایکٹیویٹ کریں» دبائیں۔ صرف ایک بار انٹرنیٹ چاہیے، پھر ایپ بغیر انٹرنیٹ چلتی ہے۔\nایکٹیویشن فائل سے بغیر انٹرنیٹ بھی ایکٹیویٹ کر سکتے ہیں۔ ایک خریداری ایک Android فون اور ایک Windows کمپیوٹر کے لیے ہے۔'],
 },
 'polar': {
  'ar': 'ويمكنك أيضاً الدفع من الصفحة نفسها، فيصلك كود التفعيل على بريدك.',
  'en': 'You can also pay on the same page and your activation code arrives by email.',
  'ur': 'اسی صفحے سے ادائیگی بھی کر سکتے ہیں، پھر ایکٹیویشن کوڈ ای میل پر آ جاتا ہے۔'},
 'howlong': {
  'ar': ['نرسل لك الكود في المحادثة نفسها بعد تأكيد الدفع. الدعم متاح يومياً من 10 صباحاً حتى 10 مساءً بتوقيت مكة، والرد عادة خلال 24 ساعة.',
         'متى يصل كود التفعيل؟\nبعد أن ترسل طلبك عبر واتساب أو البريد ويتأكد الدفع، نرسل لك الكود في المحادثة نفسها. الدعم متاح يومياً من 10 صباحاً حتى 10 مساءً بتوقيت مكة، والرد عادة خلال 24 ساعة.\nإذا لم يعمل التفعيل فراسلنا في المحادثة نفسها، وإذا لم نستطع تشغيل التطبيق على جهازك تسترد المبلغ كاملاً خلال 7 أيام.'],
  'en': ['We send the code in the same chat once payment is confirmed. Support is available daily, 10:00–22:00 Makkah time, usually replying within 24 hours.',
         'When does the activation code arrive?\nAfter you send your order by WhatsApp or email and the payment is confirmed, we send the code in the same chat. Support is available daily, 10:00–22:00 Makkah time, usually replying within 24 hours.\nIf activation doesn’t work, message us in the same chat; if we can’t get the app working on your device, you get a full refund within 7 days.'],
  'ur': ['ادائیگی کی تصدیق کے بعد ہم اسی چیٹ میں کوڈ بھیجتے ہیں۔ سپورٹ روزانہ صبح 10 سے رات 10 بجے (مکہ وقت)، عموماً 24 گھنٹے میں جواب۔',
         'ایکٹیویشن کوڈ کب آتا ہے؟\nWhatsApp یا ای میل پر آرڈر بھیجنے اور ادائیگی کی تصدیق کے بعد ہم اسی چیٹ میں کوڈ بھیجتے ہیں۔ سپورٹ روزانہ صبح 10 سے رات 10 بجے (مکہ وقت)، عموماً 24 گھنٹے میں جواب۔\nایکٹیویشن نہ چلے تو اسی چیٹ میں لکھیں؛ اگر ایپ آپ کے آلے پر نہ چل سکے تو 7 دن میں پوری رقم واپس۔'],
 },
 'transfer': {
  'ar': ['من الجهاز القديم افتح «الشراء والتفعيل» واضغط «نقل الترخيص لجهاز آخر» ثم «نعم، انقل الترخيص»، وبعدها فعّل الجهاز الجديد بالكود نفسه. النقل مجاني حتى مرتين في السنة.',
         'من الجهاز القديم افتح «الشراء والتفعيل» واضغط «نقل الترخيص لجهاز آخر» ثم «نعم، انقل الترخيص»، وبعدها فعّل الجهاز الجديد بالكود نفسه. إذا ضاع الجهاز القديم أو تعطّل، راسلنا برقم ترخيصك ورقم الجهاز الجديد وننقله لك. النقل مجاني حتى مرتين في السنة. صدّر نسخة احتياطية من تقدمك قبل تغيير الجهاز.'],
  'en': ['On the old device open «Purchase & activation», tap «Move the licence to another device», then «Yes, move the licence», and activate the new device with the same code. Moving is free up to twice a year.',
         'On the old device open «Purchase & activation», tap «Move the licence to another device», then «Yes, move the licence», and activate the new device with the same code. If the old device is lost or broken, send us your licence number and the new device ID and we move it for you. Moving is free up to twice a year. Export a backup of your progress before you change devices.'],
  'ur': ['پرانے آلے پر «خریداری اور ایکٹیویشن» کھولیں، «لائسنس دوسری ڈیوائس پر منتقل کریں» اور پھر «جی ہاں، لائسنس منتقل کریں» دبائیں، پھر نئے آلے کو اسی کوڈ سے ایکٹیویٹ کریں۔ سال میں دو بار تک منتقلی مفت ہے۔',
         'پرانے آلے پر «خریداری اور ایکٹیویشن» کھولیں، «لائسنس دوسری ڈیوائس پر منتقل کریں» اور پھر «جی ہاں، لائسنس منتقل کریں» دبائیں، پھر نئے آلے کو اسی کوڈ سے ایکٹیویٹ کریں۔ اگر پرانا آلہ گم یا خراب ہو جائے تو اپنا لائسنس نمبر اور نئے آلے کا ID بھیجیں، ہم منتقل کر دیں گے۔ سال میں دو بار تک منتقلی مفت ہے۔ آلہ بدلنے سے پہلے اپنی پیش رفت کا بیک اپ لیں۔'],
 },
 'trial': {
  'ar': ['نعم، التطبيق مجاني للتحميل والتجربة. النسخة المجانية فيها موضوع كامل مفتوح («الطيران فوق الناس والمركبات المتحركة»)، وسؤال من كل موضوع آخر، وأسئلة من قوانين دولتك، واختبار قصير من 10 أسئلة، مع الشرح الكامل والصوت. وتفتح الباقي بالنسخة الكاملة.'] * 2,
  'en': ['Yes, the app is free to download and try. The free version has one full topic open («Operations over people & moving vehicles»), a question from every other topic, questions on your country’s rules and a short 10-question test, with full explanations and audio. The full version opens the rest.'] * 2,
  'ur': ['جی ہاں، ایپ مفت ڈاؤن لوڈ اور آزمائش کے لیے ہے۔ مفت ورژن میں ایک پورا موضوع کھلا ہے («لوگوں اور گاڑیوں کے اوپر پرواز»)، ہر دوسرے موضوع سے ایک سوال، آپ کے ملک کے قوانین پر سوالات، اور 10 سوالوں کا مختصر ٹیسٹ، مکمل وضاحت اور آواز کے ساتھ۔ مکمل ورژن باقی کھول دیتا ہے۔'] * 2,
 },
 'g14': {
  'ar': 'النسخة التجريبية عينة من كل قسم. من «الشراء والتفعيل» أرسل طلب الشراء على واتساب أو البريد بضغطة، فنرسل لك وسائل الدفع المناسبة لبلدك ثم كوداً يبدأ بـ TS-. اكتب الكود في خانة «كود التفعيل» واضغط «فعّل»، فيُفتح كل شيء ويعمل دون إنترنت. ولأي مشكلة أو شكوى استخدم «الدعم الفني والشكاوى».',
  'en': 'The trial is a sample of every section. From «Purchase & activation» send the order on WhatsApp or by email in one tap and we send the payment methods for your country, then a code starting with TS-. Type the code in the «Activation code» box and tap «Activate»: everything opens and works offline. For any problem or complaint use «Support & complaints».',
  'ur': 'آزمائشی ورژن ہر حصے کا نمونہ ہے۔ «خریداری اور ایکٹیویشن» سے WhatsApp یا ای میل پر ایک دباؤ میں آرڈر بھیجیں، ہم آپ کے ملک کے ادائیگی کے طریقے اور پھر TS- سے شروع ہونے والا کوڈ بھیجیں گے۔ کوڈ «ایکٹیویشن کوڈ» کے خانے میں لکھ کر «ایکٹیویٹ کریں» دبائیں، سب کچھ کھل جائے گا اور بغیر انٹرنیٹ چلے گا۔ کسی مسئلے یا شکایت کے لیے «تکنیکی مدد اور شکایات» استعمال کریں۔'},
 # updates: kept in line with the site terms (new major versions may be priced separately)
 'updates_short': {
  'ar': 'نعم، تحديثات الإصدار الذي اشتريته مجانية، ويبقى تقدمك وتفعيلك كما هو بعد التحديث.',
  'en': 'Yes, updates to the version you bought are free, and your progress and activation stay after updating.',
  'ur': 'جی ہاں، آپ کے خریدے ہوئے ورژن کی اپ ڈیٹس مفت ہیں، اور اپ ڈیٹ کے بعد پیش رفت اور ایکٹیویشن برقرار رہتی ہے۔'},
 'fusha': {   # simple Fusha for the Arabic short answers that were in Egyptian dialect
  'wp_listen': 'يمكنك الاستماع إلى المصطلحات والأسئلة مثل قائمة صوتيات، حتى والشاشة مغلقة، وهو مناسب في السيارة أو أثناء المشي.',
  'wp_pro': 'قسم إضافي بعد الرخصة: علم الفوتوجرامتري والعمل الميداني الحقيقي بالدرون، يساعدك على العمل في المساحة والخرائط.',
  'eg_license': 'في مصر يلزم أولاً الحصول على موافقة وزارة الدفاع، ثم تصريح سلطة الطيران المدني. في Waypoint 107 صفحة لمصر فيها الخطوات والقوانين، ويمكنك مذاكرة الأساسيات الدولية التي تقوم عليها الاختبارات.',
  'wp_agl': 'AGL هو ارتفاعك فوق الأرض التي تحتك، وMSL ارتفاعك فوق سطح البحر. حدود الدرون مثل 400 قدم تُقاس AGL.'},
 'helpdesk': {
  'ar': ('زر «بلاغ للدعم» داخل التطبيق يرفق', 'صفحة «الدعم الفني والشكاوى» داخل التطبيق ترفق'),
  'en': ('In-app "Report a problem" attaches', 'The in-app «Support & complaints» page attaches'),
  'ur': ('ایپ کا "مسئلہ رپورٹ کریں" ورژن اور حالت خود منسلک کرتا ہے۔', 'ایپ کا «تکنیکی مدد اور شکایات» صفحہ ورژن اور حالت خود منسلک کرتا ہے۔')},
 'play': {
  'ar': 'اكتب الكود في خانة «كود التفعيل» في صفحة «الشراء والتفعيل» واضغط «فعّل». يحتاج التفعيل إنترنت مرة واحدة فقط، ثم يعمل التطبيق دون إنترنت. ويمكن أيضاً التفعيل بـ«ملف التفعيل» دون إنترنت.',
  'en': 'Type your code in the «Activation code» box on the «Purchase & activation» page and tap «Activate». Activation needs the internet once, then the app works offline. You can also activate offline with an activation file.',
  'ur': '«خریداری اور ایکٹیویشن» صفحے پر «ایکٹیویشن کوڈ» کے خانے میں کوڈ لکھ کر «ایکٹیویٹ کریں» دبائیں۔ صرف ایک بار انٹرنیٹ چاہیے، پھر ایپ بغیر انٹرنیٹ چلتی ہے۔ ایکٹیویشن فائل سے بغیر انٹرنیٹ بھی ایکٹیویٹ کر سکتے ہیں۔'},
}


def apply_live(app, name, items, lang, play):
    """Last layer: Polar switch, Waypoint 1.0.0 answers, German quotation marks in Baseline. Updates play in place."""
    if app == 'baseline-pmp':
        if POLAR_LIVE[app] and 'activate' in items:
            items['activate'][3] += '\n' + PMP_POLAR_SENTENCE.get(lang, PMP_POLAR_SENTENCE['en'])
        if lang == 'de':   # one style of quotation marks in German answers
            import re
            for v in items.values():
                for i in (2, 3): v[i] = re.sub(r'„([^“]{1,60})“', r'«\1»', v[i])
        a, b = PMP_PAGE.get(lang, ('', ''))   # every answer uses the menu name, «buy» included
        for v in items.values():
            for i in (2, 3): v[i] = v[i].replace(a, b)
    if app == 'waypoint107':
        for k in ('activate', 'howlong', 'transfer', 'trial'):
            pair = WP[k].get(lang) or WP[k]['en']
            if k in items: items[k][2], items[k][3] = pair[0], pair[1]
        if POLAR_LIVE[app] and 'activate' in items:
            items['activate'][3] += '\n' + WP['polar'].get(lang, WP['polar']['en'])
        if 'g14' in items and lang in WP['g14']:
            items['g14'][2] = items['g14'][3] = WP['g14'][lang]
        if 'updates' in items and lang in WP['updates_short']:
            items['updates'][2] = WP['updates_short'][lang]
        if lang == 'ar':
            for k, t in WP['fusha'].items():
                if k in items: items[k][2] = t
        a, b = WP['helpdesk'].get(lang, ('', ''))
        if 'support' in items: items['support'][3] = _support_back(items['support'][3], lang, a)
        if a and 'support' in items:
            items['support'][3] = items['support'][3].replace(a, b)
        t = WP['play'].get(lang, WP['play']['en'])
        play['activate'] = [t, t]; play['howlong'] = [t, t]
