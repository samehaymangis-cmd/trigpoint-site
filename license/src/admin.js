/* The private admin page (/admin). It holds no data or secrets: it asks for the admin token,
   keeps it for this browser tab only, and calls /admin/api/*. Arabic first, English labels beside. */
export function adminPage() {
  return `<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Trigpoint — التراخيص</title>
<style>
body{font-family:system-ui,sans-serif;margin:0;background:#f6f7f8;color:#111}main{max-width:900px;margin:auto;padding:16px}
h1{font-size:20px}section{background:#fff;border:1px solid #ddd;border-radius:10px;padding:14px;margin:12px 0}
input,select,button{font:inherit;padding:8px 10px;border:1px solid #bbb;border-radius:8px}button{background:#0b6e7f;color:#fff;border:0;cursor:pointer}
button.alt{background:#555}button.danger{background:#a22}label{display:block;margin:6px 0}
pre{white-space:pre-wrap;direction:ltr;text-align:left;background:#f0f0f0;padding:10px;border-radius:8px;font-size:13px}
table{border-collapse:collapse;width:100%;font-size:13px;direction:ltr}td,th{border-bottom:1px solid #eee;padding:4px;text-align:left}
.code{font-family:monospace;font-size:16px;background:#e9f7ef;padding:6px 10px;border-radius:6px;display:inline-block;direction:ltr}
</style></head><body><main>
<h1>تراخيص Trigpoint Studio</h1>
<section id="login"><label>كلمة الإدارة (Admin token) <input id="tok" type="password" autocomplete="off" style="width:100%"></label>
<button id="save">دخول</button></section>
<section><h2>بيع يدوي (واتساب أو تحويل)</h2>
<label>التطبيق <select id="app"><option value="baseline-pmp">Baseline PMP</option><option value="waypoint107">Waypoint 107</option><option value="benchmarkgisp">Benchmark GISP</option></select></label>
<label>اسم المشتري (يظهر جوه التطبيق) <input id="buyer"></label>
<label>إيميل المشتري <input id="email" type="email"></label>
<label>ملاحظة (رقم التحويل مثلاً) <input id="note"></label>
<button id="issue">اطلع كود شراء</button> <div id="issued"></div></section>
<section><h2>بحث</h2><input id="q" placeholder="كود، إيميل، أو رقم ترخيص L..." style="width:60%"> <button id="find">بحث</button>
<div id="res"></div></section>
<section><h2>إحصائيات</h2><button class="alt" id="stats">اعرض</button><pre id="st"></pre></section>
</main><script>
const $=id=>document.getElementById(id);
let T=sessionStorage.getItem('tp-admin')||'';$('tok').value=T;
$('save').onclick=()=>{T=$('tok').value.trim();sessionStorage.setItem('tp-admin',T);alert('تمام')};
async function call(path,body){const r=await fetch('/admin/api/'+path,{method:body?'POST':'GET',headers:{'Authorization':'Bearer '+T,'Content-Type':'application/json'},body:body?JSON.stringify(body):undefined});
 const j=await r.json().catch(()=>({error:'bad response'}));if(!r.ok)throw new Error(j.error||r.status);return j}
const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
$('issue').onclick=async()=>{try{const j=await call('issue',{app:$('app').value,buyer:$('buyer').value,email:$('email').value,note:$('note').value});
 $('issued').innerHTML='الكود: <span class="code">'+esc(j.code)+'</span> ('+esc(j.app)+')'}catch(e){alert(e.message)}};
async function find(){try{const j=await call('find?q='+encodeURIComponent($('q').value.trim()));
 let h='';for(const l of j.licenses){h+='<section><b>'+esc(l.app)+'</b> · '+esc(l.lic)+' · '+esc(l.source)+' · <b>'+esc(l.status)+'</b><br><span class="code">'+esc(l.code)+'</span><br>'+esc(l.buyer)+' '+esc(l.email)+' · '+esc(l.created)+'<br><small>'+esc(l.note)+'</small>';
  h+='<table><tr><th>device</th><th>plat</th><th>ver</th><th>activated</th><th>last seen</th><th>removed</th></tr>';
  for(const d of l.devices)h+='<tr><td>'+esc(d.device)+'</td><td>'+esc(d.plat)+'</td><td>'+esc(d.ver)+'</td><td>'+esc(d.activated)+'</td><td>'+esc(d.last_seen)+'</td><td>'+esc(d.removed?d.removed+' ('+d.removed_by+')':'')+'</td></tr>';
  h+='</table><button class="alt" data-free="'+esc(l.lic)+'" data-plat="android">فضّي خانة الأندرويد</button> <button class="alt" data-free="'+esc(l.lic)+'" data-plat="win">فضّي خانة الويندوز</button> ';
  h+=l.status==='active'?'<button class="danger" data-rev="'+esc(l.lic)+'">إيقاف الترخيص</button>':'<button data-res="'+esc(l.lic)+'">إرجاع الترخيص</button>';h+='</section>'}
 if(j.orders&&j.orders.length)h+='<pre>'+esc(JSON.stringify(j.orders,null,1))+'</pre>';
 $('res').innerHTML=h||'مفيش نتايج'}catch(e){alert(e.message)}}
$('find').onclick=find;
$('res').onclick=async e=>{const b=e.target;try{
 if(b.dataset.free){if(!confirm('تفضية الخانة؟ (مش بتتحسب نقل على العميل)'))return;const j=await call('free',{lic:b.dataset.free,plat:b.dataset.plat});alert('اتفضّى: '+j.freed);find()}
 if(b.dataset.rev){const reason=prompt('سبب الإيقاف؟');if(reason===null)return;await call('revoke',{lic:b.dataset.rev,reason});find()}
 if(b.dataset.res){await call('restore',{lic:b.dataset.res});find()}}catch(err){alert(err.message)}};
$('stats').onclick=async()=>{try{$('st').textContent=JSON.stringify(await call('stats'),null,1)}catch(e){alert(e.message)}};
</script></body></html>`;
}
