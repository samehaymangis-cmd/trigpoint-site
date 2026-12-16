# Turkish versions of the Gulf and Saudi drone rules pages (added 2026-12-16).
# Same facts, dates and sources as the Arabic, English and Urdu pages in pages_rules_gulf.py and pages_rules_sa.py.
import pages_rules_gulf as G
import pages_rules_sa as S
C = G.C
P, table, L = G.P, G.table, G.L

WARN = '<p class="lp-note"><b>2026 uyarısı:</b> Mart 2026’dan beri birçok Körfez ülkesi güvenlik nedeniyle drone uçuşlarını durdurdu veya kısıtladı ve kararlar hızla değişiyor. Uçmadan önce güncel durumu yetkili kurumdan öğrenin.</p>'

KW = WARN + '''<p>Kuveyt’te drone’lar <b>Sivil Havacılık Genel Kurumu</b>’nun kurallarına tabidir ve Mart 2026’dan beri <b>İçişleri Bakanlığı</b> ülke genelinde drone uçuşunu ve hava fotoğrafçılığını yasaklamıştır.</p>
<h2>Kuveyt’te şu an drone uçurulabilir mi?</h2>
<p>Hayır. İçişleri Bakanlığı 15 Eylül 2026’da drone ve hava fotoğrafçılığının <b>yeni bir duyuruya kadar tüm Kuveyt’te yasak olduğunu</b> yineledi (Kuwait Times haberi).</p>
<h2>89 sayılı 2026 Kanun Hükmünde Kararname</h2>
<ul><li>Drone kullanmadan önce İçişleri Bakanlığı onayı gerekir.</li>
<li>Sivil havacılık işletme lisansı olmadan Kuveyt’te drone işletilemez.</li>
<li>Lisanssız drone uçurmak veya buna yardım etmek yasaktır; cezalar arasında hapis ve para cezası vardır.</li></ul>
<p>Bu maddeler Sivil Havacılık başkanının açıklamasından alınmıştır (KUNA, 13 Eylül 2026). Resmî metni okuyamadığımız için para cezası tutarını yazmadık.</p>
<p>Yönetmelik: KCASR 22, 29/09/2019’da yayımlandı, 05/01/2020’den beri yürürlükte. Kayıt formu 1288, operatör sertifikası yenileme formu 1289.</p>
{{CTA}}'''
KW_FAQ = [('Kuveyt’te drone yasak mı?', 'Evet, şu an için. İçişleri Bakanlığı 15 Eylül 2026’da drone ve hava fotoğrafçılığının yeni bir duyuruya kadar tüm Kuveyt’te yasak olduğunu söyledi.')]

QA = WARN + '''<p>Katar’da drone’lar <b>Sivil Havacılık Kurumu (QCAA)</b>’ya tabidir ve 2026’da <b>10 sayılı 2026 drone kanunu</b> yayımlandı (QCAA sitesinde 20 Temmuz 2026).</p>
<h2>Katar’da şu an drone uçurulabilir mi?</h2>
<p>İçişleri Bakanlığı Mart 2026’da ülke genelinde drone yasağı koydu. Reuters’a göre bakanlık 30 Eylül 2026’da <b>belirli bölgelerde ve saatlerde</b> izin vereceğini açıkladı. Uçmadan önce yetkili kuruma sorun.</p>
<h2>QCAA şartları</h2>
<ul><li>Her drone’un kaydı, uçuştan önce lisans ve izin.</li>
<li>Operatör en az 18 yaşında olmalı.</li>
<li>Kurum başına en fazla 5 drone; ek parça takmak yasak.</li>
<li>Uçuştan önce sigorta. Başvuru QCAA’nın RPAS portalından yapılır.</li></ul>
{{CTA}}'''
QA_FAQ = [('Katar’da drone uçurmak serbest mi?', 'Mart 2026’da yasaklandı; Eylül 2026’da belirli bölge ve saatlerde izin verileceği açıklandı. 10 sayılı 2026 Kanunu uçuştan önce kayıt ve lisans istiyor.')]

BH = '''<p>Bahreyn’de sivil havacılık <b>Ulaştırma ve Telekomünikasyon Bakanlığı</b>’na bağlıdır.</p>
<h2>Bahreyn’de şu an drone uçurulabilir mi?</h2>
<p><b>Hayır.</b> Bakanlığın sayfasına göre <b>yeni bir duyuruya kadar Bahreyn’de tüm drone faaliyetleri ve onayları askıya alınmıştır</b>; buna drone uçuşu ve izin başvuruları da dahildir.</p>
{{CTA}}'''
BH_FAQ = [('Bahreyn’de drone serbest mi?', 'Şu an hayır. Yeni bir duyuruya kadar tüm faaliyetler ve onaylar askıda.')]

