/* Trigpoint Studio — online tools that run 100% in the visitor's browser.
   geoconvert : coordinate converter (single point + whole files)
   xyz2cad    : Excel / CSV / pasted points → AutoCAD DXF (points, labels, layers, polylines)
   Needs assets/vendor/proj4.js (MIT). No data ever leaves the device. */
(function(){
'use strict';
const LANG=()=>(typeof currentLang!=='undefined'&&['ar','ur'].includes(currentLang))?'ar':'en';
const T={
ar:{
 single:'نقطة واحدة',batch:'ملف أو جدول كامل',from:'من نظام',to:'إلى نظام',swap:'تبديل الاتجاه',zone:'Zone',north:'شمال',south:'جنوب',
 lat:'خط العرض (Lat)',lon:'خط الطول (Lon)',east:'الشرقي X (Easting)',northing:'الشمالي Y (Northing)',
 latHint:'مثال: 30.0444 أو 30°02\'40"N',result:'النتيجة',copy:'نسخ',copied:'تم النسخ',map:'افتح على خرائط جوجل',dms:'درجات/دقائق/ثوانٍ',
 adv:'إعدادات متقدمة',advTow:'معاملات تحويل خاصة إلى WGS84 (اختياري)',advTowHint:'3 أو 7 أرقام: dx,dy,dz[,rx,ry,rz,ds] بصيغة Position Vector، مثل معاملات الهيئة أو المشروع.',
 custom:'نظام آخر (EPSG أو proj4)',customHint:'اكتب رقم EPSG مثل 32637، أو الصق تعريف proj4 كامل',customLoad:'تحميل',customOk:'تم تحميل النظام',customErr:'تعذّر تحميل الكود. الصق تعريف proj4 من موقع epsg.io.',
 drop:'اسحب ملف Excel أو CSV هنا',or:'أو',pick:'اختر ملفًا',paste:'أو الصق الأعمدة من الإكسل مباشرة هنا (Ctrl+V)',header:'الصف الأول عناوين',sheet:'الورقة',
 cols:'حدّد معنى كل عمود',rows:'صف',skip:'تجاهل',id:'رقم النقطة',x:'X / الشرقي',y:'Y / الشمالي',xg:'خط الطول Lon',yg:'خط العرض Lat',z:'المنسوب Z',code:'الكود / الوصف',keep:'عمود إضافي',
 swapXY:'⇄ بدّل X و Y',convert:'حوّل الآن',points:'نقطة',skipped:'صف تم تجاهله',preview:'معاينة',
 dlCsv:'↓ CSV للإكسل',dlDxf:'↓ DXF للأوتوكاد',dlKml:'↓ KML لجوجل إيرث',
 noData:'أضف بيانات أولًا: ملف أو لصق.',noXY:'حدّد عمودي X و Y.',badXls:'ملفات .xls القديمة غير مدعومة. احفظ الملف بصيغة .xlsx أو CSV، أو انسخ الأعمدة والصقها.',readErr:'تعذّر قراءة الملف.',
 privacy:'🔒 كل الحسابات تتم على جهازك. ملفاتك وإحداثياتك لا تُرفع لأي خادم.',
 acc:n=>`دقة تحويل الداتوم المعتمدة لهذا النظام (EPSG): حوالي ${n} م. للأعمال المساحية الدقيقة استخدم معاملات معتمدة من الإعدادات المتقدمة.`,
 accOk:'التحويل بين WGS84 وUTM دقيق رياضيًا (أقل من 1 مم).',zNote:'المنسوب Z يُنقل كما هو دون تحويل.',
 zoneSug:z=>`الـ Zone المناسب لهذا الموقع: ${z}`,
 h:'ارتفاع النص',dec:'منازل المنسوب',lblId:'رقم النقطة',lblZ:'المنسوب',lblCode:'الكود',byCode:'طبقة لكل كود',pt3d:'نقاط ثلاثية الأبعاد (Z)',
 join:'توصيل النقاط بخط',joinNone:'بدون',joinAll:'بالترتيب',joinCode:'حسب الكود',labels:'الكتابة بجانب كل نقطة',opt:'إعدادات الرسم',
 cvt:'تحويل الإحداثيات قبل الرسم (اختياري)',cvtOn:'حوّل من نظام لآخر',
 tipH:'الإدراج في رسمتك بنفس الإحداثيات',tip:'افتح ملف DXF في الأوتوكاد، حدد الكل ثم Ctrl+Shift+C واختر نقطة الأساس 0,0، وفي رسمتك استخدم الأمر PASTEORIG. النقاط تنزل في أماكنها الحقيقية.',
 kmlNeed:'لتصدير KML حدّد نظام إحداثيات البيانات في «تحويل الإحداثيات».',
 sample:'جرّب بمثال',clear:'مسح',ready:'جاهز'},
en:{
 single:'Single point',batch:'Whole file or table',from:'From',to:'To',swap:'Swap direction',zone:'Zone',north:'North',south:'South',
 lat:'Latitude',lon:'Longitude',east:'Easting X',northing:'Northing Y',
 latHint:'e.g. 30.0444 or 30°02\'40"N',result:'Result',copy:'Copy',copied:'Copied',map:'Open in Google Maps',dms:'DMS',
 adv:'Advanced',advTow:'Custom datum parameters to WGS84 (optional)',advTowHint:'3 or 7 numbers: dx,dy,dz[,rx,ry,rz,ds] in Position Vector convention, e.g. your agency or project parameters.',
 custom:'Other system (EPSG or proj4)',customHint:'Type an EPSG code like 32637, or paste a full proj4 definition',customLoad:'Load',customOk:'System loaded',customErr:'Could not load that code. Paste the proj4 definition from epsg.io.',
 drop:'Drop an Excel or CSV file here',or:'or',pick:'choose a file',paste:'or paste columns straight from Excel here (Ctrl+V)',header:'First row is headers',sheet:'Sheet',
 cols:'Set what each column means',rows:'rows',skip:'Ignore',id:'Point ID',x:'X / Easting',y:'Y / Northing',xg:'Longitude',yg:'Latitude',z:'Elevation Z',code:'Code / description',keep:'Extra column',
 swapXY:'⇄ Swap X and Y',convert:'Convert now',points:'points',skipped:'rows skipped',preview:'Preview',
 dlCsv:'↓ CSV for Excel',dlDxf:'↓ DXF for AutoCAD',dlKml:'↓ KML for Google Earth',
 noData:'Add data first: a file or a paste.',noXY:'Choose the X and Y columns.',badXls:'Old .xls files are not supported. Save as .xlsx or CSV, or copy and paste the columns.',readErr:'Could not read the file.',
 privacy:'🔒 Everything is calculated on your device. Your files and coordinates are never uploaded.',
 acc:n=>`Accuracy of the EPSG datum transformation for this system: about ${n} m. For precise survey work, enter approved parameters under Advanced.`,
 accOk:'WGS84 ↔ UTM is mathematically exact (below 1 mm).',zNote:'Elevation Z is passed through unchanged.',
 zoneSug:z=>`Suggested zone for this location: ${z}`,
 h:'Text height',dec:'Elevation decimals',lblId:'Point ID',lblZ:'Elevation',lblCode:'Code',byCode:'One layer per code',pt3d:'3D points (Z)',
 join:'Connect points',joinNone:'No',joinAll:'In order',joinCode:'By code',labels:'Labels next to each point',opt:'Drawing options',
 cvt:'Convert coordinates before drawing (optional)',cvtOn:'Convert between systems',
 tipH:'Drop it into your drawing at true coordinates',tip:'Open the DXF in AutoCAD, select all, press Ctrl+Shift+C with base point 0,0, then use PASTEORIG in your drawing. Points land at their real positions.',
 kmlNeed:'To export KML, set the data’s coordinate system under “Convert coordinates”.',
 sample:'Try a sample',clear:'Clear',ready:'Ready'}};
const t=k=>(T[LANG()][k]!==undefined?T[LANG()][k]:T.en[k]);
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

/* ================= coordinate systems ================= */
const TF={"egypt1907":{"ell":"+ellps=helmert","n":"Egypt 1907","def":7697,"l":[{"c":7697,"n":"Egypt_1907_To_WGS_1984_4","a":1.2,"ar":"Egypt - onshore and offshore.","b":[24.7,21.89,37.91,33.82],"t":[-78.977883,-50.795302,-1.492191,-1.603747,0.153612,5.364408,5.33745]},{"c":8537,"n":"Egypt_1907_to_WGS_84_(2)","a":6.0,"ar":"Egypt - onshore and offshore.","b":[24.7,21.89,37.91,33.82],"t":[-121.800291,98.099695,-10.700003,0.0,0.0,0.554,0.2263]},{"c":1148,"n":"Egypt_1907_To_WGS_1984","a":11.0,"ar":"Egypt - onshore and offshore.","b":[24.7,21.89,37.91,33.82],"t":[-130.0,110.0,-13.0,0.0,0.0,0.0,0.0]}]},"ainabd":{"ell":"+ellps=intl","n":"Ain el Abd","def":1111,"l":[{"c":1056,"n":"Ain_El_Abd_To_WGS_1984_4","a":1.0,"ar":"Kuwait - onshore.","b":[46.54,28.53,48.48,30.09],"t":[-85.645,-273.077,-79.708,2.289,-1.421,2.532,3.194]},{"c":1055,"n":"Ain_el_Abd_To_WGS_1984_3","a":1.0,"ar":"Kuwait - onshore.","b":[46.54,28.53,48.48,30.09],"t":[-145.7,-249.1,1.5,0.0,0.0,0.0,0.0]},{"c":1057,"n":"Ain_El_Abd_To_WGS_1984_5","a":1.0,"ar":"Kuwait - onshore north of a line between Al Jahra' and the Kuwait/Iraq/Saudi Arabia border tripoint.","b":[46.54,29.1,48.42,30.09],"t":[-202.234,-168.351,-63.51,3.545,0.659,-1.945,2.1]},{"c":1058,"n":"Ain_El_Abd_To_WGS_1984_6","a":1.0,"ar":"Kuwait - onshore south of a line between Al Jahra' and the Kuwait/Iraq/Saudi Arabia border tripoint.","b":[46.54,28.53,48.48,29.45],"t":[-18.944,-379.364,-24.063,0.04,-0.764,6.431,3.657]},{"c":1111,"n":"Ain_El_Abd_To_WGS_1984_2","a":18.0,"ar":"Saudi Arabia - onshore.","b":[34.51,16.37,55.67,32.16],"t":[-143.0,-236.0,7.0,0.0,0.0,0.0,0.0]},{"c":1110,"n":"Ain_El_Abd_To_WGS_1984_1","a":44.0,"ar":"Bahrain - onshore.","b":[50.39,25.53,50.85,26.34],"t":[-150.0,-250.0,-1.0,0.0,0.0,0.0,0.0]}]},"nahrwan67":{"ell":"+a=6378249.145 +rf=293.465","n":"Nahrwan 1967","def":6999,"l":[{"c":6999,"n":"Nahrwan_1967_To_WGS_1984_12","a":0.15,"ar":"United Arab Emirates (UAE) - Abu Dhabi onshore.","b":[51.56,22.63,56.03,24.95],"t":[-253.4392,-148.452,386.5267,0.15605,0.43,-0.1013,-0.0424]},{"c":1531,"n":"Nahrwan_1967_To_WGS_1984_4","a":0.5,"ar":"United Arab Emirates (UAE) - Abu Dhabi offshore - Abu al Bu Khoosh.","b":[53.03,25.33,53.4,25.54],"t":[-245.0,-153.9,382.8,0.0,0.0,0.0,0.0]},{"c":7004,"n":"Nahrwan_1967_To_WGS_1984_15","a":1.0,"ar":"United Arab Emirates (UAE) - Abu Dhabi onshore east of 54°E.","b":[53.99,22.63,56.03,24.95],"t":[-246.734,-153.4345,382.1477,-0.116617,-0.165167,-0.091327,1.9e-05]},{"c":7003,"n":"Nahrwan_1967_To_WGS_1984_14","a":1.0,"ar":"United Arab Emirates (UAE) - Abu Dhabi onshore west of 54°E.","b":[51.56,22.76,54.01,24.32],"t":[-242.8907,-149.0671,384.416,0.19044,0.24987,0.13925,0.000175]},{"c":7002,"n":"Nahrwan_1967_To_WGS_1984_13","a":1.0,"ar":"United Arab Emirates (UAE) - Abu Dhabi island.","b":[54.2,24.24,54.71,24.64],"t":[-246.1633,-152.9047,382.6047,0.0989,0.1382,0.0768,2e-06]},{"c":15937,"n":"Nahrwan_1967_To_WGS_1984_7","a":2.0,"ar":"United Arab Emirates (UAE) - Abu Dhabi offshore.","b":[51.5,24.0,54.85,25.64],"t":[-245.8,-152.2,382.9,0.0,0.0,0.0,0.0]},{"c":6998,"n":"Nahrwan_1967_To_WGS_1984_11","a":5.0,"ar":"United Arab Emirates (UAE) - Abu Dhabi onshore and offshore.","b":[51.5,22.63,56.03,25.64],"t":[-233.4,-160.7,381.5,0.0,0.0,0.554,0.2263]},{"c":15952,"n":"Nahrwan_1967_To_WGS_1984_9","a":5.0,"ar":"United Arab Emirates (UAE) - Dubai offshore - Falah, Fateh and Rashid oilfields.","b":[54.06,24.94,55.3,25.8],"t":[-244.2,-149.8,379.3,0.0,0.0,0.0,0.0]},{"c":15953,"n":"Nahrwan_1967_To_WGS_1984_10","a":5.0,"ar":"United Arab Emirates (UAE) - Dubai municipality.","b":[54.84,24.85,55.55,25.34],"t":[-250.7,-157.9,380.4,0.0,0.0,0.0,0.0]},{"c":1190,"n":"Nahrwan_1967_To_WGS_1984_2","a":35.0,"ar":"Saudi Arabia - onshore Arabian Gulf coastal area.","b":[47.95,24.63,50.81,28.57],"t":[-243.0,-192.0,477.0,0.0,0.0,0.0,0.0]},{"c":1191,"n":"Nahrwan_1967_To_WGS_1984_3","a":44.0,"ar":"United Arab Emirates (UAE) - onshore and offshore. Abu Dhabi, Dubai, Sharjah, Umm al Qaywayn, Al Fujairah, Ras al Khaymah.","b":[51.5,22.63,57.13,26.27],"t":[-249.0,-156.0,381.0,0.0,0.0,0.0,0.0]}]},"nahrwan34":{"ell":"+a=6378249.145 +rf=293.465","n":"Nahrwan 1934","def":7033,"l":[{"c":7033,"n":"Nahrwan_To_WGS_1984_6","a":30.0,"ar":"Iraq - onshore.","b":[38.79,29.06,48.61,37.39],"t":[-242.2,-144.9,370.3,0.0,0.0,0.0,0.0]}]},"kudams":{"ell":"+ellps=GRS80","n":"KUDAMS","def":1061,"l":[{"c":1062,"n":"KUDAMS_To_WGS_1984_2","a":1.0,"ar":"Kuwait - Kuwait City.","b":[47.78,29.17,48.16,29.45],"t":[226.702,-193.337,-35.371,-2.229,-4.391,9.238,0.9798]},{"c":1061,"n":"KUDAMS_To_WGS_1984_1","a":1.0,"ar":"Kuwait - Kuwait City.","b":[47.78,29.17,48.16,29.45],"t":[-20.8,11.3,2.4,0.0,0.0,0.0,0.0]}]},"qnd95":{"ell":"+ellps=intl","n":"QND95","def":1840,"l":[{"c":1840,"n":"QND_1995_To_WGS_1984_1","a":null,"ar":"Qatar - onshore.","b":[50.69,24.55,51.68,26.2],"t":[-119.4248,-303.65872,-11.00061,1.164298,0.174458,1.096259,3.657065]}]},"karbala":{"ell":"+a=6378249.145 +rf=293.465","n":"Karbala 1979","def":5078,"l":[{"c":5078,"n":"Karbala_1979_to_WGS_84_(2)","a":1.0,"ar":"Iraq - onshore.","b":[38.79,29.06,48.61,37.39],"t":[70.995,-335.916,262.898,0.0,0.0,0.0,0.0]}]},"psd93":{"ell":"+a=6378249.145 +rf=293.465","n":"PSD93","def":1439,"l":[{"c":1439,"n":"PSD93_to_WGS_84_(1)","a":0.5,"ar":"Oman - onshore. Includes Musandam and the Kuria Muria (Al Hallaniyah) islands.","b":[51.99,16.59,59.91,26.58],"t":[-180.624,-225.516,173.919,-0.81,-1.898,8.336,16.71006]},{"c":1617,"n":"PSD93_to_WGS_84_(3)","a":0.5,"ar":"Oman - block 4.","b":[56.5,19.58,59.02,21.17],"t":[-191.808,-250.512,167.861,-0.792,-1.653,8.558,20.703]},{"c":8581,"n":"PSD93_to_WGS_84_(2)","a":2.5,"ar":"Oman - onshore. Includes Musandam and the Kuria Muria (Al Hallaniyah) islands.","b":[51.99,16.59,59.91,26.58],"t":[-182.045435,-225.60454,173.384038,-0.615998,-1.655001,8.378,16.867236]}]},"ed50":{"ell":"+ellps=intl","n":"ED50","def":1087,"l":[{"c":1087,"n":"ED_1950_To_WGS_1984_37","a":2.5,"ar":"Jordan.","b":[34.88,29.18,39.31,33.38],"t":[-112.0,-110.3,-140.2,0.0,0.0,0.0,0.0]},{"c":1137,"n":"ED50_to_WGS_84_(5)","a":13.0,"ar":"Egypt - Western Desert.","b":[24.7,25.71,30.0,31.68],"t":[-130.0,-117.0,-151.0,0.0,0.0,0.0,0.0]},{"c":1810,"n":"ED50_to_WGS_84_(31)","a":15.0,"ar":"Egypt - Western Desert.","b":[24.7,25.71,30.0,31.68],"t":[-84.0,-103.0,-122.5,0.0,0.0,0.554,0.2263]},{"c":1135,"n":"ED50_to_WGS_84_(3)","a":null,"ar":"Iraq, Israel, Jordan, Lebanon, Kuwait, Saudi Arabia and Syria - onshore.","b":[34.17,16.37,55.67,37.39],"t":[-103.0,-106.0,-141.0,0.0,0.0,0.0,0.0]}]},"ksagrf17":{"ell":"+ellps=GRS80","n":"KSA-GRF17","def":9383,"l":[{"c":9383,"n":"KSA-GRF17_To_WGS_1984_1","a":1.0,"ar":"Saudi Arabia - onshore and offshore.","b":[34.44,16.29,55.67,32.16],"t":[0.0,0.0,0.0,-0.008393,0.000749,-0.010276,0.0]}]}};
const ESRIWKT={"4326":"GEOGCS[\"GCS_WGS_1984\",DATUM[\"D_WGS_1984\",SPHEROID[\"WGS_1984\",6378137.0,298.257223563]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]]","22991":"PROJCS[\"Egypt_Blue_Belt\",GEOGCS[\"GCS_Egypt_1907\",DATUM[\"D_Egypt_1907\",SPHEROID[\"Helmert_1906\",6378200.0,298.3]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",300000.0],PARAMETER[\"False_Northing\",1100000.0],PARAMETER[\"Central_Meridian\",35.0],PARAMETER[\"Scale_Factor\",1.0],PARAMETER[\"Latitude_Of_Origin\",30.0],UNIT[\"Meter\",1.0]]","22992":"PROJCS[\"Egypt_Red_Belt\",GEOGCS[\"GCS_Egypt_1907\",DATUM[\"D_Egypt_1907\",SPHEROID[\"Helmert_1906\",6378200.0,298.3]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",615000.0],PARAMETER[\"False_Northing\",810000.0],PARAMETER[\"Central_Meridian\",31.0],PARAMETER[\"Scale_Factor\",1.0],PARAMETER[\"Latitude_Of_Origin\",30.0],UNIT[\"Meter\",1.0]]","22993":"PROJCS[\"Egypt_Purple_Belt\",GEOGCS[\"GCS_Egypt_1907\",DATUM[\"D_Egypt_1907\",SPHEROID[\"Helmert_1906\",6378200.0,298.3]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",700000.0],PARAMETER[\"False_Northing\",200000.0],PARAMETER[\"Central_Meridian\",27.0],PARAMETER[\"Scale_Factor\",1.0],PARAMETER[\"Latitude_Of_Origin\",30.0],UNIT[\"Meter\",1.0]]","22994":"PROJCS[\"Egypt_Extended_Purple_Belt\",GEOGCS[\"GCS_Egypt_1907\",DATUM[\"D_Egypt_1907\",SPHEROID[\"Helmert_1906\",6378200.0,298.3]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",700000.0],PARAMETER[\"False_Northing\",1200000.0],PARAMETER[\"Central_Meridian\",27.0],PARAMETER[\"Scale_Factor\",1.0],PARAMETER[\"Latitude_Of_Origin\",30.0],UNIT[\"Meter\",1.0]]","2318":"PROJCS[\"Ain_el_Abd_Aramco_Lambert\",GEOGCS[\"GCS_Ain_el_Abd_1970\",DATUM[\"D_Ain_el_Abd_1970\",SPHEROID[\"International_1924\",6378388.0,297.0]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Lambert_Conformal_Conic\"],PARAMETER[\"False_Easting\",0.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",48.0],PARAMETER[\"Standard_Parallel_1\",17.0],PARAMETER[\"Standard_Parallel_2\",33.0],PARAMETER[\"Latitude_Of_Origin\",25.08951],UNIT[\"Meter\",1.0]]","3997":"PROJCS[\"WGS_1984_Dubai_Local_TM\",GEOGCS[\"GCS_WGS_1984\",DATUM[\"D_WGS_1984\",SPHEROID[\"WGS_1984\",6378137.0,298.257223563]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",55.3333333333333],PARAMETER[\"Scale_Factor\",1.0],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","2932":"PROJCS[\"QND_1995_Qatar_National_Grid\",GEOGCS[\"GCS_QND_1995\",DATUM[\"D_QND_1995\",SPHEROID[\"International_1924\",6378388.0,297.0]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",200000.0],PARAMETER[\"False_Northing\",300000.0],PARAMETER[\"Central_Meridian\",51.2166666666667],PARAMETER[\"Scale_Factor\",0.99999],PARAMETER[\"Latitude_Of_Origin\",24.45],UNIT[\"Meter\",1.0]]","31901":"PROJCS[\"KUDAMS_KTM\",GEOGCS[\"GCS_KUDAMS\",DATUM[\"D_Kuwait_Utility\",SPHEROID[\"GRS_1980\",6378137.0,298.257222101]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",48.0],PARAMETER[\"Scale_Factor\",1.0],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","20499":"PROJCS[\"Bahrain_State_Grid\",GEOGCS[\"GCS_Ain_el_Abd_1970\",DATUM[\"D_Ain_el_Abd_1970\",SPHEROID[\"International_1924\",6378388.0,297.0]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",51.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","3392":"PROJCS[\"Karbala_1979_Polservice_UTM_Zone_38N\",GEOGCS[\"GCS_Karbala_1979_Polservice\",DATUM[\"D_Karbala_1979_Polservice\",SPHEROID[\"Clarke_1880_RGS\",6378249.145,293.465]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",45.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","3393":"PROJCS[\"Karbala_1979_Polservice_UTM_Zone_39N\",GEOGCS[\"GCS_Karbala_1979_Polservice\",DATUM[\"D_Karbala_1979_Polservice\",SPHEROID[\"Clarke_1880_RGS\",6378249.145,293.465]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",51.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","3394":"PROJCS[\"Nahrwan_1934_Iraq_Zone\",GEOGCS[\"GCS_Nahrwan_1934\",DATUM[\"D_Nahrwan_1934\",SPHEROID[\"Clarke_1880_RGS\",6378249.145,293.465]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Lambert_Conformal_Conic\"],PARAMETER[\"False_Easting\",1500000.0],PARAMETER[\"False_Northing\",1166200.0],PARAMETER[\"Central_Meridian\",45.0],PARAMETER[\"Standard_Parallel_1\",32.5],PARAMETER[\"Scale_Factor\",0.9987864078],PARAMETER[\"Latitude_Of_Origin\",32.5],UNIT[\"Meter\",1.0]]","3066":"PROJCS[\"ED_1950_Jordan_TM\",GEOGCS[\"GCS_European_1950\",DATUM[\"D_European_1950\",SPHEROID[\"International_1924\",6378388.0,297.0]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",-3000000.0],PARAMETER[\"Central_Meridian\",37.0],PARAMETER[\"Scale_Factor\",0.9998],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","3439":"PROJCS[\"PDO_1993_UTM_Zone_39N\",GEOGCS[\"GCS_PDO_1993\",DATUM[\"D_PDO_1993\",SPHEROID[\"Clarke_1880_RGS\",6378249.145,293.465]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",51.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","3440":"PROJCS[\"PDO_1993_UTM_Zone_40N\",GEOGCS[\"GCS_PDO_1993\",DATUM[\"D_PDO_1993\",SPHEROID[\"Clarke_1880_RGS\",6378249.145,293.465]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",57.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","27039":"PROJCS[\"Nahrwan_1967_UTM_Zone_39N\",GEOGCS[\"GCS_Nahrwan_1967\",DATUM[\"D_Nahrwan_1967\",SPHEROID[\"Clarke_1880_RGS\",6378249.145,293.465]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",51.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","27040":"PROJCS[\"Nahrwan_1967_UTM_Zone_40N\",GEOGCS[\"GCS_Nahrwan_1967\",DATUM[\"D_Nahrwan_1967\",SPHEROID[\"Clarke_1880_RGS\",6378249.145,293.465]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",57.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","20436":"PROJCS[\"Ain_el_Abd_UTM_Zone_36N\",GEOGCS[\"GCS_Ain_el_Abd_1970\",DATUM[\"D_Ain_el_Abd_1970\",SPHEROID[\"International_1924\",6378388.0,297.0]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",33.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","20437":"PROJCS[\"Ain_el_Abd_UTM_Zone_37N\",GEOGCS[\"GCS_Ain_el_Abd_1970\",DATUM[\"D_Ain_el_Abd_1970\",SPHEROID[\"International_1924\",6378388.0,297.0]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",39.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","20438":"PROJCS[\"Ain_el_Abd_UTM_Zone_38N\",GEOGCS[\"GCS_Ain_el_Abd_1970\",DATUM[\"D_Ain_el_Abd_1970\",SPHEROID[\"International_1924\",6378388.0,297.0]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",45.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","20439":"PROJCS[\"Ain_el_Abd_UTM_Zone_39N\",GEOGCS[\"GCS_Ain_el_Abd_1970\",DATUM[\"D_Ain_el_Abd_1970\",SPHEROID[\"International_1924\",6378388.0,297.0]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",51.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","20440":"PROJCS[\"Ain_el_Abd_UTM_Zone_40N\",GEOGCS[\"GCS_Ain_el_Abd_1970\",DATUM[\"D_Ain_el_Abd_1970\",SPHEROID[\"International_1924\",6378388.0,297.0]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",57.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","9356":"PROJCS[\"KSA-GRF17_UTM_zone_36N\",GEOGCS[\"KSA-GRF17\",DATUM[\"Kingdom_of_Saudi_Arabia_Geodetic_Reference_Frame_2017\",SPHEROID[\"GRS_1980\",6378137.0,298.257222101]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",33.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","9357":"PROJCS[\"KSA-GRF17_UTM_zone_37N\",GEOGCS[\"KSA-GRF17\",DATUM[\"Kingdom_of_Saudi_Arabia_Geodetic_Reference_Frame_2017\",SPHEROID[\"GRS_1980\",6378137.0,298.257222101]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",39.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","9358":"PROJCS[\"KSA-GRF17_UTM_zone_38N\",GEOGCS[\"KSA-GRF17\",DATUM[\"Kingdom_of_Saudi_Arabia_Geodetic_Reference_Frame_2017\",SPHEROID[\"GRS_1980\",6378137.0,298.257222101]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",45.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","9359":"PROJCS[\"KSA-GRF17_UTM_zone_39N\",GEOGCS[\"KSA-GRF17\",DATUM[\"Kingdom_of_Saudi_Arabia_Geodetic_Reference_Frame_2017\",SPHEROID[\"GRS_1980\",6378137.0,298.257222101]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",51.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]","9360":"PROJCS[\"KSA-GRF17_UTM_zone_40N\",GEOGCS[\"KSA-GRF17\",DATUM[\"Kingdom_of_Saudi_Arabia_Geodetic_Reference_Frame_2017\",SPHEROID[\"GRS_1980\",6378137.0,298.257222101]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",57.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0]]"};
/* projections exactly as EPSG v12 defines them; the datum shift is chosen like ArcGIS Pro: a named EPSG/Esri transformation (WKID) */
const CL='+a=6378249.145 +rf=293.465';
const CRS=[
 {g:'world',id:'wgs84',geo:true,ar:'WGS 84 — خطوط طول وعرض (GPS)',en:'WGS 84 — latitude / longitude (GPS)',p:'+proj=longlat +datum=WGS84 +no_defs',epsg:'4326',esri:'GCS_WGS_1984'},
 {g:'world',id:'utm',zones:'all',ar:'WGS 84 / UTM',en:'WGS 84 / UTM',p:'+proj=utm +zone=Z +datum=WGS84 +units=m +no_defs',epsg:'326Z / 327Z',exact:true},
 {g:'eg',id:'eg-red',d:'egypt1907',ar:'مصر 1907 / الحزام الأحمر',en:'Egypt 1907 / Red Belt',p:'+proj=tmerc +lat_0=30 +lon_0=31 +k=1 +x_0=615000 +y_0=810000 +ellps=helmert +units=m +no_defs',epsg:'22992',esri:'Egypt_Red_Belt'},
 {g:'eg',id:'eg-purple',d:'egypt1907',ar:'مصر 1907 / الحزام البنفسجي',en:'Egypt 1907 / Purple Belt',p:'+proj=tmerc +lat_0=30 +lon_0=27 +k=1 +x_0=700000 +y_0=200000 +ellps=helmert +units=m +no_defs',epsg:'22993',esri:'Egypt_Purple_Belt'},
 {g:'eg',id:'eg-xpurple',d:'egypt1907',ar:'مصر 1907 / البنفسجي الممتد',en:'Egypt 1907 / Extended Purple Belt',p:'+proj=tmerc +lat_0=30 +lon_0=27 +k=1 +x_0=700000 +y_0=1200000 +ellps=helmert +units=m +no_defs',epsg:'22994',esri:'Egypt_Extended_Purple_Belt'},
 {g:'eg',id:'eg-blue',d:'egypt1907',ar:'مصر 1907 / الحزام الأزرق',en:'Egypt 1907 / Blue Belt',p:'+proj=tmerc +lat_0=30 +lon_0=35 +k=1 +x_0=300000 +y_0=1100000 +ellps=helmert +units=m +no_defs',epsg:'22991',esri:'Egypt_Blue_Belt'},
 {g:'sa',id:'ksa17',d:'ksagrf17',zones:[36,37,38,39,40],ar:'KSA-GRF17 / UTM (النظام السعودي الحديث)',en:'KSA-GRF17 / UTM',p:'+proj=utm +zone=Z +ellps=GRS80 +units=m +no_defs',epsg:'93Z'},
 {g:'sa',id:'ainabd',d:'ainabd',zones:[36,37,38,39,40],ar:'Ain el Abd / UTM',en:'Ain el Abd / UTM',p:'+proj=utm +zone=Z +ellps=intl +units=m +no_defs',epsg:'204Z'},
 {g:'sa',id:'aramco',d:'ainabd',ar:'Ain el Abd / Aramco Lambert',en:'Ain el Abd / Aramco Lambert',p:'+proj=lcc +lat_0=25.08951 +lon_0=48 +lat_1=17 +lat_2=33 +x_0=0 +y_0=0 +ellps=intl +units=m +no_defs',epsg:'2318'},
 {g:'ae',id:'nahr-ad',d:'nahrwan67',zones:[39,40],ar:'Nahrwan 1967 / UTM — أبوظبي',en:'Nahrwan 1967 / UTM — Abu Dhabi',p:'+proj=utm +zone=Z '+CL+' +units=m +no_defs',epsg:'270Z',tf:6999},
 {g:'ae',id:'nahr-dxb',d:'nahrwan67',zones:[39,40],ar:'Nahrwan 1967 / UTM — دبي',en:'Nahrwan 1967 / UTM — Dubai',p:'+proj=utm +zone=Z '+CL+' +units=m +no_defs',epsg:'270Z',tf:15953},
 {g:'ae',id:'dltm',ar:'Dubai Local TM (DLTM)',en:'Dubai Local TM (DLTM)',p:'+proj=tmerc +lat_0=0 +lon_0=55.33333333333333 +k=1 +x_0=500000 +y_0=0 +datum=WGS84 +units=m +no_defs',epsg:'3997',exact:true},
 {g:'qa',id:'qnd95',d:'qnd95',ar:'QND95 / الشبكة الوطنية القطرية',en:'QND95 / Qatar National Grid',p:'+proj=tmerc +lat_0=24.45 +lon_0=51.21666666666667 +k=0.99999 +x_0=200000 +y_0=300000 +ellps=intl +units=m +no_defs',epsg:'2932'},
 {g:'kw',id:'ktm',d:'kudams',ar:'KUDAMS / KTM',en:'KUDAMS / KTM',p:'+proj=tmerc +lat_0=0 +lon_0=48 +k=1 +x_0=500000 +y_0=0 +ellps=GRS80 +units=m +no_defs',epsg:'31901'},
 {g:'bh',id:'bahrain',d:'ainabd',ar:'Ain el Abd / Bahrain Grid',en:'Ain el Abd / Bahrain Grid',p:'+proj=utm +zone=39 +ellps=intl +units=m +no_defs',epsg:'20499',tf:1110},
 {g:'om',id:'psd93',d:'psd93',zones:[39,40],ar:'PSD93 / UTM',en:'PSD93 / UTM',p:'+proj=utm +zone=Z '+CL+' +units=m +no_defs',epsg:'34xx'},
 {g:'iq',id:'karbala',d:'karbala',zones:[38,39],ar:'Karbala 1979 / UTM',en:'Karbala 1979 / UTM',p:'+proj=utm +zone=Z '+CL+' +units=m +no_defs',epsg:'3392/3393'},
 {g:'iq',id:'iraqzone',d:'nahrwan34',ar:'Nahrwan 1934 / Iraq zone',en:'Nahrwan 1934 / Iraq zone',p:'+proj=lcc +lat_1=32.5 +lat_0=32.5 +lon_0=45 +k_0=0.9987864078 +x_0=1500000 +y_0=1166200 '+CL+' +units=m +no_defs',epsg:'3394'},
 {g:'jo',id:'jtm',d:'ed50',ar:'ED50 / Jordan TM (JTM)',en:'ED50 / Jordan TM (JTM)',p:'+proj=tmerc +lat_0=0 +lon_0=37 +k=0.9998 +x_0=500000 +y_0=-3000000 +ellps=intl +units=m +no_defs',epsg:'3066'},
 {g:'custom',id:'custom',ar:'نظام آخر (EPSG / proj4)',en:'Other (EPSG / proj4)'}
];
function epsgOf(c,side){if(!c||!c.epsg)return '';const z=+(side.zone||(c.zones==='all'?36:c.zones?c.zones[0]:0));
 if(c.id==='utm')return String((side.south?32700:32600)+z);if(c.id==='ksa17')return String(9320+z);if(c.id==='ainabd')return String(20400+z);if(c.id==='nahr-ad'||c.id==='nahr-dxb')return String(27000+z);if(c.id==='psd93')return z===39?'3439':'3440';if(c.id==='karbala')return z===38?'3392':'3393';return c.epsg}
function tfList(c){return c&&c.d?TF[c.d].l:[]}
function bestTF(c,lon,lat){const L=tfList(c).filter(x=>x.b&&lon>=x.b[0]&&lon<=x.b[2]&&lat>=x.b[1]&&lat<=x.b[3]&&x.a);if(!L.length)return null;L.sort((p,q)=>p.a-q.a);return L[0].c}
const GROUPS={world:['عالمي','Worldwide'],eg:['مصر','Egypt'],sa:['السعودية','Saudi Arabia'],ae:['الإمارات','UAE'],qa:['قطر','Qatar'],kw:['الكويت','Kuwait'],bh:['البحرين','Bahrain'],om:['عُمان','Oman'],iq:['العراق','Iraq'],jo:['الأردن','Jordan'],custom:['مخصص','Custom']};
const crsById=id=>CRS.find(c=>c.id===id);
function crsOptions(sel){return Object.keys(GROUPS).map(g=>`<optgroup label="${GROUPS[g][LANG()==='ar'?0:1]}">${CRS.filter(c=>c.g===g).map(c=>`<option value="${c.id}"${c.id===sel?' selected':''}>${esc(c[LANG()]||c.en)}</option>`).join('')}</optgroup>`).join('')}
function zoneOptions(c,z){const zs=c.zones==='all'?Array.from({length:60},(_,i)=>i+1):c.zones;return zs.map(n=>`<option value="${n}"${n==z?' selected':''}>${n}</option>`).join('')}
/* side = {id, zone, south, tow, custom} → {proj, geo, acc, exact, label} */
function resolve(side){const c=crsById(side.id);if(!c)return null;
 if(c.id==='custom'){if(!side.customProj)return null;const geo=/\+proj=longlat|GEOGCS\[|GEOGCRS\[/i.test(side.customProj)&&!/PROJCS|PROJCRS/i.test(side.customProj);return {proj:side.customProj,geo,label:side.customLabel||'custom'}}
 let p=c.p;if(c.zones){const z=side.zone||(c.zones==='all'?36:c.zones[0]);p=p.replace('Z',z);if(c.zones==='all'&&side.south)p+=' +south'}
 let tf=null,acc=c.acc,custom=false;
 if(c.d){const D=TF[c.d];const code=+(side.tf||side._auto||c.tf||D.def);tf=D.l.find(x=>x.c===code)||D.l.find(x=>x.c===D.def)||D.l[0];
  if(side.tow&&/^\s*-?[\d.]+(\s*,\s*-?[\d.e-]+){2}(\s*,\s*-?[\d.e-]+){0,4}\s*$/.test(side.tow)){p+=' +towgs84='+side.tow.replace(/\s/g,'');custom=true;tf=null}else p+=' +towgs84='+tf.t.join(',');acc=tf?tf.a:null}
 const ep=epsgOf(c,side);
 return {proj:p,geo:!!c.geo,acc,exact:!!c.exact||!!c.geo,tf,custom,epsg:ep,label:(c[LANG()]||c.en)+(c.zones?' '+(side.zone||'')+(c.zones==='all'?(side.south?'S':'N'):'N'):''),wkt:ESRIWKT[ep]||(c.id==='utm'?utmWKT(+(side.zone||36),!!side.south):null)}}
function utmWKT(z,s){return `PROJCS["WGS_1984_UTM_Zone_${z}${s?'S':'N'}",GEOGCS["GCS_WGS_1984",DATUM["D_WGS_1984",SPHEROID["WGS_1984",6378137.0,298.257223563]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]],PROJECTION["Transverse_Mercator"],PARAMETER["False_Easting",500000.0],PARAMETER["False_Northing",${s?'10000000.0':'0.0'}],PARAMETER["Central_Meridian",${z*6-183}.0],PARAMETER["Scale_Factor",0.9996],PARAMETER["Latitude_Of_Origin",0.0],UNIT["Meter",1.0]]`}
/* like ArcGIS Pro: when the transformation is left on "automatic", use the most accurate EPSG transformation whose area covers the data */
function autoTF(side,lon,lat){const c=crsById(side.id);if(!c||!c.d||side.tf)return false;const b=bestTF(c,lon,lat)||c.tf||TF[c.d].def;const ch=side._auto!==b;side._auto=b;return ch}
function makeTx(a,b){const A=resolve(a),B=resolve(b);if(!A||!B||typeof proj4==='undefined')return null;const f=proj4(A.proj,B.proj);return {A,B,fwd:(x,y)=>{const r=f.forward([x,y]);return [r[0],r[1]]}}}
const utmZone=lon=>Math.min(60,Math.max(1,Math.floor((lon+180)/6)+1));

/* ================= number & DMS parsing ================= */
function normDigits(s){return String(s??'').replace(/[٠-٩]/g,d=>'٠١٢٣٤٥٦٧٨٩'.indexOf(d)).replace(/[۰-۹]/g,d=>'۰۱۲۳۴۵۶۷۸۹'.indexOf(d)).replace(/٫/g,'.').replace(/٬/g,'').trim()}
function num(s,commaDec){if(typeof s==='number')return s;s=normDigits(s);if(!s)return NaN;if(commaDec)s=s.replace(/\./g,'').replace(',','.');else s=s.replace(/,/g,'');return /^[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?$/i.test(s)?parseFloat(s):NaN}
function parseAngle(s){if(typeof s==='number')return s;s=normDigits(s);if(!s)return NaN;const plain=num(s);if(!isNaN(plain))return plain;
 let neg=/^-|[SWسغ]\s*$|^[SWسغ]/i.test(s)||/[جغ]/.test(s);const parts=s.replace(/[NSEWشقجغ]/gi,' ').match(/[\d.]+/g);if(!parts)return NaN;
 const [d,m=0,sec=0]=parts.map(Number);const v=Math.abs(d)+m/60+sec/3600;return neg?-v:v}
function dms(v,lat){const h=lat?(v<0?'S':'N'):(v<0?'W':'E');v=Math.abs(v);let d=Math.floor(v),m=Math.floor((v-d)*60),s=((v-d)*60-m)*60;if(s>=59.9995){s=0;m++}if(m>=60){m=0;d++}return `${d}°${String(m).padStart(2,'0')}′${s.toFixed(3).padStart(6,'0')}″${h}`}
const fx=(v,n)=>Number.isFinite(v)?v.toFixed(n):'';

/* ================= table import: paste / CSV / XLSX ================= */
function parseText(txt){txt=txt.replace(/^\uFEFF/,'');const lines=txt.split(/\r?\n/).filter(l=>l.trim());if(!lines.length)return [];
 const sample=lines.slice(0,20).join('\n');let sep;
 if(sample.includes('\t'))sep='\t';else{const c=(sample.match(/,/g)||[]).length,sc=(sample.match(/;/g)||[]).length;sep=sc>c/2&&sc>0?';':c>0?',':null}
 return lines.map(l=>sep?splitCSV(l,sep):l.trim().split(/\s+/))}
function splitCSV(l,sep){if(sep==='\t')return l.split('\t');const out=[];let cur='',q=false;for(let i=0;i<l.length;i++){const ch=l[i];if(q){if(ch==='"'){if(l[i+1]==='"'){cur+='"';i++}else q=false}else cur+=ch}else if(ch==='"')q=true;else if(ch===sep){out.push(cur);cur=''}else cur+=ch}out.push(cur);return out}
async function inflate(bytes,method){if(method===0)return bytes;if(method!==8||typeof DecompressionStream==='undefined')throw new Error('zip');
 const ds=new DecompressionStream('deflate-raw');const w=ds.writable.getWriter();w.write(bytes);w.close();return new Uint8Array(await new Response(ds.readable).arrayBuffer())}
async function unzip(buf){const u=new Uint8Array(buf),v=new DataView(buf);let e=-1;for(let i=u.length-22;i>=Math.max(0,u.length-70000);i--){if(v.getUint32(i,true)===0x06054b50){e=i;break}}if(e<0)throw new Error('zip');
 const n=v.getUint16(e+10,true);let p=v.getUint32(e+16,true);const files={};const dec=new TextDecoder();
 for(let k=0;k<n;k++){const method=v.getUint16(p+10,true),csize=v.getUint32(p+20,true),nl=v.getUint16(p+28,true),xl=v.getUint16(p+30,true),cl=v.getUint16(p+32,true),off=v.getUint32(p+42,true);const name=dec.decode(u.subarray(p+46,p+46+nl));
  files[name]={method,csize,off};p+=46+nl+xl+cl}
 return {names:Object.keys(files),async read(name){const f=files[name];if(!f)return null;const ln=v.getUint16(f.off+26,true),lx=v.getUint16(f.off+28,true);const st=f.off+30+ln+lx;return dec.decode(await inflate(u.slice(st,st+f.csize),f.method))}}}
const colIdx=r=>{const m=/^([A-Z]+)/.exec(r);let n=0;for(const ch of m[1])n=n*26+ch.charCodeAt(0)-64;return n-1};
async function readXlsx(buf){const z=await unzip(buf);const P=s=>new DOMParser().parseFromString(s,'application/xml');
 const wb=P(await z.read('xl/workbook.xml'));const rels=P(await z.read('xl/_rels/workbook.xml.rels')||'<r/>');const relMap={};[...rels.getElementsByTagName('Relationship')].forEach(r=>relMap[r.getAttribute('Id')]=r.getAttribute('Target'));
 const ss=[];const sx=await z.read('xl/sharedStrings.xml');if(sx)[...P(sx).getElementsByTagName('si')].forEach(si=>ss.push([...si.getElementsByTagName('t')].map(x=>x.textContent).join('')));
 const sheets=[...wb.getElementsByTagName('sheet')].map(s=>{const rid=s.getAttribute('r:id')||s.getAttributeNS('http://schemas.openxmlformats.org/officeDocument/2006/relationships','id');let tg=relMap[rid]||'';tg=tg.startsWith('/')?tg.slice(1):'xl/'+tg.replace(/^\.\//,'');return {name:s.getAttribute('name'),path:tg}});
 return {sheets:sheets.map(s=>s.name),async rows(i){const x=await z.read(sheets[i].path);if(!x)return [];const d=P(x);const out=[];
  [...d.getElementsByTagName('row')].forEach(row=>{const arr=[];[...row.getElementsByTagName('c')].forEach(c=>{const ty=c.getAttribute('t');const vv=c.getElementsByTagName('v')[0];let val='';
   if(ty==='s')val=ss[+vv?.textContent]??'';else if(ty==='inlineStr')val=[...c.getElementsByTagName('t')].map(q=>q.textContent).join('');else val=vv?vv.textContent:'';
   arr[colIdx(c.getAttribute('r')||'A1')]=val});for(let k=0;k<arr.length;k++)if(arr[k]===undefined)arr[k]='';if(arr.some(q=>String(q).trim()!==''))out.push(arr)});return out}}}

/* guess column roles */
function guessRoles(rows,hasHeader,geo){const w=Math.max(...rows.slice(0,50).map(r=>r.length));const roles=Array(w).fill('skip');const hdr=hasHeader?rows[0].map(h=>normDigits(h).toLowerCase()):[];
 const pats={id:/^(pt|pnt|point|no\.?|id|name|stn|station|رقم|النقطة|نقطة|اسم|م)$|^(point|pt)[ _-]?(no|id|num)/i,x:/^(x|e|east|easting|east\(x\)|lon|long|lng|longitude|شرق|الشرقي|شرقي|خط الطول|طول)$/i,y:/^(y|n|north|northing|lat|latitude|شمال|الشمالي|شمالي|خط العرض|عرض)$/i,z:/^(z|h|el|elev|elevation|level|height|rl|منسوب|المنسوب|ارتفاع|الارتفاع)$/i,code:/(code|desc|description|remark|feature|كود|الكود|وصف|الوصف|ملاحظ)/i};
 if(hasHeader){hdr.forEach((h,i)=>{for(const k of ['id','x','y','z','code'])if(!roles.includes(k)&&pats[k].test(h.trim())){roles[i]=k;break}});if(roles.includes('x')&&roles.includes('y'))return roles}
 const body=rows.slice(hasHeader?1:0,60);const numeric=i=>{const vals=body.map(r=>geo?parseAngle(r[i]):num(r[i])).filter(v=>!isNaN(v));return vals.length>=Math.max(1,body.length*0.8)?vals:null};
 const stats=[];for(let i=0;i<w;i++){if(roles[i]!=='skip')continue;const v=numeric(i);stats.push({i,v,int:v&&v.every(q=>Number.isInteger(q)),avg:v?v.reduce((a,b)=>a+Math.abs(b),0)/v.length:0})}
 const nums=stats.filter(s=>s.v);let k=0;
 if(nums.length>=3&&nums[0].int&&nums[0].avg<100000&&!roles.includes('id')){roles[nums[0].i]='id';k=1}
 const xy=nums.slice(k,k+2);if(xy.length===2&&!roles.includes('x')){let [a,b]=xy;
  if(!geo&&a.avg>1e6&&b.avg<1e6)[a,b]=[b,a];
  if(geo&&Math.abs(a.avg)<Math.abs(b.avg)&&b.avg<=180&&a.avg<=90)[a,b]=[b,a];/* lat usually first → x is lon (larger in our region) */
  roles[a.i]='x';roles[b.i]='y';const zc=nums[k+2];if(zc&&!roles.includes('z'))roles[zc.i]='z'}
 if(!roles.includes('id')){const s=stats.find(s=>roles[s.i]==='skip'&&s.i<(roles.indexOf('x')<0?99:roles.indexOf('x')));if(s)roles[s.i]='id'}
 const txt=stats.find(s=>!s.v&&roles[s.i]==='skip');if(txt&&!roles.includes('code'))roles[txt.i]='code';
 return roles}

/* ================= writers ================= */
function dxfStr(s){return String(s).replace(/[\r\n]+/g,' ').replace(/[^\x20-\x7e]/g,c=>'\\U+'+c.charCodeAt(0).toString(16).toUpperCase().padStart(4,'0'))}
const AR2L={'ا':'A','أ':'A','إ':'E','آ':'A','ب':'B','ت':'T','ث':'TH','ج':'G','ح':'H','خ':'KH','د':'D','ذ':'Z','ر':'R','ز':'Z','س':'S','ش':'SH','ص':'S','ض':'D','ط':'T','ظ':'Z','ع':'A','غ':'GH','ف':'F','ق':'K','ك':'K','ل':'L','م':'M','ن':'N','ه':'H','ة':'A','و':'W','ي':'Y','ى':'A','ئ':'E','ؤ':'O','ء':'A',' ':'_'};
function layerName(s){s=String(s||'').trim().replace(/[\u064B-\u065F]/g,'').replace(/[\u0600-\u06FF ]/g,c=>AR2L[c]??'');const a=s.replace(/[^A-Za-z0-9_\-$]/g,'_').replace(/_+/g,'_').replace(/^_|_$/g,'');return a?a.slice(0,60).toUpperCase():''}
function buildDXF(pts,o){const L=[];const g=(c,v)=>L.push(String(c),String(v));const layers=new Map();let ci=1;const COLORS=[1,2,3,4,5,6,30,40,140,200,210,90];
 const lay=(n,col)=>{if(!layers.has(n))layers.set(n,col??COLORS[(ci++)%COLORS.length]);return n};
 lay('TP_POINTS',7);if(o.lblId)lay('TP_PT_NO',2);if(o.lblZ)lay('TP_ELEV',3);if(o.lblCode)lay('TP_CODE',4);
 const codeLayer=new Map();let unnamed=0;const layerOf=c=>{if(!o.byCode||!c)return 'TP_POINTS';if(!codeLayer.has(c)){let n=layerName(c);if(!n)n='CODE_'+(++unnamed);let b=n,i=2;while([...codeLayer.values()].includes(n))n=b+'_'+i++;codeLayer.set(c,lay(n))}return codeLayer.get(c)};
 let minx=Infinity,miny=Infinity,maxx=-Infinity,maxy=-Infinity;pts.forEach(p=>{minx=Math.min(minx,p.x);miny=Math.min(miny,p.y);maxx=Math.max(maxx,p.x);maxy=Math.max(maxy,p.y)});
 const h=o.h||1,E=[];const e=(c,v)=>E.push(String(c),String(v));const f=v=>(Math.round(v*10000)/10000).toString();
 pts.forEach(p=>{const l=layerOf(p.code);const z=o.pt3d&&Number.isFinite(p.z)?p.z:0;
  e(0,'POINT');e(8,l);e(10,f(p.x));e(20,f(p.y));e(30,f(z));
  const tx=p.x+h*0.6;let ty=p.y+h*0.3;
  const text=(layer,s)=>{e(0,'TEXT');e(8,layer);e(10,f(tx));e(20,f(ty));e(30,f(z));e(40,f(h));e(1,dxfStr(s));e(7,'TP_ARIAL');ty-=h*1.5};
  if(o.lblId&&p.id!=='')text('TP_PT_NO',p.id);if(o.lblZ&&Number.isFinite(p.z))text('TP_ELEV',p.z.toFixed(o.dec));if(o.lblCode&&p.code)text('TP_CODE',p.code)});
 if(o.join!=='none'){const runs=[];if(o.join==='all')runs.push({l:'TP_LINES',p:pts});else{let cur=null;pts.forEach(p=>{if(!cur||cur.c!==p.code){cur={c:p.code,l:'L_'+layerOf(p.code),p:[]};runs.push(cur)}cur.p.push(p)})}
  lay('TP_LINES',1);runs.filter(r=>r.p.length>1).forEach(r=>{const l=lay(r.l==='L_TP_POINTS'?'TP_LINES':r.l,1);const d3=o.pt3d;e(0,'POLYLINE');e(8,l);e(66,1);e(10,0);e(20,0);e(30,0);e(70,d3?8:0);
   r.p.forEach(p=>{e(0,'VERTEX');e(8,l);e(10,f(p.x));e(20,f(p.y));e(30,f(d3&&Number.isFinite(p.z)?p.z:0));e(70,d3?32:0)});e(0,'SEQEND');e(8,l)})}
 g(0,'SECTION');g(2,'HEADER');g(9,'$ACADVER');g(1,'AC1009');g(9,'$INSBASE');g(10,0);g(20,0);g(30,0);
 g(9,'$EXTMIN');g(10,f(minx));g(20,f(miny));g(30,0);g(9,'$EXTMAX');g(10,f(maxx));g(20,f(maxy));g(30,0);g(9,'$PDMODE');g(70,3);g(9,'$PDSIZE');g(40,f(h*0.8));g(9,'$TEXTSTYLE');g(7,'TP_ARIAL');g(0,'ENDSEC');
 g(0,'SECTION');g(2,'TABLES');g(0,'TABLE');g(2,'LTYPE');g(70,1);g(0,'LTYPE');g(2,'CONTINUOUS');g(70,0);g(3,'Solid line');g(72,65);g(73,0);g(40,'0.0');g(0,'ENDTAB');
 g(0,'TABLE');g(2,'LAYER');g(70,layers.size+1);g(0,'LAYER');g(2,'0');g(70,0);g(62,7);g(6,'CONTINUOUS');layers.forEach((c,n)=>{g(0,'LAYER');g(2,n);g(70,0);g(62,c);g(6,'CONTINUOUS')});g(0,'ENDTAB');
 g(0,'TABLE');g(2,'STYLE');g(70,2);g(0,'STYLE');g(2,'STANDARD');g(70,0);g(40,'0.0');g(41,'1.0');g(50,'0.0');g(71,0);g(42,'2.5');g(3,'txt');g(4,'');g(0,'STYLE');g(2,'TP_ARIAL');g(70,0);g(40,'0.0');g(41,'1.0');g(50,'0.0');g(71,0);g(42,f(h));g(3,'arial.ttf');g(4,'');g(0,'ENDTAB');g(0,'ENDSEC');
 g(0,'SECTION');g(2,'BLOCKS');g(0,'ENDSEC');
 g(0,'SECTION');g(2,'ENTITIES');L.push(...E);g(0,'ENDSEC');g(0,'EOF');
 return L.join('\r\n')+'\r\n'}
function buildKML(pts,name,join){const x=s=>esc(s);let pl=pts.map(p=>`<Placemark><name>${x(p.id)}</name>${p.code?`<description>${x(p.code)}</description>`:''}<Point><coordinates>${p.lon.toFixed(8)},${p.lat.toFixed(8)}${Number.isFinite(p.z)?','+p.z:''}</coordinates></Point></Placemark>`).join('\n');
 if(join&&join!=='none'){const runs=[];if(join==='all')runs.push(pts);else{let c=null,cur;pts.forEach(p=>{if(!cur||c!==p.code){cur=[];runs.push(cur);c=p.code}cur.push(p)})}
  pl+=runs.filter(r=>r.length>1).map(r=>`<Placemark><name>${x(r[0].code||'line')}</name><LineString><tessellate>1</tessellate><coordinates>${r.map(p=>p.lon.toFixed(8)+','+p.lat.toFixed(8)).join(' ')}</coordinates></LineString></Placemark>`).join('\n')}
 return `<?xml version="1.0" encoding="UTF-8"?>\n<kml xmlns="http://www.opengis.net/kml/2.2"><Document><name>${x(name)}</name>\n${pl}\n</Document></kml>`}
const csvCell=v=>{v=String(v??'');return /[",\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v};
function download(name,content,type){const b=new Blob([content],{type});const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1500)}
const count=k=>{try{window.TPCount&&window.TPCount(k)}catch{}};
const stamp=()=>new Date().toISOString().slice(0,10);

/* ================= shared UI pieces ================= */
function crsPicker(side,key,st){const c=crsById(st.id);const r=resolve(st);
 return `<div class="wt-crs-side" data-side="${key}"><label class="wt-lbl">${t(side)}</label><select data-k="id">${crsOptions(st.id)}</select>
 ${c&&c.zones?`<div class="wt-zone"><label>${t('zone')} <select data-k="zone">${zoneOptions(c,st.zone)}</select></label>${c.zones==='all'?`<label class="wt-hemi"><select data-k="south"><option value="">${t('north')}</option><option value="1"${st.south?' selected':''}>${t('south')}</option></select></label>`:''}</div>`:''}
 ${c&&c.id==='custom'?`<div class="wt-custom"><input data-k="customIn" dir="ltr" placeholder="${esc(t('customHint'))}" value="${esc(st.customIn||'')}"><button type="button" class="button button-light button-small" data-act="loadcustom">${t('customLoad')}</button><small class="wt-msg">${esc(st.customMsg||'')}</small></div>`:''}
 ${tfSelect(c,st)}<small class="wt-epsg" dir="ltr">${c&&c.epsg?'EPSG / WKID '+epsgOf(c,st):''}</small></div>`}
function tfSelect(c,st){if(!c||!c.d)return '';const L=tfList(c);const cur=st._auto||c.tf||TF[c.d].def;const curT=L.find(x=>x.c==cur);return `<label class="wt-tf"><span>${t('tfL')}</span><select data-k="tf"><option value="">${esc(t('tfAuto'))}${curT?' · '+esc(curT.n):''}</option>${L.map(x=>`<option value="${x.c}"${String(st.tf)===String(x.c)?' selected':''}>${esc(x.n)} · ${x.c} · ${x.a?'±'+x.a+' m':'?'} · ${esc(x.ar.slice(0,38))}</option>`).join('')}</select></label>`}
function accNote(A,B){if(!A||!B)return '';const parts=[A,B].map(x=>x.custom?`<p class="wt-acc">ℹ ${t('tfCustom')}</p>`:x.tf?`<p class="wt-acc${x.tf.a&&x.tf.a<=2?' ok':''}">${x.tf.a&&x.tf.a<=2?'✓':'⚠'} ${esc(t('tfNote')(x.tf.n,x.tf.c,x.tf.a))}${x.tf.a>2?' '+esc(t('acc')(x.tf.a)):''}</p>`:'').join('');return parts||`<p class="wt-acc ok">✓ ${t('accOk')}</p>`}
async function loadCustom(st){const v=(st.customIn||'').trim();st.customMsg='';if(!v)return;
 if(/^\d{4,6}$/.test(v)){try{const r=await fetch('https://epsg.io/'+v+'.proj4');const tx=(await r.text()).trim();if(!r.ok||!tx.startsWith('+'))throw 0;st.customProj=tx;st.customLabel='EPSG:'+v;st.customMsg=t('customOk')+' · EPSG:'+v}catch{st.customProj='';st.customMsg=t('customErr')}}
 else{try{proj4(v);st.customProj=v;st.customLabel='custom';st.customMsg=t('customOk')}catch{st.customProj='';st.customMsg=t('customErr')}}}

/* importer (file / paste) — state: rows, header, roles, sheets */
function importerHTML(st,geo,roleSet){const roles=roleSet.map(r=>[r,t(r==='x'&&geo?'xg':r==='y'&&geo?'yg':r)]);
 const body=st.rows&&st.rows.length?st.rows:null;const w=body?Math.max(...body.slice(0,60).map(r=>r.length)):0;
 return `<div class="wt-import"><div class="wt-drop" data-drop><span>📄 ${t('drop')}</span> <span>${t('or')}</span> <label class="button button-dark button-small">${t('pick')}<input type="file" accept=".xlsx,.csv,.txt,.tsv,.xyz,.pnt" data-file hidden></label> <button type="button" class="text-link wt-sample" data-act="sample">${t('sample')}</button></div>
 <textarea class="wt-paste" data-k="paste" dir="ltr" rows="4" placeholder="${esc(t('paste'))}">${esc(st.paste||'')}</textarea>
 ${st.err?`<p class="wt-err">${esc(st.err)}</p>`:''}
 ${body?`<div class="wt-map"><div class="wt-map-bar"><b>${t('cols')}</b>${st.sheets&&st.sheets.length>1?`<label>${t('sheet')} <select data-k="sheet">${st.sheets.map((s,i)=>`<option value="${i}"${i==st.sheet?' selected':''}>${esc(s)}</option>`).join('')}</select></label>`:''}<label><input type="checkbox" data-k="header"${st.header?' checked':''}> ${t('header')}</label><button type="button" class="button button-light button-small" data-act="swapxy">${t('swapXY')}</button><button type="button" class="text-link" data-act="clear">${t('clear')}</button><small>${body.length-(st.header?1:0)} ${t('rows')}</small></div>
 <div class="wt-table-wrap"><table class="wt-table"><thead><tr>${Array.from({length:w},(_,i)=>`<th><select data-role="${i}">${roles.map(([k,l])=>`<option value="${k}"${st.roles[i]===k?' selected':''}>${l}</option>`).join('')}</select></th>`).join('')}</tr></thead>
 <tbody>${body.slice(0,6).map((r,ri)=>`<tr class="${ri===0&&st.header?'is-h':''}">${Array.from({length:w},(_,i)=>`<td dir="auto">${esc(r[i]??'')}</td>`).join('')}</tr>`).join('')}</tbody></table></div></div>`:''}</div>`}
async function handleFile(st,file){st.err='';st.paste='';try{
 if(/\.xls$/i.test(file.name)){st.err=t('badXls');return}
 const buf=await file.arrayBuffer();const head=new Uint8Array(buf.slice(0,4));
 if(head[0]===0x50&&head[1]===0x4b){const x=await readXlsx(buf);st.xlsx=x;st.sheets=x.sheets;st.sheet=0;st.rows=await x.rows(0)}
 else if(head[0]===0xd0&&head[1]===0xcf){st.err=t('badXls');return}
 else{let txt=new TextDecoder('utf-8').decode(buf);if(txt.includes('\uFFFD'))txt=new TextDecoder('windows-1256').decode(buf);st.rows=parseText(txt);st.sheets=null}
 st.fileName=file.name.replace(/\.[^.]+$/,'');afterRows(st)}catch(e){st.err=t('readErr');st.rows=null}}
function afterRows(st){if(!st.rows||!st.rows.length){st.rows=null;return}const r0=st.rows[0]||[];const geo=!!st.geo;
 st.header=r0.filter(c=>String(c).trim()!==''&&isNaN(geo?parseAngle(c):num(c))).length>=Math.ceil(r0.filter(c=>String(c).trim()!=='').length/2);st.roles=guessRoles(st.rows,st.header,geo)}
function collect(st,geo){const out=[];let skipped=0;if(!st.rows)return {out,skipped};const R=st.roles;const ix=k=>R.indexOf(k);const iX=ix('x'),iY=ix('y'),iZ=ix('z'),iI=ix('id'),iC=ix('code');const keeps=R.map((r,i)=>r==='keep'?i:-1).filter(i=>i>=0);
 const commaDec=st.rows.slice(st.header?1:0,30).some(r=>/^\s*-?\d+,\d+\s*$/.test(normDigits(r[iX]??'')))&&!st.rows.slice(0,30).some(r=>/\d\.\d/.test(r[iX]??''));
 st.rows.slice(st.header?1:0).forEach((r,n)=>{const x=geo?parseAngle(r[iX]):num(r[iX],commaDec),y=geo?parseAngle(r[iY]):num(r[iY],commaDec);if(!Number.isFinite(x)||!Number.isFinite(y)){skipped++;return}
  out.push({id:iI>=0?String(r[iI]??'').trim():String(n+1),x,y,z:iZ>=0?num(r[iZ],commaDec):NaN,code:iC>=0?String(r[iC]??'').trim():'',keep:keeps.map(i=>r[i]??''),row:r})});
 return {out,skipped}}
function bindImporter(root,st,rerender){
 const drop=root.querySelector('[data-drop]');if(drop){['dragover','dragenter'].forEach(ev=>drop.addEventListener(ev,e=>{e.preventDefault();drop.classList.add('over')}));['dragleave','drop'].forEach(ev=>drop.addEventListener(ev,e=>{e.preventDefault();drop.classList.remove('over')}));
  drop.addEventListener('drop',async e=>{const f=e.dataTransfer.files[0];if(f){await handleFile(st,f);rerender()}})}
 root.querySelector('[data-file]')?.addEventListener('change',async e=>{const f=e.target.files[0];if(f){await handleFile(st,f);rerender()}});
 const ta=root.querySelector('[data-k="paste"]');ta?.addEventListener('input',()=>{clearTimeout(ta._t);ta._t=setTimeout(()=>{st.paste=ta.value;st.err='';st.sheets=null;st.rows=parseText(ta.value);afterRows(st);rerender(true)},350)});
 root.querySelector('[data-k="header"]')?.addEventListener('change',e=>{st.header=e.target.checked;st.roles=guessRoles(st.rows,st.header,!!st.geo);rerender()});
 root.querySelector('[data-k="sheet"]')?.addEventListener('change',async e=>{st.sheet=+e.target.value;st.rows=await st.xlsx.rows(st.sheet);afterRows(st);rerender()});
 root.querySelectorAll('[data-role]').forEach(s=>s.addEventListener('change',e=>{const i=+s.dataset.role,v=s.value;if(['id','x','y','z','code'].includes(v))st.roles=st.roles.map((r,j)=>j!==i&&r===v?'skip':r);st.roles[i]=v;rerender()}));
 root.querySelector('[data-act="swapxy"]')?.addEventListener('click',()=>{st.roles=st.roles.map(r=>r==='x'?'y':r==='y'?'x':r);rerender()});
 root.querySelector('[data-act="clear"]')?.addEventListener('click',()=>{Object.assign(st,{rows:null,paste:'',sheets:null,err:'',result:null});rerender()});
}
function previewSVG(pts,labels){if(!pts.length)return '';const P=pts.slice(0,3000);let a=Infinity,b=Infinity,c=-Infinity,d=-Infinity;P.forEach(p=>{a=Math.min(a,p.px);b=Math.min(b,p.py);c=Math.max(c,p.px);d=Math.max(d,p.py)});
 const W=600,H=340,pad=24,sx=(c-a)||1,sy=(d-b)||1,s=Math.min((W-2*pad)/sx,(H-2*pad)/sy);const ox=(W-sx*s)/2,oy=(H-sy*s)/2;const X=v=>(ox+(v-a)*s).toFixed(1),Y=v=>(H-oy-(v-b)*s).toFixed(1);
 const showL=labels&&P.length<=150;
 return `<svg class="wt-svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="${t('preview')}"><rect width="${W}" height="${H}" fill="#0f2a20" rx="12"/>${P.map(p=>`<circle cx="${X(p.px)}" cy="${Y(p.py)}" r="2.6" fill="#d7f16f"/>${showL?`<text x="${+X(p.px)+5}" y="${+Y(p.py)-4}" font-size="9" fill="#cfe3d6">${esc(p.id)}</text>`:''}`).join('')}</svg>`}

/* ================= extra UI text ================= */
Object.assign(T.ar,{tfL:'التحويل (Transformation)',tfAuto:'تلقائي حسب الموقع — مثل ArcGIS',tfNote:(n,w,a)=>`التحويل المستخدم: ${n} (WKID ${w})${a?` — دقة ±${a} م`:''}. نفس التحويل ونفس رقمه في ArcGIS Pro وQGIS.`,tfCustom:'تُستخدم معاملات التحويل الخاصة التي أدخلتها.',dlPrj:'↓ ملف .prj لـ ArcGIS',dlGeo:'↓ GeoJSON',mapH:'موقعك على المرئية',mapHint:'اسحب للتحرك، وعجلة الماوس للتكبير. اضغط على الخريطة لاختيار نقطة.',mapHintB:'كل النقاط على المرئية. اضغط على أي نقطة لتفاصيلها.',sat:'مرئية فضائية',streets:'خريطة شوارع',zones:'حدود مناطق UTM',area:'نطاق النظام المختار',
 cursor:'المؤشر',inZone:z=>`داخل UTM Zone ${z}`,
 wOut:'⚠ النقطة خارج نطاق النظام المختار. راجع النظام، أو احتمال تكون عكست الشرقي والشمالي.',wOutB:(n,m)=>`⚠ ${n} من ${m} نقطة خارج نطاق النظام المختار. راجع النظام أو ترتيب الأعمدة.`,
 wSwap:'⚠ يبدو إنك أدخلت الشمالي مكان الشرقي (أو العرض مكان الطول). بعد التبديل النقاط تقع داخل نطاق النظام.',wSwapBtn:'بدّلهم الآن',
 wZone:(z,s)=>`⚠ موقع النقاط في UTM Zone ${s}، بينما المختار Zone ${z}. التحويل صحيح رياضيًا لكن الخطأ في المقياس يزيد بعيدًا عن المنطقة.`,wZoneBtn:z=>`استخدم Zone ${z}`,
 wHemi:'⚠ النقاط تقع في نصف الكرة الآخر. راجع اختيار شمال/جنوب.',
 wBigX:'⚠ قيم X (الشرقي) أكبر من مليون وقيم Y (الشمالي) أصغر. غالبًا عكست الأعمدة: في معظم الأنظمة الشمالي هو الرقم الأكبر.',
 wDupId:(n,e)=>`⚠ ${n} رقم نقطة مكرر، مثل: ${e}`,wDupXY:(n,e)=>`⚠ ${n} نقطة لها نفس إحداثيات نقطة أخرى، مثل: ${e}`,wOutlier:(n,e)=>`⚠ ${n} نقطة بعيدة جدًا عن باقي النقاط (غالبًا خطأ كتابة): ${e}`,wNoZ:n=>`ℹ ${n} نقطة بدون منسوب.`,
 okCheck:'✓ فحصنا البيانات: لا تكرار ولا نقاط شاذة ولا عكس في الأعمدة.',
 viewH:'نافذة المعاينة',cad:'رسم CAD',onMap:'على المرئية',fit:'عرض الكل',lblT:'الكتابات',linesT:'الخطوط',full:'ملء الشاشة',
 viewHint:'نفس شكل الرسم في الأوتوكاد: عجلة الماوس للتكبير، اسحب للتحرك، ودبل كليك لعرض الكل.',mapNeed:'لعرض النقاط على المرئية حدّد «نظام إحداثيات بياناتك» بالأعلى.',
 srcH:'نظام الإحداثيات (اختياري)',srcL:'نظام إحداثيات بياناتك',dstL:'حوّل الرسم إلى',unknown:'غير محدد',noConv:'بدون تحويل',srcWhy:'تحديد النظام يفعّل العرض على المرئية، وفحص الموقع، وتصدير KML.'});
Object.assign(T.en,{tfL:'Transformation',tfAuto:'Automatic for the location — like ArcGIS',tfNote:(n,w,a)=>`Transformation used: ${n} (WKID ${w})${a?` — ±${a} m`:''}. Same transformation and number as in ArcGIS Pro and QGIS.`,tfCustom:'Your custom datum parameters are used.',dlPrj:'↓ .prj file for ArcGIS',dlGeo:'↓ GeoJSON',mapH:'Your location on satellite imagery',mapHint:'Drag to move, scroll to zoom. Click the map to pick a point.',mapHintB:'All points on the imagery. Click any point for details.',sat:'Satellite imagery',streets:'Street map',zones:'UTM zone lines',area:'Selected system area',
 cursor:'Cursor',inZone:z=>`inside UTM zone ${z}`,
 wOut:'⚠ The point is outside the selected system’s area. Check the system, or you may have swapped Easting and Northing.',wOutB:(n,m)=>`⚠ ${n} of ${m} points are outside the selected system’s area. Check the system or the column order.`,
 wSwap:'⚠ It looks like Northing was entered as Easting (or latitude as longitude). Swapped, the points fall inside the system’s area.',wSwapBtn:'Swap them now',
 wZone:(z,s)=>`⚠ The points are in UTM zone ${s}, but zone ${z} is selected. The maths is still correct, but scale error grows away from the zone.`,wZoneBtn:z=>`Use zone ${z}`,
 wHemi:'⚠ The points are in the other hemisphere. Check North/South.',
 wBigX:'⚠ X (Easting) values are above one million while Y (Northing) values are smaller. You probably swapped the columns: in most systems Northing is the larger number.',
 wDupId:(n,e)=>`⚠ ${n} duplicated point IDs, e.g. ${e}`,wDupXY:(n,e)=>`⚠ ${n} points share the exact coordinates of another point, e.g. ${e}`,wOutlier:(n,e)=>`⚠ ${n} points are far from all the others (likely a typo): ${e}`,wNoZ:n=>`ℹ ${n} points have no elevation.`,
 okCheck:'✓ Data checked: no duplicates, no outliers, no swapped columns.',
 viewH:'Preview window',cad:'CAD view',onMap:'On imagery',fit:'Zoom extents',lblT:'Labels',linesT:'Lines',full:'Full screen',
 viewHint:'Looks like your AutoCAD drawing: scroll to zoom, drag to pan, double-click for extents.',mapNeed:'To see points on imagery, set “Your data’s coordinate system” above.',
 srcH:'Coordinate system (optional)',srcL:'Your data’s coordinate system',dstL:'Convert drawing to',unknown:'Not set',noConv:'No conversion',srcWhy:'Setting it enables the imagery view, location checks and KML export.'});

/* ================= areas of use & data checks ================= */
const AREA={'eg-red':[29,21.99,34.27,33.82],'eg-purple':[24.7,28.18,29,31.68],'eg-xpurple':[24.99,21.99,29.01,28.19],'eg-blue':[33,21.97,36.95,31.36],aramco:[34.51,16.37,55.67,32.16],dltm:[54.84,24.85,55.55,25.34],qnd95:[50.69,24.55,51.68,26.2],ktm:[47.5,28.5,48.6,30.2],bahrain:[50.39,25.53,50.85,26.34],iraqzone:[38.79,29.06,51.06,37.39],jtm:[34.88,29.18,39.31,33.38],
 ksa17:[34.5,16.3,55.7,32.2],ainabd:[34.5,16.3,55.7,32.2],'nahr-ad':[51.5,22.6,56.4,26.3],'nahr-dxb':[51.5,22.6,56.4,26.3],psd93:[51.9,16.6,59.9,26.6],karbala:[38.8,29,48.6,37.4]};
const WGS='+proj=longlat +datum=WGS84 +no_defs';
function areaOf(side){const c=crsById(side.id);if(!c)return null;if(c.id==='utm'){const cm=(side.zone||36)*6-183;return [cm-3,side.south?-80:0,cm+3,side.south?0:84]}return AREA[c.id]||null}
const inBox=(b,lo,la,m=0.5)=>b&&lo>=b[0]-m&&lo<=b[2]+m&&la>=b[1]-m&&la<=b[3]+m;
/* check points given in the source system; returns warnings [{msg,act}] */
function locate(side,pts){const r=resolve(side);if(!r||!pts.length)return {ws:[],w84:[]};let f;try{f=proj4(r.proj,WGS)}catch{return {ws:[],w84:[]}}
 const tr=(x,y)=>{try{const q=f.forward([x,y]);return Number.isFinite(q[0])&&Number.isFinite(q[1])&&Math.abs(q[1])<=90?q:null}catch{return null}};
 const c=crsById(side.id);const box=c.id==='utm'?[-180,side.south?-80:0,180,side.south?0:84]:areaOf(side);if(!box)return {ws:[],w84:[]};const sample=pts.length>400?pts.filter((_,i)=>i%Math.ceil(pts.length/400)===0):pts;
 const w84=sample.map(p=>tr(p.x,p.y));const ws=[];
 const tm=/\+proj=(utm|tmerc)/.test(r.proj)&&!r.geo;const eastOk=p=>!tm||c.id!=='utm'||(p.x>100000&&p.x<900000);
 const inside=w84.filter((q,i)=>q&&inBox(box,q[0],q[1])&&eastOk(sample[i])).length;
 if(inside<sample.length*0.6){const sw=sample.map(p=>tr(p.y,p.x));const ins2=sw.filter((q,i)=>q&&inBox(box,q[0],q[1])&&eastOk({x:sample[i].y})).length;
  if(ins2>=sample.length*0.8)ws.push({msg:t('wSwap'),act:'swapxy',lbl:t('wSwapBtn')});else ws.push({msg:sample.length>1?t('wOutB')(sample.length-inside,sample.length):t('wOut')})}
 else if(c.zones){const lons=w84.filter(Boolean).map(q=>q[0]).sort((a,b)=>a-b);const med=lons[Math.floor(lons.length/2)];const z=utmZone(med);const cur=+(side.zone||(c.zones==='all'?36:c.zones[0]));
  if(z!==cur&&(c.zones==='all'||c.zones.includes(z)))ws.push({msg:t('wZone')(cur,z),act:'zone:'+z,lbl:t('wZoneBtn')(z)})}
 return {ws,w84:w84.filter(Boolean)}}
function dataChecks(pts,o){const ws=[];if(!pts.length)return ws;const mx=a=>a.slice().sort((p,q)=>p-q)[Math.floor(a.length/2)];
 const X=pts.map(p=>p.x),Y=pts.map(p=>p.y);if(mx(X)>1e6&&mx(Y)<1e6)ws.push({msg:t('wBigX'),act:'swapxy',lbl:t('wSwapBtn')});
 const ids=new Map(),dup=[];pts.forEach(p=>{if(p.id===''||p.id==null)return;if(ids.has(p.id))dup.push(p.id);else ids.set(p.id,1)});if(dup.length)ws.push({msg:t('wDupId')(dup.length,[...new Set(dup)].slice(0,4).join('، '))});
 const xy=new Map(),dxy=[];pts.forEach(p=>{const k=Math.round(p.x*1000)+':'+Math.round(p.y*1000);if(xy.has(k))dxy.push(p.id+'='+xy.get(k));else xy.set(k,p.id)});if(dxy.length)ws.push({msg:t('wDupXY')(dxy.length,dxy.slice(0,3).join('، '))});
 if(pts.length>=8){const cx=mx(X),cy=mx(Y);const d=pts.map(p=>Math.hypot(p.x-cx,p.y-cy));const md=mx(d)||1;const far=pts.filter((p,i)=>d[i]>Math.max(25*md,2000));if(far.length&&far.length<pts.length*0.05)ws.push({msg:t('wOutlier')(far.length,far.slice(0,5).map(p=>p.id).join('، '))})}
 if(o&&o.lblZ){const nz=pts.filter(p=>!Number.isFinite(p.z)).length;if(nz&&nz<pts.length)ws.push({msg:t('wNoZ')(nz),info:true})}
 return ws}
function warnHTML(ws,okMsg){if(!ws.length)return okMsg?`<p class="wt-ok">${okMsg}</p>`:'';return `<div class="wt-warns">${ws.map(w=>`<div class="wt-warn${w.info?' info':''}"><span>${esc(w.msg)}</span>${w.act?`<button type="button" class="button button-dark button-small" data-fix="${w.act}">${esc(w.lbl)}</button>`:''}</div>`).join('')}</div>`}

/* ================= satellite map (Leaflet, lazy) ================= */
let LP=null;
function loadLeaflet(){if(window.L&&L.map)return Promise.resolve();if(LP)return LP;LP=new Promise((res,rej)=>{const l=document.createElement('link');l.rel='stylesheet';l.href='assets/vendor/leaflet/leaflet.css';document.head.appendChild(l);const s=document.createElement('script');s.src='assets/vendor/leaflet/leaflet.js';s.onload=res;s.onerror=rej;document.head.appendChild(s)});return LP}
function GeoMap(el){const m=L.map(el,{preferCanvas:true,zoomControl:true,attributionControl:true,worldCopyJump:true}).setView([27,40],4);
 const sat=L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',{maxZoom:19,maxNativeZoom:19,attribution:'Imagery © Esri, Maxar, Earthstar Geographics'});
 const lab=L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{z}/{y}/{x}',{maxZoom:19,attribution:'Labels © Esri'});
 const osm=L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'© OpenStreetMap contributors'});
 const satG=L.layerGroup([sat,lab]).addTo(m);
 const zoneL=L.layerGroup().addTo(m),zoneLbl=L.layerGroup().addTo(m),areaL=L.layerGroup().addTo(m),ptsL=L.layerGroup().addTo(m);
 for(let lo=-180;lo<=180;lo+=6)L.polyline([[-80,lo],[84,lo]],{color:'#ffd166',weight:1.4,opacity:.85,dashArray:'6 6',interactive:false}).addTo(zoneL);
 const drawZoneLabels=()=>{zoneLbl.clearLayers();const b=m.getBounds();const la=b.getNorth()-(b.getNorth()-b.getSouth())*0.06;for(let z=1;z<=60;z++){const cm=z*6-183;if(cm<b.getWest()-3||cm>b.getEast()+3)continue;L.marker([la,Math.min(Math.max(cm,b.getWest()+1),b.getEast()-1)],{interactive:false,icon:L.divIcon({className:'wt-zl',html:`<span>Zone ${z}</span>`,iconSize:null})}).addTo(zoneLbl)}};
 m.on('moveend zoomend',drawZoneLabels);drawZoneLabels();
 L.control.layers({[t('sat')]:satG,[t('streets')]:osm},{[t('zones')]:zoneL,[t('area')]:areaL},{position:'topright'}).addTo(m);L.control.scale({metric:true,imperial:false}).addTo(m);
 const info=L.control({position:'bottomright'});info.onAdd=()=>{const d=L.DomUtil.create('div','wt-mapinfo');d.innerHTML='—';return d};info.addTo(m);
 m.on('mousemove',e=>{const d=info.getContainer();if(d)d.innerHTML=`<b dir="ltr">${e.latlng.lat.toFixed(6)}, ${L.Util.wrapNum(e.latlng.lng,[-180,180],true).toFixed(6)}</b><span>${t('inZone')(utmZone(e.latlng.lng)+(e.latlng.lat<0?'S':'N'))}</span>`});
 const api={m,setArea(b,name){areaL.clearLayers();if(b)L.rectangle([[b[1],b[0]],[b[3],b[2]]],{color:'#5fe0e6',weight:2,fill:true,fillOpacity:.04,dashArray:'4 6',interactive:false}).bindTooltip(name||'',{sticky:true}).addTo(areaL)},
  setPoints(list,opt={}){ptsL.clearLayers();if(!list.length)return;const many=list.length>1;
   list.forEach(p=>{const mk=L.circleMarker([p.lat,p.lon],{radius:many?5:9,color:'#0b1a14',weight:2,fillColor:'#d7f16f',fillOpacity:1}).addTo(ptsL);if(p.html)mk.bindPopup(p.html);if(p.id!==undefined&&many)mk.bindTooltip(String(p.id),{direction:'top',offset:[0,-4]})});
   if(opt.lines)opt.lines.forEach(l=>L.polyline(l,{color:'#ff6b6b',weight:2.5}).addTo(ptsL));
   if(opt.fly===false)return;if(many)m.fitBounds(L.latLngBounds(list.map(p=>[p.lat,p.lon])).pad(0.15),{maxZoom:18});else m.setView([list[0].lat,list[0].lon],Math.max(m.getZoom(),16))},
  invalidate(){setTimeout(()=>m.invalidateSize(),60)}};return api}
function mapBoxHTML(hint){return `<div class="wt-mapcard"><div class="wt-maphead"><b>🛰 ${t('mapH')}</b><small>${hint}</small></div><div class="wt-map-el"></div></div>`}

/* ================= CAD-style viewer (canvas) ================= */
function CadView(host){host.innerHTML=`<div class="cad-view"><canvas></canvas><div class="cad-tools"><button type="button" data-c="fit" title="${t('fit')}">⤢</button><button type="button" data-c="in">+</button><button type="button" data-c="out">−</button><button type="button" data-c="lbl" class="on" title="${t('lblT')}">Aa</button><button type="button" data-c="lines" class="on" title="${t('linesT')}">╱</button><button type="button" data-c="full" title="${t('full')}">⛶</button></div><div class="cad-coord" dir="ltr">X —  Y —</div><div class="cad-tip" hidden></div></div>`;
 const wrap=host.firstChild,cv=wrap.querySelector('canvas'),ctx=cv.getContext('2d'),coord=wrap.querySelector('.cad-coord'),tip=wrap.querySelector('.cad-tip');
 let D={pts:[],lines:[],o:{}},s=1,cx=0,cy=0,W=0,H=0,dpr=1,showL=true,showLn=true,hover=null;const PAL=['#ffffff','#ff5555','#ffff55','#55ff55','#55ffff','#5599ff','#ff55ff','#ffaa44','#aaff77','#77ccff','#ff8899','#c0c0c0'];const colOf=new Map();
 const col=c=>{if(!colOf.has(c))colOf.set(c,PAL[colOf.size%PAL.length]);return colOf.get(c)};
 const sx=x=>(x-cx)*s+W/2,sy=y=>H/2-(y-cy)*s,wx=X=>(X-W/2)/s+cx,wy=Y=>cy-(Y-H/2)/s;
 function size(){const r=cv.getBoundingClientRect();dpr=window.devicePixelRatio||1;W=r.width;H=r.height;cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr);draw()}
 function fit(){if(!D.pts.length){s=1;cx=cy=0;draw();return}let a=Infinity,b=Infinity,c=-Infinity,d=-Infinity;D.pts.forEach(p=>{a=Math.min(a,p.x);b=Math.min(b,p.y);c=Math.max(c,p.x);d=Math.max(d,p.y)});cx=(a+c)/2;cy=(b+d)/2;const w=Math.max(c-a,1e-3),h=Math.max(d-b,1e-3);s=Math.min((W-80)/w,(H-80)/h);if(!isFinite(s)||s<=0)s=1;if(D.pts.length===1)s=20;draw()}
 const nice=v=>{const e=Math.pow(10,Math.floor(Math.log10(v)));const f=v/e;return (f<1.5?1:f<3.5?2:f<7.5?5:10)*e};
 function draw(){if(!W)return;ctx.setTransform(dpr,0,0,dpr,0,0);ctx.fillStyle='#212830';ctx.fillRect(0,0,W,H);
  const g=nice(90/s);ctx.strokeStyle='#2c3640';ctx.lineWidth=1;ctx.beginPath();for(let x=Math.ceil(wx(0)/g)*g;x<=wx(W);x+=g){const X=Math.round(sx(x))+.5;ctx.moveTo(X,0);ctx.lineTo(X,H)}for(let y=Math.ceil(wy(H)/g)*g;y<=wy(0);y+=g){const Y=Math.round(sy(y))+.5;ctx.moveTo(0,Y);ctx.lineTo(W,Y)}ctx.stroke();
  ctx.fillStyle='#6e7d8a';ctx.font='10px ui-monospace,Consolas,monospace';ctx.textBaseline='top';const dec=g<1?3:0;for(let x=Math.ceil(wx(0)/g)*g;x<=wx(W);x+=g*2)ctx.fillText(x.toFixed(dec),sx(x)+3,3);ctx.textBaseline='bottom';ctx.textAlign='right';for(let y=Math.ceil(wy(H)/g)*g;y<=wy(0);y+=g*2){const Y=sy(y)-2;if(Y>78&&Y<H-34)ctx.fillText(y.toFixed(dec),W-4,Y)}ctx.textAlign='left';
  if(showLn&&D.lines.length){ctx.lineWidth=1.6;D.lines.forEach(l=>{ctx.strokeStyle=col(l.c||'');ctx.beginPath();l.p.forEach((p,i)=>i?ctx.lineTo(sx(p.x),sy(p.y)):ctx.moveTo(sx(p.x),sy(p.y)));ctx.stroke()})}
  let vis=0;D.pts.forEach(p=>{const X=sx(p.x),Y=sy(p.y);if(X<-20||Y<-20||X>W+20||Y>H+20)return;vis++;ctx.strokeStyle=col(p.code||'');ctx.lineWidth=1.4;ctx.beginPath();ctx.moveTo(X-4,Y-4);ctx.lineTo(X+4,Y+4);ctx.moveTo(X+4,Y-4);ctx.lineTo(X-4,Y+4);ctx.stroke()});
  if(showL&&vis<=350){ctx.textBaseline='alphabetic';ctx.font='11px "DM Sans","IBM Plex Sans Arabic",sans-serif';D.pts.forEach(p=>{const X=sx(p.x),Y=sy(p.y);if(X<-20||Y<-20||X>W+20||Y>H+20)return;let ty=Y-6;const line=(txt,c)=>{ctx.fillStyle=c;ctx.fillText(txt,X+7,ty);ty+=13};
   if(D.o.lblId!==false&&p.id!=='')line(String(p.id),'#ffff55');ty=Y+12;if(D.o.lblZ&&Number.isFinite(p.z))line(p.z.toFixed(D.o.dec??2),'#55ff55');if(D.o.lblCode&&p.code)line(p.code,'#55ffff')})}
  /* north arrow */ctx.save();ctx.translate(W-30,40);ctx.fillStyle='#e8edf2';ctx.beginPath();ctx.moveTo(0,-20);ctx.lineTo(8,8);ctx.lineTo(0,3);ctx.lineTo(-8,8);ctx.closePath();ctx.fill();ctx.font='bold 12px sans-serif';ctx.textAlign='center';ctx.fillText('N',0,-24);ctx.restore();
  /* scale bar */const sb=nice(120/s),px=sb*s;ctx.fillStyle='#e8edf2';ctx.fillRect(14,H-22,px,4);ctx.fillRect(14,H-28,2,10);ctx.fillRect(14+px-2,H-28,2,10);ctx.font='11px sans-serif';ctx.textAlign='left';ctx.fillText((sb>=1000?(sb/1000)+' km':sb>=1?sb+' m':(sb*100).toFixed(0)+' cm'),14,H-30);
  if(hover){const X=sx(hover.x),Y=sy(hover.y);ctx.strokeStyle='#d7f16f';ctx.lineWidth=2;ctx.beginPath();ctx.arc(X,Y,8,0,7);ctx.stroke()}
  if(!D.pts.length){ctx.fillStyle='#6e7d8a';ctx.font='14px sans-serif';ctx.textAlign='center';ctx.fillText('—',W/2,H/2);ctx.textAlign='left'}}
 const zoomAt=(f,X,Y)=>{const x=wx(X),y=wy(Y);s*=f;cx=x-(X-W/2)/s;cy=y+(Y-H/2)/s;draw()};
 cv.addEventListener('wheel',e=>{e.preventDefault();const r=cv.getBoundingClientRect();zoomAt(Math.exp(-e.deltaY*0.0015),e.clientX-r.left,e.clientY-r.top)},{passive:false});
 const ptrs=new Map();let last=null,pinch=null;
 cv.addEventListener('pointerdown',e=>{cv.setPointerCapture(e.pointerId);ptrs.set(e.pointerId,{x:e.clientX,y:e.clientY});last={x:e.clientX,y:e.clientY};if(ptrs.size===2){const [a,b]=[...ptrs.values()];pinch=Math.hypot(a.x-b.x,a.y-b.y)}});
 cv.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect();const X=e.clientX-r.left,Y=e.clientY-r.top;
  if(ptrs.has(e.pointerId)){ptrs.set(e.pointerId,{x:e.clientX,y:e.clientY});if(ptrs.size===2&&pinch){const [a,b]=[...ptrs.values()];const d=Math.hypot(a.x-b.x,a.y-b.y);zoomAt(d/pinch,(a.x+b.x)/2-r.left,(a.y+b.y)/2-r.top);pinch=d;return}
   if(last){cx-=(e.clientX-last.x)/s;cy+=(e.clientY-last.y)/s;last={x:e.clientX,y:e.clientY};draw()}return}
  coord.textContent=`X ${wx(X).toFixed(3)}   Y ${wy(Y).toFixed(3)}`;let best=null,bd=12;D.pts.forEach(p=>{const d=Math.hypot(sx(p.x)-X,sy(p.y)-Y);if(d<bd){bd=d;best=p}});
  if(best!==hover){hover=best;draw();if(best){tip.hidden=false;tip.innerHTML=`<b>${esc(best.id)}</b> <span dir="ltr">X ${best.x.toFixed(3)} · Y ${best.y.toFixed(3)}${Number.isFinite(best.z)?' · Z '+best.z.toFixed(3):''}</span>${best.code?`<em>${esc(best.code)}</em>`:''}`}else tip.hidden=true}
  if(best){tip.style.left=Math.min(X+14,W-tip.offsetWidth-6)+'px';tip.style.top=Math.max(Y-40,4)+'px'}});
 const up=e=>{ptrs.delete(e.pointerId);if(ptrs.size<2)pinch=null;if(!ptrs.size)last=null;else last=[...ptrs.values()][0]};cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);cv.addEventListener('pointerleave',()=>{if(hover){hover=null;tip.hidden=true;draw()}});
 cv.addEventListener('dblclick',fit);
 wrap.querySelector('.cad-tools').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const c=b.dataset.c;if(c==='fit')fit();if(c==='in')zoomAt(1.4,W/2,H/2);if(c==='out')zoomAt(1/1.4,W/2,H/2);if(c==='lbl'){showL=!showL;b.classList.toggle('on',showL);draw()}if(c==='lines'){showLn=!showLn;b.classList.toggle('on',showLn);draw()}if(c==='full'){wrap.classList.toggle('is-full');document.body.classList.toggle('cad-lock',wrap.classList.contains('is-full'));setTimeout(()=>{size();fit()},30)}});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&wrap.classList.contains('is-full')){wrap.classList.remove('is-full');document.body.classList.remove('cad-lock');setTimeout(()=>{size();fit()},30)}});
 if(window.ResizeObserver)new ResizeObserver(()=>size()).observe(cv);
 let sig='';return {set(pts,lines,o){D={pts,lines,o};const ns=pts.length+':'+(pts[0]?pts[0].x+','+pts[0].y:'')+':'+(pts.length?pts[pts.length-1].x:'');size();if(ns!==sig){sig=ns;colOf.clear();fit()}else draw()},fit}}
function runsOf(pts,join){if(join==='none'||!join)return [];if(join==='all')return [{c:'',p:pts}];const runs=[];let cur=null;pts.forEach(p=>{if(!cur||cur.c!==p.code){cur={c:p.code,p:[]};runs.push(cur)}cur.p.push(p)});return runs.filter(r=>r.p.length>1)}

/* ================= TOOL 1: coordinate converter ================= */
const CV={mode:'single',from:{id:'wgs84',zone:36},to:{id:'eg-red',zone:36},a:'30.044420',b:'31.235712',imp:{rows:null,roles:[]},res:null,showAdv:false};
function convertSingle(){const r=convertSingle0();if(r&&r.wgs){const ch=autoTF(CV.from,r.wgs[0],r.wgs[1])|autoTF(CV.to,r.wgs[0],r.wgs[1]);if(ch)return convertSingle0()}return r}
function convertSingle0(){const tx=makeTx(CV.from,CV.to);if(!tx)return null;const A=tx.A;const a=A.geo?parseAngle(CV.b):num(CV.a),b=A.geo?parseAngle(CV.a):num(CV.b);if(!Number.isFinite(a)||!Number.isFinite(b))return {tx,err:true};
 try{const [x,y]=tx.fwd(a,b);if(!Number.isFinite(x)||!Number.isFinite(y))throw 0;let wgs=null;try{wgs=proj4(A.proj,WGS,[a,b]);if(!Number.isFinite(wgs[0]))wgs=null}catch{}return {tx,x,y,wgs,ix:a,iy:b}}catch{return {tx,err:true}}}
function renderConvert(root){if(!root._dyn||!root.contains(root._dyn)){root.innerHTML='<div class="wt-dyn"></div><div class="wt-mapbox"></div>';root._dyn=root.firstChild;root._mapbox=root.lastChild;root._map=null}
 const dyn=root._dyn;const A=resolve(CV.from),B=resolve(CV.to);const geoIn=A?A.geo:true,geoOut=B?B.geo:false;CV.imp.geo=geoIn;
 let body='',ws=[],mapPts=[];
 if(CV.mode==='single'){const r=convertSingle();
  const out=r&&!r.err?(geoOut?[[t('lat'),fx(r.y,8),dms(r.y,true)],[t('lon'),fx(r.x,8),dms(r.x,false)]]:[[t('east'),fx(r.x,3)],[t('northing'),fx(r.y,3)]]):null;
  if(r&&!r.err){const L1=locate(CV.from,[{x:r.ix,y:r.iy}]);ws=L1.ws;if(!ws.length&&!areaOf(CV.from)&&r.wgs){const b2=areaOf(CV.to);if(b2&&crsById(CV.to.id).id!=='utm'&&!inBox(b2,r.wgs[0],r.wgs[1])){ws=[A.geo&&inBox(b2,r.wgs[1],r.wgs[0])?{msg:t('wSwap'),act:'swapxy',lbl:t('wSwapBtn')}:{msg:t('wOut')}]}else if(crsById(CV.to.id).zones){const z=utmZone(r.wgs[0]),c2=crsById(CV.to.id),cur=+(CV.to.zone||36);if(z!==cur&&(c2.zones==='all'||c2.zones.includes(z)))ws=[{msg:t('wZone')(cur,z),act:'tzone:'+z,lbl:t('wZoneBtn')(z)}]}}
   if(r.wgs)mapPts=[{lat:r.wgs[1],lon:r.wgs[0],html:`<b>${esc(B.label)}</b><br><span dir="ltr">${out.map(o=>o[1]).join(' , ')}</span><br><small dir="ltr">${r.wgs[1].toFixed(7)}, ${r.wgs[0].toFixed(7)}</small>`}]}
  body=`<div class="wt-single"><div class="wt-inputs"><label>${geoIn?t('lat'):t('east')}<input data-k="a" dir="ltr" inputmode="decimal" value="${esc(CV.a)}" placeholder="${geoIn?esc(t('latHint')):'615000.000'}"></label><label>${geoIn?t('lon'):t('northing')}<input data-k="b" dir="ltr" inputmode="decimal" value="${esc(CV.b)}"></label></div>
  <div class="wt-result"><span class="section-kicker">${t('result')} · ${esc(B?B.label:'')}</span>${out?`<div class="wt-out">${out.map(([k,v,d])=>`<div><small>${k}</small><b dir="ltr">${v}</b>${d?`<small dir="ltr">${d}</small>`:''}</div>`).join('')}</div>
   <div class="wt-out-acts"><button type="button" class="button button-dark button-small" data-act="copy" data-v="${out.map(o=>o[1]).join('\t')}">${t('copy')}</button>${r.wgs?`<a class="text-link" target="_blank" rel="noopener" href="https://www.google.com/maps?q=${r.wgs[1].toFixed(7)},${r.wgs[0].toFixed(7)}">${t('map')} ↗</a><small class="wt-sug">${t('inZone')(utmZone(r.wgs[0])+(r.wgs[1]<0?'S':'N'))}</small>`:''}</div>`:'<p class="wt-muted">—</p>'}</div></div>${warnHTML(ws)}`}
 else{const st=CV.imp;if(CV.res){const L1=locate(CV.from,CV.res.pts);ws=L1.ws.concat(dataChecks(CV.res.pts,{}).filter(w=>w.act!=='swapxy'||!L1.ws.length));mapPts=CV.res.pts.slice(0,5000).map(p=>({lat:p.lat,lon:p.lon,id:p.id,html:`<b>${esc(p.id)}</b><br><span dir="ltr">${geoOut?fx(p.oy,8)+' , '+fx(p.ox,8):fx(p.ox,3)+' , '+fx(p.oy,3)}</span>`}))}
  body=importerHTML(st,geoIn,['skip','id','x','y','z','keep','code'])+(st.rows?`<div class="wt-run"><button type="button" class="button button-dark" data-act="run">${t('convert')} →</button></div>`:'')+(CV.res?warnHTML(ws,t('okCheck'))+resultBlock():'')}
 dyn.innerHTML=`<div class="wt-card"><div class="wt-tabs" role="tablist"><button type="button" data-mode="single" class="${CV.mode==='single'?'on':''}">${t('single')}</button><button type="button" data-mode="batch" class="${CV.mode==='batch'?'on':''}">${t('batch')}</button></div>
 <div class="wt-crs">${crsPicker('from','from',CV.from)}<button type="button" class="wt-swap" data-act="swap" title="${t('swap')}" aria-label="${t('swap')}">⇄</button>${crsPicker('to','to',CV.to)}</div>
 <details class="wt-adv"${CV.showAdv?' open':''}><summary>${t('adv')}</summary><p class="wt-muted">${t('advTowHint')}</p><div class="wt-inputs"><label>${t('advTow')} — ${t('from')}<input data-k="towfrom" dir="ltr" value="${esc(CV.from.tow||'')}" placeholder="-130,110,-13"></label><label>${t('advTow')} — ${t('to')}<input data-k="towto" dir="ltr" value="${esc(CV.to.tow||'')}" placeholder="-130,110,-13"></label></div></details>
 ${body}${accNote(A,B)}<p class="wt-privacy">${t('privacy')}</p></div>`;
 bindConvert(root);updateConvMap(root,mapPts)}
function updateConvMap(root,pts){const box=root._mapbox;if(!box.firstChild)box.innerHTML=mapBoxHTML(CV.mode==='single'?t('mapHint'):t('mapHintB'));else box.querySelector('.wt-maphead small').textContent=CV.mode==='single'?t('mapHint'):t('mapHintB');
 loadLeaflet().then(()=>{if(!root._map){root._map=GeoMap(box.querySelector('.wt-map-el'));root._map.m.on('click',e=>{if(CV.mode!=='single')return;const A=resolve(CV.from);if(!A)return;try{const q=proj4(WGS,A.proj,[L.Util.wrapNum(e.latlng.lng,[-180,180],true),e.latlng.lat]);if(A.geo){CV.a=q[1].toFixed(8);CV.b=q[0].toFixed(8)}else{CV.a=q[0].toFixed(3);CV.b=q[1].toFixed(3)}root._mapNoFly=true;renderConvert(root)}catch{}})}
  const gm=root._map;const c=crsById(CV.from.id);gm.setArea(areaOf(CV.from),c?(c[LANG()]||c.en):'');const key=JSON.stringify(pts.map(p=>[p.lat.toFixed(7),p.lon.toFixed(7)]).slice(0,50))+pts.length;
  const fly=!root._mapNoFly&&key!==root._mapKey;root._mapNoFly=false;root._mapKey=key;gm.setPoints(pts,{fly});gm.invalidate()}).catch(()=>{box.innerHTML=''})}
function resultBlock(){const R=CV.res;const B=resolve(CV.to);const geoOut=B&&B.geo;const rows=R.pts.slice(0,8);
 return `<div class="wt-res"><div class="wt-stats"><b>${R.pts.length}</b> ${t('points')}${R.skipped?` · ${R.skipped} ${t('skipped')}`:''}</div>
 <div class="wt-table-wrap"><table class="wt-table"><thead><tr><th>${t('id')}</th><th dir="ltr">X in</th><th dir="ltr">Y in</th><th>${geoOut?t('lon'):t('east')}</th><th>${geoOut?t('lat'):t('northing')}</th></tr></thead><tbody>${rows.map(p=>`<tr><td>${esc(p.id)}</td><td dir="ltr">${p.x}</td><td dir="ltr">${p.y}</td><td dir="ltr">${geoOut?fx(p.ox,8):fx(p.ox,3)}</td><td dir="ltr">${geoOut?fx(p.oy,8):fx(p.oy,3)}</td></tr>`).join('')}</tbody></table></div>
 <div class="wt-dl"><button type="button" class="button button-dark" data-act="csv">${t('dlCsv')}</button>${geoOut?'':`<button type="button" class="button button-light" data-act="dxf">${t('dlDxf')}</button>`}<button type="button" class="button button-light" data-act="kml">${t('dlKml')}</button><button type="button" class="button button-light" data-act="geojson">${t('dlGeo')}</button>${B&&B.wkt?`<button type="button" class="button button-light" data-act="prj">${t('dlPrj')}</button>`:''}</div></div>`}
function runBatch(){const st=CV.imp;let A=resolve(CV.from);const {out,skipped}=collect(st,A.geo);if(out.length){try{const f=proj4(A.proj,WGS);const m=out[Math.floor(out.length/2)];const w=f.forward([m.x,m.y]);if(autoTF(CV.from,w[0],w[1])|autoTF(CV.to,w[0],w[1]))A=resolve(CV.from)}catch{}}const tx=makeTx(CV.from,CV.to);if(!tx)return;
 const toW=proj4(A.proj,WGS);const pts=[];out.forEach(p=>{try{const [ox,oy]=tx.fwd(p.x,p.y);if(!Number.isFinite(ox)||!Number.isFinite(oy))throw 0;const w=toW.forward([p.x,p.y]);pts.push({...p,ox,oy,lon:w[0],lat:w[1]})}catch{}});
 CV.res={pts,skipped:skipped+(out.length-pts.length)}}
function exportBatch(kind){const R=CV.res;if(!R||!R.pts.length)return;const B=resolve(CV.to);const st=CV.imp;const base=(st.fileName||'trigpoint-points')+'-converted';const hdrKeep=st.roles.map((r,i)=>r==='keep'?(st.header?st.rows[0][i]:'col'+(i+1)):null).filter(x=>x!==null);
 if(kind==='csv'){const head=['ID','X_in','Y_in',B.geo?'Lon':'X_out',B.geo?'Lat':'Y_out','Z','Code'].concat(B.geo?['Lat_DMS','Lon_DMS']:[]).concat(hdrKeep);
  const lines=[head.join(',')].concat(R.pts.map(p=>[p.id,p.x,p.y,B.geo?fx(p.ox,8):fx(p.ox,3),B.geo?fx(p.oy,8):fx(p.oy,3),Number.isFinite(p.z)?p.z:'',p.code].concat(B.geo?[dms(p.oy,true),dms(p.ox,false)]:[]).concat(p.keep).map(csvCell).join(',')));
  download(base+'.csv','﻿'+lines.join('\r\n'),'text/csv;charset=utf-8')}
 if(kind==='dxf'){if(B.geo)return;download(base+'.dxf',buildDXF(R.pts.map(p=>({...p,x:p.ox,y:p.oy})),{h:1,lblId:true,lblZ:true,lblCode:true,byCode:true,pt3d:true,join:'none',dec:2}),'application/dxf')}
 if(kind==='kml')download(base+'.kml',buildKML(R.pts,base,'none'),'application/vnd.google-earth.kml+xml');
 if(kind==='geojson')download(base+'.geojson',buildGeoJSON(R.pts,p=>({x_out:+fx(p.ox,B.geo?8:3),y_out:+fx(p.oy,B.geo?8:3)})),'application/geo+json');
 if(kind==='prj'&&B.wkt)download(base+'.prj',B.wkt,'text/plain');
 count('dl:tool:geoconvert')}
function buildGeoJSON(pts,extra){return JSON.stringify({type:'FeatureCollection',features:pts.filter(p=>Number.isFinite(p.lat)).map(p=>({type:'Feature',geometry:{type:'Point',coordinates:Number.isFinite(p.z)?[+p.lon.toFixed(9),+p.lat.toFixed(9),p.z]:[+p.lon.toFixed(9),+p.lat.toFixed(9)]},properties:Object.assign({id:p.id,code:p.code||null,z:Number.isFinite(p.z)?p.z:null},extra?extra(p):{})}))},null,1)}
function applyFix(act,side,imp,singleSwap){if(act==='swapxy'){if(singleSwap)singleSwap();else imp.roles=imp.roles.map(r=>r==='x'?'y':r==='y'?'x':r);return true}
 if(act.startsWith('zone:')){side.zone=+act.slice(5);return true}return false}
function bindConvert(root){const re=()=>renderConvert(root);const dyn=root._dyn;
 dyn.querySelectorAll('[data-mode]').forEach(b=>b.onclick=()=>{CV.mode=b.dataset.mode;re()});
 dyn.querySelectorAll('.wt-crs-side').forEach(sd=>{const st=CV[sd.dataset.side];sd.querySelectorAll('select[data-k]').forEach(s=>s.onchange=()=>{const k=s.dataset.k;const was=resolve(st)?.geo;if(k==='id'){st.id=s.value;st.tf='';st._auto=null;const c=crsById(st.id);if(c.zones&&c.zones!=='all'&&!c.zones.includes(+st.zone))st.zone=c.zones[0]}else if(k==='south')st.south=!!s.value;else st[k]=s.value;
   if(sd.dataset.side==='from'&&resolve(st)?.geo!==was){if(CV.imp.rows){CV.imp.geo=resolve(st)?.geo;CV.imp.roles=guessRoles(CV.imp.rows,CV.imp.header,CV.imp.geo)}}if(CV.res)runBatch();re()});
  const ci=sd.querySelector('[data-k="customIn"]');if(ci)ci.oninput=()=>st.customIn=ci.value;
  const lb=sd.querySelector('[data-act="loadcustom"]');if(lb)lb.onclick=async()=>{await loadCustom(st);CV.res=null;re()}});
 dyn.querySelector('[data-act="swap"]').onclick=()=>{const r=CV.mode==='single'?convertSingle():null;const f=CV.from;CV.from=CV.to;CV.to=f;if(r&&!r.err){const g=resolve(CV.from).geo;CV.a=g?fx(r.y,8):fx(r.x,3);CV.b=g?fx(r.x,8):fx(r.y,3)}CV.res=null;if(CV.imp.rows){CV.imp.geo=resolve(CV.from)?.geo;CV.imp.roles=guessRoles(CV.imp.rows,CV.imp.header,CV.imp.geo)}re()};
 dyn.querySelector('.wt-adv').ontoggle=e=>CV.showAdv=e.target.open;
 ['towfrom','towto'].forEach(k=>{const i=dyn.querySelector(`[data-k="${k}"]`);i.onchange=()=>{CV[k==='towfrom'?'from':'to'].tow=i.value.trim();if(CV.res)runBatch();re()}});
 ['a','b'].forEach(k=>{const i=dyn.querySelector(`[data-k="${k}"]`);if(i)i.oninput=()=>{CV[k]=i.value;clearTimeout(i._t);i._t=setTimeout(()=>{const pos=i.selectionStart;re();const n=dyn.querySelector(`[data-k="${k}"]`);n.focus();try{n.setSelectionRange(pos,pos)}catch{}},300)}});
 dyn.querySelector('[data-act="copy"]')?.addEventListener('click',e=>{navigator.clipboard?.writeText(e.currentTarget.dataset.v);e.currentTarget.textContent=t('copied')});
 dyn.querySelectorAll('[data-fix]').forEach(b=>b.onclick=()=>{const a=b.dataset.fix;if(a.startsWith('tzone:')){CV.to.zone=+a.slice(6);re();return}
  applyFix(a,CV.from,CV.imp,CV.mode==='single'?()=>{const t0=CV.a;CV.a=CV.b;CV.b=t0}:null);if(CV.mode==='batch'&&CV.res)runBatch();re()});
 if(CV.mode==='batch'){bindImporter(dyn,CV.imp,(keepFocus)=>{CV.res=null;re();if(keepFocus){const ta=dyn.querySelector('[data-k="paste"]');ta?.focus();ta&&(ta.selectionStart=ta.selectionEnd=ta.value.length)}});
  dyn.querySelector('[data-act="sample"]')?.addEventListener('click',()=>{const geo=resolve(CV.from).geo;CV.imp.paste=geo?'Point\tLat\tLon\tZ\nP1\t30.04442\t31.23571\t21.5\nP2\t29.97923\t31.13420\t60.2\nP3\t31.20009\t29.91874\t5.1':'Point\tEasting\tNorthing\tZ\n1\t330725.42\t3324574.18\t21.50\n2\t320839.12\t3317601.77\t60.20\n3\t204163.85\t3455291.60\t5.10';CV.imp.rows=parseText(CV.imp.paste);CV.imp.sheets=null;afterRows(CV.imp);CV.res=null;re()});
  dyn.querySelector('[data-act="run"]')?.addEventListener('click',()=>{const r=CV.imp.roles;if(!r.includes('x')||!r.includes('y')){CV.imp.err=t('noXY');re();return}CV.imp.err='';runBatch();re();dyn.querySelector('.wt-res')?.scrollIntoView({behavior:'smooth',block:'start'})});
  ['csv','dxf','kml','geojson','prj'].forEach(k=>dyn.querySelector(`[data-act="${k}"]`)?.addEventListener('click',()=>exportBatch(k)))}}

/* ================= TOOL 2: Excel → AutoCAD ================= */
const XC={imp:{rows:null,roles:[]},o:{h:1,dec:2,lblId:true,lblZ:true,lblCode:true,byCode:true,pt3d:true,join:'none'},src:{id:'',zone:36},dst:{id:'',zone:36},view:'cad',res:null};
const xcGeo=()=>!!(XC.src.id&&resolve(XC.src)?.geo);
function xcPoints(){const st=XC.imp;const geo=xcGeo();st.geo=geo;const {out,skipped}=collect(st,geo);let pts=out,lost=0;let A=XC.src.id?resolve(XC.src):null;if(A&&out.length){try{const m=out[Math.floor(out.length/2)];const w=proj4(A.proj,WGS).forward([m.x,m.y]);if(autoTF(XC.src,w[0],w[1])|(XC.dst.id?autoTF(XC.dst,w[0],w[1]):0))A=resolve(XC.src)}catch{}}
 if(A){let toW=null;try{toW=proj4(A.proj,WGS)}catch{}const tx=XC.dst.id?makeTx(XC.src,XC.dst):null;const dstGeo=tx&&tx.B.geo;pts=[];
  out.forEach(p=>{try{const w=toW?toW.forward([p.x,p.y]):null;let x=p.x,y=p.y;if(tx&&!dstGeo){[x,y]=tx.fwd(p.x,p.y);if(!Number.isFinite(x))throw 0}pts.push({...p,sx:p.x,sy:p.y,x,y,lon:w?w[0]:NaN,lat:w?w[1]:NaN})}catch{lost++}})}
 return {pts,raw:out,skipped:skipped+lost}}
function srcPicker(key,st,lead){const c=crsById(st.id);return `<div class="wt-crs-side" data-side="${key}"><label class="wt-lbl">${t(key==='src'?'srcL':'dstL')}</label><select data-k="id"><option value="">${lead}</option>${crsOptions(st.id)}</select>
 ${c&&c.zones?`<div class="wt-zone"><label>${t('zone')} <select data-k="zone">${zoneOptions(c,st.zone)}</select></label>${c.zones==='all'?`<label class="wt-hemi"><select data-k="south"><option value="">${t('north')}</option><option value="1"${st.south?' selected':''}>${t('south')}</option></select></label>`:''}</div>`:''}
 ${c&&c.id==='custom'?`<div class="wt-custom"><input data-k="customIn" dir="ltr" placeholder="${esc(t('customHint'))}" value="${esc(st.customIn||'')}"><button type="button" class="button button-light button-small" data-act="loadcustom">${t('customLoad')}</button><small class="wt-msg">${esc(st.customMsg||'')}</small></div>`:''}${tfSelect(c,st)}${c&&c.epsg?`<small class="wt-epsg" dir="ltr">EPSG / WKID ${epsgOf(c,st)}</small>`:''}</div>`}
function renderXC(root){if(!root._top||!root.contains(root._top)){root.innerHTML='<div class="wt-top"></div><div class="wt-viewbox"></div><div class="wt-bottom"></div>';[root._top,root._vb,root._bot]=root.children;root._cad=null;root._map=null}
 const st=XC.imp;const o=XC.o;let R=null;if(st.rows&&st.roles.includes('x')&&st.roles.includes('y'))R=xcPoints();XC.res=R;
 let ws=[];if(R){if(XC.src.id&&R.raw.length){const L1=locate(XC.src,R.raw);ws=L1.ws}ws=ws.concat(dataChecks(R.raw,o).filter(w=>!(w.act==='swapxy'&&ws.some(v=>v.act==='swapxy'))));if(XC.src.id&&ws.some(w=>w.act==='swapxy'))ws=ws.filter((w,i,a)=>!(w.act==='swapxy'&&a.findIndex(v=>v.act==='swapxy')!==i))}
 const chk=(k,l)=>`<label class="wt-chk"><input type="checkbox" data-o="${k}"${o[k]?' checked':''}> ${l}</label>`;
 root._top.innerHTML=`<div class="wt-card">${importerHTML(st,xcGeo(),['skip','id','x','y','z','code'])}
 <div class="wt-opts"><div><span class="section-kicker">${t('labels')}</span><div class="wt-chks">${chk('lblId',t('lblId'))}${chk('lblZ',t('lblZ'))}${chk('lblCode',t('lblCode'))}</div></div>
 <div><span class="section-kicker">${t('opt')}</span><div class="wt-chks">${chk('byCode',t('byCode'))}${chk('pt3d',t('pt3d'))}</div>
 <div class="wt-inputs wt-3"><label>${t('h')}<input type="number" min="0.01" step="0.1" data-o="h" value="${o.h}"></label><label>${t('dec')}<input type="number" min="0" max="4" step="1" data-o="dec" value="${o.dec}"></label><label>${t('join')}<select data-o="join"><option value="none">${t('joinNone')}</option><option value="all"${o.join==='all'?' selected':''}>${t('joinAll')}</option><option value="code"${o.join==='code'?' selected':''}>${t('joinCode')}</option></select></label></div></div></div>
 <div class="wt-srcbox"><span class="section-kicker">${t('srcH')}</span><p class="wt-muted">${t('srcWhy')}</p><div class="wt-crs">${srcPicker('src',XC.src,t('unknown'))}<span class="wt-arrow">→</span>${srcPicker('dst',XC.dst,t('noConv'))}</div>${XC.src.id&&XC.dst.id?accNote(resolve(XC.src),resolve(XC.dst)):''}</div>
 ${R?`<div class="wt-stats"><b>${R.pts.length}</b> ${t('points')}${R.skipped?` · ${R.skipped} ${t('skipped')}`:''}</div>${warnHTML(ws,t('okCheck'))}`:''}</div>`;
 /* viewer */
 if(R&&R.pts.length){if(!root._vb.firstChild){root._vb.innerHTML=`<div class="wt-viewcard"><div class="wt-viewhead"><b>${t('viewH')}</b><div class="wt-tabs"><button type="button" data-view="cad">${t('cad')}</button><button type="button" data-view="map">🛰 ${t('onMap')}</button></div></div><small class="wt-muted wt-vhint"></small><div class="wt-cadhost"></div><div class="wt-maphost"></div></div>`;
   root._vb.querySelectorAll('[data-view]').forEach(b=>b.onclick=()=>{XC.view=b.dataset.view;renderXC(root)})}
  const vb=root._vb;const canMap=!!XC.src.id&&R.pts.some(p=>Number.isFinite(p.lat));if(XC.view==='map'&&!canMap)XC.view='cad';
  vb.querySelectorAll('[data-view]').forEach(b=>{b.classList.toggle('on',b.dataset.view===XC.view);if(b.dataset.view==='map')b.title=canMap?'':t('mapNeed')});
  vb.querySelector('.wt-vhint').textContent=XC.view==='cad'?t('viewHint'):(canMap?t('mapHintB'):t('mapNeed'));
  const ch=vb.querySelector('.wt-cadhost'),mh=vb.querySelector('.wt-maphost');ch.hidden=XC.view!=='cad';mh.hidden=XC.view!=='map';
  const runs=runsOf(R.pts,o.join);
  if(XC.view==='cad'){if(!root._cad)root._cad=CadView(ch);root._cad.set(R.pts,runs,o)}
  else{if(!mh.firstChild)mh.innerHTML='<div class="wt-map-el"></div>';loadLeaflet().then(()=>{if(!root._map)root._map=GeoMap(mh.querySelector('.wt-map-el'));const gm=root._map;const c=crsById(XC.src.id);gm.setArea(areaOf(XC.src),c?(c[LANG()]||c.en):'');
   const P=R.pts.filter(p=>Number.isFinite(p.lat)).slice(0,5000);const key=P.length+':'+(P[0]?P[0].lat:'');gm.setPoints(P.map(p=>({lat:p.lat,lon:p.lon,id:p.id,html:`<b>${esc(p.id)}</b>${p.code?' · '+esc(p.code):''}<br><span dir="ltr">X ${fx(p.sx,3)} · Y ${fx(p.sy,3)}${Number.isFinite(p.z)?' · Z '+p.z:''}</span>`})),{fly:key!==root._mapKey,lines:runs.map(r=>r.p.filter(p=>Number.isFinite(p.lat)).map(p=>[p.lat,p.lon]))});root._mapKey=key;gm.invalidate()}).catch(()=>{})}}
 else root._vb.innerHTML='',root._cad=null,root._map=null;
 const dstGeo=XC.dst.id&&resolve(XC.dst)?.geo;
 root._bot.innerHTML=R?`<div class="wt-card wt-bot"><div class="wt-dl"><button type="button" class="button button-dark" data-act="dxf"${R.pts.length&&!dstGeo?'':' disabled'}>${t('dlDxf')}</button><button type="button" class="button button-light" data-act="kml"${R.pts.length&&XC.src.id?'':' disabled'}>${t('dlKml')}</button><button type="button" class="button button-light" data-act="csv"${R.pts.length?'':' disabled'}>${t('dlCsv')}</button>${XC.src.id?`<button type="button" class="button button-light" data-act="geojson">${t('dlGeo')}</button>`:''}${(()=>{const D=XC.dst.id?resolve(XC.dst):XC.src.id?resolve(XC.src):null;return D&&D.wkt&&!D.geo?`<button type="button" class="button button-light" data-act="prj">${t('dlPrj')}</button>`:''})()}</div>${XC.src.id?'':`<small class="wt-muted">${t('kmlNeed')}</small>`}
 <div class="wt-tip"><b>${t('tipH')}</b><p>${t('tip')}</p></div><p class="wt-privacy">${t('privacy')}</p></div>`:`<p class="wt-privacy">${t('privacy')}</p>`;
 bindXC(root)}
function bindXC(root){const re=()=>renderXC(root);const top=root._top,bot=root._bot;
 bindImporter(top,XC.imp,(keepFocus)=>{re();if(keepFocus){const ta=top.querySelector('[data-k="paste"]');ta?.focus();ta&&(ta.selectionStart=ta.selectionEnd=ta.value.length)}});
 top.querySelector('[data-act="sample"]')?.addEventListener('click',()=>{XC.imp.paste='PT\tE\tN\tZ\tCODE\n1\t615000.00\t810000.00\t20.15\tBM\n2\t615012.40\t810003.10\t20.32\tEP\n3\t615024.85\t810006.05\t20.41\tEP\n4\t615037.10\t810009.20\t20.47\tEP\n5\t615010.20\t809985.60\t19.88\tTREE\n6\t615030.75\t809990.30\t19.95\tTREE\n7\t615000.50\t809970.00\t19.70\tWALL\n8\t615040.00\t809970.40\t19.82\tWALL';XC.imp.rows=parseText(XC.imp.paste);XC.imp.sheets=null;afterRows(XC.imp);if(!XC.src.id)XC.src={id:'eg-red',zone:36};re()});
 top.querySelectorAll('[data-o]').forEach(i=>i.onchange=()=>{const k=i.dataset.o;XC.o[k]=i.type==='checkbox'?i.checked:(k==='join'?i.value:Math.max(+i.value||0,k==='h'?0.01:0));re()});
 top.querySelectorAll('.wt-crs-side').forEach(sd=>{const st=XC[sd.dataset.side];sd.querySelectorAll('select[data-k]').forEach(s=>s.onchange=()=>{const k=s.dataset.k;const was=xcGeo();if(k==='id'){st.id=s.value;st.tf='';st._auto=null;const c=crsById(st.id);if(c&&c.zones&&c.zones!=='all'&&!c.zones.includes(+st.zone))st.zone=c.zones[0]}else if(k==='south')st.south=!!s.value;else st[k]=s.value;
  if(sd.dataset.side==='src'&&XC.imp.rows&&xcGeo()!==was){XC.imp.geo=xcGeo();XC.imp.roles=guessRoles(XC.imp.rows,XC.imp.header,XC.imp.geo)}re()});
  const ci=sd.querySelector('[data-k="customIn"]');if(ci)ci.oninput=()=>st.customIn=ci.value;const lb=sd.querySelector('[data-act="loadcustom"]');if(lb)lb.onclick=async()=>{await loadCustom(st);re()}});
 top.querySelectorAll('[data-fix]').forEach(b=>b.onclick=()=>{applyFix(b.dataset.fix,XC.src,XC.imp);re()});
 const base=()=>(XC.imp.fileName||'trigpoint-points');
 bot.querySelector('[data-act="dxf"]')?.addEventListener('click',()=>{const R=XC.res;if(!R||!R.pts.length)return;download(base()+'.dxf',buildDXF(R.pts,XC.o),'application/dxf');count('dl:tool:xyz2cad')});
 bot.querySelector('[data-act="kml"]')?.addEventListener('click',()=>{const R=XC.res;if(!R||!R.pts.length||!XC.src.id)return;download(base()+'.kml',buildKML(R.pts.filter(p=>Number.isFinite(p.lat)),base(),XC.o.join),'application/vnd.google-earth.kml+xml');count('dl:tool:xyz2cad')});
 bot.querySelector('[data-act="geojson"]')?.addEventListener('click',()=>{const R=XC.res;if(!R)return;download(base()+'.geojson',buildGeoJSON(R.pts,p=>({x:+fx(p.x,3),y:+fx(p.y,3)})),'application/geo+json');count('dl:tool:xyz2cad')});
 bot.querySelector('[data-act="prj"]')?.addEventListener('click',()=>{const D=XC.dst.id?resolve(XC.dst):resolve(XC.src);if(D&&D.wkt)download(base()+'.prj',D.wkt,'text/plain')});
 bot.querySelector('[data-act="csv"]')?.addEventListener('click',()=>{const R=XC.res;if(!R||!R.pts.length)return;download(base()+'-clean.csv','﻿'+['ID,X,Y,Z,Code'].concat(R.pts.map(p=>[p.id,fx(p.x,3),fx(p.y,3),Number.isFinite(p.z)?p.z:'',p.code].map(csvCell).join(','))).join('\r\n'),'text/csv;charset=utf-8');count('dl:tool:xyz2cad')})}

/* ===== coordinate format engine (WGS84) ===== */
const FMT=(function(){
const UTM=z=>`+proj=utm +zone=${z} +datum=WGS84 +units=m +no_defs`,UTMS=z=>UTM(z)+' +south',LL='+proj=longlat +datum=WGS84 +no_defs';
const BANDS='CDEFGHJKLMNPQRSTUVWX';
function zoneOf(lon,lat){let z=Math.floor((lon+180)/6)+1;if(z>60)z=60;
 if(lat>=56&&lat<64&&lon>=3&&lon<12)z=32;
 if(lat>=72&&lat<84){if(lon>=0&&lon<9)z=31;else if(lon>=9&&lon<21)z=33;else if(lon>=21&&lon<33)z=35;else if(lon>=33&&lon<42)z=37}return z}
const band=lat=>lat>=84?'X':BANDS[Math.max(0,Math.min(19,Math.floor((lat+80)/8)))];
function toUTM(lon,lat,zone){const z=zone||zoneOf(lon,lat);const p=proj4(LL,lat<0?UTMS(z):UTM(z),[lon,lat]);return {zone:z,band:band(lat),hemi:lat<0?'S':'N',e:p[0],n:p[1]}}
function fromUTM(z,hemiOrBand,e,n){let south;const h=String(hemiOrBand||'N').toUpperCase();if(h==='S')south=true;else if(h==='N')south=false;else south=h<'N';const p=proj4(south?UTMS(z):UTM(z),LL,[e,n]);return {lon:p[0],lat:p[1]}}
/* MGRS (WGS84, AA scheme) — 100 km letters per DMA TM 8358.1 / NGA */
const SETCOL=['ABCDEFGH','JKLMNPQR','STUVWXYZ'],SETROW=['ABCDEFGHJKLMNPQRSTUV','FGHJKLMNPQRSTUVABCDE'];
function toMGRS(lon,lat,digits=5){if(lat<-80||lat>84)return null;const u=toUTM(lon,lat);const set=(u.zone-1)%3;const col=SETCOL[set][Math.floor(u.e/100000)-1];const row=SETROW[(u.zone-1)%2][Math.floor(u.n/100000)%20];
 const f=Math.pow(10,5-digits);const e=String(Math.floor((u.e%100000)/f)).padStart(digits,'0'),n=String(Math.floor((u.n%100000)/f)).padStart(digits,'0');return {zone:u.zone,band:u.band,sq:col+row,e,n,str:`${u.zone}${u.band}${col}${row}${e}${n}`,usng:`${u.zone}${u.band} ${col}${row} ${e} ${n}`}}
const BAND_MIN_N={};/* minimum northing per band (from band south edge, at the zone central meridian) */
function fromMGRS(s){const m=/^\s*(\d{1,2})\s*([C-HJ-NP-X])\s*([A-HJ-NP-Z])([A-HJ-NP-V])\s*(\d*)\s*(\d*)\s*$/i.exec(s);if(!m)return null;let [_,z,b,c,r,e,n]=m;z=+z;b=b.toUpperCase();c=c.toUpperCase();r=r.toUpperCase();
 if(!n&&e){if(e.length%2)return null;n=e.slice(e.length/2);e=e.slice(0,e.length/2)}if(e.length!==n.length||e.length>5)return null;const d=e.length;
 const set=(z-1)%3;const ci=SETCOL[set].indexOf(c);const ri=SETROW[(z-1)%2].indexOf(r);if(ci<0||ri<0)return null;
 const half=d?Math.pow(10,5-d)/2:50000;const E=(ci+1)*100000+(d?+e*Math.pow(10,5-d):0)+half;let N=ri*100000+(d?+n*Math.pow(10,5-d):0)+half;
 const south=b<'N';const bi=BANDS.indexOf(b);const latS=-80+bi*8;/* band south edge northing */
 const minN=proj4(LL,south?UTMS(z):UTM(z),[z*6-183,latS])[1];while(N<minN-50000)N+=2000000;
 const ll=fromUTM(z,south?'S':'N',E,N);return {...ll,prec:d?Math.pow(10,5-d):100000}}
/* Geohash */
const GH='0123456789bcdefghjkmnpqrstuvwxyz';
function toGeohash(lon,lat,len=10){let mnLa=-90,mxLa=90,mnLo=-180,mxLo=180,h='',bit=0,ch=0,even=true;while(h.length<len){if(even){const mid=(mnLo+mxLo)/2;if(lon>=mid){ch=ch*2+1;mnLo=mid}else{ch*=2;mxLo=mid}}else{const mid=(mnLa+mxLa)/2;if(lat>=mid){ch=ch*2+1;mnLa=mid}else{ch*=2;mxLa=mid}}even=!even;if(++bit===5){h+=GH[ch];bit=0;ch=0}}return h}
function fromGeohash(h){h=h.toLowerCase();let mnLa=-90,mxLa=90,mnLo=-180,mxLo=180,even=true;for(const c of h){const v=GH.indexOf(c);if(v<0)return null;for(let i=4;i>=0;i--){const b=(v>>i)&1;if(even){const mid=(mnLo+mxLo)/2;if(b)mnLo=mid;else mxLo=mid}else{const mid=(mnLa+mxLa)/2;if(b)mnLa=mid;else mxLa=mid}even=!even}}return {lat:(mnLa+mxLa)/2,lon:(mnLo+mxLo)/2,prec:Math.max((mxLa-mnLa)*110540,(mxLo-mnLo)*111320*Math.cos((mnLa+mxLa)/2*Math.PI/180))/2}}
/* Maidenhead locator (IARU) */
function toMaiden(lon,lat,pairs=4){const A='ABCDEFGHIJKLMNOPQRSTUVWX';const x=Math.min(Math.floor((lon+180)*120+1e-9),43199),y=Math.min(Math.floor((lat+90)*240+1e-9),43199);
 let s=A[Math.floor(x/2400)]+A[Math.floor(y/2400)]+Math.floor((x%2400)/240)+Math.floor((y%2400)/240);if(pairs>2)s+=A[Math.floor((x%240)/10)].toLowerCase()+A[Math.floor((y%240)/10)].toLowerCase();if(pairs>3)s+=(x%10)+''+(y%10);return s}
function fromMaiden(s){const m=/^([A-R])([A-R])(\d)(\d)(?:([A-X])([A-X])(?:(\d)(\d))?)?$/i.exec(s.trim());if(!m)return null;const A='ABCDEFGHIJKLMNOPQRSTUVWX';let lo=A.indexOf(m[1].toUpperCase())*20-180+ +m[3]*2,la=A.indexOf(m[2].toUpperCase())*10-90+ +m[4];let w=2,h=1;
 if(m[5]){lo+=A.indexOf(m[5].toUpperCase())*2/24;la+=A.indexOf(m[6].toUpperCase())/24;w=2/24;h=1/24;if(m[7]){lo+=+m[7]*w/10;la+=+m[8]*h/10;w/=10;h/=10}}return {lon:lo+w/2,lat:la+h/2,prec:Math.max(w*111320*Math.cos(la*Math.PI/180),h*110540)/2}}
/* GARS (NGA): 30' cells, 15' quadrants, 5' keypads */
const GL='ABCDEFGHJKLMNPQRSTUVWXYZ';
function toGARS(lon,lat,level=3){if(lon>=180)lon-=360;let x=lon+180,y=lat+90;if(y>=180)y=179.99999999;const ci=Math.floor(x*2),ri=Math.floor(y*2);const lonb=String(ci+1).padStart(3,'0');const latb=GL[Math.floor(ri/24)]+GL[ri%24];let s=lonb+latb;if(level<2)return s;
 const qx=Math.floor((x*2-ci)*2),qy=Math.floor((y*2-ri)*2);const q=qy===1?(qx===0?1:2):(qx===0?3:4);s+=q;if(level<3)return s;const kx=Math.floor(((x*4)%1)*3),ky=Math.floor(((y*4)%1)*3);s+=String((2-ky)*3+kx+1);return s}
function fromGARS(s){const m=/^(\d{3})([A-HJ-NP-Z])([A-HJ-NP-Z])([1-4])?([1-9])?$/i.exec(s.trim());if(!m)return null;const ci=+m[1]-1;if(ci<0||ci>719)return null;const ri=GL.indexOf(m[2].toUpperCase())*24+GL.indexOf(m[3].toUpperCase());if(ri>359)return null;
 let lo=ci/2-180,la=ri/2-90,w=.5,h=.5;if(m[4]){const q=+m[4];w=h=.25;if(q===2||q===4)lo+=.25;if(q===1||q===2)la+=.25;if(m[5]){const k=+m[5]-1;w=h=.25/3;lo+=(k%3)*w;la+=(2-Math.floor(k/3))*h}}return {lon:lo+w/2,lat:la+h/2,prec:Math.max(w*111320*Math.cos(la*Math.PI/180),h*110540)/2}}
/* Plus codes via Google's open-location-code */
const olc=()=>window.OpenLocationCode?new window.OpenLocationCode():null;
function toPlus(lon,lat,len=11){const o=olc();return o?o.encode(lat,lon,len):''}
function fromPlus(s){const o=olc();if(!o)return null;s=s.trim().toUpperCase();if(!o.isFull(s))return null;const a=o.decode(s);return {lat:a.latitudeCenter,lon:a.longitudeCenter,prec:Math.max((a.latitudeHi-a.latitudeLo)*110540,(a.longitudeHi-a.longitudeLo)*111320*Math.cos(a.latitudeCenter*Math.PI/180))/2}}
const isShortPlus=s=>{const o=olc();return o&&/\+/.test(s)&&o.isValid(s.trim())&&o.isShort(s.trim())};
/* DD / DMS / DDM text */
function fmtDD(v,d=6){return v.toFixed(d)}
function fmtDMS(v,isLat,d=2){const h=isLat?(v<0?'S':'N'):(v<0?'W':'E');v=Math.abs(v);let D=Math.floor(v),M=Math.floor((v-D)*60),S=((v-D)*60-M)*60;if(+S.toFixed(d)>=60){S=0;M++}if(M>=60){M=0;D++}return `${D}°${String(M).padStart(2,'0')}′${S.toFixed(d).padStart(d?3+d:2,'0')}″${h}`}
function fmtDDM(v,isLat,d=4){const h=isLat?(v<0?'S':'N'):(v<0?'W':'E');v=Math.abs(v);let D=Math.floor(v),M=(v-D)*60;if(+M.toFixed(d)>=60){M=0;D++}return `${D}°${M.toFixed(d).padStart(3+d,'0')}′${h}`}
/* parse one angle in any of DD, DMS, DDM with optional hemisphere (EN/AR) */
function angle(s){s=String(s).trim().replace(/[٠-٩]/g,d=>'٠١٢٣٤٥٦٧٨٩'.indexOf(d)).replace(/٫/g,'.').replace(/,(?=\d)/g,'.');let hem=null;
 const hm=/([NSEWnsew]|شمال|جنوب|شرق|غرب|ش|ج|ق|غ)\s*$/.exec(s)||/^([NSEWnsew]|شمال|جنوب|شرق|غرب)\s*/.exec(s);if(hm){hem=hm[1];s=s.replace(hm[0],'').trim()}
 let neg=/^-/.test(s);const nums=s.replace(/^[-+]/,'').match(/\d+(?:\.\d+)?/g);if(!nums||nums.length>3)return null;const [d,m=0,sec=0]=nums.map(Number);if(m>=60||sec>=60)return null;let v=d+m/60+sec/3600;
 const H=hem?({N:'N',S:'S',E:'E',W:'W','شمال':'N','ش':'N','جنوب':'S','ج':'S','شرق':'E','ق':'E','غرب':'W','غ':'W'}[hem.toUpperCase()]||{n:'N',s:'S',e:'E',w:'W'}[hem]):null;
 if(H==='S'||H==='W')neg=true;return {v:neg?-v:v,axis:H==='N'||H==='S'?'lat':H==='E'||H==='W'?'lon':null}}
/* detect & parse any single coordinate string → {lat,lon,fmt,prec?,note?} */
function parse(raw){const s=String(raw||'').trim();if(!s)return null;const u=s.toUpperCase().replace(/\s+/g,' ');
 let m;
 if((m=/^\d{1,2}\s?[C-HJ-NP-X]\s?[A-HJ-NP-Z][A-HJ-NP-V](\s?\d+){0,2}$/i.exec(u))&&!/^\d{1,2}\s?[NS]\s+\d{5,}/.test(u)){const r=fromMGRS(u.replace(/\s/g,'').replace(/^(\d{1,2}[A-Z])([A-Z]{2})(\d*)$/,'$1$2$3'));if(r)return {...r,fmt:'mgrs'}}
 if((m=/^(\d{1,2})\s*([C-HJ-NP-X]|[NS]|NORTH|SOUTH)?\s*[,;\s]\s*(\d{5,7}(?:\.\d+)?)\s*(?:M\s*)?E?\s*[,;\s]\s*(\d{1,8}(?:\.\d+)?)\s*(?:M\s*)?N?$/.exec(u))){const z=+m[1];if(z>=1&&z<=60){const L=(m[2]||'').toUpperCase(),E=+m[3],N=+m[4];let south;if(L==='NORTH'||L==='')south=false;else if(L==='SOUTH')south=true;else if(L==='S'){const t=fromUTM(z,'N',E,N);south=!(t.lat>=32&&t.lat<40)}else south=L<'N';const r=fromUTM(z,south?'S':'N',E,N);return {...r,fmt:'utm',utm:{zone:z,south}}}}
 if(/^\d{3}[A-HJ-NP-Z]{2}[1-4]?[1-9]?$/i.test(u)){const r=fromGARS(u);if(r)return {...r,fmt:'gars'}}
 if(/^[A-R]{2}\d{2}([A-X]{2}(\d{2})?)?$/i.test(s)){const r=fromMaiden(s);if(r)return {...r,fmt:'maiden'}}
 if(/\+/.test(u)&&/^[23456789CFGHJMPQRVWX]{2,8}\+[23456789CFGHJMPQRVWX]*$/.test(u)){const r=fromPlus(u);if(r)return {...r,fmt:'plus'};if(isShortPlus(u))return {err:'shortplus'}}
 /* lat/lon pair */
 let parts=s.split(/\s*[,;|\t،]\s*/).filter(Boolean);
 if(parts.length!==2){const hs=s.split(/(?<=[NSEWnsew])\s+/);if(hs.length===2)parts=hs;else{const t=s.split(/\s+/);if(t.length===2)parts=t;else if(t.length===4)parts=[t.slice(0,2).join(' '),t.slice(2).join(' ')];else if(t.length===6)parts=[t.slice(0,3).join(' '),t.slice(3).join(' ')]}}
 if(parts.length===2){const a=angle(parts[0]),b=angle(parts[1]);if(a&&b){let lat=a.v,lon=b.v,note=null;
   if(a.axis==='lon'||b.axis==='lat'){lat=b.v;lon=a.v}
   else if(!a.axis&&!b.axis&&Math.abs(lat)>90&&Math.abs(lon)<=90){[lat,lon]=[lon,lat];note='swapped'}
   if(Math.abs(lat)<=90&&Math.abs(lon)<=180){const dms=/[°'′"″]|\d\s+\d/.test(s);return {lat,lon,fmt:dms?'dms':'dd',note}}}}
 if(/^[0-9B-HJKMNP-Z]{4,12}$/i.test(s)&&/[a-z]/i.test(s)){const r=fromGeohash(s);if(r)return {...r,fmt:'geohash'}}
 return null}
function all(lon,lat,o={}){const u=toUTM(lon,lat);const mg=toMGRS(lon,lat,5);return {dd:`${fmtDD(lat,o.dd??6)}, ${fmtDD(lon,o.dd??6)}`,dms:`${fmtDMS(lat,true,o.dms??2)} ${fmtDMS(lon,false,o.dms??2)}`,ddm:`${fmtDDM(lat,true,o.ddm??4)} ${fmtDDM(lon,false,o.ddm??4)}`,
 utm:`${u.zone}${u.band} ${u.e.toFixed(o.m??3)} E ${u.n.toFixed(o.m??3)} N`,utmRaw:u,mgrs:mg?mg.str:'—',usng:mg?mg.usng:'—',plus:toPlus(lon,lat,o.plus??11),geohash:toGeohash(lon,lat,o.gh??10),maiden:toMaiden(lon,lat,o.mh??4),gars:toGARS(lon,lat,3)}}
return {parse,all,toUTM,fromUTM,toMGRS,fromMGRS,toGeohash,fromGeohash,toMaiden,fromMaiden,toGARS,fromGARS,toPlus,fromPlus,fmtDMS,fmtDDM,angle,zoneOf}})();

/* ================= TOOL 3: coordinate formats ================= */
Object.assign(T.ar,{fIn:'الصق أو اكتب أي إحداثي بأي صيغة',fHint:'مثال: 30.0444, 31.2357 — أو 30°02′40″N 31°14′09″E — أو 36R 330725 3324574 — أو 36RUU3072524574 — أو 8G2H26VP+Q7',fDet:'الصيغة المكتشفة',fNone:'لم نتعرف على الصيغة. جرّب مثالًا من الأمثلة.',fShortPlus:'هذا Plus Code مختصر (بدون الجزء الأول). اكتب الكود الكامل مثل 8G2H26VP+Q7، أو أضف اسم المدينة في خرائط جوجل.',
 fSwapped:'⚠ الرقم الأول أكبر من 90 فلا يمكن أن يكون خط عرض. اعتبرناه خط طول وبدّلنا الترتيب.',fBandS:'ℹ اعتبرنا S هنا حزام العرض S (بين 32° و40° شمالًا) وليس نصف الكرة الجنوبي. لو تقصد الجنوب اكتب South بعد رقم المنطقة.',
 fPrec:'الدقة',fAll:'كل الصيغ',fLocal:'نظام محلي (متري)',fCell:p=>`هذه الصيغة تمثل مربعًا، والنقطة في منتصفه (±${p} م).`,
 fBatchH:'تحويل قائمة كاملة',fBatchP:'سطر لكل إحداثي، والصيغ ممكن تكون مختلطة. اختر صيغ الناتج ونزّل الجدول.',fOut:'صيغ الناتج',fRun:'حوّل القائمة',fBad:n=>`${n} سطر لم نتعرف عليه`,fEx:'أمثلة',
 F:{dd:['درجات عشرية (DD)','GPS وجوجل وكل برامج GIS'],dms:['درجات/دقائق/ثوانٍ (DMS)','المخططات والعقود والخرائط'],ddm:['درجات ودقائق عشرية (DDM)','أجهزة GPS والطيران والملاحة'],utm:['UTM (WGS 84)','المساحة والأوتوكاد — Zone وحزام العرض'],mgrs:['MGRS','الإحداثيات العسكرية لحلف الناتو'],usng:['USNG','الطوارئ والدفاع المدني (نفس MGRS بمسافات)'],plus:['Plus Code','عناوين خرائط جوجل المفتوحة'],geohash:['Geohash','قواعد البيانات والبرمجة'],maiden:['Maidenhead','هواة اللاسلكي (IARU)'],gars:['GARS','نظام المربعات للطيران والعمليات']}});
Object.assign(T.en,{fIn:'Paste or type any coordinate in any format',fHint:'e.g. 30.0444, 31.2357 — or 30°02′40″N 31°14′09″E — or 36R 330725 3324574 — or 36RUU3072524574 — or 8G2H26VP+Q7',fDet:'Detected format',fNone:'Format not recognised. Try one of the examples.',fShortPlus:'This is a short Plus Code (no area prefix). Enter the full code like 8G2H26VP+Q7, or add the city in Google Maps.',
 fSwapped:'⚠ The first number is above 90, so it cannot be a latitude. We read it as longitude and swapped the order.',fBandS:'ℹ We read S as latitude band S (32°–40° N), not the southern hemisphere. For the south, type South after the zone number.',
 fPrec:'Precision',fAll:'All formats',fLocal:'Local grid (metric)',fCell:p=>`This format is a cell; the point is its centre (±${p} m).`,
 fBatchH:'Convert a whole list',fBatchP:'One coordinate per line, mixed formats allowed. Pick the output formats and download the table.',fOut:'Output formats',fRun:'Convert list',fBad:n=>`${n} lines not recognised`,fEx:'Examples',
 F:{dd:['Decimal degrees (DD)','GPS, Google and every GIS'],dms:['Degrees minutes seconds (DMS)','Plans, deeds and maps'],ddm:['Degrees decimal minutes (DDM)','GPS units, aviation and marine'],utm:['UTM (WGS 84)','Surveying and CAD — zone and band'],mgrs:['MGRS','NATO military grid'],usng:['USNG','Emergency services (MGRS with spaces)'],plus:['Plus Code','Open addresses in Google Maps'],geohash:['Geohash','Databases and code'],maiden:['Maidenhead','Amateur radio (IARU)'],gars:['GARS','Area reference for aviation and operations']}});
const FK=['dd','dms','ddm','utm','mgrs','usng','plus','geohash','maiden','gars'];
const FS={q:'30.044420, 31.235712',p:{dd:6,dms:2,ddm:4,m:3,mg:5,plus:11,gh:10,mh:4},local:{id:'eg-red',zone:36},batch:'',outs:{dd:1,dms:1,utm:1,mgrs:1},bres:null};
const EX=[['DD','30.044420, 31.235712'],['DMS','30°02′39.9″N 31°14′08.6″E'],['DDM','N30 02.6652 E31 14.1427'],['UTM','36R 329900.834 3325018.935'],['MGRS','36RUU2990025018'],['Plus Code','8G2H26VP+Q7'],['Geohash','stq4yv3jkv'],['Maidenhead','KM50ob80'],['GARS','423LA39']];
const precM={dd:d=>+(1.11*Math.pow(10,5-d)).toPrecision(2),dms:d=>+(30.9*Math.pow(10,-d)).toPrecision(2),ddm:d=>+(1852*Math.pow(10,-d)).toPrecision(2),mg:d=>Math.pow(10,5-d)};
function fmtVals(lon,lat){const P=FS.p;const u=FMT.toUTM(lon,lat);const mg=FMT.toMGRS(lon,lat,P.mg);
 return {dd:`${lat.toFixed(P.dd)}, ${lon.toFixed(P.dd)}`,dms:`${FMT.fmtDMS(lat,true,P.dms)} ${FMT.fmtDMS(lon,false,P.dms)}`,ddm:`${FMT.fmtDDM(lat,true,P.ddm)} ${FMT.fmtDDM(lon,false,P.ddm)}`,
  utm:`${u.zone}${u.band} ${u.e.toFixed(P.m)} ${u.n.toFixed(P.m)}`,mgrs:mg?mg.str:'—',usng:mg?mg.usng:'—',plus:FMT.toPlus(lon,lat,P.plus),geohash:FMT.toGeohash(lon,lat,P.gh),maiden:FMT.toMaiden(lon,lat,P.mh),gars:FMT.toGARS(lon,lat,3)}}
function renderFmt(root){if(!root._dyn||!root.contains(root._dyn)){root.innerHTML='<div class="wt-dyn"></div><div class="wt-mapbox"></div>';root._dyn=root.firstChild;root._mapbox=root.lastChild;root._map=null}
 const dyn=root._dyn;const r=FMT.parse(FS.q);const ok=r&&!r.err&&Number.isFinite(r.lat);const F=T[LANG()].F;
 let notes=[];if(r&&r.err==='shortplus')notes.push({msg:t('fShortPlus')});if(ok&&r.note==='swapped')notes.push({msg:t('fSwapped')});if(ok&&r.fmt==='utm'&&/^\s*\d{1,2}\s*S\b/i.test(FS.q)&&!r.utm.south)notes.push({msg:t('fBandS'),info:true});
 const V=ok?fmtVals(r.lon,r.lat):null;let local='';
 if(ok){autoTF(FS.local,r.lon,r.lat);const L=resolve(FS.local);if(L){try{const q=proj4(WGS,L.proj,[r.lon,r.lat]);local=L.geo?`${q[1].toFixed(8)}, ${q[0].toFixed(8)}`:`E ${q[0].toFixed(3)}   N ${q[1].toFixed(3)}`}catch{local='—'}}}
 const sel=(k,opts)=>`<select data-p="${k}" dir="ltr">${opts.map(([v,l])=>`<option value="${v}"${FS.p[k]==v?' selected':''}>${l}</option>`).join('')}</select>`;
 const card=(k)=>`<div class="fm-card${ok&&r.fmt===k?' is-src':''}"><div class="fm-h"><b>${F[k][0]}</b><small>${F[k][1]}</small></div><div class="fm-v" dir="ltr">${ok?esc(V[k]):'—'}</div><div class="fm-a">${
   k==='dd'?sel('dd',[4,5,6,7,8,9].map(d=>[d,`${d} · ≈${precM.dd(d)} m`])):k==='dms'?sel('dms',[0,1,2,3,4].map(d=>[d,`${d} · ≈${precM.dms(d)} m`])):k==='ddm'?sel('ddm',[2,3,4,5,6].map(d=>[d,`${d} · ≈${precM.ddm(d)} m`])):k==='utm'?sel('m',[0,1,2,3].map(d=>[d,`${d} · ${Math.pow(10,-d)} m`])):(k==='mgrs'||k==='usng')?sel('mg',[1,2,3,4,5].map(d=>[d,`${d*2} · ${precM.mg(d)} m`])):k==='plus'?sel('plus',[[8,'8 · ≈275 m'],[10,'10 · ≈14 m'],[11,'11 · ≈3 m'],[12,'12 · ≈0.6 m']]):k==='geohash'?sel('gh',[[5,'5 · ≈2.4 km'],[7,'7 · ≈76 m'],[8,'8 · ≈19 m'],[9,'9 · ≈2.4 m'],[10,'10 · ≈0.6 m'],[12,'12 · ≈2 cm']]):k==='maiden'?sel('mh',[[2,'4'],[3,'6'],[4,'8']]):''
  }${ok?`<button type="button" class="button button-dark button-small" data-copy="${esc(V[k])}">${t('copy')}</button>`:''}</div></div>`;
 dyn.innerHTML=`<div class="wt-card"><label class="fm-in"><span class="wt-lbl">${t('fIn')}</span><input data-k="q" dir="ltr" autocomplete="off" spellcheck="false" value="${esc(FS.q)}" placeholder="${esc(t('fHint'))}"></label>
 <div class="fm-ex"><small>${t('fEx')}:</small>${EX.map(([l,v])=>`<button type="button" class="fm-chip" data-ex="${esc(v)}">${l}</button>`).join('')}</div>
 ${ok?`<div class="fm-det"><span>${t('fDet')}: <b>${F[r.fmt]?F[r.fmt][0]:r.fmt}</b></span><span dir="ltr">${r.lat.toFixed(7)}, ${r.lon.toFixed(7)}</span>${r.prec&&r.prec>1?`<small>${t('fCell')(r.prec<1000?Math.round(r.prec):Math.round(r.prec/100)*100)}</small>`:''}<a class="text-link" target="_blank" rel="noopener" href="https://www.google.com/maps?q=${r.lat.toFixed(7)},${r.lon.toFixed(7)}">${t('map')} ↗</a></div>`:FS.q.trim()&&!(r&&r.err)?`<p class="wt-err">${t('fNone')}</p>`:''}
 ${warnHTML(notes)}
 <div class="fm-grid">${FK.map(card).join('')}
  <div class="fm-card fm-local"><div class="fm-h"><b>${t('fLocal')}</b><small>${esc(resolve(FS.local)?.label||'')}</small></div><div class="fm-v" dir="ltr">${ok?esc(local):'—'}</div><div class="fm-a fm-localpick">${crsPicker('to','to',FS.local).replace('data-side="to"','data-side="local"')}${ok&&local?`<button type="button" class="button button-dark button-small" data-copy="${esc(local)}">${t('copy')}</button>`:''}</div></div></div>
 ${(()=>{const L=resolve(FS.local);return L&&L.tf?accNote(L,{acc:null,exact:true}):''})()}
 <details class="wt-adv fm-batch"${FS.batchOpen?' open':''}><summary>${t('fBatchH')}</summary><p class="wt-muted">${t('fBatchP')}</p>
  <textarea data-k="batch" dir="ltr" rows="6" placeholder="30.0444, 31.2357&#10;36RUU2990025018&#10;8G2H26VP+Q7">${esc(FS.batch)}</textarea>
  <div class="wt-chks"><span class="wt-lbl">${t('fOut')}</span>${FK.map(k=>`<label class="wt-chk"><input type="checkbox" data-out="${k}"${FS.outs[k]?' checked':''}> ${F[k][0].replace(/\s*\(.*\)/,'')}</label>`).join('')}</div>
  <div class="wt-run"><button type="button" class="button button-dark" data-act="frun">${t('fRun')} →</button></div>
  ${FS.bres?`<div class="wt-res"><div class="wt-stats"><b>${FS.bres.rows.length}</b> ${t('points')}${FS.bres.bad?` · ${t('fBad')(FS.bres.bad)}`:''}</div><div class="wt-table-wrap"><table class="wt-table"><thead><tr><th>#</th><th>Input</th>${FS.bres.keys.map(k=>`<th>${F[k][0].replace(/\s*\(.*\)/,'')}</th>`).join('')}</tr></thead><tbody>${FS.bres.rows.slice(0,8).map((x,i)=>`<tr><td>${i+1}</td><td dir="ltr">${esc(x.in)}</td>${FS.bres.keys.map(k=>`<td dir="ltr">${esc(x.v[k])}</td>`).join('')}</tr>`).join('')}</tbody></table></div>
  <div class="wt-dl"><button type="button" class="button button-dark" data-act="fcsv">${t('dlCsv')}</button><button type="button" class="button button-light" data-act="fkml">${t('dlKml')}</button><button type="button" class="button button-light" data-act="fgeo">${t('dlGeo')}</button></div></div>`:''}
 </details><p class="wt-privacy">${t('privacy')}</p></div>`;
 bindFmt(root);
 const pts=FS.bres&&FS.batchOpen?FS.bres.rows.map((x,i)=>({lat:x.lat,lon:x.lon,id:i+1,html:`<span dir="ltr">${esc(x.in)}</span>`})):ok?[{lat:r.lat,lon:r.lon,html:`<b>${F[r.fmt]?F[r.fmt][0]:''}</b><br><span dir="ltr">${esc(V.dd)}<br>${esc(V.mgrs)}</span>`}]:[];
 const box=root._mapbox;if(!box.firstChild)box.innerHTML=mapBoxHTML(t('mapHint'));
 loadLeaflet().then(()=>{if(!root._map){root._map=GeoMap(box.querySelector('.wt-map-el'));root._map.m.on('click',e=>{const lo=L.Util.wrapNum(e.latlng.lng,[-180,180],true);FS.q=`${e.latlng.lat.toFixed(7)}, ${lo.toFixed(7)}`;root._mapNoFly=true;renderFmt(root)})}
  const key=JSON.stringify(pts.slice(0,30).map(p=>[p.lat.toFixed(6),p.lon.toFixed(6)]))+pts.length;const fly=!root._mapNoFly&&key!==root._mapKey;root._mapNoFly=false;root._mapKey=key;root._map.setArea(null);root._map.setPoints(pts,{fly});root._map.invalidate()}).catch(()=>{})}
function runFmtBatch(){const lines=FS.batch.split(/\r?\n/).map(s=>s.trim()).filter(Boolean);const keys=FK.filter(k=>FS.outs[k]);const rows=[];let bad=0;
 lines.forEach(l=>{const r=FMT.parse(l);if(!r||r.err||!Number.isFinite(r.lat)){bad++;return}rows.push({in:l,lat:r.lat,lon:r.lon,fmt:r.fmt,v:fmtVals(r.lon,r.lat)})});FS.bres={rows,bad,keys}}
function bindFmt(root){const dyn=root._dyn;const re=()=>renderFmt(root);
 const q=dyn.querySelector('[data-k="q"]');q.oninput=()=>{FS.q=q.value;clearTimeout(q._t);q._t=setTimeout(()=>{const pos=q.selectionStart;re();const n=dyn.querySelector('[data-k="q"]');n.focus();try{n.setSelectionRange(pos,pos)}catch{}},250)};
 dyn.querySelectorAll('[data-ex]').forEach(b=>b.onclick=()=>{FS.q=b.dataset.ex;re()});
 dyn.querySelectorAll('[data-p]').forEach(s=>s.onchange=()=>{FS.p[s.dataset.p]=+s.value;if(FS.bres)runFmtBatch();re()});
 dyn.querySelectorAll('[data-copy]').forEach(b=>b.onclick=()=>{navigator.clipboard?.writeText(b.dataset.copy);b.textContent=t('copied')});
 const sd=dyn.querySelector('.wt-crs-side[data-side="local"]');if(sd){sd.querySelectorAll('select[data-k]').forEach(s=>s.onchange=()=>{const k=s.dataset.k;if(k==='id'){FS.local.id=s.value;FS.local.tf='';FS.local._auto=null;const c=crsById(s.value);if(c&&c.zones&&c.zones!=='all'&&!c.zones.includes(+FS.local.zone))FS.local.zone=c.zones[0]}else if(k==='south')FS.local.south=!!s.value;else FS.local[k]=s.value;re()});
  const ci=sd.querySelector('[data-k="customIn"]');if(ci)ci.oninput=()=>FS.local.customIn=ci.value;const lb=sd.querySelector('[data-act="loadcustom"]');if(lb)lb.onclick=async()=>{await loadCustom(FS.local);re()}}
 const det=dyn.querySelector('.fm-batch');det.ontoggle=()=>{if(FS.batchOpen!==det.open){FS.batchOpen=det.open;if(FS.bres)re()}};
 const ta=dyn.querySelector('[data-k="batch"]');ta.oninput=()=>FS.batch=ta.value;
 dyn.querySelectorAll('[data-out]').forEach(c=>c.onchange=()=>{FS.outs[c.dataset.out]=c.checked?1:0;if(FS.bres){runFmtBatch();re()}});
 dyn.querySelector('[data-act="frun"]').onclick=()=>{FS.batch=ta.value;runFmtBatch();re();dyn.querySelector('.fm-batch .wt-res')?.scrollIntoView({behavior:'smooth',block:'nearest'})};
 const F=T[LANG()].F;const base='trigpoint-coordinates';
 dyn.querySelector('[data-act="fcsv"]')?.addEventListener('click',()=>{const B=FS.bres;const head=['Input','Lat','Lon'].concat(B.keys.map(k=>F[k][0]));download(base+'.csv','﻿'+[head.map(csvCell).join(',')].concat(B.rows.map(x=>[x.in,x.lat.toFixed(9),x.lon.toFixed(9)].concat(B.keys.map(k=>x.v[k])).map(csvCell).join(','))).join('\r\n'),'text/csv;charset=utf-8');count('dl:tool:geoformats')});
 dyn.querySelector('[data-act="fkml"]')?.addEventListener('click',()=>{download(base+'.kml',buildKML(FS.bres.rows.map((x,i)=>({id:String(i+1),code:x.in,lat:x.lat,lon:x.lon,z:NaN})),base,'none'),'application/vnd.google-earth.kml+xml');count('dl:tool:geoformats')});
 dyn.querySelector('[data-act="fgeo"]')?.addEventListener('click',()=>{download(base+'.geojson',buildGeoJSON(FS.bres.rows.map((x,i)=>({id:i+1,lat:x.lat,lon:x.lon,z:NaN,code:null,v:x.v,in:x.in})),p=>Object.assign({input:p.in},p.v)),'application/geo+json');count('dl:tool:geoformats')});
}

/* ================= install as an app (PWA) ================= */
Object.assign(T.ar,{instH:'اشتغل بيها من غير إنترنت',instP:'ثبّت الأداة على جهازك كتطبيق: أيقونة على الشاشة، وتفتح وتشتغل حتى في موقع العمل بدون نت.',instB:'⬇ ثبّت الأداة',instIOS:'على آيفون وآيباد: اضغط زر المشاركة ⎋ ثم «إضافة إلى الشاشة الرئيسية».',instOther:'من قائمة المتصفح ⋮ اختر «تثبيت التطبيق» أو «إضافة إلى الشاشة الرئيسية».',instOk:'✓ الأداة مثبّتة على جهازك وتعمل بدون إنترنت.',instDone:'تم التثبيت ✓'});
Object.assign(T.en,{instH:'Use it without internet',instP:'Install the tool as an app: an icon on your screen that opens and works even on site with no connection.',instB:'⬇ Install the tool',instIOS:'On iPhone and iPad: tap Share ⎋, then “Add to Home Screen”.',instOther:'From the browser menu ⋮ choose “Install app” or “Add to Home screen”.',instOk:'✓ Installed on this device and works offline.',instDone:'Installed ✓'});
let deferredPrompt=null,installed=false;
window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();deferredPrompt=e;installBar()});
window.addEventListener('appinstalled',()=>{installed=true;deferredPrompt=null;installBar()});
const standalone=()=>window.matchMedia&&window.matchMedia('(display-mode: standalone)').matches||navigator.standalone===true;
function installBar(){const el=document.getElementById('webtool');if(!el)return;let bar=document.getElementById('wt-install');if(!bar){bar=document.createElement('div');bar.id='wt-install';bar.className='wt-install';el.parentNode.insertBefore(bar,el)}
 if(standalone()){bar.innerHTML=`<p class="wt-ok">${t('instOk')}</p>`;return}
 const ios=/iphone|ipad|ipod/i.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
 bar.innerHTML=`<div class="wt-inst-ico">📲</div><div><b>${t('instH')}</b><p>${t('instP')}</p>${installed?'':deferredPrompt?'':`<small>${ios?t('instIOS'):t('instOther')}</small>`}</div>${installed?`<span class="wt-inst-done">${t('instDone')}</span>`:deferredPrompt?`<button type="button" class="button button-lime" data-install>${t('instB')}</button>`:''}`;
 bar.querySelector('[data-install]')?.addEventListener('click',async()=>{if(!deferredPrompt)return;deferredPrompt.prompt();const r=await deferredPrompt.userChoice;if(r&&r.outcome==='accepted'){installed=true;count('dl:tool:'+document.body.dataset.tool)}deferredPrompt=null;installBar()})}
if(typeof navigator!=='undefined'&&'serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost'))window.addEventListener('load',()=>navigator.serviceWorker.register('/sw.js').catch(()=>{}));

/* ================= mount ================= */
const MOUNT={geoconvert:renderConvert,xyz2cad:renderXC,geoformats:renderFmt};
function mount(){let el=document.getElementById('webtool');const main=document.getElementById('tool-content');if(!el&&main){const sec=document.createElement('section');sec.className='shell webtool-wrap';sec.innerHTML='<div id="webtool"></div>';const hero=main.querySelector('.tool-hero');hero?hero.after(sec):main.prepend(sec);el=sec.firstChild}const id=document.body.dataset.tool;if(el&&MOUNT[id]){MOUNT[id](el);installBar()}}
window.TPWeb={mount,_test:{FMT:typeof FMT!=='undefined'?FMT:null,parseText,parseAngle,num,guessRoles,buildDXF,buildKML,resolve,makeTx,CRS,dms,readXlsx,tfList,TF,epsgOf}};
document.addEventListener('DOMContentLoaded',()=>setTimeout(mount,0));
})();
/* keep the tool alive across language switches (tools.js re-renders the page) */
document.addEventListener('DOMContentLoaded',()=>{if(typeof setLanguage==='function'){const _sl=setLanguage;setLanguage=function(l,s=true){_sl(l,s);setTimeout(()=>window.TPWeb&&window.TPWeb.mount(),0)}}});
