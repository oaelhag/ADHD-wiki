from lib import *
R={
"wUF":wiki("تنسيق الوالدين","united-front"),"wRP":wiki("الإصلاح بعد الانفجار","repair"),
"adam":{"t":"Adamsons K, Johnson SK. An updated and expanded meta-analysis of nonresident fathering and child well-being. J Fam Psychol. 2013;27(4):589-99. doi:10.1037/a0033786","u":"https://pubmed.ncbi.nlm.nih.gov/23978321/"},
"king":{"t":"King V, Sobolewski JM. Nonresident fathers' contributions to adolescent well-being. J Marriage Fam. 2006;68(3):537-57. doi:10.1111/j.1741-3737.2006.00274.x","u":"https://pmc.ncbi.nlm.nih.gov/articles/PMC2239255/"},
"fried":{"t":"Friedman SL, Sigelman CK, Gepty AA. Sources of variability in remote communication between deployed military fathers and their children. Parenting. 2024;25(4). doi:10.1080/15295192.2024.2416991 [Summary read]","u":"https://www.centreforevidence.org/article/20241024-sources-of-variability-in-remote-communication-between-deployed-military-fathers-and-their-children"},
"baude":{"t":"Baude A, Henaff G, Potin E, Bourassa A, Saint Jacques MC, Noël J. Information and communication technology use among children separated from one or both parents: a scoping review. Fam Relat. 2023;72(2):601-20. [Read via AIFS summary]","u":"https://aifs.gov.au/resources/short-articles/ict-use-enhance-parent-child-relationships-after-separation"},
"robi":{"t":"Robichaud JM, Mageau GA, Kil H, McLaughlin C, Comeau N, Schumann K. Parental apologies as a potential determinant of adolescents' basic psychological needs satisfaction and frustration. J Exp Child Psychol. 2025;254:106204. doi:10.1016/j.jecp.2025.106204","u":"https://selfdeterminationtheory.org/wp-content/uploads/2025/02/2025_RobichaudMageauEtal_Apologies.pdf"},
"goll":{"t":"Gollwitzer PM, Sheeran P. Implementation intentions and goal achievement: a meta-analysis of effects and processes. Adv Exp Soc Psychol. 2006;38:69-119. doi:10.1016/S0065-2601(06)38002-1 [Summary read]","u":"https://www.socmot.uni-konstanz.de/publications/implementation-intentions-and-goal-achievement-meta-analysis-effects-and-processes"},
"ashley":{"t":"Ashley S, Hall PS. The long-distance dad: how you can be there for your child, whether divorced, deployed, or on the road. Avon (MA): Adams Media; 2008."},
"sayers":{"t":"Sayers SL. Coming back together: a guide to successful reintegration. Oakland (CA): New Harbinger; 2014."},
"rodsky":{"t":"Rodsky E. Fair play: a game-changing solution for when you have too much to do (and more life to live). New York: G.P. Putnam's Sons; 2019."},
"siegel":{"t":"Siegel DJ, Hartzell M. Parenting from the inside out: how a deeper self-understanding can help you raise children who thrive. New York: TarcherPerigee; 2003."},
}
def mstep(h,t,a,why=''):
    return step(h,t,a,why).replace('<b>جرّبي</b>','<b>جرّب</b>').replace('<b>تجنّبي</b>','<b>تجنّب</b>').replace('جرّبتُها','جرّبتُها')
