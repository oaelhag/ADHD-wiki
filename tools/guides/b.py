from lib import *
R={
"wBO":wiki("الإنهاك والاحتراق","burnout"),"wUF":wiki("تنسيق الوالدين","united-front"),"wSH":wiki("الخزي وتقدير الذات","shame"),
"br2":{"t":"Mikolajczak M, Roskam I. A theoretical and clinical framework for parental burnout: the balance between risks and resources (BR2). Front Psychol. 2018;9:886. doi:10.3389/fpsyg.2018.00886","u":"https://pmc.ncbi.nlm.nih.gov/articles/PMC6006266/"},
"cons":{"t":"Mikolajczak M, Brianda ME, Avalosse H, Roskam I. Consequences of parental burnout: its specific effect on child neglect and violence. Child Abuse Negl. 2018;80:134-45. doi:10.1016/j.chiabu.2018.03.025","u":"https://pubmed.ncbi.nlm.nih.gov/29604504/"},
"globe":{"t":"Roskam I, Aguiar J, Akgun E, et al. Parental burnout around the globe: a 42-country study. Affect Sci. 2021;2(1):58-79. doi:10.1007/s42761-020-00028-4","u":"https://pubmed.ncbi.nlm.nih.gov/33758826/"},
"special":{"t":"Roskam I, Mikolajczak M. Parental burnout in the context of special needs, adoption, and single parenthood. Children (Basel). 2023;10(7):1131. doi:10.3390/children10071131","u":"https://pmc.ncbi.nlm.nih.gov/articles/PMC10378352/"},
"bayot":{"t":"Bayot M, Brianda ME, van der Straten N, Mikolajczak M, Shankland R, Roskam I. Treating parental burnout: impact and particularities of a mindfulness- and compassion-based approach. Children (Basel). 2024;11(2):168. doi:10.3390/children11020168","u":"https://mdpi.com/2227-9067/11/2/168"},
"meta":{"t":"A meta-analysis of parental burnout interventions. PubMed PMID: 41443317. [Abstract excerpt only; authors not verified]","u":"https://pubmed.ncbi.nlm.nih.gov/41443317/"},
"zhao":{"t":"Zhao F, Wu H, Li Y, Zhang H, Hou J. Coparenting behavior and children internalizing/externalizing problems: a meta-analysis. Int J Environ Res Public Health. 2022;19(16):10346. doi:10.3390/ijerph191610346","u":"https://pmc.ncbi.nlm.nih.gov/articles/PMC9407961"},
"rodsky":{"t":"Rodsky E. Fair play: a game-changing solution for when you have too much to do (and more life to live). New York: G.P. Putnam's Sons; 2019."},
"nagoski":{"t":"Nagoski E, Nagoski A. Burnout: the secret to unlocking the stress cycle. New York: Ballantine Books; 2019."},
"neff":{"t":"Neff K, Germer C. Mindful self-compassion for burnout. New York: Guilford Press; 2024."},
"hanson":{"t":"Hanson R, Hanson J, Pollycove R. Mother nurture: a mother's guide to health in body, mind, and intimate relationships. New York: Penguin; 2002."},
"bertin":{"t":"Bertin M. Mindful parenting for ADHD: a guide to cultivating calm, reducing stress, and helping children thrive. Oakland (CA): New Harbinger; 2015."},
"morgan":{"t":"Morgan N. Parenting children with ADHD + workbook 2-in-1. 2024."},
"ashley":{"t":"Ashley S, Hall PS. The long-distance dad: how you can be there for your child, whether divorced, deployed, or on the road. Avon (MA): Adams Media; 2008."},
"sayers":{"t":"Sayers SL. Coming back together: a guide to successful reintegration. Oakland (CA): New Harbinger; 2014."},
}
P=['نوم قليل أو متقطع','كل القرارات عليّ','مشكلات المدرسة والواجب','انفجارات متكررة في البيت','ضغط مال أو عمل','بُعد شخص كان يساعد','لوم من الناس أو من نفسي','لا وقت لي أبدًا']
Q=['شخص أكلمه بصدق','من يتولى مهمة كاملة عني','وقت ثابت لي ولو قصيرًا','نوم كافٍ أغلب الليالي','مختص أو مدرسة متعاونة','شيء يريحني فعلًا','دعاء أو معنى يسندني','لحظات طيبة مع طفلي']
def ck(l,k): return ''.join(f'<label><input type="checkbox" data-k="{k}"> {x}</label>' for x in l)
hero=f'''<div class="tool" style="margin-top:0" id="scale">
<h3>ميزانكِ اليوم</h3>
<p class="hint" style="margin:0 0 10px">علّمي على ما ينطبق. هذا للتأمل فقط، وليس اختبارًا ولا تشخيصًا. لا يُحفظ شيء ولا يُرسل.</p>
<div class="beamwrap" aria-hidden="true"><div class="beam" id="beam"><i class="p"></i><i class="s"></i></div><div class="post"></div></div>
<div class="lists"><fieldset class="lp"><legend>ما يضغطني</legend>{ck(P,'p')}</fieldset><fieldset class="ls"><legend>ما يسندني</legend>{ck(Q,'s')}</fieldset></div>
<div class="out" id="scaleOut" aria-live="polite">الإنهاك يرتبط باختلال طويل بين الجهتين.</div>
</div>'''
main=sec('s-what','ما هو <span>الإنهاك</span>؟',prose(
 f'هو استنزاف طويل من دور الأم أو الأب. قد تشعرين أنكِ فارغة، أو بعيدة عن أبنائك، أو أنكِ لم تعودي الأم التي كنتِها{c("wBO br2")}. ليس كسلًا، ولا قلة حب.',
 f'والدراسات تربطه بميزان مختل: ما يضغط كثير، وما يسند قليل، ولمدة طويلة{c("br2")}. لذلك لا يكفي أن نقول لكِ «ارتاحي». يلزم أن يتغير شيء في الميزان نفسه.')
 +f'''<div class="stats"><div class="stat"><div class="big">42</div><p>بلدًا دُرس فيها إنهاك الوالدين، وشارك أكثر من 17 ألف أب وأم. لستِ وحدكِ{c("globe")}.</p></div>
<div class="stat"><div class="big" style="font-size:32px">حِمل أكبر</div><p>في دراسة، كان الإنهاك أعلى عند والدي أطفال لديهم احتياجات خاصة. المقارنة كانت صغيرة، ولم تحدد من منهم لديه ADHD{c("special")}.</p></div></div>
<p class="note">طلب المساعدة مبكرًا يحميكِ ويحمي البيت. فالإنهاك الشديد ارتبط بأفكار مؤلمة وبعنف أو إهمال لم يرده أحد{c("cons")}. هذا ارتباط، وليس مصيرًا.</p>''')
main+=sec('s-steps','سبع خطوات <span>صغيرة</span>',prose('لا نريد أن نضيف إلى قائمتكِ مهمة جديدة. ابدئي بالأولى، فهي <b>حذف</b> وليست إضافة.')+steps([
 ('احذفي شيئًا واحدًا',f'اختاري مهمة لا يضر أحدًا أن تُترك أسبوعين: ترتيب، أو طبخة، أو نشاط. اتركيها بقرار{c("bertin")}.','أن تعوّضي ما حذفتِه بمهمة أخرى.'),
 ('انقلي مهمة كاملة',f'مهمة يتولاها غيركِ من أولها إلى آخرها: يتذكرها، ويخطط لها، وينفذها{c("rodsky hanson")}.','«ساعدني حين أطلب». يبقى التذكّر عليكِ، وهو حمل لا يراه أحد.'),
 ('اطلبي عونًا محددًا',f'شخص، ومهمة، ووقت. «هل تأخذه يوم الثلاثاء من الرابعة إلى الخامسة؟»{c("br2 nagoski")}.','«أنا متعبة» وحدها. قد لا يعرف الآخر ماذا يفعل.','استعملي أداة الطلب في القسم التالي.'),
 ('عشر دقائق مكتوبة',f'وقت ثابت لشيء يريحكِ، مكتوب مثل أي موعد. حتى خمس دقائق تُحسب{c("morgan bertin")}.','أن تنتظري حتى تنتهي الأعمال. لن تنتهي.'),
 ('أخرجي الضغط من جسدكِ',f'بعد موقف صعب: امشي، أو تحركي، أو شدّي عضلاتكِ ثم أرخيها مع زفير طويل. والبكاء والضحك مع شخص قريب يساعدان أيضًا{c("nagoski")}.','أن تنتقلي من انفجار إلى غسل الأطباق كأن شيئًا لم يكن.','نصيحة كتاب. إن كان عندكِ مرض أو حمل فاسألي الطبيب عن الحركة المناسبة.'),
 ('كلّمي نفسكِ كصديقة',f'اكتبي ما كنتِ ستقولينه لصديقة في مكانكِ. ثم اقرئيه لنفسكِ{c("neff")}.','«أنا أم فاشلة». جرّبي: «اليوم كان ثقيلًا».'),
 ('قولي الحقيقة لشخص آمن',f'شخص واحد يسمع ولا يحاكم. الكلام يخفف الشعور بأنكِ وحدكِ{c("wSH")}.','أن يكون طفلكِ هو من يحمل همّكِ.')]))
