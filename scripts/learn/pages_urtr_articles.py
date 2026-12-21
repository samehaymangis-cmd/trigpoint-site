# Urdu and Turkish versions of the Part 108 (BVLOS) and Gaussian Splatting articles (added 2026-12-21).
# Same facts, dates and sources as pages_articles.py (read 2026-12-15). Part 108 is still a proposed rule:
# a search on 2026-12-21 found no final rule published, so the dated status line is kept as it is.
import pages_articles as A

L2 = ('ur', 'tr')

P108 = {
'ur': '''<p class="lp-note"><b>15 دسمبر 2026 کی صورتحال:</b> Part 108 اب بھی ایک <b>مجوزہ قاعدہ</b> ہے۔ حتمی قاعدہ 10 جولائی 2026 سے وائٹ ہاؤس (OIRA) کے جائزے میں ہے اور کانگریس کی مقرر کردہ 7 دسمبر 2026 کی آخری تاریخ تک شائع نہیں ہوا۔ جب تک یہ حتمی نہیں ہوتا، امریکہ میں BVLOS پروازوں کے لیے اب بھی FAA کی منظوری، جیسے Part 107 ویور، درکار ہے۔</p>
<h2>Part 108 کیا ہے؟</h2>
<p>Part 108 ڈرون کو <b>نظر کی حد سے باہر (BVLOS)</b> ہر بار الگ ویور کے بغیر اڑانے کے لیے FAA کا مجوزہ قاعدہ ہے۔ FAA نے یہ تجویز 7 اگست 2025 کو شائع کی (ڈاکٹ FAA-2025-1908)۔ تبصرے 6 اکتوبر 2025 کو بند ہوئے، اور FAA نے ADS-B، الیکٹرانک نمایاں پن اور detect-and-avoid پر انہیں 14 دن کے لیے، 11 فروری 2026 تک، دوبارہ کھولا۔</p>
<h2>ٹائم لائن</h2>
<ul><li><b>7 اگست 2025:</b> مجوزہ قاعدہ فیڈرل رجسٹر میں شائع ہوا۔</li>
<li><b>6 اکتوبر 2025:</b> تبصروں کا پہلا دور بند ہوا۔</li>
<li><b>28 جنوری سے 11 فروری 2026:</b> راستے کے حق اور الیکٹرانک نمایاں پن پر تبصرے دوبارہ کھلے۔</li>
<li><b>10 جولائی 2026:</b> حتمی قاعدہ جائزے کے لیے OIRA کو بھیجا گیا۔</li>
<li><b>7 دسمبر 2026:</b> FAA Reauthorization Act of 2024 کی دفعہ 930 کی آخری تاریخ حتمی قاعدے کے بغیر گزر گئی (AVweb، 8 دسمبر 2026)۔</li></ul>
<h2>تجویز میں کیا ہے (حتمی قاعدے میں بدل سکتا ہے)</h2>
<ul><li><b>پرمٹ اور سرٹیفکیٹ:</b> محدود بیڑے، وزن اور دائرے والی کم خطرے کی کارروائیوں کے لیے FAA کا <b>پرمٹ</b> اور زیادہ خطرے کی کارروائیوں کے لیے <b>آپریٹنگ سرٹیفکیٹ</b> درکار ہوگا۔</li>
<li><b>وزن:</b> کچھ طیارے پے لوڈ سمیت <b>1,320 پاؤنڈ</b> تک ہو سکتے ہیں۔</li>
<li><b>بلندی:</b> زمین سے <b>400 فٹ</b> یا اس سے کم، پہلے سے مقرر اور کنٹرول شدہ رسائی والی جگہوں سے۔</li>
<li><b>لوگوں کے اوپر:</b> آبادی کی کثافت کی بنیاد پر پانچ زمرے، کثافت بڑھنے کے ساتھ زیادہ پابندیاں؛ بڑے کھلے اجتماعات کے اوپر پرواز نہیں۔</li>
<li><b>افراد:</b> حفاظت اور سیکیورٹی کا ذمہ دار ایک <b>آپریشنز سپروائزر</b>، اور پروازوں کی نگرانی کرنے اور ضرورت پر مداخلت کرنے والے <b>فلائٹ کوآرڈینیٹرز</b>۔ کسی کو بھی FAA ایئرمین یا ریموٹ پائلٹ سرٹیفکیٹ کی ضرورت نہیں ہوگی۔</li>
<li><b>راستے کا حق:</b> ڈرون ADS-B نشر کرنے والے انسان بردار طیاروں کو راستہ دیں گے، دوسرے تعاون کرنے والے طیاروں کو پہچان کر ان سے بچیں گے، لائٹس رکھیں گے اور Remote ID نشر کریں گے۔</li>
<li><b>FAA کے بتائے گئے استعمال:</b> پیکج کی ترسیل، زراعت، فضائی سروے، شہری مفاد (بشمول عوامی تحفظ)، تفریح اور فلائٹ ٹیسٹنگ۔</li></ul>
<h2>سرویئرز اور نقشہ سازوں کے لیے اس کا مطلب</h2>
<p>پائپ لائن، سڑکوں اور بجلی کی لائنوں جیسے لمبے کوریڈور کے کام سب سے زیادہ فائدہ اٹھائیں گے اگر حتمی قاعدے میں کم خطرے کی کارروائیوں کے لیے پرمٹ برقرار رہے: آج ان میں سے ہر ایک کو اپنا ویور چاہیے۔ حتمی متن آنے تک Part 107 اور ویور کے ساتھ منصوبہ بندی کریں اور اپنا Part 107 سرٹیفکیٹ تازہ رکھیں۔</p>
<p>Part 107 کی تیاری کر رہے ہیں؟ <a href="/learn/ur/drone-practice-test">مفت پریکٹس ٹیسٹ</a> آزمائیں اور <a href="/learn/ur/drone-rules-usa">FAA کے موجودہ قوانین</a> پڑھیں۔</p>
{{CTA}}''',
'tr': '''<p class="lp-note"><b>15 Aralık 2026 itibarıyla durum:</b> Part 108 hâlâ bir <b>taslak kuraldır</b>. Nihai kural 10 Temmuz 2026’dan beri Beyaz Saray (OIRA) incelemesindedir ve Kongre’nin belirlediği 7 Aralık 2026 son tarihine kadar yayımlanmadı. Nihai hâle gelene kadar ABD’de BVLOS uçuşları için hâlâ Part 107 muafiyeti gibi bir FAA onayı gerekir.</p>
<h2>Part 108 nedir?</h2>
<p>Part 108, drone’ların <b>görüş hattı ötesinde (BVLOS)</b> her seferinde ayrı muafiyet gerekmeden uçurulması için FAA’nın taslak kuralıdır. FAA taslağı 7 Ağustos 2025’te yayımladı (dosya FAA-2025-1908). Yorumlar 6 Ekim 2025’te kapandı; FAA, ADS-B, elektronik görünürlük ve algıla-kaçın konularında yorumları 14 günlüğüne, 11 Şubat 2026’ya kadar yeniden açtı.</p>
<h2>Zaman çizelgesi</h2>
<ul><li><b>7 Ağustos 2025:</b> taslak kural Federal Register’da yayımlandı.</li>
<li><b>6 Ekim 2025:</b> ilk yorum dönemi kapandı.</li>
<li><b>28 Ocak – 11 Şubat 2026:</b> geçiş üstünlüğü ve elektronik görünürlük konusunda yorumlar yeniden açıldı.</li>
<li><b>10 Temmuz 2026:</b> nihai kural incelemeye OIRA’ya gönderildi.</li>
<li><b>7 Aralık 2026:</b> 2024 FAA Yeniden Yetkilendirme Yasası’nın 930. maddesindeki son tarih nihai kural olmadan geçti (AVweb, 8 Aralık 2026).</li></ul>
<h2>Taslakta neler var (nihai kuralda değişebilir)</h2>
<ul><li><b>İzin ve sertifikalar:</b> filo, ağırlık ve kapsamı sınırlı düşük riskli operasyonlar için FAA <b>izni</b>, yüksek riskli operasyonlar için <b>işletme sertifikası</b> gerekecek.</li>
<li><b>Ağırlık:</b> bazı hava araçları faydalı yük dahil <b>1.320 libreye</b> kadar çıkabilecek.</li>
<li><b>İrtifa:</b> zeminden <b>400 ft</b> veya altında, önceden belirlenmiş ve erişimi kontrollü yerlerden.</li>
<li><b>İnsanların üzerinde:</b> nüfus yoğunluğuna göre beş kategori, yoğunluk arttıkça daha fazla sınır; büyük açık hava toplulukları üzerinde uçuş yok.</li>
<li><b>Kişiler:</b> emniyet ve güvenlikten sorumlu bir <b>operasyon sorumlusu</b> ile uçuşları izleyip gerektiğinde müdahale eden <b>uçuş koordinatörleri</b>. İkisi için de FAA pilot veya uzaktan pilot sertifikası gerekmeyecek.</li>
<li><b>Geçiş üstünlüğü:</b> drone’lar ADS-B yayını yapan insanlı hava araçlarına yol verecek, diğer işbirlikçi hava araçlarını algılayıp onlardan kaçınacak, ışık taşıyacak ve Remote ID yayınlayacak.</li>
<li><b>FAA’nın saydığı kullanımlar:</b> paket teslimatı, tarım, hava ölçmesi, kamu yararı (kamu güvenliği dahil), eğlence ve uçuş testi.</li></ul>
<h2>Ölçü ve haritacılık yapanlar için anlamı</h2>
<p>Nihai kural düşük riskli operasyonlar için izinleri korursa, boru hattı, yol ve enerji hattı gibi uzun koridor işleri en çok kazananlar olur: bugün bunların her biri ayrı muafiyet ister. Nihai metin çıkana kadar planınızı Part 107 ve muafiyetle yapın, Part 107 sertifikanızı güncel tutun.</p>
<p>Part 107’ye mi hazırlanıyorsunuz? <a href="/learn/tr/drone-practice-test">Ücretsiz deneme sınavını</a> çözün ve <a href="/learn/tr/drone-rules-usa">güncel FAA kurallarını</a> okuyun.</p>
{{CTA}}''',
}

