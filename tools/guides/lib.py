import json,html
G='/home/claude/adhd-wiki/docs/guides/'
W="https://oaelhag.github.io/ADHD-wiki/#/concept/"
def wiki(ar,cid): return {"t":f"ADHD Wiki: مرجع العائلة. {ar} [Internet]. ADHD Wiki; 2026 [cited 2026 Dec 24].","u":W+cid}
def c(k): return f'<sup class="c" data-r="{k}"></sup>'
def step(h,t,a,why=''):
    return f'''<article class="step"><div class="step-h"><h3>{h}</h3></div>
<div class="cols"><div class="try"><b>جرّبي</b>{t}</div>
<div class="avoid"><b>تجنّبي</b>{a}</div></div>
{f'<p class="why-note">{why}</p>' if why else ''}<label class="chk"><input class="try-box" type="checkbox"> جرّبتُها</label></article>
'''
def steps(l): return f'<div class="meter" aria-live="polite"><span id="mtxt">جرّبتِ 0 من {len(l)}</span><div class="bar"><i id="mbar"></i></div></div>\n<div class="steps">\n'+'\n'.join(step(*x) for x in l)+'</div>'
def pair(n,y): return f'<div class="pair"><div class="no"><small>بدل أن نقول</small>{n}</div><div class="yes"><small>جرّبي</small>{y}</div></div>'
def pairs(l): return '<div class="pairs">\n'+'\n'.join(pair(*x) for x in l)+'\n</div>'
COL=['#0e8a8a','#7a68cf','#ee6a58','#b87408','#3b82c4','#2f9e6a']
def cards(l): return '<div class="cards">\n'+'\n'.join(f'<article class="card" style="--c:{COL[i%6]}"><h3>{h}</h3><p>{p}</p></article>' for i,(h,p) in enumerate(l))+'\n</div>'
def sec(i,h,b,cls=''): return f'<section id="{i}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}><div class="wrap">\n<h2>{h}</h2>\n{b}\n</div></section>\n'
def prose(*p): return '<div class="prose">'+''.join(f'<p>{x}</p>' for x in p)+'</div>'
def ul(l): return '<ul>'+''.join(f'<li>{x}</li>' for x in l)+'</ul>'
def page(id,title,body_cls,nav,eyebrow,study,h1,lead,hero,promises,main,closing,foot,refs,js='',css=''):
    n=''.join(f'<a href="#{a}" data-go>{t}</a>' for a,t in nav)
    pr=''.join(f'<div class="promise"><b>{a}</b>{b}</div>' for a,b in promises)
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<title>{title}</title>
<link rel="stylesheet" href="fonts.css">
<link rel="stylesheet" href="guide.css">
<link rel="stylesheet" href="print.css">
<style>{css}</style>
</head>
<body class="{body_cls}" data-key="{id}">

<nav class="nav" aria-label="أقسام الدليل"><div class="nav-in">
{n}
</div></nav>

<header class="hero"><div class="wrap">
<span class="eyebrow">{eyebrow}</span><a class="eyebrow" href="../#/concept/{study[0]}">{study[1]}</a>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
{hero}
<div class="promises">{pr}</div>
</div></header>

<main>
{main}
<!--FRIDGE-->
<section class="closing"><div class="wrap"><p>{closing}</p></div></section>

<section id="s-refs" class="refs"><div class="wrap">
<h2>المصادر <span>والمراجع</span></h2>
<div class="prose"><p>المراجع بنمط فانكوفر. كل رقم صغير في النص يشير إلى موضعه هنا.</p></div>
<ol id="reflist"></ol>
<div class="foot">{foot} حقوق الكتب لمؤلفيها، وننصح بقراءة الأصل. مرجع تعليمي عائلي، وليس تشخيصًا ولا وصفة دواء، والقرارات الطبية للطبيب أو المختص.</div>
</div></section>
</main>

<script>window.GUIDE_REFS={json.dumps(refs,ensure_ascii=False,indent=0)};</script>
<script src="guide.js"></script>
<script>{js}</script>
</body>
</html>
'''