main+=sec('s-ask','اكتبي <span>طلبًا</span> واضحًا','''<div class="tool" id="ask" style="margin-top:8px">
<p class="hint" style="margin:0">ثلاث كلمات، ونكتب لكِ الجملة.</p>
<label for="who">من؟</label><input type="text" id="who" placeholder="أختي، جارتي، زوجي">
<label for="what">ماذا؟</label><input type="text" id="what" placeholder="أن تجلسي معه في الواجب">
<label for="when">متى؟</label><input type="text" id="when" placeholder="كل ثلاثاء من الرابعة إلى الخامسة">
<div class="out" id="askOut" aria-live="polite">ستظهر الجملة هنا.</div>
<p style="margin:12px 0 0"><button class="btn" id="askCopy" type="button">انسخي الجملة</button></p></div>'''
 +pairs([('«لا أحد يساعدني!»','«أحتاج أن تتولى أنت متابعة المدرسة كلها هذا الشهر.»'),
 ('«لا بأس، سأفعلها أنا»','«هذه المرة لا أستطيع. من يمكنه أن يأخذها؟»'),
 ('«كان يجب أن أصبر»','«تعبتُ، وهذا مفهوم. ما الذي أخففه غدًا؟»'),
 ('«لو كنتُ أمًا جيدة لما تعبت»','«أحبه، وأنا متعبة. الاثنان صحيحان.»')]))