F108 = {
'ur': [('کیا Part 108 نافذ ہو چکا ہے؟', 'نہیں۔ 15 دسمبر 2026 کو Part 108 اب بھی مجوزہ قاعدہ ہے۔ حتمی قاعدہ 10 جولائی 2026 سے OIRA کے جائزے میں ہے اور 7 دسمبر 2026 کی آخری تاریخ گزر گئی۔'),
       ('کیا میں آج امریکہ میں BVLOS اڑا سکتا ہوں؟', 'صرف FAA کی منظوری کے ساتھ، جیسے Part 107 ویور۔ Part 108 حتمی ہونے کے بعد ہر بار الگ ویور کی ضرورت ختم کر دے گا۔'),
       ('کیا Part 108 کے لیے ریموٹ پائلٹ سرٹیفکیٹ چاہیے؟', 'تجویز کے مطابق آپریشنز سپروائزر اور فلائٹ کوآرڈینیٹرز کو FAA ایئرمین یا ریموٹ پائلٹ سرٹیفکیٹ کی ضرورت نہیں ہوگی۔ حتمی قاعدہ مختلف ہو سکتا ہے۔')],
'tr': [('Part 108 yürürlükte mi?', 'Hayır. 15 Aralık 2026 itibarıyla Part 108 hâlâ taslak kuraldır. Nihai kural 10 Temmuz 2026’dan beri OIRA incelemesinde ve 7 Aralık 2026 son tarihini kaçırdı.'),
       ('Bugün ABD’de BVLOS uçabilir miyim?', 'Yalnızca Part 107 muafiyeti gibi bir FAA onayıyla. Part 108 nihai hâle gelince her seferinde ayrı muafiyet ihtiyacını kaldıracak.'),
       ('Part 108 için uzaktan pilot sertifikası gerekir mi?', 'Taslağa göre operasyon sorumlusu ve uçuş koordinatörlerinin FAA pilot veya uzaktan pilot sertifikasına ihtiyacı olmayacak. Nihai kural farklı olabilir.')],
}

