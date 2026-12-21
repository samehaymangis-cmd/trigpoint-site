# Turkish version of the free drone licence practice test (added 2026-12-21; Urdu already lives in pages_drone_test.py).
# Same 17 questions, answers and sections as pages_drone_test.py; practice questions, not official exam questions.
import pages_drone_test as D
Q = D.Q
US, SA, AE = 'ABD', 'Suudi Arabistan', 'BAE'

# (country, cite, answer index, (question, options, why))
RAW = [
 (US, '14 CFR 107.51(b)', 1, ('Part 107’ye göre, bir yapının 400 ft yarıçapı dışında küçük bir drone’un en yüksek irtifası nedir?', ['Yerden 200 ft', 'Yerden 400 ft', 'Yerden 500 ft', 'Deniz seviyesinden 1.200 ft'], 'Yerden 400 ft’i geçemez; yalnızca bir yapının 400 ft yarıçapı içinde ve yapının tepesinden en fazla 400 ft yukarıda uçulabilir.')),
 (US, '14 CFR 107.51(a)', 1, ('İzin verilen en yüksek yer hızı nedir?', ['60 knot', '87 knot (100 mph)', '100 knot', '120 knot'], 'Sınır 87 knot, yani saatte 100 mildir.')),
 (US, '14 CFR 107.51(c)', 1, ('Kontrol istasyonundan en az görüş mesafesi ne olmalıdır?', ['1 kara mili', '3 kara mili', '5 kara mili', '3 deniz mili'], 'Kontrol istasyonundan görüş en az 3 kara mili olmalıdır.')),
 (US, '14 CFR 107.51(d)', 0, ('Drone bulutlardan ne kadar uzakta kalmalıdır?', ['500 ft altında ve yatayda 2.000 ft', '1.000 ft altında ve yatayda 1 mil', '500 ft altında ve yatayda 1.000 ft', 'Yalnızca bulutun dışında'], 'Bulutun en az 500 ft altında ve yatayda 2.000 ft uzakta kalın.')),
 (US, '14 CFR 107.9', 1, ('Bir uçuş, drone dışında 650 USD maddi hasara yol açtı. FAA’ya ne zamana kadar bildirilmeli?', ['24 saat içinde', '10 gün içinde', '30 gün içinde', 'Bildirim gerekmez'], 'Ciddi yaralanma, bilinç kaybı veya drone dışındaki mala 500 USD’yi aşan hasar 10 gün içinde bildirilir.')),
 (US, '14 CFR 107.29', 2, ('Gece uçuşu için çarpışma önleme ışıkları en az ne kadar uzaktan görünmelidir?', ['1 kara mili', '2 kara mili', '3 kara mili', '5 kara mili'], 'Gece uçuşu, en az 3 kara milinden görünen ve yeterli yanıp sönme hızına sahip ışıklar gerektirir.')),
 (US, '14 CFR 107.65', 1, ('Uzaktan pilot, tekrar eğitimini ne sıklıkla yapmalıdır?', ['12 ayda bir', '24 ayda bir', '36 ayda bir', 'Hiçbir zaman'], 'Tekrar eğitimi (FAA Safety’de ücretsiz ve çevrim içi) son 24 takvim ayı içinde yapılmış olmalıdır.')),
 (US, '14 CFR 107.3', 1, ('Part 107 hangi ağırlıktaki drone’ları kapsar?', ['25 kg’dan hafif', '55 lb’den hafif', '250 g’dan hafif', '150 kg’a kadar'], 'Küçük insansız hava aracı, kalkışta her şey dahil 55 libreden hafiftir.')),
 (SA, 'GACAR 107.10(a)(1)', 1, ('GACAR Part 107’de açık kategori için hangi ağırlık sınırı geçerlidir?', ['5 kg’dan hafif', '25 kg’dan hafif', '55 lb’den hafif', '150 kg’dan hafif'], 'Açık kategori 25 kg’dan hafif hava araçlarını kapsar; 25 ile 150 kg arası özel kategoridir.')),
 (SA, 'GACAR 107.59(b)', 2, ('Açık kategoride yerden en yüksek uçuş yüksekliği nedir?', ['60 m', '90 m', '120 m (400 ft)', '150 m'], 'Yerden 120 m’den (400 ft) yükseğe çıkmayın.')),
 (SA, 'GACA AC 107-02; GACAR 107.73', 2, ('GACA uzaktan pilot sınavını geçmek için kaç puan gerekir?', ['%60', '%70', '%75', '%80'], 'Sınav 60 sorudur ve geçme notu %75’tir.')),
 (SA, 'GACAR 107.10(a)(3)(iv)', 2, ('Açık kategoride kontrollü bir havalimanından ne kadar uzak durulmalıdır?', ['En az 2 km', 'En az 5 km', 'En az 8 km', 'En az 15 km'], 'Açık kategori uçuşları kontrollü bir havalimanına 8 km’den yakın yapılamaz.')),
 (SA, 'GACA AC 107-02', 2, ('Sınavdan kaldınız. Ne zaman tekrar girebilirsiniz?', ['Ertesi gün', '7 gün sonra', '14 gün sonra', '6 ay sonra'], 'Sınava 14 gün sonra, yüz yüze tekrar girilebilir.')),
 (SA, 'GACAR 107.65', 2, ('GACA uzaktan pilot sertifikası için en düşük yaş kaçtır?', ['16', '17', '18', '21'], 'En az 18 yaşında olmak, güvenlik kontrolünden geçmek ve İngilizce okuyup konuşabilmek gerekir.')),
 (AE, 'GCAA CAR-UAR, UAR.ORG.020(b)(1)', 2, ('GCAA kurallarına göre hobi drone’unun en fazla ağırlığı nedir?', ['250 g', '2 kg', '5 kg', '25 kg'], 'Hobi uçuşu 5 kg’a kadar insansız hava araçlarını kapsar.')),
 (AE, 'GCAA CAR-UAR, UAR.ORG.005(a)', 1, ('BAE’de oturanlar drone’u nereye kaydeder?', ['Havalimanına', 'UAE PASS ile UAE Drones platformuna', 'Herhangi bir karakola', 'Kayıt gerekmez'], 'Kayıt ve uçuş izinleri, UAE PASS ile giriş yapılan UAE Drones platformundan yapılır.')),
 (AE, 'GCAA CAR-UAR, UAR.ORG.020(a)(6)', 1, ('Hobi drone’u ne zaman uçabilir?', ['Işıklarla gece ve gündüz', 'Gündüz ve görüş hattında', '400 ft altında her zaman', 'Yalnızca gece'], 'Hobi uçuşları yalnızca gündüz, görüş hattında ve onaylı bölgelerde yapılır.')),
]

