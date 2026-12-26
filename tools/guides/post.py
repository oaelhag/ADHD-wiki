import re,shutil,os,json
from lib import G
NM='/tmp/gb/node_modules/@fontsource/'
os.makedirs(G+'fonts',exist_ok=True); os.makedirs(G+'pdf',exist_ok=True)
css=''
for pk,fam,ws in [('readex-pro','Readex Pro',(400,500,600)),('baloo-bhaijaan-2','Baloo Bhaijaan 2',(600,800))]:
    for w in ws:
        for sub,ur in [('arabic','U+0600-06FF,U+0750-077F,U+0870-088E,U+0890-0891,U+0897-08E1,U+08E3-08FF,U+200C-200E,U+2010-2011,U+204F,U+2E41,U+FB50-FDFF,U+FE70-FE74,U+FE76-FEFC'),('latin','U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-200B,U+2012-203F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD')]:
            fn=f'{pk}-{sub}-{w}-normal.woff2'; shutil.copy(NM+pk+'/files/'+fn,G+'fonts/'+fn)
            css+=f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:normal;font-display:swap;src:url(fonts/{fn}) format('woff2');unicode-range:{ur}}}\n"
open(G+'fonts.css','w').write(css)
open(G+'print.css','w').write('''/* ورقة الثلاجة ونسخة الطباعة: مشترك لكل الأدلة */
.fridge{background:var(--card);border:3px solid var(--ink);border-radius:26px;padding:20px 24px;margin:18px 0}
.fridge h3{font-size:26px;margin:0 0 4px}.fridge .sub{margin:0 0 12px;color:var(--soft);font-size:16px}
.fridge ol{list-style:none;margin:0;padding:0;display:grid;gap:10px;counter-reset:f}
.fridge li{counter-increment:f;display:grid;grid-template-columns:44px 1fr;gap:14px;align-items:start;border-radius:18px;padding:10px 14px;background:color-mix(in srgb,var(--k) 16%,var(--card))}
.fridge li::before{content:counter(f);width:44px;height:44px;border-radius:50%;background:var(--k);color:#fff;display:grid;place-items:center;font-family:var(--disp);font-weight:800;font-size:22px}
.fridge li b{font-family:var(--disp);font-size:21px;line-height:1.4;display:block}.fridge li p{margin:0;font-size:16px;line-height:1.7}
.fridge .say{font-family:var(--disp);font-weight:600;font-size:21px;text-align:center;margin:14px 0 0;padding:10px 14px;border:2.5px dashed var(--k,#7a68cf);border-radius:18px}
.fridge .fill{margin:12px 0 0;font-size:16px;display:grid;gap:12px}.fridge .fill span{display:flex;gap:10px;align-items:end}.fridge .fill span::after{content:"";flex:1;border-bottom:2px dotted var(--soft);min-height:26px}
.fridge .src{margin:12px 0 0;font-size:13px;color:var(--soft)}
.dl{display:flex;gap:12px;flex-wrap:wrap}.dl a{font-family:var(--body);font-size:17px;font-weight:500;background:var(--ink);color:var(--bg);border-radius:999px;padding:9px 24px;text-decoration:none;min-height:44px}
.dl a+a{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--ink)}
@page{size:A4;margin:14mm 13mm}
@media print{
 :root{color-scheme:light}
 *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
 .nav,.meter,.btn,.dl,.chk,.tool,.light,.hint,a.eyebrow{display:none!important}
 body{background:#fff!important;color:#17324d;font-size:11.5pt!important;line-height:1.75}
 .hero{padding:0 0 8px!important;background:none!important}.hero h1{font-size:30pt!important}.lead{font-size:13pt;max-width:none}
 .wrap{max-width:none;padding:0}section{padding:18px 0 0!important}section h2{font-size:20pt!important;break-after:avoid}h3{break-after:avoid}
 .step,.card,.pair,.stat,.promise,.face,.two>div,.why .box,.signs li,.note,.fridge li{break-inside:avoid}.fridge{break-inside:avoid;break-before:page}
 .step{padding:12px 16px}.try,.avoid,.card p,.pair>div,.stat p,.note,.care li,.honest ul,.honest li{font-size:11.5pt!important;line-height:1.7}
 .cards,.cols{gap:10px}.cards{grid-template-columns:1fr 1fr}.cols{grid-template-columns:1fr 1fr}.pair{grid-template-columns:1fr 1fr}
 .refs ol{font-size:9pt;gap:4px}.refs a{color:#17324d;text-decoration:none}.foot{font-size:9pt;padding-bottom:0}
 sup.c{font-size:8pt}
 #s-print h2,#s-card,.namebtn,.pebble{display:none!important}
}
''')
C=['#c9402d','#b87408','#2b6fae','#0b7676','#6552bd']
F={
'sleep':('ساعة الهدوء','نفس الترتيب كل ليلة',[('الأجهزة إلى مكانها','خارج غرفة النوم.'),('حمّام وأسنان وملابس','وماء بجانب السرير.'),('شيء هادئ معًا','قراءة أو حديث بنور خافت.'),('تصبح على خير','نفس الجملة، ثم أخرج.')],'«وقت النوم. أنا قريب.»',['نبدأ الساعة:','النور يُطفأ:','نستيقظ:']),
'screens':('وقت الإطفاء','نفس الخطوات كل يوم',[('تنبيه قبل النهاية','خمس دقائق، ثم دقيقتان. والمؤقت أمامه.'),('يطفئ بنفسه','نعطيه لحظة ليحفظ لعبته.'),('نمدحه فورًا','«أطفأتَ بهدوء. أحسنت.»'),('ننتقل لما اتفقنا عليه','شيء معروف، ونبدأه معه.')],'«انتهى الوقت. غدًا فرصة جديدة.»',['وقتنا اليومي:','الأجهزة تنام في:','بعد الإطفاء:']),
'far-parent':('بجانب الهاتف','قبل أن أتصل',[('هذه ليست محاسبة','الشكاوى والدرجات لموعدي مع أمه.'),('البداية الثابتة','نفس الجملة أو اللعبة.'),('سؤال من عالمه','وأتركه يعلّمني.'),('أختم بالموعد القادم','وأكتب سطرًا عما قال.')],'«اشتقت إليك. أكلمك يوم ___.»',['موعدنا:','بدايتنا:','آخر ما حكاه:']),
'outbursts':('وقت الانفجار','أربع خطوات، بالترتيب',[('أهدأ أنا أولًا','نَفَس بطيء، وصوت أخفض.'),('السلامة','أبعد ما يؤذي، وأبعد الإخوة.'),('جملة واحدة ثم أسكت','«أنا هنا. نتكلم بعد قليل.»'),('حين يهدأ تمامًا','«الغضب مقبول، والأذى لا. كيف نصلحه؟»')],'انتهت النوبة؟ نعود إلى بعضنا.',[]),
'mother-burnout':('قبل أن أنطفئ','لكل يوم ثقيل',[('ماذا أحذف اليوم؟','شيء واحد يمكن أن ينتظر.'),('من يحمل مهمة كاملة؟','يتذكرها ويخطط لها وينفذها.'),('عشر دقائق لي','مكتوبة، مثل أي موعد.'),('أحرّك جسدي','مشي قصير، أو شدّ ثم إرخاء مع زفير.')],'اليوم كان ثقيلًا. لستُ أمًا فاشلة.',['أتصل بـ:','موعدي هذا الأسبوع:']),
'kid-tools':('بطاقتي أنا','علّقها حيث تراها',[('أحمر: سأنفجر','أضم يدي، وأسكت، وأمشي إلى مكاني.'),('أصفر: بدأت أتضايق','أتنفس ببطء، وأطلب استراحة.'),('أخضر: أنا بخير','أكمل. وأتدرّب.')],'«بدأت أتضايق. أحتاج خمس دقائق، ثم أرجع.»',['مكاني الهادئ:','يهدّئني:','أكلّم:']),
'home-learning':('وقت الواجب','نفس الترتيب كل يوم',[('استراحة لها نهاية','«عشر دقائق ثم نبدأ.»'),('مكان ثابت، وهاتف بعيد','ومؤقت أمامه.'),('الخطوات على ورقة','واحدة واحدة، لا كلها معًا.'),('جلسة قصيرة ثم حركة','نبدأ بالأصعب إن كان يقدر.'),('الدفتر في الحقيبة','وعلامة على القائمة.')],'العلاقة قبل الدرجات.',['مكاننا:','ساعتنا:']),
'school-partnership':('قبل الكلام مع المدرسة','جهّزي ورقة واحدة',[('ما ينجح معه','ابدئي بشيء جيد.'),('مشكلة واحدة محددة','متى؟ وأين؟ وكم مرة؟'),('طلب أو طلبان','كل طلب لمشكلة بعينها.'),('موعد للمراجعة','بعد أسبوعين: ما الذي تغيّر؟')],'«هذا ما نفعله في البيت. ماذا تقترحين؟»',['اسم المعلمة وأنسب وقت:','موعد المراجعة:']),
'emotional-illiteracy':('حين لا يجد الكلمة','نساعده، ولا نستجوبه',[('نهدأ أولًا','الكلام بعد الهدوء.'),('نسأل عن الجسد','بطنك؟ صدرك؟ يداك؟'),('نعرض كلمتين','«غاضب، أم خائف؟» و«لا أعرف» جواب مقبول.'),('نقبل الشعور','ثم نفكر معًا ماذا نفعل.')],'محبَط · خائف · خجلان · حزين · متعب · غاضب',[]),
}
KC={'kid-tools':['#d4503f','#b87408','#2a8a5a']}
def block(i):
    t,s,l,say,fill=F[i]; cs=KC.get(i,C)
    li=''.join(f'<li style="--k:{cs[n]}"><div><b>{a}</b><p>{b}</p></div></li>' for n,(a,b) in enumerate(l))
    fl='<div class="fill">'+''.join(f'<span>{x}</span>' for x in fill)+'</div>' if fill else ''
    return f'<div class="fridge"><h3>{t}</h3><p class="sub">{s}</p><ol>{li}</ol><p class="say">{say}</p>{fl}<p class="src">ADHD Wiki: مرجع العائلة. مرجع تعليمي، وليس تشخيصًا. عند الخطر: الطوارئ أو مختص فورًا.</p></div>'
