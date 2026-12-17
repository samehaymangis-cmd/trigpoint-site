# Coordinate conversion landing pages + land area calculator.
# Every worked example was run in GeoConvert and in PROJ 9.8.1 (pyproj) on 2026-12-15 and matches to the millimetre.
C = '2026-12-15'
EPSG = lambda c: (f'EPSG:{c} — epsg.io', f'https://epsg.io/{c}')

def link(lang, q):
    return ('/tools/geoconvert?' if lang == 'ar' else f'/{lang}/tools/geoconvert?') + q

def conv(lang, d):
    t = d[lang]
    rows = ''.join(f'<tr><td>{a}</td><td dir="ltr">{b}</td></tr>' for a, b in t['ex'])
    btn = f'<p><a class="button button-dark" href="{link(lang, d["q"]).replace("&", "&amp;")}">{t["try"]}</a></p>'
    body = (f'<p>{t["intro"]}</p><h2>{t["h_sys"]}</h2><table><tr><th>{t["th"][0]}</th><th>{t["th"][1]}</th></tr>' +
            ''.join(f'<tr><td>{a}</td><td dir="ltr">{b}</td></tr>' for a, b in t['sys']) + '</table>'
            f'<h2>{t["h_ex"]}</h2><table>{rows}</table>{btn}<p class="lp-note">{t["acc"]}</p>'
            f'<h2>{t["h_how"]}</h2><ol>' + ''.join(f'<li>{s}</li>' for s in t['how']) + '</ol>{{CTA}}')
    return dict(title=t['title'], crumb=t['crumb'], desc=t['desc'], h1=t['h1'], eyebrow=t['eyebrow'], lead=t['lead'], body=body,
                faq=t['faq'], app='geoconvert', checked=C, sources=[EPSG(c) for c in d['epsg']],
                related=[s for s in ('convert-wgs84-to-utm', 'convert-ain-el-abd-to-ksa-grf17', 'convert-egypt-red-belt-wgs84', 'convert-dltm-to-wgs84', 'convert-qnd95-to-wgs84', 'state-plane-converter', 'land-area-calculator') if s != d['slug']])

HOW_AR = ['افتح GeoConvert من الزرار فوق (النظامين متظبطين جاهز).', 'الصق أعمدة الإحداثيات من Excel أو ارفع ملف CSV أو KML.', 'راجع النتيجة وصدّرها Excel أو KML أو DXF.']
HOW_EN = ['Open GeoConvert with the button above (both systems are already set).', 'Paste coordinate columns from Excel or upload a CSV or KML file.', 'Check the result and export to Excel, KML or DXF.']

