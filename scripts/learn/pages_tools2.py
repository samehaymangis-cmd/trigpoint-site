# Batch 2: GISP practice test, drone survey flight planner (GSD), PERT calculator.
# GSD and PERT are pure formulas; the worked examples were run in the page's own calculator on 2026-12-15.
from src import *
C = '2026-12-15'
PIX4D = ('Pix4D — Best practices for image acquisition', 'https://support.pix4d.com/hc/best-practices-for-image-acquisition-and-photogrammetry')

def Q(q, o, a, why):
    return dict(q=q, o=o, a=a, why=why)

# ---------------- GISP practice test ----------------
GQ = {
'en': [
 Q('“Everything is related to everything else, but near things are more related than distant things” is known as…', ['Tobler’s First Law of Geography', 'The modifiable areal unit problem', 'Snow’s law', 'Moran’s I'], 0, 'This is Waldo Tobler’s First Law of Geography, the basis for spatial autocorrelation and interpolation.'),
 Q('Which ellipsoid does the NAD83 datum use?', ['Clarke 1866', 'WGS 84', 'GRS80', 'International 1924'], 2, 'NAD83 uses GRS80; NAD27 used Clarke 1866. GRS80 and WGS 84 differ by a fraction of a millimetre in the semi-minor axis.'),
 Q('In vector GIS, topology describes…', ['Elevation of features', 'Spatial relationships such as adjacency, connectivity and containment', 'The colour scheme of a layer', 'The file format'], 1, 'Topology stores how features relate: which polygons share a border, which lines connect, what lies inside what.'),
 Q('Which classification method puts roughly the same number of features in each class?', ['Equal interval', 'Natural breaks (Jenks)', 'Quantile', 'Standard deviation'], 2, 'Quantile classification divides features into classes with equal counts.'),
 Q('A choropleth map of population by district should usually show…', ['Raw population counts', 'A normalized value such as people per km²', 'District names only', 'Elevation'], 1, 'Larger districts would look important just for their size, so choropleths use rates or densities.'),
 Q('Which GNSS technique gives centimetre-level positions in real time using corrections from a base station?', ['Autonomous single-point', 'RTK', 'Differential with code only', 'Dead reckoning'], 1, 'Real-Time Kinematic (RTK) uses carrier-phase corrections from a base or network for centimetre accuracy.'),
 Q('Airborne LiDAR measures distance by…', ['Stereo parallax between photos', 'The travel time of laser pulses', 'Radar backscatter phase only', 'Thermal emission'], 1, 'LiDAR times each laser pulse out and back to compute range.'),
 Q('You reproject a land-cover raster (class codes). Which resampling method should you use?', ['Bilinear', 'Cubic convolution', 'Nearest neighbour', 'Average'], 2, 'Nearest neighbour keeps the original class values; the others would invent codes that are averages.'),
 Q('Turning street addresses into map coordinates is called…', ['Georeferencing', 'Geocoding', 'Rubber sheeting', 'Digitizing'], 1, 'Geocoding matches addresses to locations. Georeferencing aligns an image or scanned map to coordinates.'),
 Q('Which overlay keeps only the areas common to both input layers?', ['Union', 'Intersect', 'Erase', 'Merge'], 1, 'Intersect outputs only overlapping areas; Union keeps everything from both.'),
 Q('Which interpolation method also gives a statistical estimate of prediction error?', ['IDW', 'Natural neighbour', 'Kriging', 'Spline'], 2, 'Kriging is geostatistical and produces a prediction standard error surface.'),
 Q('PostGIS spatial indexes are usually built with which index type?', ['B-tree', 'Hash', 'GiST', 'Bitmap'], 2, 'PostGIS uses GiST (an R-tree–style index) for geometry columns.'),
 Q('Which OGC web service returns vector features rather than map images?', ['WMS', 'WMTS', 'WFS', 'WCS'], 2, 'WFS serves features; WMS and WMTS serve images; WCS serves coverages such as rasters.'),
 Q('Which open OGC format stores vector and raster data in a single SQLite file?', ['Shapefile', 'GeoPackage', 'KML', 'GeoJSON'], 1, 'GeoPackage (.gpkg) is an OGC standard built on SQLite.'),
 Q('Horizontal positional accuracy is most often reported as…', ['Mean elevation', 'RMSE', 'Kappa', 'R²'], 1, 'Root Mean Square Error against independent check points is the usual measure, for example in ASPRS standards.'),
],
'ar': [
 Q('مقولة «كل شيء مرتبط بكل شيء، لكن الأشياء القريبة أكثر ارتباطًا من البعيدة» اسمها…', ['قانون توبلر الأول للجغرافيا', 'مشكلة الوحدة المساحية القابلة للتعديل', 'قانون سنو', 'مؤشر موران'], 0, 'ده قانون والدو توبلر الأول، وهو أساس الارتباط الذاتي المكاني والاستيفاء.'),
 Q('داتم NAD83 بيستخدم أنهي إليبسويد؟', ['Clarke 1866', 'WGS 84', 'GRS80', 'International 1924'], 2, 'NAD83 على GRS80، وNAD27 كان على Clarke 1866. والفرق بين GRS80 وWGS 84 أقل من مليمتر.'),
 Q('الطوبولوجي في البيانات الخطية (Vector) بيوصف…', ['ارتفاع العناصر', 'العلاقات المكانية زي التجاور والاتصال والاحتواء', 'ألوان الطبقة', 'صيغة الملف'], 1, 'الطوبولوجي بيحفظ مين جنب مين، وأنهي خطوط متصلة، وإيه جوه إيه.'),
 Q('أنهي طريقة تصنيف بتحط تقريبًا نفس عدد العناصر في كل فئة؟', ['الفترات المتساوية', 'الفواصل الطبيعية (Jenks)', 'الربيعيات (Quantile)', 'الانحراف المعياري'], 2, 'Quantile بيقسم العناصر لفئات فيها نفس العدد.'),
 Q('خريطة كوروبليث للسكان حسب الحي المفروض تعرض غالبًا…', ['عدد السكان الخام', 'قيمة منسوبة زي عدد السكان لكل كم²', 'أسماء الأحياء بس', 'الارتفاع'], 1, 'الأحياء الكبيرة هتبان مهمة بسبب مساحتها بس، فالكوروبليث بيستخدم معدلات أو كثافات.'),
 Q('أنهي طريقة GNSS بتدي دقة سنتيمترات لحظيًا بتصحيحات من محطة أساس؟', ['الرصد المنفرد', 'RTK', 'التفاضلي بالكود بس', 'الملاحة التقديرية'], 1, 'RTK بيستخدم تصحيحات طور الموجة الحاملة من محطة أساس أو شبكة للوصول لدقة سنتيمترات.'),
 Q('الليدار الجوي بيقيس المسافة عن طريق…', ['البارالاكس بين الصور', 'زمن رحلة نبضة الليزر', 'طور الرادار بس', 'الانبعاث الحراري'], 1, 'الليدار بيحسب زمن ذهاب ورجوع كل نبضة ليزر ومنه المسافة.'),
 Q('هتعيد إسقاط راستر غطاء أرضي (أكواد فئات). تستخدم أنهي طريقة Resampling؟', ['Bilinear', 'Cubic convolution', 'Nearest neighbour', 'Average'], 2, 'Nearest neighbour بيحافظ على قيم الفئات الأصلية، والباقي هيطلع أكواد متوسطة مالهاش معنى.'),
 Q('تحويل عناوين الشوارع لإحداثيات على الخريطة اسمه…', ['Georeferencing', 'Geocoding', 'Rubber sheeting', 'Digitizing'], 1, 'Geocoding بيطابق العناوين بالمواقع، أما Georeferencing فهو ربط صورة أو خريطة ممسوحة بالإحداثيات.'),
 Q('أنهي عملية تراكب بتحتفظ بالمناطق المشتركة بين الطبقتين بس؟', ['Union', 'Intersect', 'Erase', 'Merge'], 1, 'Intersect بيطلع الأجزاء المتداخلة بس، وUnion بيحتفظ بكل حاجة من الطبقتين.'),
 Q('أنهي طريقة استيفاء بتدي كمان تقدير إحصائي لخطأ التنبؤ؟', ['IDW', 'Natural neighbour', 'Kriging', 'Spline'], 2, 'الكريجنج طريقة جيوإحصائية وبتطلع سطح للخطأ المعياري للتنبؤ.'),
 Q('الفهارس المكانية في PostGIS غالبًا بتتعمل بأنهي نوع؟', ['B-tree', 'Hash', 'GiST', 'Bitmap'], 2, 'PostGIS بيستخدم GiST (فهرس شبه R-tree) لأعمدة الأشكال الهندسية.'),
 Q('أنهي خدمة ويب من OGC بترجّع عناصر خطية مش صور خرائط؟', ['WMS', 'WMTS', 'WFS', 'WCS'], 2, 'WFS بيرجّع عناصر، وWMS وWMTS صور، وWCS بيانات تغطية زي الراستر.'),
 Q('أنهي صيغة مفتوحة من OGC بتخزن بيانات Vector وراستر في ملف SQLite واحد؟', ['Shapefile', 'GeoPackage', 'KML', 'GeoJSON'], 1, 'GeoPackage (.gpkg) معيار OGC مبني على SQLite.'),
 Q('دقة الموقع الأفقية غالبًا بتتقاس بـ…', ['متوسط الارتفاع', 'RMSE', 'Kappa', 'R²'], 1, 'جذر متوسط مربع الخطأ (RMSE) مقابل نقاط تحقق مستقلة هو المقياس المعتاد، زي معايير ASPRS.'),
],
}