def msteps(l): return f'<div class="meter" aria-live="polite"><span id="mtxt">جرّبتَ 0 من {len(l)}</span><div class="bar"><i id="mbar"></i></div></div>\n<div class="steps">\n'+'\n'.join(mstep(*x) for x in l)+'</div>'
def mpairs(l): return pairs(l).replace('جرّبي</small>','جرّب</small>')
hero='''<div class="tool" style="margin-top:0" id="plan">
<h3>خطة المكالمة القادمة</h3>
<p class="hint" style="margin:0">اكتبها الآن، قبل أن تنساها. تبقى في هذا المتصفح فقط.</p>
<label for="day">متى أتصل؟</label><input type="text" id="day" placeholder="الخميس بعد المغرب">
<label for="cue">ما الذي يذكّرني؟</label><input type="text" id="cue" placeholder="منبّه الساعة السابعة">
<label for="ask1">عن أي شيء من عالمه أسأل؟</label><input type="text" id="ask1" placeholder="اللعبة التي يحبها">
<div class="out" id="planOut" aria-live="polite">ستظهر خطتك هنا.</div>
<p style="margin:12px 0 0"><button class="btn" id="planCopy" type="button">انسخ الخطة</button></p></div>'''
main=sec('s-what','ما الذي <span>يصنع الفرق</span>؟',prose(
 f'قد تظن أن البعيد لا يملك إلا القليل. الدراسات تقول شيئًا آخر: في تحليل لـ52 دراسة على آباء لا يسكنون مع أبنائهم، لم يرتبط <b>عدد</b> مرات الاتصال وحده بحال الأبناء. الذي ارتبط هو المشاركة في أنشطة الطفل، والعلاقة الطيبة معه، وتنوع أشكال المشاركة{c("adam")}.',
 f'وعند المراهقين، كان أثر الاتصال يمر عبر جودة العلاقة والأبوة المتجاوبة{c("king")}. وعند آباء عسكريين بعيدين، ارتبطت جودة التواصل بسلوك الطفل، لا عدد المرات{c("fried")}.',
 f'وهذا لا يعني أن الاتصال بلا قيمة. الاتصال المتكرر ارتبط بقوة بالعلاقة الطيبة، ومن خلالها وصل أثره{c("king")}. فالموعد المنتظم طريق، وليس الغاية.')
 +'''<div class="stats"><div class="stat"><div class="big" style="font-size:32px">نوع المكالمة</div><p>أهم من عددها. مكالمة قصيرة طيبة تفي بها خير من وعد يومي ينكسر.</p></div>
<div class="stat"><div class="big" style="font-size:32px">أمه أيضًا</div><p>'''+f'أثر علاقة المراهق بأمه كان أقوى وأثبت من أثر علاقته بالأب البعيد. وأسوأ حال حين تضعف العلاقتان{c("king")}. دعمك لها دعم له.</p></div></div>'
 +'<p class="note">بصراحة: هذه دراسات على أسر منفصلة أو عسكرية، وهي ارتباطات. ليست تجارب على كل أب بعيد.</p>')
main+=sec('s-steps','سبع خطوات <span>صغيرة</span>',prose('لا تبدأ بالسبع. خذ واحدة لمدة أسبوعين.')+msteps([
 ('موعد تقدر على الوفاء به',f'يوم وساعة يعرفهما طفلك وأمه. ابدأ بموعد أو اثنين في الأسبوع{c("ashley")}. وإن لم تضمن الموعد فقل ذلك مسبقًا.','وعد «سأتصل كل يوم» ثم يفوتك.'),
 ('بداية ثابتة',f'نفس الجملة، أو سؤال، أو لعبة قصيرة في أول كل مكالمة{c("ashley")}. البداية المعروفة تريح الاثنين.','أن تبدأ بـ«هل أنهيت واجبك؟».'),
 ('قصيرة ومريحة',f'بضع دقائق طيبة تكفي. بعض الأطفال يتعبهم الاتصال الطويل عبر الشاشة{c("baude")}.','أن تمسكه على الخط لأنك اشتقت إليه.'),
 ('لا تكن المحاسِب',f'اترك الدرجات والشكاوى لموعدك مع أمه. إن صرتَ من يؤدّب فقط فقد يكره المكالمة{c("ashley")}.','«سمعتُ ما فعلتَ أمس» في أول دقيقة.'),
 ('ادخل عالمه',f'اسأل عن شيء يحبه ودعه يعلّمك. أو اصنعا شيئًا معًا: قصة، أو لعبة، أو رسم طريق، أو صورة من يومك{c("ashley adam")}.','أسئلة متتابعة تشبه التحقيق.'),
 ('احمل مهمة كاملة',f'مهمة تتذكرها وتخطط لها وتنهيها أنت: متابعة المدرسة، أو المواعيد، أو الطلبات{c("rodsky")}. هذه مشاركة حقيقية.','«قولي لي إن احتجتِ شيئًا». يبقى التذكّر عليها.'),
 ('موعد أسبوعي مع أمه',f'20 إلى 30 دقيقة، بعيدًا عن الطفل: المواعيد، والمال، والمهام، وشيء يُحل{c("sayers")}.','اللوم ونبش الماضي.','اختم بسطرين مكتوبين بما اتفقتما عليه.')]))