GS = {
'ur': '''<p><b>3D Gaussian Splatting (3DGS)</b> عام ڈرون تصاویر کو ایک 3D منظر میں بدل دیتا ہے جس میں آپ حقیقی وقت میں گھوم سکتے ہیں، ان باریکیوں کے ساتھ جیسے پتے، تاریں، شیشہ اور چمکدار چھتیں، جنہیں روایتی میش اکثر دھندلا کر دیتا ہے۔</p>
<h2>یہ کہاں سے آیا</h2>
<p>یہ طریقہ SIGGRAPH 2023 میں Kerbl، Kopanas، Leimkühler اور Drettakis (Inria) نے شائع کیا۔ یہ کیمرہ کیلیبریشن سے پہلے ہی بننے والے بکھرے پوائنٹس سے شروع ہوتا ہے، منظر کو لاکھوں چھوٹے 3D گاؤسیئنز کی شکل میں پیش کرتا ہے، انہیں تصاویر کے مطابق بہتر بناتا ہے، اور نئے زاویے حقیقی وقت میں دکھاتا ہے: مصنفین کے مطابق 1080p پر 100 فریم فی سیکنڈ یا اس سے زیادہ۔</p>
<h2>ڈرون کے کام میں یہ کیسے فٹ ہوتا ہے</h2>
<ol><li>اچھے اوورلیپ کے ساتھ عام نقشہ سازی کی پرواز کریں، اور اونچی چیزوں کے گرد ترچھی تصاویر بھی لیں۔</li>
<li>تصاویر کو معمول کے مطابق الائن کریں (structure from motion)۔ وہی کیمرہ پوزیشنز اور بکھرے پوائنٹس splatting کے مرحلے میں جاتے ہیں۔</li>
<li>گاؤسیئنز کو ٹرین کریں، پھر منظر کو ویور یا ویب میپ کے لیے ایکسپورٹ کریں۔</li></ol>
<p>تفصیل کتنی ملے گی یہ اب بھی زمینی ریزولوشن طے کرتی ہے، اس لیے پہلے <a href="/learn/ur/gsd-calculator">GSD کیلکولیٹر</a> سے پرواز کی بلندی طے کریں۔</p>
<h2>تجارتی سافٹ ویئر</h2>
<p>DJI Terra نے جولائی 2025 میں 3DGS ری کنسٹرکشن شامل کی (DroneLife، 18 جولائی 2025)۔ DJI کی جولائی 2026 کی اپ ڈیٹ 3DGS کے لیے کلسٹر کمپیوٹنگ شامل کرتی ہے، مرئی روشنی اور LiDAR پوائنٹ کلاؤڈ کے کام قبول کرتی ہے، اور TerraGS، PLY اور 3D Tiles ایکسپورٹ کرتی ہے، ساتھ میں خودکار آرتھوفوٹو۔ ہر پروسیسنگ نوڈ کو Gaussian Splatting لائسنس چاہیے۔</p>
<h2>سروے کے کام کے لیے splats یا میش؟</h2>
<ul><li><b>splats استعمال کریں:</b> بصری معائنے، ثقافتی ورثے، رئیل اسٹیٹ، سائٹ پریزنٹیشنز اور دیکھنے کے لیے ڈیجیٹل ٹوئنز کے لیے۔</li>
<li><b>میش، پوائنٹ کلاؤڈ اور آرتھوفوٹو رکھیں:</b> پیمائشوں، حجم اور CAD کے لیے۔ ہمیں DJI کی طرف سے 3DGS کی درستگی کے شائع شدہ اعداد نہیں ملے، اس لیے کسی بھی پیمائش پر بھروسہ کرنے سے پہلے اسے گراؤنڈ کنٹرول پوائنٹس سے چیک کریں۔</li></ul>
{{CTA}}''',
'tr': '''<p><b>3D Gaussian Splatting (3DGS)</b>, sıradan drone fotoğraflarını gerçek zamanlı içinde gezinebileceğiniz bir 3B sahneye dönüştürür; klasik ağ (mesh) modelin çoğu zaman bulanıklaştırdığı yapraklar, teller, cam ve parlak çatılar gibi ince ayrıntıları korur.</p>
<h2>Nereden geliyor</h2>
<p>Yöntem SIGGRAPH 2023’te Kerbl, Kopanas, Leimkühler ve Drettakis (Inria) tarafından yayımlandı. Kamera kalibrasyonunun zaten ürettiği seyrek noktalardan başlar, sahneyi milyonlarca küçük 3B Gauss olarak temsil eder, bunları fotoğraflara göre iyileştirir ve yeni bakış açılarını gerçek zamanlı çizer: yazarlar 1080p’de saniyede 100 kare veya daha fazlasını bildiriyor.</p>
<h2>Drone iş akışına nasıl oturur</h2>
<ol><li>İyi bindirmeli normal bir haritalama uçuşu yapın, yüksek nesnelerin çevresinde eğik geçişler ekleyin.</li>
<li>Fotoğrafları her zamanki gibi hizalayın (structure from motion). Aynı kamera konumları ve seyrek noktalar splatting adımını besler.</li>
<li>Gauss’ları eğitin, ardından sahneyi bir görüntüleyici veya web haritası için dışa aktarın.</li></ol>
<p>Ne kadar ayrıntı alacağınızı hâlâ yer çözünürlüğü belirler; bu yüzden uçuş yüksekliğini önce <a href="/learn/tr/gsd-calculator">GSD hesaplayıcı</a> ile planlayın.</p>
<h2>Ticari destek</h2>
<p>DJI Terra, Temmuz 2025’te 3DGS yeniden oluşturmayı ekledi (DroneLife, 18 Temmuz 2025). DJI’nin Temmuz 2026 güncellemesi 3DGS için küme hesaplama ekliyor, görünür ışık ve LiDAR nokta bulutu görevlerini kabul ediyor ve otomatik ortofotoyla birlikte TerraGS, PLY ve 3D Tiles dışa aktarıyor. Her işlem düğümü için Gaussian Splatting lisansı gerekir.</p>
<h2>Ölçü işi için splat mı, ağ model mi?</h2>
<ul><li><b>Splat kullanın:</b> görsel denetim, kültürel miras, gayrimenkul, saha sunumları ve insanların baktığı dijital ikizler için.</li>
<li><b>Ağ model, nokta bulutu ve ortofotoyu koruyun:</b> ölçümler, hacimler ve CAD için. DJI’nin 3DGS için yayımladığı bir doğruluk rakamı bulamadık; bu yüzden herhangi bir ölçüme güvenmeden önce yer kontrol noktalarıyla kontrol edin.</li></ul>
{{CTA}}''',
}