GT = {
'en': dict(title='Free GISP Practice Test: 15 Sample Questions with Explanations', crumb='GISP practice test',
  desc='Free GISP practice test: 15 sample questions across the GISCI knowledge areas (datums, cartography, GNSS, LiDAR, overlay, kriging, PostGIS, OGC services) with explanations. Pass mark and exam facts checked with GISCI.',
  h1='GISP practice test: 15 free questions', eyebrow='GISP · free practice', lead='One or two questions from each GISCI knowledge area, with a short explanation after every answer.',
  intro='These are original questions written to the GISCI knowledge areas, not questions from the real exam. The real exam has 100 scored questions in 4 hours and is graded as a scaled score of 73 to pass, so your percentage here is only a rough guide.',
  more='Want the full picture first? Read the <a href="/learn/en/gisp-exam-guide">GISP exam guide</a>.'),
'ar': dict(title='اختبار GISP تجريبي مجاني: 15 سؤال بالشرح العربي', crumb='اختبار GISP التجريبي',
  desc='اختبار GISP تجريبي مجاني: 15 سؤال من محاور GISCI (الداتم، الكارتوجرافيا، GNSS، الليدار، التراكب، الكريجنج، PostGIS، خدمات OGC) مع شرح عربي لكل إجابة، ومعلومات الامتحان متراجعة من GISCI.',
  h1='اختبار GISP تجريبي: 15 سؤال مجانًا', eyebrow='GISP · تدريب مجاني', lead='سؤال أو اتنين من كل محور من محاور GISCI، وبعد كل إجابة شرح قصير بالعربي.',
  intro='الأسئلة دي مكتوبة على محاور GISCI، ومش أسئلة من الامتحان الحقيقي. الامتحان الحقيقي 100 سؤال محسوب في 4 ساعات، والنجاح بدرجة موزونة 73، فالنسبة هنا مؤشر تقريبي بس. الأسئلة بالإنجليزي في الامتحان، فخليك متعود على المصطلحات.',
  more='عايز الصورة الكاملة الأول؟ اقرا <a href="/learn/ar/gisp-exam-guide">دليل امتحان GISP</a>.'),
}

