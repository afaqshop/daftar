import pathlib,re
p=pathlib.Path('public/index.html');s=p.read_text(encoding='utf-8')

# 1) اسم السلايدر الحالي
s=s.replace('<span class="ic">🔤</span><div class="grow"><b>حجم الخط</b></div>',
            '<span class="ic">📐</span><div class="grow"><b>حجم الصفحة</b></div>',1)

# 2) سلايدر حجم الخط بعده
old='<span class="pct" id="fontpct">${s.font||100}%</span></div></div>'
new=old+'''
 <div class="srow"><span class="ic">🔤</span><div class="grow"><b>حجم الخط</b></div><button class="chip" data-a="textdef">الافتراضي</button>
 <div class="fontline"><span class="mu" style="font-size:12px">A</span><input type="range" id="textsz" min="85" max="130" step="5" value="${s.textFont||100}"><span style="font-size:19px;font-weight:700">A</span><span class="pct" id="textpct">${s.textFont||100}%</span></div></div>'''
assert old in s and 'id="textsz"' not in s
s=s.replace(old,new,1)

# 3) كل مقاسات الخط تصير مرتبطة بمتغير --tf
s=re.sub(r'font-size:([0-9.]+)px',r'font-size:calc(\1px*var(--tf,1))',s)

# 4) تطبيق الحجم المحفوظ + السلايدر
if 'applyTextFont' not in s:
 s=s.replace('</body>',"""<script>/* حجم الخط */
function applyTextFont(){try{document.documentElement.style.setProperty('--tf',(db.set.textFont||100)/100)}catch(e){}}
document.addEventListener('input',e=>{if(e.target.id==='textsz'){db.set.textFont=+e.target.value;applyTextFont();const pc=document.getElementById('textpct');if(pc)pc.textContent=db.set.textFont+'%';save()}});
document.addEventListener('click',e=>{const b=e.target.closest('[data-a="textdef"]');if(!b)return;db.set.textFont=100;applyTextFont();save();render()});
setTimeout(applyTextFont,300);
</script></body>""",1)

p.write_text(s,encoding='utf-8');print('ok')