FGS = {
'ur': [('کیا میں Gaussian Splatting ماڈل پر پیمائش کر سکتا ہوں؟', 'اسے بصری ماڈل سمجھیں۔ ہمیں DJI کی طرف سے 3DGS کی درستگی کے شائع شدہ اعداد نہیں ملے، اس لیے ہر پیمائش گراؤنڈ کنٹرول پوائنٹس سے چیک کریں، اور سروے کی ڈیلیوری کے لیے میش، پوائنٹ کلاؤڈ یا آرتھوفوٹو استعمال کریں۔'),
       ('کون سا سافٹ ویئر ڈرون تصاویر سے Gaussian splats بناتا ہے؟', 'DJI Terra جولائی 2025 سے 3DGS ری کنسٹرکشن کرتا ہے اور TerraGS، PLY اور 3D Tiles ایکسپورٹ کرتا ہے۔ اصل تحقیقی کوڈ Inria کا ہے (SIGGRAPH 2023)۔')],
'tr': [('Gaussian Splatting modeli üzerinde ölçüm yapabilir miyim?', 'Onu görsel bir model olarak görün. DJI’nin 3DGS için yayımladığı bir doğruluk rakamı bulamadık; bu yüzden her ölçümü yer kontrol noktalarıyla kontrol edin ve ölçü teslimleri için ağ model, nokta bulutu veya ortofoto kullanın.'),
       ('Drone fotoğraflarından Gaussian splat’i hangi yazılım üretir?', 'DJI Terra Temmuz 2025’ten beri 3DGS yeniden oluşturmayı destekliyor ve TerraGS, PLY ve 3D Tiles dışa aktarıyor. Özgün araştırma kodu Inria’ya ait (SIGGRAPH 2023).')],
}