main+=sec('s-far','إن كان أحد الوالدين <span>بعيدًا</span>',prose(
 f'المسافة تمنع أشياء كثيرة، لكنها لا تمنع كل شيء. هناك مهام يمكن أن يحملها البعيد كاملة{c("rodsky ashley")}. هكذا يخف الحمل عن الحاضر، ويبقى البعيد شريكًا.')
 +cards([('متابعة المدرسة',f'رسائل المعلمين، والمواعيد، وتقارير الأسبوع{c("rodsky")}.'),
 ('المواعيد والحجوزات',f'حجز الطبيب أو المختص، والتذكير بها{c("rodsky")}.'),
 ('الطلبات والفواتير',f'طلب الأغراض من بعيد، ومتابعة الفواتير حيث يمكن{c("rodsky ashley")}.'),
 ('وقت ثابت مع الطفل',f'مكالمة في موعد معروف، لها بداية ثابتة: سؤال أو لعبة قصيرة{c("ashley")}. وهي أيضًا دقائق راحة لكِ.'),
 ('موعد للوالدين وحدهما',f'مرة في الأسبوع، 20 إلى 30 دقيقة: ما نجح، وما صعب، ومن يتولى ماذا{c("sayers")}.'),
 ('ثلاث قواعد متفق عليها',f'قليلة وواضحة، يقولها الاثنان بالكلمات نفسها{c("wUF")}.')])
 +f'<p class="note">وإن اختلفتما فليكن بعيدًا عن الطفل. في تحليل كبير، كان الخلاف بين الوالدين أقوى ما ارتبط بمشكلات الأطفال، والارتباط صغير ولا يثبت السبب{c("zhao")}. وليس مطلوبًا منكِ وحدكِ أن تُنجحي الصلة بينهما.</p>')
main+=sec('s-help','متى أطلب <span>مساعدة</span> الآن؟',f'<div class="care"><p style="margin:0">هذه ليست علامات فشل. هي علامات أنكِ تحتاجين من يسندكِ{c("wBO")}:</p>'+ul([
 '<b>فكرة أن تؤذي نفسكِ، أو تمنّي ألا تستيقظي.</b> اتصلي بالطوارئ في بلدكِ أو بمختص الآن، وأخبري شخصًا قريبًا، ولا تبقي وحدكِ.',
 '<b>خوف من أن تؤذي طفلكِ، أو أن ذلك حدث.</b> ضعيه في مكان آمن أو مع شخص تثقين به، واطلبي عونًا اليوم.',
 'رغبة ملحّة في ترك كل شيء والهروب.',
 'أيام بلا نوم أو بلا أكل، أو اعتماد على مادة لتحمّل اليوم.',
 'حزن أو فراغ لا يخف لأسابيع. راجعي طبيبًا أو مختصًا نفسيًا، ولو عن بُعد.',
 'عنف أو تهديد من أي شخص في البيت. سلامتكم أولًا.'])+'</div>')
main+=sec('s-honest','بصراحة: ماذا <span>نعرف</span>؟','<div class="honest">'+ul([
 f'برامج جماعية لإنهاك الوالدين خففته في تجارب، واستمر الأثر نحو ثلاثة أشهر. قرأنا مقتطفًا من الملخص فقط{c("meta")}.',
 f'اليقظة والرحمة بالنفس لا تناسبان الجميع. في تجربة صغيرة ذكر سبعة مشاركين إنهاكًا أعلى بعد البرنامج{c("bayot")}. إن أتعبكِ تمرين فاتركيه.',
 'خطوات هذا الدليل من الكتب. لم نجد تجربة تختبرها واحدة واحدة.',
 'لم نقرأ دراسة على أمهات أطفال ADHD في ظروف بُعد أو ضغط طويل تحديدًا.',
 'الدراسة التي بُني عليها الدليل ما زالت بانتظار مراجعة مختص.'])+'</div>')
