from lib import *
def wk(k,ar): return wiki(ar,k)
R={
"wSC":wk("screens","الشاشات"),"wSL":wk("sleep","النوم"),
"saline":{"t":"Saline S. What your ADHD child wishes you knew: working together to empower kids for success in school and life. New York: TarcherPerigee; 2018. p. 201-20."},
"burdick":{"t":"Burdick D. ADHD: non-medication treatments and skills for children and teens. Eau Claire (WI): PESI Publishing; 2016. p. 161-3."},
"hiscock":{"t":"Hiscock H, Sciberras E, editors. Sleep and ADHD: an evidence-based guide to assessment and treatment. London: Academic Press; 2019. Chapter 11."},
"ws":{"t":"Webster-Stratton C. The incredible years: a trouble-shooting guide for parents of children aged 2-8 years. Seattle: Incredible Years; 2005. p. 231-9."},
"braaten":{"t":"Braaten E. Bright kids who couldn't care less. New York: Guilford Press; 2023. Chapter 4."},
"nat":{"t":"Natterson C. Decoding boys: new science behind the subtle art of raising sons. New York: Ballantine Books; 2020. Chapter 7."},
"aap":{"t":"American Academy of Pediatrics. Digital ecosystems, children, and adolescents: policy statement. Pediatrics. 2026. [News release read]","u":"https://www.aap.org/en/news-room/news-releases/aap/2026/american-academy-of-pediatrics-calls-for-creating-a-child-friendly-digital-world/"},
"eirich":{"t":"Eirich R, McArthur BA, Anhorn C, McGuinness C, Christakis DA, Madigan S. Association of screen time with internalizing and externalizing behavior problems in children 12 years or younger: a systematic review and meta-analysis. JAMA Psychiatry. 2022;79(5):393-405. doi:10.1001/jamapsychiatry.2022.0155","u":"https://jamanetwork.com/journals/jamapsychiatry/fullarticle/2790338"},
"ra":{"t":"Ra CK, Cho J, Stone MD, et al. Association of digital media use with subsequent symptoms of attention-deficit/hyperactivity disorder among adolescents. JAMA. 2018;320(3):255-63. doi:10.1001/jama.2018.8931","u":"https://pmc.ncbi.nlm.nih.gov/articles/PMC6553065/"},
"toledo":{"t":"Toledo-Vargas M, Chong KH, Maddren CI, et al. Parental technology use in a child's presence and health and development in the early years: a systematic review and meta-analysis. JAMA Pediatr. 2025;179(7):730-7. [Abstract read]","u":"https://jamanetwork.com/journals/jamapediatrics/article-abstract/2833506"},
}
def pstep(h,t,a,why=''):
    return step(h,t,a,why).replace('<b>جرّبي</b>','<b>جرّبوا</b>').replace('<b>تجنّبي</b>','<b>تجنّبوا</b>').replace('جرّبتُها','جرّبناها')
def psteps(l): return f'<div class="meter" aria-live="polite"><span id="mtxt">جرّبتم 0 من {len(l)}</span><div class="bar"><i id="mbar"></i></div></div>\n<div class="steps">\n'+'\n'.join(pstep(*x) for x in l)+'</div>'
def ppairs(l): return pairs(l).replace('جرّبي</small>','جرّبوا</small>')
F=[('base','وقت الشاشة اليومي','ساعة بعد الغداء'),('extra','وقت إضافي لمن يطفئ بهدوء','30 دقيقة'),('dock','أين تنام الأجهزة؟','رف في الصالة'),('free','أوقات بلا شاشات للجميع','الأكل، وقبل النوم'),('after','ماذا بعد الإطفاء؟','لعبة ورق معًا')]
hero='<div class="tool" style="margin-top:0" id="deal"><h3>اتفاق بيتنا</h3><p class="hint" style="margin:0">املؤوه مع طفلكم، لا قبله. يبقى في هذا المتصفح فقط.</p>'+''.join(f'<label for="{i}">{l}</label><input type="text" id="{i}" placeholder="{p}">' for i,l,p in F)+'<div class="out" id="dealOut" aria-live="polite">سيظهر الاتفاق هنا.</div><p style="margin:12px 0 0"><button class="btn" id="dealCopy" type="button">انسخوا الاتفاق</button></p></div>'
main=sec('s-why','هل الشاشة هي <span>السبب</span>؟',prose(
 f'لا نعرف دليلًا يثبت أن الشاشات تسبب ADHD. في تحليل كبير لأطفال حتى 12 سنة، كان ارتباط مدة الشاشة بأعراضه صغيرًا جدًا، وأضعف في الدراسات التي تابعتهم مع الوقت{c("eirich")}. وعند المراهقين ظهر ارتباط متواضع{c("ra")}.',
 f'فلا تلوموا أنفسكم، ولا تنتظروا أن يزول كل شيء بإطفاء الجهاز. ومع ذلك تستحق الشاشة تنظيمًا حين تأخذ من النوم والواجب والحركة{c("aap")}.'))
