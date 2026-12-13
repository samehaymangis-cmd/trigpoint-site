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
const EG='+ellps=helmert +towgs84=-78.9779,-50.7953,-1.4922,-1.6037,0.1536,5.3644,5.3374 +units=m +no_defs';/* = EPSG:1148 Egypt 1907 to WGS 84 (4), Molodensky-Badekas converted exactly to Bursa-Wolf (±1 mm) */
const CRS=[
 {g:'world',id:'wgs84',geo:true,ar:'WGS 84 — خطوط طول وعرض (GPS)',en:'WGS 84 — latitude / longitude (GPS)',p:'+proj=longlat +datum=WGS84 +no_defs',epsg:'4326'},
 {g:'world',id:'utm',zones:'all',ar:'WGS 84 / UTM',en:'WGS 84 / UTM',p:'+proj=utm +zone=Z +datum=WGS84 +units=m +no_defs',epsg:'326Z / 327Z',exact:true},
 {g:'eg',id:'eg-red',ar:'مصر 1907 / الحزام الأحمر',en:'Egypt 1907 / Red Belt',p:'+proj=tmerc +lat_0=30 +lon_0=31 +k=1 +x_0=615000 +y_0=810000 '+EG,epsg:'22992',acc:1.2},
 {g:'eg',id:'eg-purple',ar:'مصر 1907 / الحزام البنفسجي',en:'Egypt 1907 / Purple Belt',p:'+proj=tmerc +lat_0=30 +lon_0=27 +k=1 +x_0=700000 +y_0=200000 '+EG,epsg:'22993',acc:1.2},
 {g:'eg',id:'eg-xpurple',ar:'مصر 1907 / البنفسجي الممتد',en:'Egypt 1907 / Extended Purple Belt',p:'+proj=tmerc +lat_0=30 +lon_0=27 +k=1 +x_0=700000 +y_0=1200000 '+EG,epsg:'22994',acc:1.2},
 {g:'eg',id:'eg-blue',ar:'مصر 1907 / الحزام الأزرق',en:'Egypt 1907 / Blue Belt',p:'+proj=tmerc +lat_0=30 +lon_0=35 +k=1 +x_0=300000 +y_0=1100000 '+EG,epsg:'22991',acc:1.2},
 {g:'sa',id:'ksa17',zones:[36,37,38,39,40],ar:'KSA-GRF17 / UTM (النظام السعودي الحديث)',en:'KSA-GRF17 / UTM',p:'+proj=utm +zone=Z +ellps=GRS80 +towgs84=0,0,0,-0.008393,0.000749,-0.010276,0 +units=m +no_defs',epsg:'93Z',acc:1},
 {g:'sa',id:'ainabd',zones:[36,37,38,39,40],ar:'Ain el Abd / UTM',en:'Ain el Abd / UTM',p:'+proj=utm +zone=Z +ellps=intl +towgs84=-143,-236,7 +units=m +no_defs',epsg:'204Z',acc:18},
 {g:'sa',id:'aramco',ar:'Ain el Abd / Aramco Lambert',en:'Ain el Abd / Aramco Lambert',p:'+proj=lcc +lat_0=25.08951 +lon_0=48 +lat_1=17 +lat_2=33 +x_0=0 +y_0=0 +ellps=intl +towgs84=-143,-236,7 +units=m +no_defs',epsg:'2318',acc:18},
 {g:'ae',id:'nahr-ad',zones:[39,40],ar:'Nahrwan 1967 / UTM — أبوظبي',en:'Nahrwan 1967 / UTM — Abu Dhabi',p:'+proj=utm +zone=Z +a=6378249.145 +rf=293.465 +towgs84=-253.4392,-148.452,386.5267,0.15605,0.43,-0.1013,-0.0424 +units=m +no_defs',epsg:'270Z',acc:2},
 {g:'ae',id:'nahr-dxb',zones:[39,40],ar:'Nahrwan 1967 / UTM — دبي',en:'Nahrwan 1967 / UTM — Dubai',p:'+proj=utm +zone=Z +a=6378249.145 +rf=293.465 +towgs84=-250.7,-157.9,380.4 +units=m +no_defs',epsg:'270Z',acc:5},
 {g:'ae',id:'dltm',ar:'Dubai Local TM (DLTM)',en:'Dubai Local TM (DLTM)',p:'+proj=tmerc +lat_0=0 +lon_0=55.33333333333333 +k=1 +x_0=500000 +y_0=0 +datum=WGS84 +units=m +no_defs',epsg:'3997',exact:true},
 {g:'qa',id:'qnd95',ar:'QND95 / الشبكة الوطنية القطرية',en:'QND95 / Qatar National Grid',p:'+proj=tmerc +lat_0=24.45 +lon_0=51.21666666666667 +k=0.99999 +x_0=200000 +y_0=300000 +ellps=intl +towgs84=-119.425,-303.659,-11.0006,1.1643,0.174458,1.09626,3.65706 +units=m +no_defs',epsg:'2932',acc:1},
 {g:'kw',id:'ktm',ar:'KUDAMS / KTM',en:'KUDAMS / KTM',p:'+proj=tmerc +lat_0=0 +lon_0=48 +k=1 +x_0=500000 +y_0=0 +ellps=GRS80 +towgs84=226.702,-193.337,-35.371,-2.229,-4.391,9.238,0.9798 +units=m +no_defs',epsg:'31901',acc:1},
 {g:'bh',id:'bahrain',ar:'Ain el Abd / Bahrain Grid',en:'Ain el Abd / Bahrain Grid',p:'+proj=utm +zone=39 +ellps=intl +towgs84=-150,-250,-1 +units=m +no_defs',epsg:'20499',acc:44},
 {g:'om',id:'psd93',zones:[39,40],ar:'PSD93 / UTM',en:'PSD93 / UTM',p:'+proj=utm +zone=Z +a=6378249.145 +rf=293.465 +towgs84=-180.624,-225.516,173.919,-0.81,-1.898,8.336,16.7101 +units=m +no_defs',epsg:'34xx',acc:0.5},
 {g:'iq',id:'karbala',zones:[38,39],ar:'Karbala 1979 / UTM',en:'Karbala 1979 / UTM',p:'+proj=utm +zone=Z +a=6378249.145 +rf=293.465 +towgs84=70.995,-335.916,262.898 +units=m +no_defs',epsg:'3392/3393',acc:1},
 {g:'iq',id:'iraqzone',ar:'Nahrwan 1934 / Iraq zone',en:'Nahrwan 1934 / Iraq zone',p:'+proj=lcc +lat_1=32.5 +lat_0=32.5 +lon_0=45 +k_0=0.9987864078 +x_0=1500000 +y_0=1166200 +a=6378249.145 +rf=293.465 +towgs84=-242.2,-144.9,370.3 +units=m +no_defs',epsg:'3394',acc:30},
 {g:'jo',id:'jtm',ar:'ED50 / Jordan TM (JTM)',en:'ED50 / Jordan TM (JTM)',p:'+proj=tmerc +lat_0=0 +lon_0=37 +k=0.9998 +x_0=500000 +y_0=-3000000 +ellps=intl +towgs84=-112,-110.3,-140.2 +units=m +no_defs',epsg:'3066',acc:2.5},
 {g:'custom',id:'custom',ar:'نظام آخر (EPSG / proj4)',en:'Other (EPSG / proj4)'}
];
const GROUPS={world:['عالمي','Worldwide'],eg:['مصر','Egypt'],sa:['السعودية','Saudi Arabia'],ae:['الإمارات','UAE'],qa:['قطر','Qatar'],kw:['الكويت','Kuwait'],bh:['البحرين','Bahrain'],om:['عُمان','Oman'],iq:['العراق','Iraq'],jo:['الأردن','Jordan'],custom:['مخصص','Custom']};
const crsById=id=>CRS.find(c=>c.id===id);
function crsOptions(sel){return Object.keys(GROUPS).map(g=>`<optgroup label="${GROUPS[g][LANG()==='ar'?0:1]}">${CRS.filter(c=>c.g===g).map(c=>`<option value="${c.id}"${c.id===sel?' selected':''}>${esc(c[LANG()]||c.en)}</option>`).join('')}</optgroup>`).join('')}
function zoneOptions(c,z){const zs=c.zones==='all'?Array.from({length:60},(_,i)=>i+1):c.zones;return zs.map(n=>`<option value="${n}"${n==z?' selected':''}>${n}</option>`).join('')}
/* side = {id, zone, south, tow, custom} → {proj, geo, acc, exact, label} */
function resolve(side){const c=crsById(side.id);if(!c)return null;
 if(c.id==='custom'){if(!side.customProj)return null;const geo=/\+proj=longlat|GEOGCS\[|GEOGCRS\[/i.test(side.customProj)&&!/PROJCS|PROJCRS/i.test(side.customProj);return {proj:side.customProj,geo,label:side.customLabel||'custom'}}
 let p=c.p;if(c.zones){const z=side.zone||(c.zones==='all'?36:c.zones[0]);p=p.replace('Z',z);if(c.zones==='all'&&side.south)p+=' +south'}
 if(side.tow&&/^\s*-?[\d.]+(\s*,\s*-?[\d.e-]+){2}(\s*,\s*-?[\d.e-]+){0,4}\s*$/.test(side.tow)&&!c.exact&&!c.geo){p=p.replace(/\+towgs84=\S+/,'')+' +towgs84='+side.tow.replace(/\s/g,'')}
 return {proj:p,geo:!!c.geo,acc:side.tow?null:c.acc,exact:!!c.exact||!!c.geo,label:(c[LANG()]||c.en)+(c.zones?' '+(side.zone||'')+(c.zones==='all'?(side.south?'S':'N'):'N'):'')}}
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
 <small class="wt-epsg" dir="ltr">${c&&c.epsg?'EPSG '+c.epsg.replace('Z',st.zone||''):''}</small></div>`}
function accNote(A,B){if(!A||!B)return '';const acc=[A,B].filter(x=>x.acc).map(x=>x.acc);if(!acc.length)return `<p class="wt-acc ok">✓ ${t('accOk')}</p>`;return `<p class="wt-acc">⚠ ${t('acc')(Math.max(...acc))}</p>`}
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

/* ================= TOOL 1: coordinate converter ================= */
const CV={mode:'single',from:{id:'wgs84',zone:36},to:{id:'eg-red',zone:36},a:'30.044420',b:'31.235712',imp:{rows:null,roles:[]},res:null,showAdv:false};
function convertSingle(){const tx=makeTx(CV.from,CV.to);if(!tx)return null;const A=tx.A;const a=A.geo?parseAngle(CV.b):num(CV.a),b=A.geo?parseAngle(CV.a):num(CV.b);if(!Number.isFinite(a)||!Number.isFinite(b))return {tx,err:true};
 try{const [x,y]=tx.fwd(a,b);let wgs=null;try{wgs=proj4(A.proj,'+proj=longlat +datum=WGS84 +no_defs',[a,b])}catch{}return {tx,x,y,wgs}}catch{return {tx,err:true}}}
function renderConvert(root){const A=resolve(CV.from),B=resolve(CV.to);const geoIn=A?A.geo:true,geoOut=B?B.geo:false;CV.imp.geo=geoIn;
 let body='';
 if(CV.mode==='single'){const r=convertSingle();
  const out=r&&!r.err?(geoOut?[[t('lat'),fx(r.y,8),dms(r.y,true)],[t('lon'),fx(r.x,8),dms(r.x,false)]]:[[t('east'),fx(r.x,3)],[t('northing'),fx(r.y,3)]]):null;
  const z=r&&r.wgs?utmZone(r.wgs[0]):null;
  body=`<div class="wt-single"><div class="wt-inputs"><label>${geoIn?t('lat'):t('east')}<input data-k="a" dir="ltr" inputmode="decimal" value="${esc(CV.a)}" placeholder="${geoIn?esc(t('latHint')):'615000.000'}"></label><label>${geoIn?t('lon'):t('northing')}<input data-k="b" dir="ltr" inputmode="decimal" value="${esc(CV.b)}"></label></div>
  <div class="wt-result"><span class="section-kicker">${t('result')} · ${esc(B?B.label:'')}</span>${out?`<div class="wt-out">${out.map(([k,v,d])=>`<div><small>${k}</small><b dir="ltr">${v}</b>${d?`<small dir="ltr">${d}</small>`:''}</div>`).join('')}</div>
   <div class="wt-out-acts"><button type="button" class="button button-dark button-small" data-act="copy" data-v="${out.map(o=>o[1]).join('\t')}">${t('copy')}</button>${r.wgs?`<a class="text-link" target="_blank" rel="noopener" href="https://www.google.com/maps?q=${r.wgs[1].toFixed(7)},${r.wgs[0].toFixed(7)}">${t('map')} ↗</a>`:''}${z&&(crsById(CV.to.id)?.zones||crsById(CV.from.id)?.zones)?`<small class="wt-sug">${t('zoneSug')(z+(r.wgs[1]<0?'S':'N'))}</small>`:''}</div>`:'<p class="wt-muted">—</p>'}</div></div>`}
 else{const st=CV.imp;body=importerHTML(st,geoIn,['skip','id','x','y','z','keep','code'])+(st.rows?`<div class="wt-run"><button type="button" class="button button-dark" data-act="run">${t('convert')} →</button></div>`:'')+(CV.res?resultBlock():'')}
 root.innerHTML=`<div class="wt-card"><div class="wt-tabs" role="tablist"><button type="button" data-mode="single" class="${CV.mode==='single'?'on':''}">${t('single')}</button><button type="button" data-mode="batch" class="${CV.mode==='batch'?'on':''}">${t('batch')}</button></div>
 <div class="wt-crs">${crsPicker('from','from',CV.from)}<button type="button" class="wt-swap" data-act="swap" title="${t('swap')}" aria-label="${t('swap')}">⇄</button>${crsPicker('to','to',CV.to)}</div>
 <details class="wt-adv"${CV.showAdv?' open':''}><summary>${t('adv')}</summary><p class="wt-muted">${t('advTowHint')}</p><div class="wt-inputs"><label>${t('advTow')} — ${t('from')}<input data-k="towfrom" dir="ltr" value="${esc(CV.from.tow||'')}" placeholder="-130,110,-13"></label><label>${t('advTow')} — ${t('to')}<input data-k="towto" dir="ltr" value="${esc(CV.to.tow||'')}" placeholder="-130,110,-13"></label></div></details>
 ${body}${accNote(A,B)}<p class="wt-privacy">${t('privacy')}</p></div>`;
 bindConvert(root)}
function resultBlock(){const R=CV.res;const B=resolve(CV.to);const geoOut=B&&B.geo;const rows=R.pts.slice(0,8);
 return `<div class="wt-res"><div class="wt-stats"><b>${R.pts.length}</b> ${t('points')}${R.skipped?` · ${R.skipped} ${t('skipped')}`:''}</div>
 <div class="wt-table-wrap"><table class="wt-table"><thead><tr><th>${t('id')}</th><th dir="ltr">X in</th><th dir="ltr">Y in</th><th>${geoOut?t('lon'):t('east')}</th><th>${geoOut?t('lat'):t('northing')}</th></tr></thead><tbody>${rows.map(p=>`<tr><td>${esc(p.id)}</td><td dir="ltr">${p.x}</td><td dir="ltr">${p.y}</td><td dir="ltr">${geoOut?fx(p.ox,8):fx(p.ox,3)}</td><td dir="ltr">${geoOut?fx(p.oy,8):fx(p.oy,3)}</td></tr>`).join('')}</tbody></table></div>
 ${previewSVG(R.pts.map(p=>({...p,px:p.ox,py:p.oy})),true)}
 <div class="wt-dl"><button type="button" class="button button-dark" data-act="csv">${t('dlCsv')}</button><button type="button" class="button button-light" data-act="dxf">${t('dlDxf')}</button>${R.pts[0]&&R.pts[0].lat!==undefined?`<button type="button" class="button button-light" data-act="kml">${t('dlKml')}</button>`:''}</div></div>`}
function runBatch(){const st=CV.imp;const A=resolve(CV.from);const {out,skipped}=collect(st,A.geo);const tx=makeTx(CV.from,CV.to);if(!tx)return;
 const toW=proj4(A.proj,'+proj=longlat +datum=WGS84 +no_defs');const pts=[];out.forEach(p=>{try{const [ox,oy]=tx.fwd(p.x,p.y);if(!Number.isFinite(ox))throw 0;const w=toW.forward([p.x,p.y]);pts.push({...p,ox,oy,lon:w[0],lat:w[1]})}catch{}});
 CV.res={pts,skipped:skipped+(out.length-pts.length)}}
function exportBatch(kind){const R=CV.res;if(!R||!R.pts.length)return;const B=resolve(CV.to),A=resolve(CV.from);const st=CV.imp;const base=(st.fileName||'trigpoint-points')+'-converted';const hdrKeep=st.roles.map((r,i)=>r==='keep'?(st.header?st.rows[0][i]:'col'+(i+1)):null).filter(x=>x!==null);
 if(kind==='csv'){const head=['ID','X_in','Y_in',B.geo?'Lon':'X_out',B.geo?'Lat':'Y_out','Z','Code'].concat(B.geo?['Lat_DMS','Lon_DMS']:[]).concat(hdrKeep);
  const lines=[head.join(',')].concat(R.pts.map(p=>[p.id,p.x,p.y,B.geo?fx(p.ox,8):fx(p.ox,3),B.geo?fx(p.oy,8):fx(p.oy,3),Number.isFinite(p.z)?p.z:'',p.code].concat(B.geo?[dms(p.oy,true),dms(p.ox,false)]:[]).concat(p.keep).map(csvCell).join(',')));
  download(base+'.csv','\uFEFF'+lines.join('\r\n'),'text/csv;charset=utf-8')}
 if(kind==='dxf'){if(B.geo)return;download(base+'.dxf',buildDXF(R.pts.map(p=>({...p,x:p.ox,y:p.oy})),{h:1,lblId:true,lblZ:true,lblCode:true,byCode:true,pt3d:true,join:'none',dec:2}),'application/dxf')}
 if(kind==='kml')download(base+'.kml',buildKML(R.pts,base,'none'),'application/vnd.google-earth.kml+xml');
 count('dl:tool:geoconvert')}
function bindConvert(root){const re=()=>renderConvert(root);
 root.querySelectorAll('[data-mode]').forEach(b=>b.onclick=()=>{CV.mode=b.dataset.mode;re()});
 root.querySelectorAll('.wt-crs-side').forEach(sd=>{const st=CV[sd.dataset.side];sd.querySelectorAll('select[data-k]').forEach(s=>s.onchange=()=>{const k=s.dataset.k;const was=resolve(st)?.geo;if(k==='id'){st.id=s.value;const c=crsById(st.id);if(c.zones&&c.zones!=='all'&&!c.zones.includes(+st.zone))st.zone=c.zones[0]}else if(k==='south')st.south=!!s.value;else st[k]=s.value;
   if(sd.dataset.side==='from'&&resolve(st)?.geo!==was){if(CV.imp.rows){CV.imp.geo=resolve(st)?.geo;CV.imp.roles=guessRoles(CV.imp.rows,CV.imp.header,CV.imp.geo)}}CV.res=null;re()});
  const ci=sd.querySelector('[data-k="customIn"]');if(ci)ci.oninput=()=>st.customIn=ci.value;
  const lb=sd.querySelector('[data-act="loadcustom"]');if(lb)lb.onclick=async()=>{await loadCustom(st);CV.res=null;re()}});
 root.querySelector('[data-act="swap"]').onclick=()=>{const r=CV.mode==='single'?convertSingle():null;const f=CV.from;CV.from=CV.to;CV.to=f;if(r&&!r.err){const g=resolve(CV.from).geo;CV.a=g?fx(r.y,8):fx(r.x,3);CV.b=g?fx(r.x,8):fx(r.y,3)}CV.res=null;if(CV.imp.rows){CV.imp.geo=resolve(CV.from)?.geo;CV.imp.roles=guessRoles(CV.imp.rows,CV.imp.header,CV.imp.geo)}re()};
 root.querySelector('.wt-adv').ontoggle=e=>CV.showAdv=e.target.open;
 ['towfrom','towto'].forEach(k=>{const i=root.querySelector(`[data-k="${k}"]`);i.onchange=()=>{CV[k==='towfrom'?'from':'to'].tow=i.value.trim();CV.res=null;re()}});
 ['a','b'].forEach(k=>{const i=root.querySelector(`[data-k="${k}"]`);if(i)i.oninput=()=>{CV[k]=i.value;clearTimeout(i._t);i._t=setTimeout(()=>{const pos=i.selectionStart;re();const n=root.querySelector(`[data-k="${k}"]`);n.focus();try{n.setSelectionRange(pos,pos)}catch{}},250)}});
 root.querySelector('[data-act="copy"]')?.addEventListener('click',e=>{navigator.clipboard?.writeText(e.currentTarget.dataset.v);e.currentTarget.textContent=t('copied')});
 if(CV.mode==='batch'){bindImporter(root,CV.imp,(keepFocus)=>{CV.res=null;re();if(keepFocus){const ta=root.querySelector('[data-k="paste"]');ta?.focus();ta&&(ta.selectionStart=ta.selectionEnd=ta.value.length)}});
  root.querySelector('[data-act="sample"]')?.addEventListener('click',()=>{const geo=resolve(CV.from).geo;CV.imp.paste=geo?'Point\tLat\tLon\tZ\nP1\t30.04442\t31.23571\t21.5\nP2\t29.97923\t31.13420\t60.2\nP3\t31.20009\t29.91874\t5.1':'Point\tEasting\tNorthing\tZ\n1\t330725.42\t3324574.18\t21.50\n2\t320839.12\t3317601.77\t60.20\n3\t204163.85\t3455291.60\t5.10';CV.imp.rows=parseText(CV.imp.paste);CV.imp.sheets=null;afterRows(CV.imp);CV.res=null;re()});
  root.querySelector('[data-act="run"]')?.addEventListener('click',()=>{const r=CV.imp.roles;if(!r.includes('x')||!r.includes('y')){CV.imp.err=t('noXY');re();return}CV.imp.err='';runBatch();re();root.querySelector('.wt-res')?.scrollIntoView({behavior:'smooth',block:'start'})});
  ['csv','dxf','kml'].forEach(k=>root.querySelector(`[data-act="${k}"]`)?.addEventListener('click',()=>exportBatch(k)))}}

/* ================= TOOL 2: Excel → AutoCAD ================= */
const XC={imp:{rows:null,roles:[]},o:{h:1,dec:2,lblId:true,lblZ:true,lblCode:true,byCode:true,pt3d:true,join:'none'},cvt:false,from:{id:'eg-red',zone:36},to:{id:'utm',zone:36},res:null};
function xcPoints(){const st=XC.imp;const geo=XC.cvt?!!resolve(XC.from)?.geo:false;st.geo=geo;const {out,skipped}=collect(st,geo);let pts=out,lost=0;
 if(XC.cvt){const tx=makeTx(XC.from,XC.to);if(tx){if(tx.B.geo)return {pts:[],skipped,geoOut:true};const toW=proj4(tx.A.proj,'+proj=longlat +datum=WGS84 +no_defs');pts=[];out.forEach(p=>{try{const [x,y]=tx.fwd(p.x,p.y);const w=toW.forward([p.x,p.y]);if(!Number.isFinite(x))throw 0;pts.push({...p,x,y,lon:w[0],lat:w[1]})}catch{lost++}})}}
 return {pts,skipped:skipped+lost}}
function renderXC(root){const st=XC.imp;const geoIn=XC.cvt?!!resolve(XC.from)?.geo:false;st.geo=geoIn;const o=XC.o;let R=null;if(st.rows&&st.roles.includes('x')&&st.roles.includes('y'))R=xcPoints();XC.res=R;
 const chk=(k,l)=>`<label class="wt-chk"><input type="checkbox" data-o="${k}"${o[k]?' checked':''}> ${l}</label>`;
 root.innerHTML=`<div class="wt-card">${importerHTML(st,geoIn,['skip','id','x','y','z','code'])}
 <div class="wt-opts"><div><span class="section-kicker">${t('labels')}</span><div class="wt-chks">${chk('lblId',t('lblId'))}${chk('lblZ',t('lblZ'))}${chk('lblCode',t('lblCode'))}</div></div>
 <div><span class="section-kicker">${t('opt')}</span><div class="wt-chks">${chk('byCode',t('byCode'))}${chk('pt3d',t('pt3d'))}</div>
 <div class="wt-inputs wt-3"><label>${t('h')}<input type="number" min="0.01" step="0.1" data-o="h" value="${o.h}"></label><label>${t('dec')}<input type="number" min="0" max="4" step="1" data-o="dec" value="${o.dec}"></label><label>${t('join')}<select data-o="join"><option value="none">${t('joinNone')}</option><option value="all"${o.join==='all'?' selected':''}>${t('joinAll')}</option><option value="code"${o.join==='code'?' selected':''}>${t('joinCode')}</option></select></label></div></div></div>
 <details class="wt-adv"${XC.cvt?' open':''}><summary>${t('cvt')}</summary><label class="wt-chk"><input type="checkbox" data-k="cvt"${XC.cvt?' checked':''}> ${t('cvtOn')}</label>${XC.cvt?`<div class="wt-crs">${crsPicker('from','from',XC.from)}<span class="wt-arrow">→</span>${crsPicker('to','to',XC.to)}</div>${accNote(resolve(XC.from),resolve(XC.to))}`:''}</details>
 ${R?`<div class="wt-res"><div class="wt-stats"><b>${R.pts.length}</b> ${t('points')}${R.skipped?` · ${R.skipped} ${t('skipped')}`:''}</div>${previewSVG(R.pts.map(p=>({...p,px:p.x,py:p.y})),o.lblId)}
 <div class="wt-dl"><button type="button" class="button button-dark" data-act="dxf"${R.pts.length?'':' disabled'}>${t('dlDxf')}</button><button type="button" class="button button-light" data-act="kml"${R.pts.length&&XC.cvt?'':' disabled'} title="${esc(XC.cvt?'':t('kmlNeed'))}">${t('dlKml')}</button><button type="button" class="button button-light" data-act="csv"${R.pts.length?'':' disabled'}>${t('dlCsv')}</button></div>${XC.cvt?'':`<small class="wt-muted">${t('kmlNeed')}</small>`}
 <div class="wt-tip"><b>${t('tipH')}</b><p>${t('tip')}</p></div></div>`:''}
 <p class="wt-privacy">${t('privacy')}</p></div>`;
 bindXC(root)}
function bindXC(root){const re=()=>renderXC(root);
 bindImporter(root,XC.imp,(keepFocus)=>{re();if(keepFocus){const ta=root.querySelector('[data-k="paste"]');ta?.focus();ta&&(ta.selectionStart=ta.selectionEnd=ta.value.length)}});
 root.querySelector('[data-act="sample"]')?.addEventListener('click',()=>{XC.imp.paste='PT\tE\tN\tZ\tCODE\n1\t615000.00\t810000.00\t20.15\tBM\n2\t615012.40\t810003.10\t20.32\tEP\n3\t615024.85\t810006.05\t20.41\tEP\n4\t615037.10\t810009.20\t20.47\tEP\n5\t615010.20\t809985.60\t19.88\tTREE\n6\t615030.75\t809990.30\t19.95\tTREE\n7\t615000.50\t809970.00\t19.70\tWALL\n8\t615040.00\t809970.40\t19.82\tWALL';XC.imp.rows=parseText(XC.imp.paste);XC.imp.sheets=null;afterRows(XC.imp);re()});
 root.querySelectorAll('[data-o]').forEach(i=>i.onchange=()=>{const k=i.dataset.o;XC.o[k]=i.type==='checkbox'?i.checked:(k==='join'?i.value:Math.max(+i.value||0,k==='h'?0.01:0));re()});
 root.querySelector('[data-k="cvt"]')?.addEventListener('change',e=>{XC.cvt=e.target.checked;if(XC.imp.rows){XC.imp.geo=XC.cvt&&resolve(XC.from)?.geo;XC.imp.roles=guessRoles(XC.imp.rows,XC.imp.header,XC.imp.geo)}re()});
 root.querySelectorAll('.wt-crs-side').forEach(sd=>{const st=XC[sd.dataset.side];sd.querySelectorAll('select[data-k]').forEach(s=>s.onchange=()=>{const k=s.dataset.k;if(k==='id'){st.id=s.value;const c=crsById(st.id);if(c.zones&&c.zones!=='all'&&!c.zones.includes(+st.zone))st.zone=c.zones[0]}else if(k==='south')st.south=!!s.value;else st[k]=s.value;
  if(sd.dataset.side==='from'&&XC.imp.rows){XC.imp.geo=!!resolve(XC.from)?.geo;XC.imp.roles=guessRoles(XC.imp.rows,XC.imp.header,XC.imp.geo)}re()});
  const ci=sd.querySelector('[data-k="customIn"]');if(ci)ci.oninput=()=>st.customIn=ci.value;const lb=sd.querySelector('[data-act="loadcustom"]');if(lb)lb.onclick=async()=>{await loadCustom(st);re()}});
 const base=()=>(XC.imp.fileName||'trigpoint-points');
 root.querySelector('[data-act="dxf"]')?.addEventListener('click',()=>{const R=XC.res;if(!R||!R.pts.length)return;download(base()+'.dxf',buildDXF(R.pts,XC.o),'application/dxf');count('dl:tool:xyz2cad')});
 root.querySelector('[data-act="kml"]')?.addEventListener('click',()=>{const R=XC.res;if(!R||!R.pts.length||!XC.cvt)return;download(base()+'.kml',buildKML(R.pts,base(),XC.o.join),'application/vnd.google-earth.kml+xml');count('dl:tool:xyz2cad')});
 root.querySelector('[data-act="csv"]')?.addEventListener('click',()=>{const R=XC.res;if(!R||!R.pts.length)return;download(base()+'-clean.csv','\uFEFF'+['ID,X,Y,Z,Code'].concat(R.pts.map(p=>[p.id,fx(p.x,3),fx(p.y,3),Number.isFinite(p.z)?p.z:'',p.code].map(csvCell).join(','))).join('\r\n'),'text/csv;charset=utf-8');count('dl:tool:xyz2cad')})}

/* ================= mount ================= */
const MOUNT={geoconvert:renderConvert,xyz2cad:renderXC};
function mount(){let el=document.getElementById('webtool');const main=document.getElementById('tool-content');if(!el&&main){const sec=document.createElement('section');sec.className='shell webtool-wrap';sec.innerHTML='<div id="webtool"></div>';const hero=main.querySelector('.tool-hero');hero?hero.after(sec):main.prepend(sec);el=sec.firstChild}const id=document.body.dataset.tool;if(el&&MOUNT[id])MOUNT[id](el)}
window.TPWeb={mount,_test:{parseText,parseAngle,num,guessRoles,buildDXF,buildKML,resolve,makeTx,CRS,dms,readXlsx}};
document.addEventListener('DOMContentLoaded',()=>setTimeout(mount,0));
})();
/* keep the tool alive across language switches (tools.js re-renders the page) */
document.addEventListener('DOMContentLoaded',()=>{if(typeof setLanguage==='function'){const _sl=setLanguage;setLanguage=function(l,s=true){_sl(l,s);setTimeout(()=>window.TPWeb&&window.TPWeb.mount(),0)}}});