PAGES = {'gisp-practice-test': {l: dict(title=t['title'], crumb=t['crumb'], desc=t['desc'], h1=t['h1'], eyebrow=t['eyebrow'], lead=t['lead'],
    body=f'<p>{t["intro"]}</p>{{{{QUIZ:main}}}}<p>{t["more"]}</p>{{{{CTA}}}}', quizzes={'main': GQ[l]}, pass_=0.73, app='gisp', checked=C,
    sources=[GISCI_INFO, GISCI_ECM], related=['gisp-exam-guide', 'convert-wgs84-to-utm', 'land-area-calculator']) for l, t in GT.items()}}
for p in PAGES['gisp-practice-test'].values():
    p['pass'] = p.pop('pass_')

# ---------------- GSD / survey flight planner ----------------
def gsd_calc(l):
    L = {'en': ('Camera sensor width (mm)', 'Lens focal length (mm)', 'Image width (px)', 'Image height (px)', 'Flight height above ground (m)', 'Front overlap (%)', 'Side overlap (%)', 'Area to map (hectares)', 'Target GSD (cm/px)',
                'GSD (cm/px)', 'Footprint across track (m)', 'Footprint along track (m)', 'Distance between photos (m)', 'Distance between flight lines (m)', 'Approximate number of photos', 'Flight height for the target GSD (m)'),
         'ar': ('عرض حساس الكاميرا (مم)', 'البعد البؤري للعدسة (مم)', 'عرض الصورة (بكسل)', 'ارتفاع الصورة (بكسل)', 'ارتفاع الطيران فوق الأرض (م)', 'التداخل الأمامي (%)', 'التداخل الجانبي (%)', 'مساحة المنطقة (هكتار)', 'الدقة المطلوبة GSD (سم/بكسل)',
                'GSD (سم/بكسل)', 'عرض التغطية للصورة (م)', 'طول التغطية للصورة (م)', 'المسافة بين الصور (م)', 'المسافة بين خطوط الطيران (م)', 'عدد الصور تقريبًا', 'الارتفاع المطلوب للدقة دي (م)')}[l]
    ids = ['g-sw', 'g-f', 'g-iw', 'g-ih', 'g-h', 'g-fo', 'g-so', 'g-ha', 'g-tg']
    vals = ['13.2', '8.8', '5472', '3648', '100', '80', '70', '10', '2']
    ins = ''.join(f'<label>{L[i]}<input id="{d}" type="text" inputmode="decimal" value="{v}"></label>' for i, (d, v) in enumerate(zip(ids, vals)))
    outs = ''.join(f'<tr><td>{L[9 + i]}</td><td><output data-o="{k}"></output></td></tr>' for i, k in enumerate(['gsd', 'fw', 'fh', 'dp', 'dl', 'n', 'ht']))
    return f'<div class="lc" id="gsd"><div class="lc-in">{ins}</div><table class="lc-table">{outs}</table></div>'

