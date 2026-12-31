import pathlib,re
p=pathlib.Path('public/index.html');s=p.read_text(encoding='utf-8')
s=s.replace('data-a="autobk">🕐 نسخة تلقائية الآن','data-a="autobk">🕐 النسخ التلقائية')
js=r'''
<script>
/* النسخ التلقائية - آخر 10 */
(function(){
const ABK=KEY+'_autos';
const getA=()=>{try{return JSON.parse(localStorage.getItem(ABK)||'[]')}catch(e){return[]}};
const setA=a=>{a=a.slice(0,10);while(a.length){try{localStorage.setItem(ABK,JSON.stringify(a));return}catch(e){a=a.slice(0,Math.max(1,a.length-2));if(a.length===1){try{localStorage.setItem(ABK,JSON.stringify(a))}catch(_){}return}}}};
function snap(reason,force){try{const data=JSON.stringify(db);const a=getA();if(a[0]&&a[0].data===data)return false;if(!force&&a[0]&&Date.now()-a[0].at<12*3600e3)return false;a.unshift({at:Date.now(),reason:reason||'تلقائية',data});setA(a);draw();return true}catch(e){return false}}
const ago=t=>{const d=Math.floor((Date.now()-t)/864e5);return d<=0?'الآن':d===1?'قبل يوم':'قبل '+d+' يوم'};
const cnt=d=>{const c=(d.accounts||[]).filter(x=>x.type==='customer').length,su=(d.accounts||[]).filter(x=>x.type==='supplier').length;return c+' زبون · '+su+' مورد · '+((d.inv||[]).length)+' فاتورة · '+((d.tx||[]).length)+' حركة'};
function listHTML(){const a=getA();return '<h3 style="text-align:center;margin:4px 0 10px">🕐 النسخ التلقائية (آخر 10)</h3>'+(a.length?a.map((x,i)=>{let d={};try{d=JSON.parse(x.data)}catch(e){}
 return '<div style="display:flex;align-items:center;gap:12px;padding:14px 4px;border-bottom:1px dashed var(--line);'+(x.restored?'background:#e9f9ef;border:1.5px solid #22c55e;border-radius:16px;padding:14px 10px':'')+'"><div class="grow"><b dir="ltr" style="font-size:17px">'+new Date(x.at).toLocaleString('en-GB')+'</b><div>'+ago(x.at)+' · '+(x.reason||'تلقائية')+'</div>'+(x.restored?'<div style="display:inline-block;background:#16a34a;color:#fff;border-radius:99px;padding:2px 12px;font-weight:700;margin:3px 0">✅ تم الاسترجاع منها</div>':'')+'<div class="mu">'+cnt(d)+'</div></div><button data-abk="'+i+'" style="background:'+(x.restored?'#16a34a':'#f59e0b')+';color:#fff;border:0;border-radius:16px;padding:18px;font-weight:800;font-size:16px;cursor:pointer;flex:none">تحديث منها</button></div>'}).join(''):'<div class="mu" style="text-align:center">ما في نسخ تلقائية بعد</div>')
 +'<p class="mu" style="line-height:1.9;margin:14px 0">تؤخذ لقطة تلقائية بعد كل حفظ أو تعديل أو حذف (بعد ثوانٍ قليلة) وعند تسجيل الخروج، وتُحفظ داخل الجهاز. للاحتفاظ بنسخة خارج الجهاز استخدم «تحميل نسخة احتياطية».</p>'
 +'<button data-abknew="1" style="width:100%;background:#0a7a68;color:#fff;border:0;border-radius:14px;padding:14px;font-weight:800;font-size:16px;cursor:pointer;margin-bottom:8px">🕐 أخذ نسخة الآن</button>'
 +'<button data-abkclose="1" style="width:100%;background:#eef2f7;color:#111;border:0;border-radius:14px;padding:14px;font-weight:800;font-size:16px;cursor:pointer">إغلاق</button>'}
function draw(){const el=document.getElementById('autoBk');const a=getA();
 if(el){const sig='s'+a.length+'_'+(a[0]?a[0].at:0);if(el.dataset.sig!==sig){el.dataset.sig=sig;el.innerHTML=a.length?'<div class="mu" style="margin-top:8px">✅ النسخ التلقائي يعمل — آخر نسخة: '+new Date(a[0].at).toLocaleString('en-GB')+'</div>':''}}
 const m=document.getElementById('abkModal');if(m&&m.style.display!=='none'){const sig=a.length+'_'+(a[0]?a[0].at:0)+'_'+a.map(x=>x.restored||0).join(',');if(m.dataset.sig!==sig){m.dataset.sig=sig;m.firstElementChild.innerHTML=listHTML()}}}
function openModal(){let m=document.getElementById('abkModal');
 if(!m){m=document.createElement('div');m.id='abkModal';m.style.cssText='position:fixed;inset:0;background:rgba(0,0,0,.45);z-index:9999;display:flex;align-items:flex-end;justify-content:center';
  m.innerHTML='<div style="background:#fff;color:#111;width:100%;max-width:560px;max-height:88vh;overflow:auto;border-radius:26px 26px 0 0;padding:20px 18px 26px;direction:rtl"></div>';
  m.addEventListener('click',e=>{if(e.target===m)m.style.display='none'});document.body.appendChild(m)}
 m.dataset.sig='';m.style.display='flex';draw()}
new MutationObserver(draw).observe(document.body,{childList:true,subtree:true});
document.addEventListener('click',async e=>{
 const b=e.target.closest('[data-abk],[data-abknew],[data-abkclose],[data-a="autobk"],[data-a="drivebk"]');if(!b)return;
 if(b.dataset.abkclose){document.getElementById('abkModal').style.display='none';return}
 if(b.dataset.a==='autobk'){openModal();return}
 if(b.dataset.abknew){toast(snap('يدوية',true)?'تم حفظ نسخة تلقائية ✅':'النسخة موجودة أصلاً بدون تغيير');draw();return}
 if(b.dataset.a==='drivebk'){const x=JSON.parse(JSON.stringify(db));if(x.set){delete x.set.pinHash;delete x.set.cred}(x.users||[]).forEach(u=>delete u.pinHash);db.set.lastBackup=Date.now();save();
  const f=new File([JSON.stringify(x)],'daftar-backup-'+today()+'.json',{type:'application/json'});
  if(navigator.canShare&&navigator.canShare({files:[f]})){try{await navigator.share({files:[f],title:'نسخة دفتر الديون الاحتياطية'});return}catch(err){if(err&&err.name==='AbortError')return}}
  download(f.name,JSON.stringify(x),'application/json');smartAlert('نزلت النسخة على جهازك. ارفعها من تطبيق Google Drive أو من المتصفح.');return}
 const a=getA(),x=a[+b.dataset.abk];if(!x)return;
 if(!(await smartConfirm('ستُستبدل البيانات الحالية بهذه النسخة. متابعة؟')))return;
 snap('قبل الاسترجاع',true);let d;try{d=JSON.parse(x.data)}catch(err){}
 if(!valid(d))return smartAlert('نسخة غير صالحة');
 const a2=getA();a2.forEach(y=>y.restored=0);const m=a2.find(y=>y.at===x.at);if(m)m.restored=Date.now();setA(a2);
 db=d;save();cur=null;render();draw();toast('تم الاسترجاع ✅')});
document.addEventListener('change',e=>{if(e.target.id==='imp'&&e.target.files[0])snap('قبل الاستعادة من ملف',true)},true);
const _sv=save;save=function(){_sv();setTimeout(()=>snap('تلقائية'),1500)};
setTimeout(()=>{snap('تلقائية');draw()},1200);
})();
</script>
'''
s2=re.sub(r'<script>\n/\* النسخ التلقائية - آخر 10 \*/.*?</script>',lambda m:js.strip(),s,count=1,flags=re.S)
assert s2!=s
p.write_text(s2,encoding='utf-8');print('ok')