D = [
 dict(slug='convert-wgs84-to-utm', q='from=wgs84&to=utm&tz=38&a=24.7136&b=46.6753', epsg=(4326, 32638), **{
  'ar': dict(title='تحويل الإحداثيات من WGS 84 إلى UTM أونلاين مجانًا (خطوط الطول والعرض إلى UTM)', crumb='تحويل WGS 84 إلى UTM',
    desc='حوّل خطوط الطول والعرض (WGS 84) إلى إحداثيات UTM أونلاين مجانًا، مع مثال محلول للرياض في النطاق 38 شمال، وتحديد رقم النطاق، وتحويل عدد كبير من النقاط مرة واحدة من Excel.',
    h1='تحويل WGS 84 (خطوط الطول والعرض) إلى UTM', eyebrow='تحويل إحداثيات · مجاني', lead='إزاي تعرف نطاق UTM، ومثال محلول متراجع على PROJ، وتحويل نقاطك كلها مرة واحدة.',
    intro='إحداثيات الـ GPS والموبايل وجوجل إيرث بتطلع بخطوط الطول والعرض على WGS 84. للرسم في الأوتوكاد أو حساب المسافات والمساحات بالمتر محتاج تحوّلها لـ <b>UTM</b>. رقم النطاق = الجزء الصحيح من ((خط الطول + 180) ÷ 6) + 1؛ مثلًا الرياض على خط طول 46.7 في النطاق 38.',
    h_sys='الأنظمة', th=('النظام', 'كود EPSG'), sys=(('WGS 84 جغرافي (خطوط طول وعرض)', 'EPSG:4326'), ('WGS 84 / UTM النطاق 38 شمال (السعودية الوسطى)', 'EPSG:32638')),
    h_ex='مثال محلول: الرياض', ex=(('خط العرض', '24.7136°'), ('خط الطول', '46.6753°'), ('Easting (UTM 38N)', '669459.622 m'), ('Northing (UTM 38N)', '2734271.672 m')),
    try_='', acc='التحويل بين WGS 84 وUTM مسقط رياضي على نفس الداتم، وخطؤه الحسابي أقل من مليمتر. الدقة الفعلية على الأرض تتبع دقة إحداثياتك الأصلية. المثال ده متطابق مع مكتبة PROJ.',
    h_how='حوّل نقاطك كلها مرة واحدة', how=HOW_AR, faq=[('أعرف رقم نطاق UTM إزاي؟', 'خد خط الطول وزوّد عليه 180 واقسم على 6 وخد الجزء الصحيح وزوّد 1. مصر غالبًا 35 و36، والسعودية من 36 لـ 40.'), ('هل التحويل من WGS 84 لـ UTM دقيق؟', 'الحساب نفسه دقيق لأقل من مليمتر لأنه نفس الداتم، لكن دقة النتيجة على الأرض على قد دقة إحداثياتك الأصلية.')]),
  'en': dict(title='Convert WGS 84 Latitude/Longitude to UTM Online (Free)', crumb='WGS 84 to UTM',
    desc='Convert latitude/longitude (WGS 84) to UTM coordinates online for free, with a worked example for Riyadh in zone 38N, how to find the zone number, and batch conversion from Excel.',
    h1='Convert WGS 84 latitude/longitude to UTM', eyebrow='Coordinate conversion · free', lead='How to find the UTM zone, a worked example checked against PROJ, and converting all your points at once.',
    intro='GPS, phones and Google Earth give latitude and longitude on WGS 84. To draw in CAD or measure distances and areas in metres you need <b>UTM</b>. Zone number = floor((longitude + 180) ÷ 6) + 1; Riyadh at 46.7° E is in zone 38.',
    h_sys='The systems', th=('System', 'EPSG code'), sys=(('WGS 84 geographic (lat/lon)', 'EPSG:4326'), ('WGS 84 / UTM zone 38N (central Saudi Arabia)', 'EPSG:32638')),
    h_ex='Worked example: Riyadh', ex=(('Latitude', '24.7136°'), ('Longitude', '46.6753°'), ('Easting (UTM 38N)', '669459.622 m'), ('Northing (UTM 38N)', '2734271.672 m')),
    acc='WGS 84 to UTM is a pure projection on the same datum, so the computation adds under a millimetre of error. Real-world accuracy follows your source coordinates. This example matches the PROJ library.',
    h_how='Convert all your points at once', how=HOW_EN, faq=[('How do I find my UTM zone?', 'Add 180 to the longitude, divide by 6, drop the decimals and add 1.'), ('Is WGS 84 to UTM exact?', 'The maths is: same datum, so the computation adds under a millimetre. The result on the ground is only as accurate as your source coordinates.')])}),
 dict(slug='convert-ain-el-abd-to-ksa-grf17', q='from=ainabd&fz=38&to=ksa17&tz=38&a=670000&b=2735000', epsg=(20438, 9358), **{
  'ar': dict(title='تحويل الإحداثيات من عين العبد إلى KSA-GRF17 (النظام الجيوديسي السعودي) أونلاين', crumb='تحويل عين العبد إلى KSA-GRF17',
    desc='حوّل إحداثيات عين العبد 1970 (Ain el Abd UTM) إلى الإطار المرجعي السعودي KSA-GRF17 أونلاين مجانًا، مع مثال محلول ودقة التحويل وفرق المسافة بين النظامين.',
    h1='تحويل عين العبد إلى KSA-GRF17', eyebrow='السعودية · تحويل داتم', lead='الفرق بين النظامين، ومثال محلول متراجع على PROJ، ودقة التحويل اللي لازم تعرفها.',
    intro='مخططات ورفوعات كتير قديمة في السعودية على داتم <b>عين العبد 1970</b>، والجديد على <b>KSA-GRF17</b> (الإطار المرجعي الجيوديسي للمملكة). التحويل بينهم تحويل داتم مش بس مسقط، فالنقطة بتتحرك عشرات الأمتار، ولازم تعرف دقة المعاملات المستخدمة.',
    h_sys='الأنظمة', th=('النظام', 'كود EPSG'), sys=(('Ain el Abd / UTM النطاق 38 شمال', 'EPSG:20438'), ('KSA-GRF17 / UTM النطاق 38 شمال', 'EPSG:9358')),
    h_ex='مثال محلول', ex=(('Easting عين العبد', '670000.000 m'), ('Northing عين العبد', '2735000.000 m'), ('Easting KSA-GRF17', '669934.630 m'), ('Northing KSA-GRF17', '2735012.707 m')),
    acc='التحويل المستخدم Ain el Abd إلى WGS 84 (EPSG:1111، نفس رقم WKID في ArcGIS Pro وQGIS) ودقته حوالي ±18 م. ده مناسب للخرائط والـ GIS، لكن للأعمال المساحية الدقيقة استخدم معاملات معتمدة لمنطقتك من الإعدادات المتقدمة في الأداة.',
    h_how='حوّل نقاطك كلها مرة واحدة', how=HOW_AR, faq=[('كام الفرق بين عين العبد وKSA-GRF17؟', 'في المثال ده النقطة اتحركت حوالي 66 م شرق-غرب و13 م شمال-جنوب، والفرق بيختلف حسب المكان.'), ('دقة التحويل كام؟', 'التحويل العام حوالي ±18 م، فللمساحة الدقيقة استخدم معاملات محلية معتمدة.')]),
  'en': dict(title='Convert Ain el Abd to KSA-GRF17 (Saudi Geodetic Frame) Online', crumb='Ain el Abd to KSA-GRF17',
    desc='Convert Ain el Abd 1970 UTM coordinates to the Saudi KSA-GRF17 frame online for free, with a worked example, the transformation used and its accuracy.',
    h1='Convert Ain el Abd to KSA-GRF17', eyebrow='Saudi Arabia · datum transformation', lead='What changes between the two systems, a worked example checked against PROJ, and the accuracy to expect.',
    intro='Many older Saudi plans and surveys are on the <b>Ain el Abd 1970</b> datum, while new work uses <b>KSA-GRF17</b>. Moving between them is a datum transformation, not just a projection, so points shift by tens of metres and the parameters you use matter.',
    h_sys='The systems', th=('System', 'EPSG code'), sys=(('Ain el Abd / UTM zone 38N', 'EPSG:20438'), ('KSA-GRF17 / UTM zone 38N', 'EPSG:9358')),
    h_ex='Worked example', ex=(('Ain el Abd Easting', '670000.000 m'), ('Ain el Abd Northing', '2735000.000 m'), ('KSA-GRF17 Easting', '669934.630 m'), ('KSA-GRF17 Northing', '2735012.707 m')),
    acc='Transformation used: Ain el Abd to WGS 84 (EPSG:1111, the same WKID in ArcGIS Pro and QGIS), accuracy about ±18 m. Fine for mapping and GIS; for precise survey work enter approved local parameters in the tool’s advanced settings.',
    h_how='Convert all your points at once', how=HOW_EN, faq=[('How far apart are Ain el Abd and KSA-GRF17?', 'In this example the point moves about 66 m east-west and 13 m north-south; it varies by location.'), ('How accurate is the conversion?', 'The general transformation is about ±18 m; use approved local parameters for precise surveys.')])}),
 dict(slug='convert-egypt-red-belt-wgs84', q='from=eg-red&to=wgs84&a=637572.014&b=814928.889', epsg=(22992, 4326), **{
  'ar': dict(title='تحويل إحداثيات الحزام الأحمر (مصر 1907) إلى WGS 84 أونلاين مجانًا', crumb='تحويل الحزام الأحمر إلى WGS 84',
    desc='حوّل إحداثيات الحزام الأحمر Egypt 1907 Red Belt إلى خطوط طول وعرض WGS 84 أونلاين مجانًا، مع مثال محلول في القاهرة ودقة التحويل، وباقي أحزمة مصر: البنفسجي والأزرق.',
    h1='تحويل الحزام الأحمر (مصر 1907) إلى WGS 84', eyebrow='مصر · أحزمة الإحداثيات', lead='مثال محلول من القاهرة متراجع على PROJ، ودقة التحويل، وإزاي تحوّل ملف كامل.',
    intro='الخرائط المساحية في مصر على داتم <b>مصر 1907</b> بأحزمة: الأحمر (الوسط والقاهرة والدلتا)، والبنفسجي (غرب)، والأزرق (شرق وسيناء). عشان تفتح النقط على جوجل إيرث أو تستخدمها مع GPS لازم تحوّلها لـ <b>WGS 84</b>.',
    h_sys='الأنظمة', th=('النظام', 'كود EPSG'), sys=(('Egypt 1907 / Red Belt (الحزام الأحمر)', 'EPSG:22992'), ('WGS 84 جغرافي', 'EPSG:4326')),
    h_ex='مثال محلول: القاهرة', ex=(('Easting الحزام الأحمر', '637572.014 m'), ('Northing الحزام الأحمر', '814928.889 m'), ('خط العرض WGS 84', '30.04441999°'), ('خط الطول WGS 84', '31.23571200°')),
    acc='التحويل المستخدم Egypt 1907 إلى WGS 84 (EPSG:7697، نفس رقم WKID في ArcGIS Pro وQGIS) ودقته حوالي ±1.2 م.',
    h_how='حوّل ملف كامل مرة واحدة', how=HOW_AR, faq=[('أعرف الحزام بتاعي إزاي؟', 'الأحمر للقاهرة والدلتا ووسط مصر، والبنفسجي للغرب، والأزرق للشرق وسيناء. لو مش متأكد جرّب الحزام ووقّع النقطة على الخريطة في الأداة.'), ('دقة التحويل كام؟', 'حوالي ±1.2 م بالتحويل EPSG:7697.')]),
  'en': dict(title='Convert Egypt Red Belt (Egypt 1907) to WGS 84 Online', crumb='Egypt Red Belt to WGS 84',
    desc='Convert Egypt 1907 Red Belt coordinates to WGS 84 latitude/longitude online for free, with a worked example in Cairo, the transformation accuracy, and the Purple and Blue belts.',
    h1='Convert Egypt Red Belt (Egypt 1907) to WGS 84', eyebrow='Egypt · grid belts', lead='A Cairo example checked against PROJ, the accuracy, and converting a whole file.',
    intro='Survey maps in Egypt use the <b>Egypt 1907</b> datum with grid belts: Red (central Egypt, Cairo and the Delta), Purple (west) and Blue (east and Sinai). To view points in Google Earth or use them with GPS you convert them to <b>WGS 84</b>.',
    h_sys='The systems', th=('System', 'EPSG code'), sys=(('Egypt 1907 / Red Belt', 'EPSG:22992'), ('WGS 84 geographic', 'EPSG:4326')),
    h_ex='Worked example: Cairo', ex=(('Red Belt Easting', '637572.014 m'), ('Red Belt Northing', '814928.889 m'), ('WGS 84 latitude', '30.04441999°'), ('WGS 84 longitude', '31.23571200°')),
    acc='Transformation used: Egypt 1907 to WGS 84 (EPSG:7697, the same WKID in ArcGIS Pro and QGIS), accuracy about ±1.2 m.',
    h_how='Convert a whole file at once', how=HOW_EN, faq=[('Which Egypt belt am I in?', 'Red for Cairo, the Delta and central Egypt, Purple for the west, Blue for the east and Sinai.'), ('How accurate is it?', 'About ±1.2 m using EPSG:7697.')])}),
 dict(slug='convert-dltm-to-wgs84', q='from=dltm&to=wgs84&a=495000&b=2785000', epsg=(3997, 4326), **{
  'ar': dict(title='تحويل إحداثيات DLTM دبي إلى WGS 84 أونلاين مجانًا', crumb='تحويل DLTM إلى WGS 84',
    desc='حوّل إحداثيات دبي المحلية DLTM (Dubai Local TM) إلى خطوط طول وعرض WGS 84 أونلاين مجانًا، مع مثال محلول متراجع على PROJ وتحويل ملفات كاملة من Excel.',
    h1='تحويل DLTM (دبي) إلى WGS 84', eyebrow='الإمارات · دبي', lead='مثال محلول متراجع على PROJ، وتحويل نقاطك كلها مرة واحدة.',
    intro='بلدية دبي بتستخدم مسقط <b>Dubai Local TM (DLTM)</b> على داتم WGS 84. التحويل لخطوط الطول والعرض مسقط بس من غير تغيير داتم، فهو دقيق جدًا.',
    h_sys='الأنظمة', th=('النظام', 'كود EPSG'), sys=(('WGS 84 / Dubai Local TM', 'EPSG:3997'), ('WGS 84 جغرافي', 'EPSG:4326')),
    h_ex='مثال محلول', ex=(('Easting DLTM', '495000.000 m'), ('Northing DLTM', '2785000.000 m'), ('خط العرض', '25.17102283°'), ('خط الطول', '55.28373504°')),
    acc='نفس الداتم (WGS 84)، فالتحويل مسقط رياضي وخطؤه الحسابي أقل من مليمتر، والدقة الفعلية تتبع دقة إحداثياتك الأصلية.', h_how='حوّل نقاطك كلها مرة واحدة', how=HOW_AR,
    faq=[('هل DLTM هو UTM؟', 'لا، DLTM مسقط ميركاتور مستعرض محلي لدبي بمعاملات مختلفة عن UTM 40 شمال، لكن الاتنين على WGS 84.')]),
  'en': dict(title='Convert Dubai DLTM Coordinates to WGS 84 Online', crumb='DLTM to WGS 84',
    desc='Convert Dubai Local Transverse Mercator (DLTM) coordinates to WGS 84 latitude/longitude online for free, with a worked example checked against PROJ and batch conversion from Excel.',
    h1='Convert Dubai DLTM to WGS 84', eyebrow='UAE · Dubai', lead='A worked example checked against PROJ, and converting all your points at once.',
    intro='Dubai Municipality uses the <b>Dubai Local TM (DLTM)</b> projection on the WGS 84 datum. Converting to latitude/longitude is a projection only, with no datum shift, so it is very precise.',
    h_sys='The systems', th=('System', 'EPSG code'), sys=(('WGS 84 / Dubai Local TM', 'EPSG:3997'), ('WGS 84 geographic', 'EPSG:4326')),
    h_ex='Worked example', ex=(('DLTM Easting', '495000.000 m'), ('DLTM Northing', '2785000.000 m'), ('Latitude', '25.17102283°'), ('Longitude', '55.28373504°')),
    acc='Same datum (WGS 84), so this is a pure projection that adds under a millimetre of computational error; real accuracy follows your source coordinates.', h_how='Convert all your points at once', how=HOW_EN,
    faq=[('Is DLTM the same as UTM?', 'No. DLTM is a local transverse Mercator for Dubai with different parameters from UTM zone 40N, but both are on WGS 84.')])}),
 dict(slug='convert-qnd95-to-wgs84', q='from=wgs84&to=qnd95&a=25.2854&b=51.5310', epsg=(4326, 2932), **{
  'ar': dict(title='تحويل الإحداثيات من WGS 84 إلى QND95 (الشبكة الوطنية القطرية) أونلاين', crumb='تحويل WGS 84 إلى QND95 قطر',
    desc='حوّل خطوط الطول والعرض WGS 84 إلى إحداثيات الشبكة الوطنية القطرية QND95 والعكس أونلاين مجانًا، مع مثال محلول في الدوحة متراجع على PROJ.',
    h1='تحويل WGS 84 إلى QND95 (قطر) والعكس', eyebrow='قطر · تحويل داتم', lead='مثال محلول في الدوحة متراجع على PROJ، والتحويل المستخدم، وتحويل ملف كامل.',
    intro='الخرائط والرفوعات في قطر على <b>QND95 / Qatar National Grid</b>، وده داتم مختلف عن WGS 84، فالتحويل بينهم تحويل داتم بسبع معاملات مش مسقط بس.',
    h_sys='الأنظمة', th=('النظام', 'كود EPSG'), sys=(('WGS 84 جغرافي', 'EPSG:4326'), ('QND95 / Qatar National Grid', 'EPSG:2932')),
    h_ex='مثال محلول: الدوحة', ex=(('خط العرض', '25.2854°'), ('خط الطول', '51.5310°'), ('Easting QND95', '231735.610 m'), ('Northing QND95', '392498.417 m')),
    acc='التحويل المستخدم QND95 إلى WGS 84 (EPSG:1840، نفس رقم WKID في ArcGIS Pro وQGIS) لليابسة في قطر. المثال متطابق مع مكتبة PROJ للمليمتر.',
    h_how='حوّل نقاطك كلها مرة واحدة', how=HOW_AR, faq=[('كود EPSG للشبكة القطرية كام؟', 'QND95 / Qatar National Grid هو EPSG:2932.'), ('ينفع أحوّل من QND95 لـ WGS 84؟', 'أيوة، اعكس النظامين في الأداة.')]),
  'en': dict(title='Convert WGS 84 to QND95 (Qatar National Grid) Online', crumb='WGS 84 to QND95 Qatar',
    desc='Convert WGS 84 latitude/longitude to QND95 Qatar National Grid coordinates and back, online and free, with a worked example in Doha checked against PROJ.',
    h1='Convert WGS 84 to QND95 (Qatar) and back', eyebrow='Qatar · datum transformation', lead='A Doha example checked against PROJ, the transformation used, and converting a whole file.',
    intro='Maps and surveys in Qatar use <b>QND95 / Qatar National Grid</b>, a different datum from WGS 84, so the conversion is a seven-parameter datum transformation, not just a projection.',
    h_sys='The systems', th=('System', 'EPSG code'), sys=(('WGS 84 geographic', 'EPSG:4326'), ('QND95 / Qatar National Grid', 'EPSG:2932')),
    h_ex='Worked example: Doha', ex=(('Latitude', '25.2854°'), ('Longitude', '51.5310°'), ('QND95 Easting', '231735.610 m'), ('QND95 Northing', '392498.417 m')),
    acc='Transformation used: QND95 to WGS 84 (EPSG:1840, the same WKID in ArcGIS Pro and QGIS) for onshore Qatar. This example matches the PROJ library to the millimetre.',
    h_how='Convert all your points at once', how=HOW_EN, faq=[('What is the EPSG code for the Qatar National Grid?', 'QND95 / Qatar National Grid is EPSG:2932.'), ('Can I convert QND95 back to WGS 84?', 'Yes, swap the two systems in the tool.')])}),
 dict(slug='state-plane-converter', q='from=wgs84&to=spcs-ft&tz=32139&a=30.2672&b=-97.7431', epsg=(4326, 2277, 32139), **{
  'ar': dict(title='تحويل الإحداثيات إلى State Plane الأمريكي (NAD83) بالقدم أو المتر أونلاين', crumb='تحويل State Plane NAD83',
    desc='حوّل خطوط الطول والعرض WGS 84 إلى إحداثيات State Plane الأمريكية على NAD83 بالمتر أو القدم الأمريكي، لكل الولايات، مع مثال محلول لأوستن تكساس متراجع على PROJ.',
    h1='تحويل WGS 84 إلى State Plane الأمريكي (NAD83)', eyebrow='الولايات المتحدة · State Plane', lead='اختار الولاية والنطاق، بالمتر أو بالقدم، ومثال محلول متراجع على PROJ.',
    intro='المساحة والخرائط في أمريكا بتستخدم <b>State Plane Coordinate System (SPCS83)</b> على داتم <b>NAD83</b>، وكل ولاية متقسمة لنطاق أو أكتر، وكتير من الملفات القديمة بالقدم الأمريكي (US survey foot). GeoConvert فيه 122 نطاق بالمتر و102 بالقدم، وكمان NAD83 جغرافي وNAD83 / UTM.',
    h_sys='الأنظمة', th=('النظام', 'كود EPSG'), sys=(('WGS 84 جغرافي', 'EPSG:4326'), ('NAD83 / Texas Central (ftUS)', 'EPSG:2277'), ('NAD83 / Texas Central (متر)', 'EPSG:32139')),
    h_ex='مثال محلول: أوستن، تكساس', ex=(('خط العرض', '30.2672°'), ('خط الطول', '-97.7431°'), ('الشرقي (ftUS)', '3114226.214'), ('الشمالي (ftUS)', '10070436.131'), ('الشرقي (م)', '949218.049'), ('الشمالي (م)', '3069475.072')),
    acc='التحويل المستخدم: NAD83 إلى WGS 84 (EPSG:1188، وفي هاواي EPSG:1252)، ودقته حوالي ±4 م. المثال مطابق لمكتبة PROJ بالمليمتر. القدم الأمريكي اتلغى رسميًا بعد 31 ديسمبر 2022 (NIST) والقدم الدولي هو المعتمد، لكن الأداة بتكتب جنب كل نطاق الوحدة الصح ليه في EPSG (ftUS أو ft).',
    h_how='حوّل نقاطك كلها مرة واحدة', how=HOW_AR, faq=[('أعرف نطاق State Plane بتاعي إزاي؟', 'من اسم الولاية والمقاطعة: أغلب الولايات متقسمة North / Central / South أو East / West. اختار النطاق في الأداة ووقّع النقطة على الخريطة؛ لو بعيدة يبقى النطاق غلط.'), ('القدم الأمريكي ولا الدولي؟', 'الفرق جزءين في المليون تقريبًا. الملفات القديمة في أغلب الولايات بالقدم الأمريكي، والأداة بتستخدم وحدة كل نطاق زي ما هي في EPSG.')]),
  'en': dict(title='State Plane Coordinate Converter (NAD83, US Feet or Metres) Online', crumb='State Plane converter (NAD83)',
    desc='Convert WGS 84 latitude/longitude to US State Plane coordinates on NAD83, in metres or feet, for every state, with an Austin, Texas example checked against PROJ.',
    h1='Convert WGS 84 to US State Plane (NAD83)', eyebrow='USA · State Plane', lead='Pick the state zone, metres or feet, with a worked example checked against PROJ.',
    intro='US surveys and county GIS data use the <b>State Plane Coordinate System of 1983 (SPCS83)</b> on <b>NAD83</b>. Each state has one or more zones, and a lot of existing data is in US survey feet. GeoConvert has 122 zones in metres and 102 in feet, plus NAD83 geographic and NAD83 / UTM.',
    h_sys='The systems', th=('System', 'EPSG code'), sys=(('WGS 84 geographic', 'EPSG:4326'), ('NAD83 / Texas Central (ftUS)', 'EPSG:2277'), ('NAD83 / Texas Central (metres)', 'EPSG:32139')),
    h_ex='Worked example: Austin, Texas', ex=(('Latitude', '30.2672°'), ('Longitude', '-97.7431°'), ('Easting (ftUS)', '3114226.214'), ('Northing (ftUS)', '10070436.131'), ('Easting (m)', '949218.049'), ('Northing (m)', '3069475.072')),
    acc='Transformation used: NAD83 to WGS 84 (EPSG:1188; EPSG:1252 in Hawaii), accurate to about ±4 m. This example matches the PROJ library to the millimetre. NIST retired the US survey foot after 31 December 2022 in favour of the international foot; the tool labels each zone with the unit EPSG defines for it (ftUS or ft).',
    h_how='Convert all your points at once', how=HOW_EN, faq=[('How do I find my State Plane zone?', 'From the state and county: most states are split North / Central / South or East / West. Pick the zone in the tool and check the point on the map; if it lands far away, the zone is wrong.'), ('US survey feet or international feet?', 'They differ by about 2 parts per million. Most legacy state data is in US survey feet; the tool uses each zone’s unit as EPSG defines it.')])}),
]
for d in D:
    for l in ('ar', 'en'):
        d[l]['try'] = 'جرّب المثال في GeoConvert' if l == 'ar' else 'Try this example in GeoConvert'

