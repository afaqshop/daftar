import pathlib
p=pathlib.Path('public/index.html');s=p.read_text(encoding='utf-8')
old_start=s.index('function draw(){',s.index('بريد النسخ الاحتياطي + ترحيل'))
old_end=s.index('new MutationObserver',old_start)
new_draw='''function draw(){
 if(document.getElementById('emailBkBox'))return;
 const heads=[...document.querySelectorAll('h1,h2,h3,b,div')].filter(e=>e.children.length===0&&e.textContent.trim()==='البيانات');
 if(!heads.length)return;
 const box=document.createElement('div');box.id='emailBkBox';
 box.style.cssText='background:#fff;border:1px solid var(--line,#e5e7eb);border-radius:18px;padding:16px;margin:12px 0';
 box.innerHTML='<b>📧 بريد النسخ الاحتياطي</b>'
 +'<input id="backupEmail" type="email" dir="ltr" autocomplete="off" name="backup-email-x" placeholder="example@gmail.com" value="'+((db.set&&db.set.backupEmail)||'')+'" style="width:100%;box-sizing:border-box;padding:14px;border:1.5px solid var(--line,#cbd5e1);border-radius:14px;text-align:center;margin:12px 0 8px">'
 +'<div class="mu" style="margin-bottom:10px">يُستخدم عند ترحيل النسخة عبر الإيميل.</div>'
 +'<button data-saveemail="1" style="width:100%;background:#0a7a68;color:#fff;border:0;border-radius:14px;padding:14px;font-weight:800;cursor:pointer;margin-bottom:8px">حفظ البريد</button>'
 +'<button data-emailbk="1" style="width:100%;background:#f59e0b;color:#fff;border:0;border-radius:14px;padding:16px;font-weight:800;cursor:pointer">📧 ترحيل النسخة إلى الإيميل</button>';
 heads[0].parentNode.insertBefore(box,heads[0])}
'''
s=s[:old_start]+new_draw+s[old_end:]
if "closest('[data-saveemail]')" not in s:
 s=s.replace("document.addEventListener('change',e=>{if(e.target.id==='backupEmail')",
 """document.addEventListener('click',e=>{const b=e.target.closest('[data-saveemail]');if(!b)return;
 const inp=document.getElementById('backupEmail');const v=(inp.value||'').trim();
 if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v)){toast('الرجاء إدخال بريد صحيح ❌');inp.focus();return}
 db.set.backupEmail=v;save();toast('تم حفظ البريد ✅')});
document.addEventListener('change',e=>{if(e.target.id==='backupEmail')""",1)
p.write_text(s,encoding='utf-8');print('ok')