main+=sec('s-ask','قبل القاعدة: ثلاثة <span>أسئلة</span>',cards([
 ('ماذا تزاحم؟',f'النوم؟ الواجب؟ الحركة؟ الأصدقاء؟ ابدؤوا بما تأذى أكثر{c("aap")}.'),
 ('ماذا يشاهد أو يلعب؟',f'شاهدوا معه، أو العبوا لعبته مرة. اسألوه عنها{c("saline burdick")}.'),
 ('لماذا يلجأ إليها؟',f'ملل؟ قلق؟ صعوبة دراسة؟ وحدة؟ قد تكون عرضًا لا سببًا{c("braaten")}. وقد تكون عند طفل مرفوض مكان صداقة{c("saline")}.')])
 +f'<p class="note">ولا يوجد رقم متفق عليه لهذا العمر. أكاديمية طب الأطفال الأمريكية لا تضع حدًا زمنيًا، وتنظر إلى المحتوى وإلى ما تزاحمه الشاشة{c("aap")}.</p>')
main+=sec('s-steps','سبع خطوات <span>صغيرة</span>',prose('ابدؤوا بواحدة أو اثنتين لمدة أسبوعين.')+psteps([
 ('ادخلوا عالمه أولًا',f'عشر دقائق: «أرني لعبتك. ما الذي يعجبك فيها؟»{c("burdick saline")}.','أن يكون أول كلام عن الشاشة هو المنع.'),
 ('الأجهزة تنام خارج الغرف',f'مكان شحن واحد خارج غرف النوم، وموعد نوم لا تغيّره الشاشة{c("nat ws burdick")}. وأوقفوا المحتوى المثير قبل النوم.','سحب مفاجئ في ليلة غضب. اتفقوا على الموعد نهارًا.'),
 ('وقت أساسي معروف',f'وقت يومي ثابت يعرفه، ووقت إضافي قصير يكسبه من يطفئ بهدوء{c("saline")}.','تفاوض جديد كل يوم.','في هذه الطريقة لا يُسحب الوقت الأساسي بسبب السلوك العام. وبعض الكتب تعدّ الشاشة كلها امتيازًا.'),
 ('نهاية يراها قادمة',f'مؤقت أمامه، وتنبيه قبل 5 دقائق ثم قبل دقيقتين. إن أطفأ بهدوء فامدحوه ونفّذوا ما وعدتم{c("saline")}.','«أطفئ الآن» بلا مقدمة.'),
 ('الواجب قبلها',f'ضعوا الشاشة بعد الواجب، وفي جدول البيت المعلّق{c("ws burdick")}.','أن تصير الشاشة مساومة في كل سطر من الواجب.'),
 ('أوقات بلا شاشات للجميع',f'وجبة، أو ساعة عند اجتماع البيت{c("saline aap")}.','قاعدة على الطفل وحده.'),
 ('ابدؤوا بهواتفكم',f'قولوا: «سأضع هاتفي أيضًا». استعمال الأهل أمام الصغار ارتبط بوقت شاشة أكثر، وأغلب الدراسات دون الخامسة{c("toledo saline")}.','«أطفئ!» وأعيننا في الهاتف.')]))
main+=sec('s-off','حين ينتهي الوقت <span>ويغضب</span>',prose(f'التهديد الكبير الذي لا ينفَّذ يعلّمه ألا يصدّق. والعقوبة الطويلة، كشهر بلا جهاز، لا معنى لها عنده{c("saline")}. اختاروا نتيجة صغيرة متفقًا عليها، ويمكن أن تسألوه أن يقترحها{c("saline")}.')
 +ppairs([('«مئة مرة قلت لك! لا جهاز شهرًا!»','«انتهى الوقت. غدًا فرصة جديدة.»'),
 ('«أنت مدمن»','«التوقف صعب وسط اللعبة. ماذا يساعدك؟»'),
 ('«أطفئ فورًا»','«باقي خمس دقائق. أين يمكنك أن تحفظ اللعبة؟»')])
 +'<p class="note">وإن انفجر، فالسلامة أولًا، والكلام بعد الهدوء. التفاصيل في <a href="outbursts.html">دليل الانفجار</a>. الجمل أعلاه اقتراح منا ولم تُختبر.</p>')