QS = [Q(f'<b>{c}.</b> {t[0]}', t[1], a, t[2], cite) for c, cite, a, t in RAW]

BODY = '''<p>Bu sorular doğrudan yönetmelik metinlerinden hazırlandı ve her cevap ilgili maddeyi gösteriyor: kuralı ve nerede yazdığını birlikte öğrenirsiniz. Bunlar <b>deneme sorularıdır, resmî sınav soruları değildir</b>; FAA ve GACA soru bankalarını yayımlamaz.</p>
<h2>Sınav kısaca</h2>
<table><tr><th>Ülke</th><th>Sınav</th><th>Biçim</th><th>Geçme notu</th></tr>
<tr><td>ABD (FAA)</td><td>FAA onaylı bir merkezde Unmanned Aircraft General – Small (UAG)</td><td>60 soru, 2 saat; sınav için 14, sertifika için 16 yaş</td><td>%70</td></tr>
<tr><td>Suudi Arabistan (GACA)</td><td>Uzaktan pilot sınavı; başvuru uas.gaca.gov.sa üzerinden</td><td>İngilizce 60 soru; 18 yaş; güvenlik kontrolü</td><td>%75</td></tr>
<tr><td>BAE (GCAA)</td><td>GCAA onaylı bir kuruluştan eğitim sertifikası, ardından UAE Drones’ta kayıt</td><td>Eğitim kuruluşu belirler</td><td>—</td></tr>
<tr><td>Mısır</td><td>Önce Savunma Bakanlığı izni (2017 tarihli 216 sayılı Kanun)</td><td colspan="2"><a href="/learn/tr/drone-rules-egypt">Mısır sayfasına</a> bakın</td></tr></table>
<h2>Deneme sınavı: 17 soru</h2><p>Açıklamayı ve kaynağı görmek için bir cevap seçin. Suudi Arabistan’daki geçme notu olan %75’i hedefleyin.</p>
{{QUIZ:main}}
<h2>Drone lisansına nasıl çalışılır</h2>
<ol><li><b>Rakamları ezberleyin:</b> irtifa, hız, görüş, bulut mesafesi ve bildirim süreleri sınavın her sürümünde çıkar.</li>
<li><b>Havacılık haritaları ve hava raporlarıyla pratik yapın:</b> ABD sınavı hava sahasını okumaya ve METAR ile TAF çözmeye ağırlık verir.</li>
<li><b>Süreli tam sınavlar çözün:</b> 2 saatte 60 soru, 10 soruluk bir testten çok farklı hissettirir.</li>
<li><b>Uçacağınız ülkenin kurallarını okuyun:</b> <a href="/learn/tr/drone-rules-saudi-arabia">Suudi Arabistan</a>, <a href="/learn/tr/drone-rules-uae">BAE</a>, <a href="/learn/tr/drone-rules-egypt">Mısır</a> ve <a href="/learn/tr/drone-rules-usa">ABD</a> sayfalarımız.</li></ol>
{{CTA}}'''

FAQ = [('Bunlar gerçek FAA veya GACA soruları mı?', 'Hayır. Soru bankaları yayımlanmaz. Bu sorular yönetmeliklerden hazırlandı ve maddesini gösteriyor; yani aynı kuralları öğretir.'),
       ('Part 107 sınavı kaç sorudur ve geçme notu nedir?', 'FAA UAG sınavı 2 saatte 60 sorudur ve geçme notu %70’tir.'),
       ('Suudi GACA sınavının geçme notu nedir?', 'İngilizce 60 soru, geçme notu %75. Kalan aday 14 gün sonra tekrar girebilir.')]

PAGES = {'drone-practice-test': {'tr': dict(
    title='Ücretsiz drone lisansı deneme sınavı (FAA Part 107, GACA, BAE)', crumb='Drone lisansı deneme sınavı',
    desc='Ücretsiz drone pilotu deneme sınavı: FAA Part 107, GACA (Suudi Arabistan) ve GCAA (BAE) kurallarından 17 soru, her cevap maddesiyle açıklanmış.',
    h1='Ücretsiz drone lisansı deneme sınavı', eyebrow='Part 107 · GACA · GCAA',
    lead='Her uzaktan pilot sınavında sorulan kurallardan 17 soru, her biri maddesiyle açıklanmış.',
    body=BODY, quizzes={'main': QS}, faq=FAQ, app='waypoint', checked=D.C, sources=D.SRC, related=D.REL, **{'pass': 0.75})}}