OM = WARN + '''<p>Umman’da drone’lar <b>Sivil Havacılık Kurumu</b>’na tabidir. Kurum 25 Mayıs 2026’da kamu, ticari ve hobi drone izinlerini <b>yeniden başlattı</b>; uçuş <b>yalnızca “Serb” platformunda gösterilen yeşil bölgelerde</b> serbest (Times of Oman haberi).</p>
<h2>Temel şartlar</h2>
<ul><li>Operatör en az 18 yaşında; başvuru AWR 033 formuyla, ücret onaydan önce ödenir.</li>
<li>Polis, iç güvenlik ve hava kuvvetlerinin itiraz etmemesi gerekir; çekim için Enformasyon Bakanlığı onayı da.</li>
<li>Hobi model uçaklar (CAR-101): 400 ft’e kadar, görüş mesafesi içinde, gece yasak, havalimanından en az 5,5 km uzakta.</li></ul>
{{CTA}}'''
OM_FAQ = [('Umman’da drone serbest mi?', 'Evet, izinle ve yalnızca Serb platformundaki yeşil bölgelerde (25 Mayıs 2026’dan beri).')]

GL = WARN + '<p>Körfez ülkeleri, Mısır ve ABD drone kurallarının kısa karşılaştırması. Ayrıntılar için ülke adına tıklayın.</p>' + table(
 ['Ülke', 'Kurum', 'Aralık 2026 durumu'], [
 [L('tr', 'drone-rules-saudi-arabia', 'Suudi Arabistan'), 'GACA', 'Kayıt ve izinle serbest'],
 [L('tr', 'drone-rules-uae', 'BAE'), 'GCAA', '2026-03 Güvenlik Kararı ile geçici olarak askıda'],
 [L('tr', 'drone-rules-kuwait', 'Kuveyt'), 'Sivil Havacılık + İçişleri Bakanlığı', 'Yeni duyuruya kadar yasak'],
 [L('tr', 'drone-rules-qatar', 'Katar'), 'QCAA + İçişleri Bakanlığı', 'Belirli bölge ve saatlerde serbest'],
 [L('tr', 'drone-rules-bahrain', 'Bahreyn'), 'Ulaştırma Bakanlığı', 'Yeni duyuruya kadar askıda'],
 [L('tr', 'drone-rules-oman', 'Umman'), 'Sivil Havacılık Kurumu', 'İzinler 25 Mayıs 2026’dan beri yeniden veriliyor'],
 [L('tr', 'drone-rules-egypt', 'Mısır'), 'Savunma Bakanlığı', 'Önceden izin olmadan yasak'],
 [L('tr', 'drone-rules-usa', 'ABD'), 'FAA', 'Serbest (hobi için TRUST, iş için Part 107)'],
]) + '{{CTA}}'
GL_FAQ = [('Körfez’de şu an nerede drone uçurabilirim?', 'Aralık 2026 itibarıyla: Suudi Arabistan (kayıt ve izinle), Umman (Serb yeşil bölgelerinde), Katar (belirli bölge ve saatlerde). Uçmadan önce yetkili kurumla teyit edin.')]

SA = '''<p>Suudi Arabistan’da drone kurallarını <b>Sivil Havacılık Genel Kurumu (GACA)</b> belirler ve kurallar GACAR Part 107’dedir. Aşağıda ana maddeler, madde numaralarıyla.</p>
<h2>Açık kategorinin ana kuralları</h2>
<ul><li><b>Ağırlık:</b> 25 kg’dan az <cite>(107.10)</cite>; 25–150 kg özel kategori.</li>
<li><b>Yükseklik:</b> yerden en fazla 120 m (400 ft) <cite>(107.59(b))</cite>.</li>
<li><b>Görüş:</b> drone uçuş boyunca gözünüzün önünde olmalı <cite>(107.37)</cite>.</li>
<li><b>Gece:</b> açık kategoride gece uçuşu yasak <cite>(107.35)</cite>.</li>
<li><b>Havalimanı:</b> kontrollü havalimanına 8 km içinde yasak <cite>(107.10)</cite>.</li>
<li><b>İnsanlar:</b> ilgisiz kişilerden 30 m uzak, kalabalıkların üzerinde değil <cite>(107.10)</cite>.</li>
<li><b>Fotoğraf ve harita çekimi:</b> önceden onay gerekir <cite>(107.8)</cite>.</li>
<li><b>Remote ID:</b> 1 Ocak 2026’dan beri zorunlu <cite>(107.302)</cite>.</li></ul>
<h2>Kayıt</h2><p>Drone kaydı <cite>(107.15)</cite> ve işletme izni <cite>(107.17)</cite> GACA’nın uas.gaca.gov.sa platformunda yapılır.</p>
<h2>Suudi drone lisansı nasıl alınır?</h2>
<ol><li>18 yaş, güvenlik onayı, İngilizce okuma ve konuşma <cite>(107.65)</cite>.</li>
<li>uas.gaca.gov.sa’da başvuru, ardından güvenlik kontrolü.</li>
<li>60 soruluk İngilizce sınav, geçme notu %75 <cite>(107.73)</cite>.</li>
<li>Kalırsanız 14 gün sonra yüz yüze tekrar sınav.</li>
<li>Her 24 ayda bir bilgi yenileme <cite>(107.71)</cite>.</li></ol>
{{CTA}}'''
SA_FAQ = [('Suudi Arabistan’da drone uçurmak için lisans gerekir mi?', 'Evet: drone kaydı ve işletme izni uas.gaca.gov.sa’da yapılır, pilot da sınavı geçtikten sonra GACA uzaktan pilot sertifikası alır.'),
          ('Suudi drone sınavı hangi dilde?', 'İngilizce; 60 soru, geçme notu %75.')]