PAGES = {d['slug']: {l: conv(l, d) for l in ('ar', 'en')} for d in D}

# ---------------- Land area calculator ----------------
UNITS = [  # id, m2 per unit, names ar/en/tr
 ('m2', 1, 'متر مربع', 'Square metre (m²)', 'Metrekare (m²)', 'مربع میٹر (m²)'),
 ('feddan', 4200.833, 'فدان', 'Feddan (Egypt)', 'Feddan (Mısır)', 'فدان (مصر)'),
 ('qirat', 4200.833 / 24, 'قيراط', 'Qirat (1/24 feddan)', 'Kırat (1/24 feddan)', 'قیراط (فدان کا 1/24)'),
 ('sahm', 4200.833 / 576, 'سهم', 'Sahm (1/24 qirat)', 'Sahm (1/24 kırat)', 'سہم (قیراط کا 1/24)'),
 ('dunam', 1000, 'دونم (متري)', 'Dunam / dönüm (metric)', 'Dönüm (1.000 m²)', 'دونم (میٹرک، 1,000 m²)'),
 ('dunam-iq', 2500, 'دونم عراقي', 'Iraqi dunam', 'Irak dönümü', 'عراقی دونم'),
 ('ha', 10000, 'هكتار', 'Hectare', 'Hektar', 'ہیکٹر'),
 ('acre', 4046.8564224, 'فدّان إنجليزي (أكر)', 'Acre', 'Akre (acre)', 'ایکڑ'),
 ('km2', 1e6, 'كيلومتر مربع', 'Square kilometre', 'Kilometrekare', 'مربع کلومیٹر'),
 ('ft2', 0.09290304, 'قدم مربع', 'Square foot', 'Fit kare', 'مربع فٹ'),
 ('yd2', 0.83612736, 'ياردة مربعة', 'Square yard', 'Yarda kare', 'مربع گز'),
]
LI = {'ar': 2, 'en': 3, 'tr': 4, 'ur': 5}