js='''(function(){
var bx=[].slice.call(document.querySelectorAll('#scale input')),beam=document.getElementById('beam'),o=document.getElementById('scaleOut');
bx.forEach(function(b){b.checked=false;b.addEventListener('change',function(){
 var p=bx.filter(function(x){return x.checked&&x.dataset.k==='p';}).length,s=bx.filter(function(x){return x.checked&&x.dataset.k==='s';}).length;
 beam.style.transform='rotate('+Math.max(-11,Math.min(11,(p-s)*2.4))+'deg)';
 o.textContent=!p&&!s?'الإنهاك يرتبط باختلال طويل بين الجهتين.':p>s?'جهة الضغط أثقل اليوم. اختاري شيئًا واحدًا تحذفينه أو تنقلينه. والبقية تنتظر.':p===s?'الجهتان متقاربتان. ما السند الذي لا تريدين أن تخسريه؟ احميه هذا الأسبوع.':'عندكِ ما يسندكِ اليوم. ثبّتي واحدًا منه بموعد.';});});
var f=['who','what','when'].map(function(i){return document.getElementById(i);}),a=document.getElementById('askOut'),cp=document.getElementById('askCopy'),t='';
function u(){var v=f.map(function(x){return x.value.trim();});t=v[1]?((v[0]?v[0]+'، ':'')+'أحتاج مساعدتك في شيء محدد: '+v[1]+(v[2]?'، '+v[2]:'')+'. هل يناسبك؟ وإن لم يناسبك، فما الذي تستطيعه؟'):'';a.textContent=t||'ستظهر الجملة هنا.';}
f.forEach(function(x){x.addEventListener('input',u);});
cp.addEventListener('click',function(){if(!t)return;try{navigator.clipboard.writeText(t).then(function(){cp.textContent='نُسخت';setTimeout(function(){cp.textContent='انسخي الجملة';},1800);},function(){});}catch(e){}});
})();'''
css='''.beamwrap{height:92px;position:relative;margin:0 0 6px;max-width:420px}
.beam{position:absolute;top:34px;left:6%;right:6%;height:10px;border-radius:9px;background:var(--ink);transition:transform .5s}
.beam i{position:absolute;bottom:10px;width:58px;height:32px;border-radius:16px 16px 6px 6px}.beam i.p{right:0;background:var(--coral)}.beam i.s{left:0;background:var(--sea)}
.post{position:absolute;left:50%;top:40px;width:0;height:0;border:26px solid transparent;border-bottom:44px solid var(--sun);border-top:0;transform:translateX(-50%)}
.lists{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}
.lists fieldset{border:1.5px solid var(--line);border-radius:18px;padding:8px 16px 12px;margin:0;min-width:0}
.lists legend{font-family:var(--disp);font-weight:600;font-size:18px;padding:0 8px}.lp legend{color:var(--coral)}.ls legend{color:var(--sea)}
.tool .lists label{display:flex;gap:10px;align-items:center;font-size:16px;color:var(--ink);margin:4px 0;min-height:36px;cursor:pointer}
.lists input{width:21px;height:21px;flex:none;accent-color:var(--sea)}.lp input{accent-color:var(--coral)}'''
open(G+'mother-burnout.html','w').write(page('mother-burnout','لا تنطفئي','school',
 [('s-what','ما هو الإنهاك؟'),('s-steps','سبع خطوات'),('s-ask','اكتبي طلبًا'),('s-far','إن كان أحدكما بعيدًا'),('s-help','مساعدة الآن'),('s-honest','ماذا نعرف'),('s-print','ورقة الثلاجة'),('s-refs','المصادر')],
 'دليل للأم التي تحمل الكثير',('burnout','الدراسة الأصلية في ADHD Wiki'),'لا <em>تنطفئي</em>',
 f'تتابعين البيت والمدرسة والانفعالات، ثم تسألين نفسكِ لماذا نفد صبركِ. التعب هنا ليس عيبًا فيكِ. هو حمل كبير، وهذا الدليل عن تخفيفه{c("wBO")}.',
 hero,[('نحذف قبل أن نضيف','أول خطوة أن تتركي شيئًا.'),('بلا كلفة','لا شراء ولا اشتراك في خطوة من الخطوات.'),('بصراحة','نقول ما ثبت وما لم يثبت.')],
 main,'لا يحتاج بيتكم إلى أم لا تتعب. يحتاج إلى أم لا تُترك وحدها.',
 'الدليل تبسيط لدراستي <a href="../#/concept/burnout">الإنهاك</a> و<a href="../#/concept/united-front">تنسيق الوالدين</a> في موقع ADHD Wiki.',R,js,css))
