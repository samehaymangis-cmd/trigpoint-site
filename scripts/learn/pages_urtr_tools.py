# Urdu and Turkish versions of the drone GSD calculator (added 2026-12-21).
# Same formulas, default values and worked example as pages_tools2.py.
import pages_tools2 as T2

L2 = ('ur', 'tr')
GL = {
 'ur': ('کیمرہ سینسر کی چوڑائی (mm)', 'لینس کی فوکل لمبائی (mm)', 'تصویر کی چوڑائی (px)', 'تصویر کی اونچائی (px)', 'زمین سے پرواز کی بلندی (m)', 'آگے کا اوورلیپ (%)', 'سائیڈ اوورلیپ (%)', 'نقشے کا رقبہ (ہیکٹر)', 'مطلوبہ GSD (cm/px)',
        'GSD (cm/px)', 'تصویر کی چوڑائی میں کوریج (m)', 'تصویر کی لمبائی میں کوریج (m)', 'تصاویر کے درمیان فاصلہ (m)', 'پرواز کی لائنوں کے درمیان فاصلہ (m)', 'تصاویر کی تقریبی تعداد', 'مطلوبہ GSD کے لیے پرواز کی بلندی (m)'),
 'tr': ('Kamera sensör genişliği (mm)', 'Objektif odak uzaklığı (mm)', 'Görüntü genişliği (px)', 'Görüntü yüksekliği (px)', 'Yerden uçuş yüksekliği (m)', 'İleri bindirme (%)', 'Yan bindirme (%)', 'Haritalanacak alan (hektar)', 'Hedef GSD (cm/px)',
        'GSD (cm/px)', 'Uçuş yönüne dik kaplama (m)', 'Uçuş yönünde kaplama (m)', 'Fotoğraflar arası mesafe (m)', 'Uçuş hatları arası mesafe (m)', 'Yaklaşık fotoğraf sayısı', 'Hedef GSD için uçuş yüksekliği (m)'),
}

def gsd_calc(l):
    L = GL[l]
    ids = ['g-sw', 'g-f', 'g-iw', 'g-ih', 'g-h', 'g-fo', 'g-so', 'g-ha', 'g-tg']
    vals = ['13.2', '8.8', '5472', '3648', '100', '80', '70', '10', '2']
    ins = ''.join(f'<label>{L[i]}<input id="{d}" type="text" inputmode="decimal" value="{v}"></label>' for i, (d, v) in enumerate(zip(ids, vals)))
    outs = ''.join(f'<tr><td>{L[9 + i]}</td><td><output data-o="{k}"></output></td></tr>' for i, k in enumerate(['gsd', 'fw', 'fh', 'dp', 'dl', 'n', 'ht']))
    return f'<div class="lc" id="gsd"><div class="lc-in">{ins}</div><table class="lc-table">{outs}</table></div>'