def area_calc(lang):
    i = LI[lang]
    opts = ''.join(f'<option value="{u[0]}"' + (' selected' if u[0] == 'feddan' else '') + f'>{u[i]}</option>' for u in UNITS)
    rows = ''.join(f'<tr data-u="{u[0]}" data-m2="{u[1]!r}"><td>{u[i]}</td><td><output></output></td></tr>' for u in UNITS)
    w = {'ar': ('المساحة', 'الوحدة', 'الوحدة', 'القيمة', 'أو احسب مساحة قطعة من إحداثياتها', 'اكتب إحداثيات الأركان بالترتيب (Easting Northing) سطر لكل نقطة، بالمتر (UTM أو حزام محلي):', 'احسب المساحة'),
         'en': ('Area', 'Unit', 'Unit', 'Value', 'Or get a plot’s area from its corner coordinates', 'Enter corner coordinates in order (Easting Northing), one point per line, in metres (UTM or a local grid):', 'Calculate area'),
         'tr': ('Alan', 'Birim', 'Birim', 'Değer', 'Ya da köşe koordinatlarından parsel alanını hesaplayın', 'Köşe koordinatlarını sırayla girin (Doğu Kuzey), her satıra bir nokta, metre cinsinden (UTM veya yerel grid):', 'Alanı hesapla'),
         'ur': ('رقبہ', 'اکائی', 'اکائی', 'قدر', 'یا کونوں کے کوآرڈینیٹس سے پلاٹ کا رقبہ نکالیں', 'کونوں کے کوآرڈینیٹس ترتیب سے لکھیں (Easting Northing)، ہر سطر میں ایک نقطہ، میٹر میں (UTM یا مقامی گرڈ):', 'رقبہ نکالیں')}[lang]
    return (f'<div class="lc" id="area"><div class="lc-in"><label>{w[0]}<input id="area-v" type="text" inputmode="decimal" value="1"></label>'
            f'<label>{w[1]}<select id="area-u">{opts}</select></label></div>'
            f'<table class="lc-table"><tr><th>{w[2]}</th><th>{w[3]}</th></tr>{rows}</table>'
            f'<h2 class="lp-h3">{w[4]}</h2><label>{w[5]}<textarea id="area-xy">669400 2734200\n669500 2734200\n669500 2734300\n669400 2734300</textarea></label>'
            f'<button type="button" class="button button-dark" id="area-calc">{w[6]}</button> <output id="area-xy-out" class="lq-score"></output></div>')