main+=sec('s-silent','حين لا يريد <span>الكلام</span>',prose(f'الصمت لا يعني أنه لا يحبك. قد يكون متعبًا، أو مشغولًا، أو غاضبًا، أو لا يعرف ماذا يقول. اترك له مساحة{c("ashley")}. الجمل التالية اقتراح منا، ولم تُختبر.')
 +mpairs([('«لماذا لا تريد أن تكلمني؟»','«لا بأس. أنا هنا يوم الخميس. أحب أن أسمعك متى شئت.»'),
 ('«احكِ لي كل شيء عن يومك»','«أنا سأبدأ: أضحكني اليوم شيء…»'),
 ('«أنا تعبتُ لأجلكم وأنت لا ترد»','«اشتقت إليك. هذا كل ما أردت قوله.»'),
 ('«أعطِ الهاتف لأمك»','«دقيقة واحدة فقط: أرني شيئًا عندك، أو أريك شيئًا عندي.»')])
 +'<p class="note">وإن تكرر الرفض أسابيع، أو ظهر حزن أو انعزال، فتحدث مع أمه، واطلبا مختصًا. لا نعرف السبب من المكالمة.</p>')
main+=sec('s-miss','إن فاتك موعد، أو انتهت <span>بغضب</span>',prose(f'سيحدث هذا. المهم ما بعده. ابدأ أنت{c("siegel wRP")}.')
 +cards([('1. اهدأ أولًا',f'لا ترسل شيئًا وأنت منفعل. ماء، أو مشي، ثم عد{c("siegel")}.'),
 ('2. قل ما فعلت',f'«قلتُ إني سأتصل ولم أتصل.» أو «رفعتُ صوتي، وهذا ضايقك.»{c("wRP")}'),
 ('3. بلا «لكن»',f'اعتذار يركز على ما أصابه. في دراسة على مراهقين، الاعتذار الدفاعي لم يختلف عن عدمه{c("robi")}.'),
 ('4. موعد جديد',f'حدد الموعد التالي ثم التزم به{c("ashley")}. إن لم يرد، اتركه وعد لاحقًا.')]))
main+=sec('s-adhd','تذكيرات لعقل <span>يتشتت</span>',prose(
 f'إن كان عندك ADHD، فالنية الطيبة وحدها قد لا تكفي. الذي يساعد كثيرين خطة محددة بصيغة «إذا حدث كذا، فسأفعل كذا»{c("goll")}. الأدلة على الناس عمومًا، وليست على الآباء ذوي ADHD.')
 +cards([('المنبّه','«إذا رنّ منبّه السابعة يوم الخميس، أترك ما في يدي وأتصل.»'),
 ('قبل المنبّه','منبّه ثانٍ قبله بعشر دقائق، لتخرج مما أنت غارق فيه.'),
 ('ورقة الهاتف','ورقة واحدة تحت الهاتف: البداية الثابتة، وآخر شيء حكاه.'),
 ('بعد المكالمة','«إذا أغلقتُ الخط، أكتب سطرًا واحدًا عما قال.» تسأل عنه المرة القادمة.'),
 ('إن نسيت','لا تجلد نفسك. اعتذر وأرسل الموعد الجديد في الدقيقة نفسها.'),
 ('عند الانقطاع','إن كانت الشبكة غير مضمونة، اتفقا على بديل: رسالة صوتية مسجلة يسمعها متى شاء.')]))
main+=sec('s-mother','مع <span>أمه</span>',prose(f'هي من تحمل اليوم كله. ابدأ موعدكما بالشكر وبسؤال: «ما أثقل شيء هذا الأسبوع؟»{c("sayers")}.')
 +cards([('فريق واحد',f'قل للطفل: «أمك وأنا سنتعامل مع هذا.»{c("ashley")}'),
 ('لا قرار وحدك',f'لا تعلن عقوبة أو وعدًا كبيرًا قبل أن تتشاورا{c("ashley sayers")}.'),
 ('اسأل ولا تصحّح',f'أنت لا ترى كل شيء. «ماذا جرّبتِ؟» قبل «كان يجب أن…»{c("sayers")}.'),
 ('قواعد قليلة',f'ثلاث قواعد متفق عليها، يقولها الاثنان بالكلمات نفسها{c("wUF")}.')])
 +mpairs([('«أنتِ لا تعرفين كيف تتعاملين معه»','«يبدو أن الأسبوع كان صعبًا. من أي شيء أبدأ معكِ؟»'),
 ('«ماذا تريدين مني وأنا هنا؟»','«سآخذ متابعة المدرسة هذا الشهر كلها.»')]))
