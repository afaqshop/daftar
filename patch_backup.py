import pathlib
p=pathlib.Path('public/index.html');s=p.read_text(encoding='utf-8')
old='<div class="row"><button class="btn o" data-a="export">نسخة احتياطية</button><button class="btn o" data-a="csv">تصدير Excel (CSV)</button></div>'
new='<div class="row"><button class="btn o" data-a="export">💾 تحميل نسخة احتياطية</button><button class="btn o" data-a="drivebk">☁️ حفظ في Google Drive</button></div><div class="row"><button class="btn o" data-a="csv">تصدير Excel (CSV)</button><button class="btn o" data-a="autobk">🕐 نسخة تلقائية الآن</button></div><div id="autoBk"></div>'
assert old in s
s=s.replace(old,new,1)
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
function draw(){const el=document.getElementById('autoBk');if(!el)return;const a=getA();const sig=a.length+'_'+(a[0]?a[0].at:0)+'_'+a.map(x=>x.restored||0).join(',');if(el.dataset.sig===sig)return;el.dataset.sig=sig;
 el.innerHTML='<h3 style="margin:14px 0 6px">🕐 النسخ التلقائية (آخر 10)</h3>'+(a.length?a.map((x,i)=>{let d={};try{d=JSON.parse(x.data)}catch(e){}
  return '<div style="display:flex;align-items:center;gap:12px;padding:12px 4px;border-bottom:1px dashed var(--line);'+(x.restored?'background:#e9f9ef;border:1.5px solid #22c55e;border-radius:16px;padding:12px':'')+'"><div class="grow"><b dir="ltr">'+new Date(x.at).toLocaleString('en-GB')+'</b><div>'+ago(x.at)+' · '+(x.reason||'تلقائية')+'</div>'+(x.restored?'<div style="display:inline-block;background:#16a34a;color:#fff;border-radius:99px;padding:2px 12px;font-weight:700">✅ تم الاسترجاع منها</div>':'')+'<div class="mu">'+cnt(d)+'</div></div><button data-abk="'+i+'" style="background:'+(x.restored?'#16a34a':'#f59e0b')+';color:#fff;border:0;border-radius:16px;padding:16px 18px;font-weight:800;font-size:16px;cursor:pointer">تحديث منها</button></div>'}).join(''):'<div class="mu">ما في نسخ تلقائية بعد</div>')
 +'<div class="mu" style="margin-top:8px">'+(a.length?'✅ النسخ التلقائي يعمل — آخر نسخة: '+new Date(a[0].at).toLocaleString('en-GB'):'')+'</div>'}
new MutationObserver(draw).observe(document.body,{childList:true,subtree:true});
document.addEventListener('click',async e=>{
 const b=e.target.closest('[data-abk],[data-a="autobk"],[data-a="drivebk"]');if(!b)return;
 if(b.dataset.a==='autobk'){toast(snap('يدوية',true)?'تم حفظ نسخة تلقائية ✅':'النسخة موجودة أصلاً بدون تغيير');draw();return}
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
if 'النسخ التلقائية - آخر 10' not in s:
    s=s.replace('</body>',js+'</body>',1)
p.write_text(s,encoding='utf-8');print('ok', 'autoBk' in s, 'drivebk' in s)