GS = {
'ur': dict(title='ڈرون میپنگ GSD کیلکولیٹر: پرواز کی بلندی، اوورلیپ اور تصاویر', crumb='ڈرون GSD کیلکولیٹر',
  desc='ڈرون میپنگ کے لیے مفت کیلکولیٹر: کیمرہ اور بلندی سے GSD، تصویر کی کوریج، اوورلیپ کے حساب سے تصاویر اور لائنوں کا فاصلہ، تصاویر کی تعداد اور مطلوبہ GSD کے لیے بلندی۔',
  h1='ڈرون میپنگ کے لیے GSD کیلکولیٹر', eyebrow='فوٹوگرامیٹری · مفت ٹول', lead='سروے کی پرواز کی منصوبہ بندی کریں: GSD، کوریج، فاصلے، تصاویر کی تعداد اور مطلوبہ GSD کے لیے درکار بلندی۔',
  body='''<p><b>گراؤنڈ سیمپلنگ ڈسٹنس (GSD)</b> زمین پر تصویر کے ایک پکسل کا سائز ہے۔ یہی طے کرتا ہے کہ آپ کے آرتھوموزیک اور 3D ماڈل میں کتنی تفصیل ہوگی۔</p>
{CALC}
<h2>فارمولے</h2><ul><li><b>GSD (cm/px)</b> = سینسر کی چوڑائی (mm) × پرواز کی بلندی (m) × 100 ÷ (فوکل لمبائی (mm) × تصویر کی چوڑائی (px))</li>
<li><b>کوریج</b> = GSD × تصویر کی چوڑائی (یا اونچائی) پکسلز میں</li><li><b>تصاویر کے درمیان فاصلہ</b> = لمبائی میں کوریج × (1 − آگے کا اوورلیپ)</li><li><b>لائنوں کے درمیان فاصلہ</b> = چوڑائی میں کوریج × (1 − سائیڈ اوورلیپ)</li></ul>
<p class="lp-note">مثال (پہلے سے درج قدریں): 1 انچ اور 20 میگا پکسل کا کیمرہ (سینسر 13.2 mm، فوکل لمبائی 8.8 mm، 5472 × 3648 px) 100 میٹر پر <b>2.74 cm/px</b> کا GSD اور 150 × 100 میٹر کی کوریج دیتا ہے۔ 80% آگے اور 70% سائیڈ اوورلیپ کے ساتھ تصاویر 20 میٹر کے فاصلے پر، 45 میٹر کے فاصلے والی لائنوں پر ہوں گی، یعنی 10 ہیکٹر کے لیے تقریباً 112 تصاویر۔ 2 cm GSD کے لیے تقریباً 73 میٹر پر اڑائیں۔</p>
<h2>کتنا اوورلیپ؟</h2><p>Pix4D عام نقشہ سازی کے لیے کم از کم <b>75% آگے</b> اور <b>60% سائیڈ</b> اوورلیپ تجویز کرتا ہے؛ جنگل، فصلوں اور پانی کے لیے زیادہ چاہیے۔ تصاویر کی تعداد مستطیل رقبے کا اندازہ ہے؛ کناروں پر اضافی لائنیں رکھیں۔</p>
<p>منصوبہ بندی سے پہلے اپنے ملک میں زیادہ سے زیادہ اجازت شدہ بلندی چیک کریں: <a href="/learn/ur/drone-rules-usa">امریکہ</a>، <a href="/learn/ur/drone-rules-saudi-arabia">سعودی عرب</a>، <a href="/learn/ur/drone-rules-uae">متحدہ عرب امارات</a>، <a href="/learn/ur/drone-rules-egypt">مصر</a>۔</p>{{CTA}}''',
  faq=[('نقشہ سازی کے لیے کون سا GSD اچھا ہے؟', 'یہ کام پر منحصر ہے: سائٹ سروے میں چند سینٹی میٹر فی پکسل عام ہے، اور حاصل ہونے والی درستگی عموماً GSD کا 1 سے 3 گنا ہوتی ہے۔'), ('کیا نیچے اڑنے سے GSD بہتر ہوتا ہے؟', 'جی ہاں۔ GSD بلندی کے تناسب سے بدلتا ہے: آدھی بلندی پر آدھا GSD، لیکن تقریباً چار گنا زیادہ تصاویر۔')]),
'tr': dict(title='Drone haritalama GSD hesaplayıcı: uçuş yüksekliği, bindirme ve fotoğraf sayısı', crumb='Drone GSD hesaplayıcı',
  desc='Drone haritalama için ücretsiz hesaplayıcı: kamera ve yükseklikten GSD, görüntü kaplaması, bindirmeye göre fotoğraf ve hat aralığı, fotoğraf sayısı ve hedef GSD için yükseklik.',
  h1='Drone haritalama için GSD hesaplayıcı', eyebrow='Fotogrametri · ücretsiz araç', lead='Bir ölçü uçuşu planlayın: GSD, kaplama, aralıklar, fotoğraf sayısı ve hedef GSD için gereken yükseklik.',
  body='''<p><b>Yer örnekleme aralığı (GSD)</b>, görüntüdeki bir pikselin yerdeki boyutudur. Ortomozaiğinizin ve 3B modelinizin ne kadar ayrıntılı olacağını belirler.</p>
{CALC}
<h2>Formüller</h2><ul><li><b>GSD (cm/px)</b> = sensör genişliği (mm) × uçuş yüksekliği (m) × 100 ÷ (odak uzaklığı (mm) × görüntü genişliği (px))</li>
<li><b>Kaplama</b> = GSD × piksel cinsinden görüntü genişliği (veya yüksekliği)</li><li><b>Fotoğraflar arası mesafe</b> = uçuş yönünde kaplama × (1 − ileri bindirme)</li><li><b>Hatlar arası mesafe</b> = dik kaplama × (1 − yan bindirme)</li></ul>
<p class="lp-note">Örnek (varsayılan değerler): 1 inç, 20 MP bir kamera (13,2 mm sensör, 8,8 mm odak uzaklığı, 5472 × 3648 px) 100 m’de <b>2,74 cm/px</b> GSD ve 150 × 100 m kaplama verir. %80 ileri ve %70 yan bindirmeyle fotoğraflar 20 m arayla, 45 m aralıklı hatlar üzerinde çekilir; 10 ha için yaklaşık 112 fotoğraf. 2 cm GSD için yaklaşık 73 m’de uçun.</p>
<h2>Ne kadar bindirme?</h2><p>Pix4D genel haritalama için en az <b>%75 ileri</b> ve <b>%60 yan</b> bindirme öneriyor; orman, tarla ve su daha fazlasını ister. Fotoğraf sayısı dikdörtgen bir alan için tahmindir; kenarlara ek hat koyun.</p>
<p>Planlamadan önce ülkenizde izin verilen en yüksek irtifayı kontrol edin: <a href="/learn/tr/drone-rules-usa">ABD</a>, <a href="/learn/tr/drone-rules-saudi-arabia">Suudi Arabistan</a>, <a href="/learn/tr/drone-rules-uae">BAE</a>, <a href="/learn/tr/drone-rules-egypt">Mısır</a>.</p>{{CTA}}''',
  faq=[('Haritalama için hangi GSD uygundur?', 'İşe bağlıdır: şantiye ölçülerinde piksel başına birkaç santimetre yaygındır ve ulaşılabilir doğruluk genelde GSD’nin 1 ila 3 katıdır.'), ('Daha alçaktan uçmak GSD’yi iyileştirir mi?', 'Evet. GSD yükseklikle orantılıdır: yarı yükseklikte yarı GSD, ama yaklaşık dört kat fazla fotoğraf.')]),
}

PAGES = {
 'gsd-calculator': {l: dict(title=GS[l]['title'], crumb=GS[l]['crumb'], desc=GS[l]['desc'], h1=GS[l]['h1'], eyebrow=GS[l]['eyebrow'], lead=GS[l]['lead'],
    body=GS[l]['body'].replace('{CALC}', gsd_calc(l)), faq=GS[l]['faq'], app='waypoint', checked=T2.C, sources=[T2.PIX4D],
    related=['drone-practice-test', 'drone-gaussian-splatting', 'drone-rules-saudi-arabia', 'land-area-calculator']) for l in L2},
}