AREA = {
'ar': dict(title='تحويل المساحات: فدان وقيراط ومتر مربع ودونم وهكتار (حاسبة مساحة الأرض)', crumb='حاسبة مساحة الأرض',
  desc='حاسبة مساحة الأرض مجانًا: حوّل بين الفدان والقيراط والسهم والمتر المربع والدونم والهكتار والأكر فورًا، واحسب مساحة قطعة أرض من إحداثيات أركانها.',
  h1='حاسبة مساحة الأرض: فدان وقيراط ومتر ودونم', eyebrow='تحويل المساحات · مجاني', lead='اكتب المساحة بأي وحدة وتطلع لك بكل الوحدات، أو احسب مساحة قطعة من إحداثياتها.',
  after='''<h2>الفدان كام متر؟</h2><p>الفدان المستخدم في مصر = <b>4,200.833 م²</b> = 24 قيراط. القيراط = 175.035 م² = 24 سهم، والسهم = 7.293 م².</p>
<table><tr><th>التحويل</th><th>القيمة</th></tr><tr><td>1 فدان</td><td>4,200.833 م² = 24 قيراط</td></tr><tr><td>1 قيراط</td><td>175.035 م²</td></tr><tr><td>1 سهم</td><td>7.293 م²</td></tr>
<tr><td>1 دونم (السعودية والأردن وفلسطين وتركيا)</td><td>1,000 م²</td></tr><tr><td>1 دونم عراقي</td><td>2,500 م²</td></tr><tr><td>1 هكتار</td><td>10,000 م² = 2.38 فدان تقريبًا</td></tr><tr><td>1 أكر</td><td>4,046.856 م² = 0.963 فدان تقريبًا</td></tr></table>
<h2>حساب المساحة من الإحداثيات</h2><p>الحاسبة بتستخدم طريقة الإحداثيات (Shoelace): المساحة = نص القيمة المطلقة لمجموع (س١×ص٢ − س٢×ص١) حوالين الشكل. الإحداثيات لازم تكون بالمتر على مسقط زي UTM أو أحزمة مصر، مش خطوط طول وعرض. لو نقطك بخطوط طول وعرض حوّلها الأول بـ <a href="/learn/ar/convert-wgs84-to-utm">تحويل WGS 84 إلى UTM</a>.</p>''',
  faq=[('الفدان كام متر مربع؟', '4,200.833 مترًا مربعًا، يعني 24 قيراط.'), ('القيراط كام متر؟', '175.035 مترًا مربعًا تقريبًا.'), ('الدونم كام متر؟', 'الدونم المتري 1,000 م² (السعودية والأردن وفلسطين وتركيا)، والدونم العراقي 2,500 م².'), ('الهكتار كام فدان؟', 'حوالي 2.38 فدان.')]),
'en': dict(title='Land Area Converter: Feddan, Qirat, Dunam, Acre, Hectare and m²', crumb='Land area calculator',
  desc='Free land area calculator: convert between feddan, qirat, sahm, square metres, dunam, hectare, acre and square feet instantly, and get a plot’s area from its corner coordinates.',
  h1='Land area calculator: feddan, dunam, acre and m²', eyebrow='Area conversion · free', lead='Type an area in any unit to see it in every other unit, or get a plot’s area from its coordinates.',
  after='''<h2>Conversion factors</h2><table><tr><th>Unit</th><th>In square metres</th></tr><tr><td>1 feddan (Egypt)</td><td>4,200.833 m² = 24 qirat</td></tr><tr><td>1 qirat</td><td>175.035 m² = 24 sahm</td></tr><tr><td>1 sahm</td><td>7.293 m²</td></tr>
<tr><td>1 metric dunam / dönüm</td><td>1,000 m²</td></tr><tr><td>1 Iraqi dunam</td><td>2,500 m²</td></tr><tr><td>1 hectare</td><td>10,000 m²</td></tr><tr><td>1 acre</td><td>4,046.8564224 m² (exact)</td></tr><tr><td>1 square foot</td><td>0.09290304 m² (exact)</td></tr></table>
<h2>Area from coordinates</h2><p>The calculator uses the coordinate (shoelace) method: area = half the absolute value of Σ(x₁y₂ − x₂y₁) around the shape. Coordinates must be in metres on a projection such as UTM, not latitude/longitude. Convert first with <a href="/learn/en/convert-wgs84-to-utm">WGS 84 to UTM</a>.</p>''',
  faq=[('How many square metres in a feddan?', '4,200.833 m², which is 24 qirat.'), ('How big is a dunam?', 'A metric dunam is 1,000 m²; an Iraqi dunam is 2,500 m².'), ('How many feddan in an acre?', 'About 0.963 feddan.')]),
'tr': dict(title='Dönüm Hesaplama: Dönüm, Metrekare, Hektar, Dekar ve Akre Çevirici', crumb='Arazi alanı hesaplama',
  desc='Ücretsiz dönüm hesaplama: dönüm, metrekare, hektar, akre, feddan ve daha fazlası arasında anında çevirin; köşe koordinatlarından parsel alanını hesaplayın.',
  h1='Dönüm hesaplama ve arazi alanı çevirici', eyebrow='Alan çevirme · ücretsiz', lead='Alanı herhangi bir birimde yazın, tüm birimlerde görün ya da koordinatlardan parsel alanını hesaplayın.',
  after='''<h2>1 dönüm kaç metrekare?</h2><p>Türkiye’de kullanılan dönüm (dekar) <b>1.000 m²</b>’dir. 1 hektar = 10 dönüm = 10.000 m². 1 akre = 4.046,856 m² ≈ 4,05 dönüm.</p>
<h2>Koordinatlardan alan</h2><p>Hesaplayıcı koordinat (shoelace) yöntemini kullanır. Koordinatlar UTM gibi bir projeksiyonda metre cinsinden olmalıdır, enlem/boylam değil.</p>''',
  faq=[('1 dönüm kaç metrekare?', '1.000 metrekare (1 dekar).'), ('1 hektar kaç dönüm?', '10 dönüm.')]),
'ur': dict(title='زمین کا رقبہ کیلکولیٹر: ایکڑ، ہیکٹر، مربع میٹر، مربع فٹ اور دونم', crumb='زمین کا رقبہ کیلکولیٹر',
  desc='مفت زمین کا رقبہ کیلکولیٹر: ایکڑ، ہیکٹر، مربع میٹر، مربع فٹ، مربع گز، دونم اور فدان کے درمیان فوراً تبدیل کریں، اور کونوں کے کوآرڈینیٹس سے پلاٹ کا رقبہ نکالیں۔',
  h1='زمین کا رقبہ کیلکولیٹر: ایکڑ، ہیکٹر اور مربع میٹر', eyebrow='رقبے کی تبدیلی · مفت', lead='کسی بھی اکائی میں رقبہ لکھیں اور باقی تمام اکائیوں میں دیکھیں، یا کوآرڈینیٹس سے پلاٹ کا رقبہ نکالیں۔',
  after='''<h2>تبدیلی کے عوامل</h2><table><tr><th>اکائی</th><th>مربع میٹر میں</th></tr><tr><td>1 ایکڑ</td><td>4,046.8564224 m² (بالکل درست)</td></tr><tr><td>1 ہیکٹر</td><td>10,000 m² ≈ 2.471 ایکڑ</td></tr><tr><td>1 مربع فٹ</td><td>0.09290304 m² (بالکل درست)</td></tr><tr><td>1 مربع گز</td><td>0.83612736 m² (بالکل درست)</td></tr>
<tr><td>1 میٹرک دونم</td><td>1,000 m²</td></tr><tr><td>1 فدان (مصر)</td><td>4,200.833 m² = 24 قیراط</td></tr></table>
<h2>کوآرڈینیٹس سے رقبہ</h2><p>کیلکولیٹر کوآرڈینیٹ (shoelace) طریقہ استعمال کرتا ہے: رقبہ = شکل کے گرد Σ(x₁y₂ − x₂y₁) کی مطلق قدر کا آدھا۔ کوآرڈینیٹس UTM جیسے پروجیکشن پر میٹر میں ہونے چاہییں، عرض بلد اور طول بلد میں نہیں۔</p>''',
  faq=[('ایک ایکڑ میں کتنے مربع میٹر ہیں؟', '4,046.856 مربع میٹر، یعنی تقریباً 43,560 مربع فٹ۔'), ('ایک ہیکٹر میں کتنے ایکڑ ہیں؟', 'تقریباً 2.471 ایکڑ۔')]),
}

PAGES['land-area-calculator'] = {l: dict(title=a['title'], crumb=a['crumb'], desc=a['desc'], h1=a['h1'], eyebrow=a['eyebrow'], lead=a['lead'],
    body=area_calc(l) + a['after'] + '{{CTA}}', faq=a['faq'], app='geoconvert', related=['convert-wgs84-to-utm', 'convert-egypt-red-belt-wgs84', 'gisp-exam-guide'])
    for l, a in AREA.items()}