PAGES = {
 'drone-rules-kuwait': {'tr': P('drone-rules-kuwait', 'Kuveyt Drone Kuralları 2026: Uçuş Serbest mi?', 'Kuveyt drone kuralları',
     'Kuveyt’te drone yasak mı? İçişleri Bakanlığı’nın ülke geneli yasağı ve 89 sayılı 2026 kararnamesinin şartları.',
     'Kuveyt’te drone kuralları 2026', 'Sivil Havacılık · İçişleri Bakanlığı', 'Güncel yasak ve yeni kanunun şartları.', KW, KW_FAQ, G.KW_SRC, '/assets/share/kw-drone.jpg')},
 'drone-rules-qatar': {'tr': P('drone-rules-qatar', 'Katar Drone Kuralları 2026: 10 Sayılı Kanun ve Kayıt', 'Katar drone kuralları',
     'Katar’da drone kuralları: 10 sayılı 2026 Kanunu, QCAA kaydı ve lisansı, 18 yaş şartı ve belirli bölgelerde uçuş izni.',
     'Katar’da drone kuralları 2026', 'QCAA · Katar', 'Güncel durum ve başvuru yolu.', QA, QA_FAQ, G.QA_SRC, '/assets/share/qa-drone.jpg')},
 'drone-rules-bahrain': {'tr': P('drone-rules-bahrain', 'Bahreyn Drone Kuralları 2026: Drone Serbest mi?', 'Bahreyn drone kuralları',
     'Bahreyn’de drone serbest mi? Ulaştırma Bakanlığı’na göre tüm drone faaliyetleri ve onaylar yeni bir duyuruya kadar askıda.',
     'Bahreyn’de drone kuralları 2026', 'Ulaştırma Bakanlığı', 'Bakanlığın sayfasına göre güncel durum.', BH, BH_FAQ, G.BH_SRC, '/assets/share/bh-drone.jpg')},
 'drone-rules-oman': {'tr': P('drone-rules-oman', 'Umman Drone Kuralları 2026: İzin ve Serb Platformu', 'Umman drone kuralları',
     'Umman’da drone kuralları: 25 Mayıs 2026’dan beri izinler yeniden veriliyor, uçuş yalnızca Serb platformundaki yeşil bölgelerde.',
     'Umman’da drone kuralları 2026', 'Sivil Havacılık Kurumu · Umman', 'İzinler ve şartlar.', OM, OM_FAQ, G.OM_SRC, '/assets/share/sa-drone.jpg')},
 'drone-rules-gulf': {'tr': P('drone-rules-gulf', 'Körfez Ülkelerinde Drone Kuralları 2026: Karşılaştırma', 'Körfez drone kuralları',
     'Suudi Arabistan, BAE, Kuveyt, Katar, Bahreyn, Umman, Mısır ve ABD’de drone kuralları tek tabloda: yetkili kurum ve Aralık 2026 durumu.',
     'Körfez, Mısır ve ABD’de drone kuralları 2026', 'Karşılaştırma · Aralık 2026', 'Nerede uçabilirsiniz ve hangi kurum yetkili?', GL, GL_FAQ, G.GL_SRC, '/assets/share/sa-drone.jpg')},
 'drone-rules-saudi-arabia': {'tr': dict(title='Suudi Arabistan Drone Lisansı 2026: GACA Kuralları, Kayıt ve Sınav', crumb='Suudi Arabistan drone kuralları',
     desc='Suudi Arabistan drone kuralları: ağırlık kategorileri, 120 m yükseklik sınırı, uas.gaca.gov.sa’da kayıt ve 60 soruluk GACA sınavı (%75 geçme notu).',
     h1='Suudi Arabistan drone kuralları ve lisansı', eyebrow='GACA · GACAR Part 107', lead='Kurallar, kayıt ve sınav, madde numaralarıyla.',
     body=SA, faq=SA_FAQ, app='waypoint', checked=S.C, sources=S.SRC, related=['drone-rules-uae', 'drone-rules-gulf'], img='/assets/share/sa-drone.jpg')},
}