sheet_dir='/tmp/gb/sheets/'; os.makedirs(sheet_dir,exist_ok=True)
for i in F:
    p=G+i+'.html'; h=open(p).read()
    kid=i=='kid-tools'
    sec=f'''<!--FRIDGE--><section id="s-print"><div class="wrap">
<h2>{'علّقها على <span>الثلاجة</span>' if kid else 'ورقة <span>الثلاجة</span>'}</h2>
<div class="dl"><a href="pdf/{i}-fridge.pdf" target="_blank" rel="noopener">الورقة للطباعة (PDF)</a><a href="pdf/{i}.pdf" target="_blank" rel="noopener">الدليل كاملًا للطباعة (PDF)</a></div>
{block(i)}
</div></section><!--/FRIDGE-->'''
    if '<!--/FRIDGE-->' in h: h=re.sub(r'<!--FRIDGE-->.*?<!--/FRIDGE-->',lambda m:sec,h,flags=re.S)
    elif '<!--FRIDGE-->' in h: h=h.replace('<!--FRIDGE-->',sec)
    else:
        assert h.count('<section class="closing">')==1; h=h.replace('<section class="closing">',sec+'\n<section class="closing">')
        assert h.count('href="#s-refs" data-go')==1,(i,h.count('href="#s-refs" data-go'))
        h=h.replace('<a href="#s-refs" data-go','<a href="#s-print" data-go>ورقة الثلاجة</a><a href="#s-refs" data-go')
    h=re.sub(r'<link rel="preconnect"[^>]*>\n','',h); h=re.sub(r'<link href="https://fonts\.googleapis[^>]*>','<link rel="stylesheet" href="fonts.css">',h)
    if 'href="print.css"' not in h: h=h.replace('</head>','<link rel="stylesheet" href="print.css">\n</head>')
    open(p,'w').write(h)
    open(G+f'_s_{i}.html','w').write(f'''<!DOCTYPE html><html lang="ar" dir="rtl" data-theme="light"><meta charset="utf-8"><title>{F[i][0]}</title><link rel="stylesheet" href="fonts.css"><link rel="stylesheet" href="guide.css"><link rel="stylesheet" href="print.css"><style>@page{{size:A4;margin:12mm}}body{{background:#fff!important}}.fridge{{break-before:auto!important;margin:0;min-height:268mm;display:flex;flex-direction:column;justify-content:space-between;padding:26px 30px}}.fridge h3{{font-size:44pt;line-height:1.25}}.fridge .sub{{font-size:17pt}}.fridge ol{{gap:14px}}.fridge li{{grid-template-columns:64px 1fr;padding:15px 20px;align-items:center}}.fridge li::before{{width:60px;height:60px;font-size:28pt}}.fridge li b{{font-size:23pt}}.fridge li p{{font-size:16pt!important}}.fridge .say{{font-size:21pt}}.fridge .fill{{font-size:16pt;gap:18px}}.fridge .src{{font-size:9.5pt}}</style><body>{block(i)}</body></html>''')