GS = {
'en': dict(title='Drone Mapping GSD Calculator: Flight Height, Overlap and Photo Count', crumb='Drone GSD calculator',
  desc='Free drone mapping calculator: ground sampling distance (GSD) from camera and flight height, image footprint, photo and flight-line spacing for your overlap, photo count for an area, and the height for a target GSD.',
  h1='Drone mapping GSD calculator', eyebrow='Photogrammetry · free tool', lead='Plan a survey flight: GSD, footprint, overlap spacing, number of photos, and the height you need for a target GSD.',
  body='''<p>The <b>ground sampling distance (GSD)</b> is the size of one image pixel on the ground. It sets how much detail your orthomosaic and 3D model can show.</p>
{CALC}
<h2>The formulas</h2><ul><li><b>GSD (cm/px)</b> = sensor width (mm) × flight height (m) × 100 ÷ (focal length (mm) × image width (px))</li>
<li><b>Footprint</b> = GSD × image width (or height) in pixels</li><li><b>Distance between photos</b> = footprint along track × (1 − front overlap)</li><li><b>Distance between flight lines</b> = footprint across track × (1 − side overlap)</li></ul>
<p class="lp-note">Worked example (the default values): a 1-inch 20 MP camera (13.2 mm sensor width, 8.8 mm lens, 5472 × 3648 px) at 100 m gives a GSD of <b>2.74 cm/px</b> and a footprint of 150 × 100 m. With 80% front and 70% side overlap, photos are 20 m apart on lines 45 m apart, about 112 photos for 10 ha. For a 2 cm GSD fly at about 73 m.</p>
<h2>How much overlap?</h2><p>Pix4D recommends at least <b>75% front</b> and <b>60% side</b> overlap for general mapping; forests, crops and water need more. The photo count here is an estimate for a rectangular area; add extra lines around the edges.</p>
<p>Check the height limit in your country before you plan: <a href="/learn/en/drone-rules-usa">USA</a>, <a href="/learn/en/drone-rules-saudi-arabia">Saudi Arabia</a>, <a href="/learn/en/drone-rules-uae">UAE</a>, <a href="/learn/en/drone-rules-egypt">Egypt</a>.</p>{{CTA}}''',
  faq=[('What is a good GSD for mapping?', 'It depends on the job: a few centimetres per pixel is common for site surveys, and the accuracy you can reach is usually 1 to 3 times the GSD.'), ('Does flying lower improve GSD?', 'Yes. GSD scales directly with height: half the height gives half the GSD, but four times as many photos.')]),
'ar': dict(title='حاسبة GSD للدرون: ارتفاع الطيران والتداخل وعدد الصور للمسح الجوي', crumb='حاسبة GSD للدرون',
  desc='حاسبة مجانية لتخطيط طيران المسح بالدرون: دقة البكسل على الأرض GSD من الكاميرا والارتفاع، ومساحة تغطية الصورة، والمسافة بين الصور وبين خطوط الطيران حسب التداخل، وعدد الصور، والارتفاع المطلوب لدقة معينة.',
  h1='حاسبة GSD لتخطيط طيران المسح بالدرون', eyebrow='فوتوجرامتري · أداة مجانية', lead='خطط طيرانك: الـ GSD، وتغطية الصورة، والمسافات حسب التداخل، وعدد الصور، والارتفاع اللي يديك الدقة المطلوبة.',
  body='''<p><b>GSD (Ground Sampling Distance)</b> هو حجم البكسل الواحد على الأرض، وهو اللي بيحدد التفاصيل اللي هتظهر في الأورثوموزاييك والموديل التلاتي الأبعاد.</p>
{CALC}
<h2>المعادلات</h2><ul><li><b>GSD (سم/بكسل)</b> = عرض الحساس (مم) × ارتفاع الطيران (م) × 100 ÷ (البعد البؤري (مم) × عرض الصورة بالبكسل)</li>
<li><b>تغطية الصورة</b> = GSD × عرض (أو ارتفاع) الصورة بالبكسل</li><li><b>المسافة بين الصور</b> = طول التغطية × (1 − التداخل الأمامي)</li><li><b>المسافة بين الخطوط</b> = عرض التغطية × (1 − التداخل الجانبي)</li></ul>
<p class="lp-note">مثال محلول (القيم الافتراضية): كاميرا 1 بوصة 20 ميجابكسل (عرض حساس 13.2 مم، عدسة 8.8 مم، 5472 × 3648 بكسل) على ارتفاع 100 م بتدي GSD حوالي <b>2.74 سم/بكسل</b> وتغطية 150 × 100 م. بتداخل أمامي 80% وجانبي 70% الصور كل 20 م والخطوط كل 45 م، يعني حوالي 112 صورة لـ 10 هكتار. ولو عايز GSD 2 سم طير على حوالي 73 م.</p>
<h2>التداخل كام؟</h2><p>Pix4D بتنصح بتداخل أمامي <b>75%</b> على الأقل وجانبي <b>60%</b> على الأقل في الحالات العادية، والغابات والزراعات والمياه محتاجة أكتر. عدد الصور هنا تقديري لمنطقة مستطيلة، فزوّد خطوط على الأطراف.</p>
<p>راجع حد الارتفاع المسموح في بلدك قبل ما تخطط: <a href="/learn/ar/drone-rules-saudi-arabia">السعودية</a>، <a href="/learn/ar/drone-rules-uae">الإمارات</a>، <a href="/learn/ar/drone-rules-egypt">مصر</a>، <a href="/learn/ar/drone-rules-usa">أمريكا</a>.</p>{{CTA}}''',
  faq=[('الـ GSD المناسب للمسح كام؟', 'حسب الشغل: كام سنتيمتر للبكسل شائع في رفع المواقع، والدقة اللي بتوصلها غالبًا من 1 لـ 3 أضعاف الـ GSD.'), ('لو طرت أوطى الـ GSD هيتحسن؟', 'أيوة، الـ GSD بيتناسب مع الارتفاع: نص الارتفاع يدي نص الـ GSD، بس عدد الصور يبقى حوالي 4 أضعاف.')]),
}
PAGES['gsd-calculator'] = {l: dict(title=t['title'], crumb=t['crumb'], desc=t['desc'], h1=t['h1'], eyebrow=t['eyebrow'], lead=t['lead'],
    body=t['body'].replace('{CALC}', gsd_calc(l)), faq=t['faq'], app='waypoint', checked=C, sources=[PIX4D],
    related=['drone-practice-test', 'drone-gaussian-splatting', 'drone-rules-saudi-arabia', 'land-area-calculator']) for l, t in GS.items()}