T108 = {
 'ur': ('FAA Part 108 BVLOS قاعدہ: صورتحال اور تجویز (دسمبر 2026)', 'Part 108 BVLOS',
        'کیا Part 108 حتمی ہو گیا؟ 15 دسمبر 2026 کی صورتحال، ٹائم لائن، اور FAA کی تجویز: پرمٹ یا سرٹیفکیٹ، 1,320 پاؤنڈ، 400 فٹ، آپریشنز سپروائزر، ADS-B راستے کا حق۔',
        'Part 108: FAA کا BVLOS قاعدہ، صورتحال اور تجویز', 'FAA · مجوزہ 14 CFR Part 108',
        'دسمبر 2026 کی آخری تاریخ کے بعد بھی حتمی نہیں۔ یہ ہے موجودہ صورتحال اور تجویز کیا بدلے گی۔'),
 'tr': ('FAA Part 108 BVLOS kuralı: durum ve taslak (Aralık 2026)', 'Part 108 BVLOS',
        'Part 108 kesinleşti mi? 15 Aralık 2026 durumu, zaman çizelgesi ve FAA taslağı: izin mi sertifika mı, 1.320 lb, 400 ft, operasyon sorumlusu, ADS-B geçiş üstünlüğü.',
        'Part 108: FAA BVLOS kuralı, durumu ve taslağı', 'FAA · Taslak 14 CFR Part 108',
        'Aralık 2026 son tarihinden sonra da kesinleşmedi. İşte bugünkü durum ve taslağın değiştireceği şeyler.'),
}
TGS = {
 'ur': ('ڈرون تصاویر سے Gaussian Splatting: طریقہ، DJI Terra اور حدود', 'Gaussian Splatting',
        '3D Gaussian Splatting کیا ہے، ڈرون تصاویر سے splats کیسے بنائیں، DJI Terra کیا ایکسپورٹ کرتا ہے (TerraGS، PLY، 3D Tiles)، اور سروے کی پیمائش کے لیے میش کب رکھیں۔',
        'ڈرون تصاویر سے 3D Gaussian Splatting', '3DGS · ڈرون نقشہ سازی',
        'عام نقشہ سازی کی پرواز سے حقیقت جیسا 3D، اور یہ ابھی پیمائش کے لیے میش کی جگہ کیوں نہیں لیتا۔'),
 'tr': ('Drone fotoğraflarıyla Gaussian Splatting: iş akışı, DJI Terra ve sınırlar', 'Gaussian Splatting',
        '3D Gaussian Splatting nedir, drone fotoğraflarından splat nasıl üretilir, DJI Terra neleri dışa aktarır (TerraGS, PLY, 3D Tiles) ve ölçüm için ağ model ne zaman korunmalı.',
        'Drone fotoğraflarıyla 3D Gaussian Splatting', '3DGS · Drone haritacılığı',
        'Normal bir haritalama uçuşundan gerçekçi 3B ve neden henüz ölçüm için ağ modelin yerini tutmadığı.'),
}

def _p(t, body, faq, src, rel):
    return dict(title=t[0], crumb=t[1], desc=t[2], h1=t[3], eyebrow=t[4], lead=t[5], body=body, faq=faq,
                app='waypoint', checked=A.C, sources=src, related=rel, img='/assets/share/us-drone.jpg')

PAGES = {
 'drone-part-108-bvlos': {l: _p(T108[l], P108[l], F108[l], A.SRC_108, A.REL_108) for l in L2},
 'drone-gaussian-splatting': {l: _p(TGS[l], GS[l], FGS[l], A.SRC_GS, A.REL_GS) for l in L2},
}