main+=sec('s-you','وأنت <span>أيضًا</span>',f'<div class="care"><p style="margin:0">قد تحمل شوقًا أو ذنبًا أو عجزًا. لا تحمل ذلك وحدك، ولا تجعل طفلك هو من يواسيك{c("ashley")}.</p>'+ul([
 'صديق واحد أو أب في ظرف قريب، تكلمه بصدق.',
 'مختص نفسي، ولو عن بُعد، إن طال الحزن أو اشتد.',
 '<b>إن جاءتك فكرة أن تؤذي نفسك، أو تمنّيت ألا تستيقظ،</b> اتصل بالطوارئ في بلدك أو بمختص الآن، وأخبر شخصًا قريبًا.'])+'</div>')
main+=sec('s-honest','بصراحة: ماذا <span>نعرف</span>؟','<div class="honest">'+ul([
 f'الأدلة على نوع المشاركة من أسر منفصلة أو عسكرية. قرأنا ملخص التحليل الكبير، لا نصه كاملًا{c("adam")}.',
 'خطوات هذا الدليل من الكتب ومن استنتاجنا. لم نجد تجربة تختبرها واحدة واحدة.',
 'لم نجد دراسة على أب بعيد لطفل لديه ADHD.',
 'كتاب الأب البعيد كُتب في 2008، ومعظمه عن الطلاق والسفر، وتقنياته قديمة.',
 'صعوبة الطفل قد تكون من ADHD، أو من الضغط والبُعد، أو منهما. المكالمة لا تفصل بينها، والمختص يساعد.',
 'الدليل بانتظار مراجعة مختص.'])+'</div>')
js='''(function(){
var ids=['day','cue','ask1'],f=ids.map(function(i){return document.getElementById(i);}),o=document.getElementById('planOut'),cp=document.getElementById('planCopy'),t='';
try{var sv=JSON.parse(localStorage.getItem('far-parent-plan')||'[]');f.forEach(function(x,i){if(sv[i])x.value=sv[i];});}catch(e){}
function u(){var v=f.map(function(x){return x.value.trim();});
t=v[0]?'أتصل: '+v[0]+'.'+(v[1]?' إذا جاء «'+v[1]+'» أترك ما في يدي.':'')+(v[2]?' وأسأل عن: '+v[2]+'.':''):'';
o.textContent=t||'ستظهر خطتك هنا.';try{localStorage.setItem('far-parent-plan',JSON.stringify(v));}catch(e){}}
f.forEach(function(x){x.addEventListener('input',u);});u();
cp.addEventListener('click',function(){if(!t)return;try{navigator.clipboard.writeText(t).then(function(){cp.textContent='نُسخت';setTimeout(function(){cp.textContent='انسخ الخطة';},1800);},function(){});}catch(e){}});
})();'''
h=page('far-parent','أب من بعيد','school',
 [('s-what','ما الذي يصنع الفرق'),('s-steps','سبع خطوات'),('s-silent','حين لا يريد الكلام'),('s-miss','بعد موعد فائت'),('s-adhd','تذكيرات'),('s-mother','مع أمه'),('s-you','وأنت أيضًا'),('s-honest','ماذا نعرف'),('s-print','ورقة الثلاجة'),('s-refs','المصادر')],
 'دليل للأب البعيد عن بيته',('united-front','الدراسة الأصلية في ADHD Wiki'),'أب <em>من بعيد</em>',
 'المسافة تأخذ أشياء كثيرة. لكنها لا تأخذ كل شيء. هنا خطوات صغيرة تبقيك حاضرًا في يوم طفلك، وتخفف عن أمه.',
 hero,[('قصير','دقائق تقدر على تكرارها.'),('بلا محاسبة','المكالمة مكان للقرب.'),('بصراحة','نقول ما ثبت وما لم يثبت.')],
 main,'لا يحتاج طفلك إلى مكالمة مثالية. يحتاج أن يعرف أنك ستعود إليه في الموعد القادم.',
 'الدليل مبني على دراستي <a href="../#/concept/united-front">تنسيق الوالدين</a> و<a href="../#/concept/repair">الإصلاح</a> في موقع ADHD Wiki.',R,js)
h=h.replace('data-key="far-parent"','data-key="far-parent" data-g="m"')
open(G+'far-parent.html','w').write(h)