# ---------------- PERT calculator ----------------
PL = {  # labels: O, M, P, E (beta), triangular, SD, variance, range 68, 95, 99.7, unit
 'en': ('Optimistic (O)', 'Most likely (M)', 'Pessimistic (P)', 'PERT (beta) estimate E = (O + 4M + P) ÷ 6', 'Triangular estimate (O + M + P) ÷ 3', 'Standard deviation σ = (P − O) ÷ 6', 'Variance σ²', 'About 68% (E ± 1σ)', 'About 95% (E ± 2σ)', 'About 99.7% (E ± 3σ)', 'to'),
 'ar': ('المتفائل (O)', 'الأكثر احتمالًا (M)', 'المتشائم (P)', 'تقدير PERT (بيتا) E = (O + 4M + P) ÷ 6', 'التقدير المثلثي (O + M + P) ÷ 3', 'الانحراف المعياري σ = (P − O) ÷ 6', 'التباين σ²', 'حوالي 68% (E ± 1σ)', 'حوالي 95% (E ± 2σ)', 'حوالي 99.7% (E ± 3σ)', 'إلى'),
 'tr': ('İyimser (O)', 'En olası (M)', 'Kötümser (P)', 'PERT (beta) tahmini E = (O + 4M + P) ÷ 6', 'Üçgen tahmin (O + M + P) ÷ 3', 'Standart sapma σ = (P − O) ÷ 6', 'Varyans σ²', 'Yaklaşık %68 (E ± 1σ)', 'Yaklaşık %95 (E ± 2σ)', 'Yaklaşık %99,7 (E ± 3σ)', '–'),
 'fr': ('Optimiste (O)', 'Plus probable (M)', 'Pessimiste (P)', 'Estimation PERT (bêta) E = (O + 4M + P) ÷ 6', 'Estimation triangulaire (O + M + P) ÷ 3', 'Écart type σ = (P − O) ÷ 6', 'Variance σ²', 'Environ 68 % (E ± 1σ)', 'Environ 95 % (E ± 2σ)', 'Environ 99,7 % (E ± 3σ)', 'à'),
 'de': ('Optimistisch (O)', 'Wahrscheinlichst (M)', 'Pessimistisch (P)', 'PERT-Schätzung (Beta) E = (O + 4M + P) ÷ 6', 'Dreiecksschätzung (O + M + P) ÷ 3', 'Standardabweichung σ = (P − O) ÷ 6', 'Varianz σ²', 'Etwa 68 % (E ± 1σ)', 'Etwa 95 % (E ± 2σ)', 'Etwa 99,7 % (E ± 3σ)', 'bis'),
 'ur': ('پرامید (O)', 'سب سے زیادہ ممکن (M)', 'مایوس کن (P)', 'PERT (بیٹا) تخمینہ E = (O + 4M + P) ÷ 6', 'مثلثی تخمینہ (O + M + P) ÷ 3', 'معیاری انحراف σ = (P − O) ÷ 6', 'تغیر σ²', 'تقریباً 68% (E ± 1σ)', 'تقریباً 95% (E ± 2σ)', 'تقریباً 99.7% (E ± 3σ)', 'سے'),
 'es': ('Optimista (O)', 'Más probable (M)', 'Pesimista (P)', 'Estimación PERT (beta) E = (O + 4M + P) ÷ 6', 'Estimación triangular (O + M + P) ÷ 3', 'Desviación estándar σ = (P − O) ÷ 6', 'Varianza σ²', 'Aprox. 68 % (E ± 1σ)', 'Aprox. 95 % (E ± 2σ)', 'Aprox. 99,7 % (E ± 3σ)', 'a'),
}
def pert_calc(l):
    L = PL[l]
    ins = ''.join(f'<label>{L[i]}<input id="{d}" type="text" inputmode="decimal" value="{v}"></label>' for i, (d, v) in enumerate([('p-o', '4'), ('p-m', '6'), ('p-p', '14')]))
    rows = (f'<tr><td>{L[3]}</td><td><output data-o="e"></output></td></tr><tr><td>{L[4]}</td><td><output data-o="t"></output></td></tr>'
            f'<tr><td>{L[5]}</td><td><output data-o="sd"></output></td></tr><tr><td>{L[6]}</td><td><output data-o="var"></output></td></tr>' +
            ''.join(f'<tr><td>{L[7 + i]}</td><td><output data-o="r{i + 1}a"></output> {L[10]} <output data-o="r{i + 1}b"></output></td></tr>' for i in range(3)))
    return f'<div class="lc" id="pert"><div class="lc-in">{ins}</div><table class="lc-table">{rows}</table></div>'