main+=sec('s-safe','الأمان: قولوه <span>قبل</span> أن يحدث',cards([
 ('ثلاث قواعد',f'لا أشارك كلمة السر، ولا معلوماتي، ولا ألتقي غريبًا من الإنترنت{c("saline")}.'),
 ('«لن أغضب»',f'«إن رأيت شيئًا مزعجًا أو وصلتك صورة عارية، أخبرني. لن أغضب ولن أعيّرك.»{c("nat")}'),
 ('لا ترسل ولا تعيد',f'لا يرسل صورة له إن طُلبت، ولا يعيد إرسال ما وصله أبدًا{c("nat")}.'),
 ('عند التهديد أو الابتزاز','لا رد ولا دفع. احتفظوا بالرسائل، وأبلغوا المنصة والجهة المختصة. (نصيحة عامة، ليست من الكتب.)')]))
main+=sec('s-help','متى نطلب <span>مساعدة</span>؟','<div class="care">'+ul([
 'يترك الدراسة أو أصدقاءه أو ما كان يحبه، ويقضي أغلب وقته على الشاشة.',
 'يستمر رغم ضرر واضح، أو تكون ردة فعله عند سحب الجهاز شديدة جدًا.',
 'يبقى نومه مضطربًا رغم ضبط الشاشات.',
 '<b>قلق أو حزن شديد، أو أي كلام عن إيذاء نفسه:</b> اطلبوا الطوارئ أو مختصًا فورًا، ولا تتركوه وحده.'])+f'<p style="margin:10px 0 0">هذه علامات لمراجعة مختص، لا تشخيص{c("wSC")}.</p></div>')
main+=sec('s-honest','بصراحة: ماذا <span>نعرف</span>؟','<div class="honest">'+ul([
 'لم نجد تجربة تثبت أن تقليل الشاشات يحسّن أعراض ADHD.',
 'لا كتاب بين ما قرأنا يخص الأعمار 9 إلى 12 وحدها. طريقة الوقت الأساسي والإضافي من خبرة مؤلفة، لا من تجربة.',
 f'بعض المصادر تقترح الامتناع فترة، وبعضها يفضّل التخفيف التدريجي{c("hiscock wSC")}.',
 'قرأنا بيان الأكاديمية الصحفي فقط.',
 'بعض الشاشات مقصود بها أن تبقيكم. صعوبة التوقف ليست ضعف تربية وحدها.',
 'الدليل بانتظار مراجعة مختص.'])+'</div>')
js='''(function(){
var ids=['base','extra','dock','free','after'],names=['وقتنا اليومي','الإضافي لمن يطفئ بهدوء','الأجهزة تنام في','بلا شاشات للجميع','بعد الإطفاء'],f=ids.map(function(i){return document.getElementById(i);}),o=document.getElementById('dealOut'),cp=document.getElementById('dealCopy'),t='';
try{var sv=JSON.parse(localStorage.getItem('screens-deal')||'[]');f.forEach(function(x,i){if(sv[i])x.value=sv[i];});}catch(e){}
function u(){var v=f.map(function(x){return x.value.trim();});t=v.map(function(x,i){return x?names[i]+': '+x+'.':'';}).filter(Boolean).join(' ');
o.textContent=t||'سيظهر الاتفاق هنا.';try{localStorage.setItem('screens-deal',JSON.stringify(v));}catch(e){}}
f.forEach(function(x){x.addEventListener('input',u);});u();
cp.addEventListener('click',function(){if(!t)return;try{navigator.clipboard.writeText(t).then(function(){cp.textContent='نُسخ';setTimeout(function(){cp.textContent='انسخوا الاتفاق';},1800);},function(){});}catch(e){}});
})();'''
h=page('screens','الشاشة بلا معركة','school',
 [('s-why','هل هي السبب؟'),('s-ask','ثلاثة أسئلة'),('s-steps','سبع خطوات'),('s-off','حين يغضب'),('s-safe','الأمان'),('s-help','متى نطلب مساعدة'),('s-honest','ماذا نعرف'),('s-print','ورقة الثلاجة'),('s-refs','المصادر')],
 'دليل للوالدين',('screens','الدراسة الأصلية في ADHD Wiki'),'الشاشة بلا <em>معركة</em>',
 'كل يوم نفس الشد: «خمس دقائق فقط». هنا طريقة أهدأ لطفل في عمر المدرسة: نفهم أولًا، ثم نتفق، ثم نجعل النهاية متوقعة.',
 hero,[('نفهم قبل أن نمنع','الشاشة قد تكون عرضًا.'),('اتفاق لا تهديد','قليل وواضح ونكتبه.'),('بصراحة','لا رقم سحري للوقت.')],
 main,'لا نريد بيتًا بلا شاشات. نريد بيتًا لا تأخذ فيه الشاشة النوم ولا العلاقة.',
 'الدليل تبسيط لدراسة <a href="../#/concept/screens">الشاشات</a> في موقع ADHD Wiki.',R,js)
h=h.replace('data-key="screens"','data-key="screens" data-g="p"')
assert 'wSL' in R
open(G+'screens.html','w').write(h)