PT = {
'en': dict(title='PERT Calculator: Three-Point Estimate, Standard Deviation and Ranges (PMP)', crumb='PERT calculator',
  desc='Free PERT three-point estimating calculator for PMP: beta (O + 4M + P) / 6 and triangular estimates, standard deviation, variance and 68/95/99.7% ranges, with a worked example.',
  h1='PERT three-point estimate calculator', eyebrow='PMP · free tool', lead='Enter optimistic, most likely and pessimistic estimates to get the PERT and triangular estimates, σ and confidence ranges.',
  text='<p>Three-point estimating turns uncertainty into numbers. The PMP exam expects you to know both the <b>beta (PERT)</b> and the <b>triangular</b> formulas and which one a question asks for.</p>{CALC}<p class="lp-note">Worked example (the default values): O = 4, M = 6, P = 14 days gives E = (4 + 24 + 14) ÷ 6 = <b>7 days</b>, triangular 8 days, σ = 10 ÷ 6 ≈ 1.67, so about 95% of outcomes fall between 3.67 and 10.33 days.</p><p>Also see the <a href="/learn/en/pmp-evm-calculator">EVM calculator</a> and the <a href="/learn/en/pmp-exam-2026">PMP 2026 exam guide</a>.</p>{{CTA}}',
  faq=[('What is the PERT formula?', 'E = (O + 4M + P) ÷ 6, with standard deviation (P − O) ÷ 6.'), ('When do I use the triangular estimate?', 'When a question asks for a simple average of the three estimates: (O + M + P) ÷ 3.')]),
'ar': dict(title='حاسبة PERT: التقدير الثلاثي والانحراف المعياري (PMP)', crumb='حاسبة PERT',
  desc='حاسبة PERT مجانية لطلاب PMP: التقدير الثلاثي بيتا (O + 4M + P) ÷ 6 والمثلثي، والانحراف المعياري والتباين ونطاقات 68 و95 و99.7%، مع مثال محلول.',
  h1='حاسبة PERT للتقدير الثلاثي', eyebrow='PMP · أداة مجانية', lead='اكتب التقدير المتفائل والأكثر احتمالًا والمتشائم، تطلع لك تقدير PERT والمثلثي والانحراف المعياري ونطاقات الثقة.',
  text='<p>التقدير الثلاثي بيحوّل عدم اليقين لأرقام. امتحان PMP بيتوقع إنك تعرف معادلة <b>بيتا (PERT)</b> والمعادلة <b>المثلثية</b> وتفرّق السؤال طالب أنهي واحدة.</p>{CALC}<p class="lp-note">مثال محلول (القيم الافتراضية): O = 4 وM = 6 وP = 14 يوم يدي E = (4 + 24 + 14) ÷ 6 = <b>7 أيام</b>، والمثلثي 8 أيام، وσ = 10 ÷ 6 ≈ 1.67، يعني حوالي 95% من النتائج بين 3.67 و10.33 يوم.</p><p>شوف كمان <a href="/learn/ar/pmp-evm-calculator">حاسبة القيمة المكتسبة EVM</a> و<a href="/learn/ar/pmp-exam-2026">دليل امتحان PMP 2026</a>.</p>{{CTA}}',
  faq=[('معادلة PERT إيه؟', 'E = (O + 4M + P) ÷ 6، والانحراف المعياري (P − O) ÷ 6.'), ('إمتى أستخدم التقدير المثلثي؟', 'لما السؤال يطلب متوسط بسيط للتلات تقديرات: (O + M + P) ÷ 3.')]),
'tr': dict(title='PERT Hesaplayıcı: Üç Noktalı Tahmin ve Standart Sapma (PMP)', crumb='PERT hesaplayıcı',
  desc='PMP için ücretsiz PERT hesaplayıcı: beta (O + 4M + P) / 6 ve üçgen tahmin, standart sapma, varyans ve %68/%95/%99,7 aralıkları, örnekli.',
  h1='PERT üç noktalı tahmin hesaplayıcı', eyebrow='PMP · ücretsiz araç', lead='İyimser, en olası ve kötümser tahminleri girin; PERT ve üçgen tahmini, σ ve güven aralıklarını görün.',
  text='<p>PMP sınavı hem <b>beta (PERT)</b> hem de <b>üçgen</b> formülünü bilmenizi bekler.</p>{CALC}<p class="lp-note">Örnek: O = 4, M = 6, P = 14 gün → E = <b>7 gün</b>, üçgen 8 gün, σ ≈ 1,67.</p><p>Ayrıca: <a href="/learn/tr/pmp-evm-calculator">EVM hesaplayıcı</a>, <a href="/learn/tr/pmp-exam-2026">PMP 2026 sınavı</a>.</p>{{CTA}}',
  faq=[('PERT formülü nedir?', 'E = (O + 4M + P) ÷ 6; standart sapma (P − O) ÷ 6.')]),
'ur': dict(title='PERT کیلکولیٹر: تین نکاتی تخمینہ اور معیاری انحراف (PMP)', crumb='PERT کیلکولیٹر',
  desc='PMP کے لیے مفت PERT کیلکولیٹر: بیٹا (O + 4M + P) ÷ 6 اور مثلثی تخمینہ، معیاری انحراف، تغیر اور 68، 95 اور 99.7% کی حدیں، حل شدہ مثال کے ساتھ۔',
  h1='PERT تین نکاتی تخمینہ کیلکولیٹر', eyebrow='PMP · مفت ٹول', lead='پرامید، سب سے زیادہ ممکن اور مایوس کن تخمینہ لکھیں اور PERT، مثلثی تخمینہ، σ اور اعتماد کی حدیں دیکھیں۔',
  text='<p>PMP امتحان توقع کرتا ہے کہ آپ <b>بیٹا (PERT)</b> اور <b>مثلثی</b> دونوں فارمولے جانتے ہوں اور سمجھیں کہ سوال کون سا مانگ رہا ہے۔</p>{CALC}<p class="lp-note">حل شدہ مثال (پہلے سے بھری قدریں): O = 4، M = 6، P = 14 دن سے E = (4 + 24 + 14) ÷ 6 = <b>7 دن</b>، مثلثی 8 دن، σ = 10 ÷ 6 ≈ 1.67، یعنی تقریباً 95% نتائج 3.67 سے 10.33 دن کے درمیان۔</p><p>یہ بھی دیکھیں: <a href="/learn/ur/pmp-evm-calculator">EVM کیلکولیٹر</a> اور <a href="/learn/ur/pmp-exam-2026">PMP 2026 امتحان گائیڈ</a>۔</p>{{CTA}}',
  faq=[('PERT کا فارمولا کیا ہے؟', 'E = (O + 4M + P) ÷ 6، اور معیاری انحراف (P − O) ÷ 6۔'), ('مثلثی تخمینہ کب استعمال کریں؟', 'جب سوال تینوں تخمینوں کی سادہ اوسط مانگے: (O + M + P) ÷ 3۔')]),
'fr': dict(title='Calculateur PERT : estimation à trois points et écart type (PMP)', crumb='Calculateur PERT',
  desc='Calculateur PERT gratuit pour le PMP : estimation bêta (O + 4M + P) / 6 et triangulaire, écart type, variance et intervalles 68/95/99,7 %, avec exemple.',
  h1='Calculateur d’estimation PERT à trois points', eyebrow='PMP · outil gratuit', lead='Saisissez les estimations optimiste, plus probable et pessimiste pour obtenir PERT, triangulaire, σ et intervalles.',
  text='<p>L’examen PMP attend que vous connaissiez la formule <b>bêta (PERT)</b> et la formule <b>triangulaire</b>.</p>{CALC}<p class="lp-note">Exemple : O = 4, M = 6, P = 14 jours → E = <b>7 jours</b>, triangulaire 8 jours, σ ≈ 1,67.</p><p>Voir aussi : <a href="/learn/fr/pmp-evm-calculator">calculateur EVM</a>, <a href="/learn/fr/pmp-exam-2026">examen PMP 2026</a>.</p>{{CTA}}',
  faq=[('Quelle est la formule PERT ?', 'E = (O + 4M + P) ÷ 6 ; écart type (P − O) ÷ 6.')]),
'de': dict(title='PERT-Rechner: Dreipunktschätzung und Standardabweichung (PMP)', crumb='PERT-Rechner',
  desc='Kostenloser PERT-Rechner für die PMP-Prüfung: Beta (O + 4M + P) / 6 und Dreiecksschätzung, Standardabweichung, Varianz und 68/95/99,7 %-Bereiche, mit Beispiel.',
  h1='PERT-Rechner für die Dreipunktschätzung', eyebrow='PMP · kostenloses Tool', lead='Optimistische, wahrscheinlichste und pessimistische Schätzung eingeben und PERT, Dreieck, σ und Bereiche erhalten.',
  text='<p>Die PMP-Prüfung erwartet die <b>Beta-(PERT-)</b> und die <b>Dreiecks</b>formel.</p>{CALC}<p class="lp-note">Beispiel: O = 4, M = 6, P = 14 Tage → E = <b>7 Tage</b>, Dreieck 8 Tage, σ ≈ 1,67.</p><p>Siehe auch: <a href="/learn/de/pmp-evm-calculator">EVM-Rechner</a>, <a href="/learn/de/pmp-exam-2026">PMP-Prüfung 2026</a>.</p>{{CTA}}',
  faq=[('Wie lautet die PERT-Formel?', 'E = (O + 4M + P) ÷ 6; Standardabweichung (P − O) ÷ 6.')]),
'es': dict(title='Calculadora PERT: estimación de tres puntos y desviación estándar (PMP)', crumb='Calculadora PERT',
  desc='Calculadora PERT gratis para el PMP: estimación beta (O + 4M + P) / 6 y triangular, desviación estándar, varianza y rangos del 68/95/99,7 %, con ejemplo.',
  h1='Calculadora PERT de estimación de tres puntos', eyebrow='PMP · herramienta gratis', lead='Introduce las estimaciones optimista, más probable y pesimista para obtener PERT, triangular, σ y rangos.',
  text='<p>El examen PMP espera que conozcas la fórmula <b>beta (PERT)</b> y la <b>triangular</b>.</p>{CALC}<p class="lp-note">Ejemplo: O = 4, M = 6, P = 14 días → E = <b>7 días</b>, triangular 8 días, σ ≈ 1,67.</p><p>Ver también: <a href="/learn/es/pmp-evm-calculator">calculadora EVM</a>, <a href="/learn/es/pmp-exam-2026">examen PMP 2026</a>.</p>{{CTA}}',
  faq=[('¿Cuál es la fórmula PERT?', 'E = (O + 4M + P) ÷ 6; desviación estándar (P − O) ÷ 6.')]),
}
PAGES['pmp-pert-calculator'] = {l: dict(title=t['title'], crumb=t['crumb'], desc=t['desc'], h1=t['h1'], eyebrow=t['eyebrow'], lead=t['lead'],
    body=t['text'].replace('{CALC}', pert_calc(l)), faq=t['faq'], app='pmp', checked=C, related=['pmp-evm-calculator', 'pmp-exam-2026']) for l, t in PT.items()}
