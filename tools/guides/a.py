from lib import *
R={
"wOD":wiki("العناد والتحدي","oppositional-defiant"),"wCW":wiki("لا يستطيع أم لا يريد؟","cant-vs-wont"),"wER":wiki("تنظيم الانفعال","emotion-regulation"),"wRP":wiki("الإصلاح بعد الخطأ","repair"),"wTO":wiki("العزل (Time-out)","time-out"),
"greene":{"t":"Greene RW. The explosive child: a new approach for understanding and parenting easily frustrated, chronically inflexible children. New York: Harper; 2014."},
"barkT":{"t":"Barkley RA, Robin AL, Benton CM. Your defiant teen: 10 steps to resolve conflict and rebuild your relationship. 2nd ed. New York: Guilford Press; 2014."},
"bark12":{"t":"Barkley RA. 12 principles for raising a child with ADHD. New York: Guilford Press; 2021."},
"siegel":{"t":"Siegel DJ, Bryson TP. No-drama discipline: the whole-brain way to calm the chaos and nurture your child's developing mind. New York: Bantam; 2014."},
"lyons":{"t":"Lyons R. Defusing explosive behavior in children with ADHD. 2023."},
"ws":{"t":"Webster-Stratton C. The incredible years: a trouble-shooting guide for parents of children aged 2-8 years. Seattle: Incredible Years; 2005."},
"dawson":{"t":"Dawson P, Guare R. Smart but scattered: the revolutionary \"executive skills\" approach to helping kids reach their potential. New York: Guilford Press; 2009."},
"saline":{"t":"Saline S. What your ADHD child wishes you knew: working together to empower kids for success in school and life. New York: TarcherPerigee; 2018."},
"faber":{"t":"Faber A, Mazlish E. How to talk so kids will listen & listen so kids will talk. 1980."},
"insideout":{"t":"Siegel DJ, Hartzell M. Parenting from the inside out: how a deeper self-understanding can help you raise children who thrive. New York: Tarcher; 2013."},
"mate":{"t":"Maté G. Scattered minds: the origins and healing of attention deficit disorder. 1999."},
"shaw":{"t":"Shaw P, Stringaris A, Nigg J, Leibenluft E. Emotion dysregulation in attention deficit hyperactivity disorder. Am J Psychiatry. 2014;171(3):276-93. doi:10.1176/appi.ajp.2013.13070966","u":"https://pmc.ncbi.nlm.nih.gov/articles/PMC4282137"},
"ollendick":{"t":"Ollendick TH, Greene RW, Austin KE, et al. Parent management training and collaborative & proactive solutions: a randomized control trial for oppositional youth. J Clin Child Adolesc Psychol. 2016;45(5):591-604.","u":"https://pmc.ncbi.nlm.nih.gov/articles/PMC4564364"},
"murrihy":{"t":"Murrihy RC, Drysdale SAO, Dedousis-Wallace A, et al. Community-delivered collaborative and proactive solutions and parent management training for oppositional youth: a randomized trial. Behav Ther. 2023;54(2):400-17. doi:10.1016/j.beth.2022.10.005","u":"https://opus.lib.uts.edu.au/handle/10453/172440"},
"kaminski":{"t":"Kaminski JW, Claussen AH. Evidence base update for psychosocial treatments for disruptive behaviors in children. J Clin Child Adolesc Psychol. 2017;46(4):477-99. doi:10.1080/15374416.2017.1310044","u":"https://pmc.ncbi.nlm.nih.gov/articles/PMC5600477"},
"robichaud":{"t":"Robichaud JM, Mageau GA, Kil H, McLaughlin C, Comeau N, Schumann K. Parental apologies as a potential determinant of adolescents' basic psychological needs satisfaction and frustration. J Exp Child Psychol. 2025;254:106204. doi:10.1016/j.jecp.2025.106204","u":"https://doi.org/10.1016/j.jecp.2025.106204"},
}
hero='''<div class="tool" style="margin-top:0" id="stageTool">
<h3>أين هو الآن؟</h3>
<p class="hint" style="margin:0 0 6px">اختاري المرحلة، لتظهر لكِ خطوة واحدة تناسبها.</p>
<div class="chips" role="group" aria-label="مرحلة الانفعال">
<button class="chip" style="--c:#a56a05" aria-pressed="false" data-s="0" type="button">بدأ يتوتر</button>
<button class="chip" style="--c:#c9402d" aria-pressed="false" data-s="1" type="button">انفجر</button>
<button class="chip" style="--c:#2b6fae" aria-pressed="false" data-s="2" type="button">بدأ يهدأ</button>
<button class="chip" style="--c:#237a51" aria-pressed="false" data-s="3" type="button">هدأ تمامًا</button>
</div>
<div class="out" id="stageOut" aria-live="polite">لا ترفعي سقف المطلوب من نفسك. مرحلة واحدة، وخطوة واحدة.</div>
</div>'''
main=sec('s-why','لماذا <span>يعاند</span>؟',
 prose(f'العناد سلوك، وليس طبعًا ثابتًا. والسلوك يمكن أن يتغير{c("wOD barkT")}.',
 f'قبل أن نسأل «لماذا لا يريد؟» نسأل: «هل يستطيع الآن؟». عند غرين، كثير من الانفجارات تأتي حين نطلب شيئًا تنقصه مهارته: كالانتقال من لعبة، أو تحمّل خيبة{c("greene")}. وعند باركلي، قد يعرف المطلوب ولا يقدر على تنفيذه لحظتها{c("bark12")}.',
 'ولا نعرف السبب عند طفلك تحديدًا. قد يكون ADHD، أو ضغطًا وتغييرًا كبيرًا في حياته، أو الاثنين، أو غير ذلك. المختص هو من يساعد على معرفته.')
 +cards([
 ('هل هو جائع أو متعب؟',f'ابدئي بالجسد: أكل، وماء، ونوم، وراحة بعد المدرسة. ثم اطلبي{c("siegel dawson")}.'),
 ('هل الطلب كبير؟','جرّبي نسخة أصغر، أو ابدآ معًا. إن نجح، فربما كان الطلب أكبر من قدرته الآن'+c("dawson")+'.'),
 ('هل قطعنا عليه شيئًا؟',f'الانتقال صعب على بعض الأطفال. أخبريه قبله بوقت، وبما سيأتي بعده{c("dawson")}.'),
 ('هل يخفي خوفًا؟','«لن أفعل» قد تعني «أخاف أن أفشل». اسأليه بهدوء عمّا يصعب عليه'+c("wCW")+'.'),
 ('هل تغيّر شيء حوله؟','انتقال، أو غياب، أو توتر في البيت. أحيانًا يظهر الحزن على شكل غضب. هذا احتمال نسأل عنه، وليس حكمًا.'),
 ('هل يتماسك خارج البيت؟',f'بعض الأطفال يضبطون أنفسهم في المدرسة، ثم ينهارون في البيت{c("dawson")}. هذا لا يعني أنه «يستقصدكِ».')])
 +f'<p class="note">تقدّر مراجعة علمية أن 25 إلى 45% من الأطفال المصابين بـADHD لديهم صعوبة في تنظيم الانفعال{c("shaw")}. أي أنها شائعة، وليست عند كل طفل.</p>')
main+=sec('s-steps','ثماني خطوات <span>صغيرة</span>',
 prose('ثلاث قبل الانفجار، واثنتان أثناءه، وثلاث بعده. اختاري <b>واحدة</b> هذا الأسبوع. الانفجار القادم لا يعني أنكِ فشلتِ.')+steps([
 ('قبل: اكتبي ما يتكرر',f'أسبوعين، سطر لكل مرة: متى؟ ماذا طُلب؟ كيف انتهى؟ ثم ابحثي عن النمط{c("barkT greene")}.','أن تكتبيها كقائمة ذنوب، أو أن تقرئيها عليه.'),
 ('قبل: اختاري معركة واحدة',f'اسألي: هل هذا مهم اليوم؟ وهل عندي طاقة لأتابعه؟ ما ليس مهمًا يؤجَّل الآن، بقرار منكِ{c("greene barkT")}.','أن تبدئي بالإصرار ثم تتراجعي لأنه صرخ. الأفضل أن تقرري التأجيل قبل الطلب.','غرين يسمي هذا «الخطة C»: تأجيل مقصود، وليس استسلامًا.'),
 ('قبل: التقطي أول إشارة',f'صوت يعلو، أو يد تنقبض، أو صمت مفاجئ. هذا وقت المساعدة: ماء، أو حركة، أو استراحة قصيرة{c("ws")}.','أن تنتظري حتى يصل إلى الذروة، أو أن تكرري الطلب بصوت أعلى.'),
 ('أثناء: اهدئي أنتِ، وقلّلي الكلام',f'نَفَس بطيء، وصوت أخفض، وجملة واحدة: «أنا هنا. نتكلم بعد قليل»{c("lyons siegel bark12")}.','المحاضرة، والأسئلة، والتهديد. لا يستطيع أن يفكر جيدًا في هذه اللحظة.'),
 ('أثناء: السلامة أولًا',f'أبعدي ما قد يؤذي، وخذي الإخوة إلى مكان آخر. ابقي قريبة إن كان قربك يهدّئه{c("ws lyons")}.','أن تطارديه بالكلام، أو أن تمسكيه بالقوة وأنتِ غاضبة. إن خفتِ على أحد فاطلبي مساعدة فورًا.','الكتب تختلف: ويبستر-ستراتون تبتعد قليلًا مع المراقبة، ولايونز تقول لا تتركيه وحده. جرّبي ما يهدّئ طفلك.'),
 ('بعد: الشعور مقبول، والأذى لا',f'حين يهدأ تمامًا: «كنتَ غاضبًا جدًا. الغضب مقبول، والضرب غير مقبول»{c("siegel lyons")}.','أن تبدئي الدرس وهو ما زال يرتجف أو يبكي.'),
 ('بعد: يُصلح ما أفسده',f'اسأليه: «ماذا نفعل لنصلحه؟» من كسر يساعد في الإصلاح أو التنظيف{c("saline faber")}.','انتزاع كلمة «آسف» بالقوة، أو عقاب كبير لا علاقة له بما حدث.'),
 ('بعد: حلّا المشكلة معًا',f'في وقت هادئ من يوم آخر، خذي المشكلة التي تتكرر أكثر، واستعملي الخطوات الثلاث في القسم التالي{c("greene")}.','أن تدخلي بحل جاهز وتطلبي منه الموافقة عليه.')]))
main+=sec('s-talk','حوار من <span>ثلاث خطوات</span>',
 prose(f'هذه طريقة غرين، ويسميها «الخطة B»{c("greene")}. تنجح أكثر في وقت هادئ، لا وسط الغضب. والمثال هنا من إعدادنا.')
 +'''<ol class="talk">
<li><b>اسمعي همّه</b><q>لاحظتُ أن إغلاق اللعبة صار صعبًا. ما الأمر؟</q><span>ثم اسكتي وانتظري. إن قال «لا أعرف»: «خذ وقتك».</span><q class="kid">أكون في وسط الجولة، وأخسر كل شيء.</q></li>
<li><b>قولي همّكِ أنتِ</b><q>ما يقلقني أن وقت النوم يتأخر، فتتعب في الصباح.</q><span>همّ واحد، بلا لوم. ولم نصل إلى الحل بعد.</span></li>
<li><b>ابحثا عن حل ينفعكما</b><q>هل عندك فكرة تجعلك لا تخسر الجولة، وتنام في موعدك؟</q><span>أعطيه الفرصة الأولى. الحل الجيد يستطيع كل منكما تنفيذه فعلًا.</span><q class="kid">أنظر إلى الساعة، ولا أبدأ جولة جديدة قبل النوم بربع ساعة.</q></li>
</ol>
<p class="note">واختمي بجملة: «إن لم ينفع، نتكلم مرة أخرى». قد لا تنجح المحاولة الأولى، وهذا متوقع. وإن رفض الكلام اليوم فاتركيه، وعودي في يوم آخر.</p>''')
main+=sec('s-words','جمل <span>جاهزة</span>',prose('كتبناها لهذا الدليل. غيّريها لتشبه صوتكِ.')+pairs([
 ('«كم مرة قلت لك؟!»','«خطوة واحدة الآن: ضع الجهاز على الطاولة.»'),
 ('«اهدأ حالًا!»','«أنا هنا. نتكلم حين تكون مستعدًا.»'),
 ('«أنت عنيد مثل…»','«أرى أن هذا صعب عليك الآن.»'),
 ('«لا شيء يستحق كل هذا!»','«هذا ضايقك كثيرًا.»'),
 ('«إن لم تفعل فسترى!»','«هذا لا أستطيع أن أسمح به. نستريح، ثم نكمل.»')]))
main+=sec('s-you','وإن <span>صرختِ أنتِ</span>؟',
 prose('يحدث هذا في بيوت كثيرة، خصوصًا مع التعب. ما زال بإمكانكِ أن تعودي وتصلحي.')
 +cards([('اهدئي أولًا',f'ماء، أو مشي قصير، أو نَفَس. لا أحد يُصلح وهو في قمة الغضب{c("insideout")}.'),
 ('سمّي ما فعلتِ',f'«صرختُ، وهذا أزعجك. أنا آسفة.» ثم اسمعي رده{c("wRP robichaud")}.'),
 ('بلا «لكنك»',f'في تجربة على مراهقين، الاعتذار الذي يدافع عن النفس لم يكن أفضل من عدم الاعتذار{c("robichaud")}.')])
 +'<p class="note">وإن كان الصراخ يتكرر لأنكِ مستنزفة، فالمشكلة في الحمل لا فيكِ. <a href="mother-burnout.html" style="font-weight:600">افتحي دليل «لا تنطفئي»</a>.</p>')
main+=sec('s-differ','أين <span>تختلف</span> الكتب؟',
 f'''<div class="two"><div><b>قواعد ومكافآت وعواقب</b>باركلي وتدريب الوالدين: مدح، ومكافأة قريبة، وعاقبة قصيرة وثابتة{c("barkT bark12")}. هذا النوع من البرامج له أدلة كثيرة حتى عمر 12 سنة{c("kaminski")}.</div>
<div><b>حل المشكلة معًا</b>غرين: ينقصه مهارة لا رغبة، والعقاب قد يصعّد الانفجار{c("greene")}. وماتيه يقدّم العلاقة على ضبط السلوك{c("mate")}.</div></div>
<div class="stats"><div class="stat"><div class="big">134</div><p>طفلًا ويافعًا (7–14 سنة) لديهم اضطراب العناد جرّبوا الطريقتين مع معالجين. بعد العلاج لم يعد نحو النصف في <b>كل</b> مجموعة يستوفي التشخيص. لم تتفوق واحدة على الأخرى{c("ollendick")}. ودراسة لاحقة وصلت إلى نتيجة قريبة{c("murrihy")}.</p></div></div>
<p class="note">المعنى العملي: لا يلزمكِ أن تختاري فريقًا. اختاري طريقة يقدر بيتكم على الثبات عليها. وإن كان العزل (time-out) يزيد خوفه أو غضبه فتوقفي عنه{c("wTO")}.</p>''')
main+=sec('s-help','متى <span>نستشير</span> مختصًا؟',f'<div class="care"><p style="margin:0">لا تنتظري إن لاحظتِ شيئًا من هذا{c("wOD wCW wRP")}:</p>'+ul([
 'كلام عن الموت أو إيذاء نفسه، ولو كان مزاحًا. اتصلي بالطوارئ أو بمختص فورًا، ولا تتركيه وحده.',
 'عنف يؤذي أحدًا، أو تهديد بسلاح، أو هروب من البيت.',
 'تغيّر مفاجئ في سلوكه، أو بعد مرض أو فقد أو حدث مخيف.',
 'شك في تنمر أو إساءة.',
 'انفجارات تزيد رغم أسابيع من المحاولة، أو تعطّل المدرسة والبيت.',
 'خوفكِ أنتِ من أن تؤذيه، أو أن يؤذيكِ. اطلبي عونًا اليوم.'])
 +'<p style="margin:14px 0 0;font-size:16px;color:var(--soft)">واسألي المختص عن «تدريب الوالدين». وأي سؤال عن الدواء فهو للطبيب.</p></div>')
main+=sec('s-honest','بصراحة: ماذا <span>نعرف</span>؟','<div class="honest">'+ul([
 f'أقوى الأدلة لبرامج كاملة مع مدرّب، وليست لنصيحة واحدة من دليل{c("kaminski")}.',
 f'لا نعرف دراسة تحسم: نبقى قربه وقت الانفجار أم نبتعد قليلًا؟{c("wER")}',
 f'خطوات التهدئة هنا من اتفاق الكتب وخبرة مؤلفيها. وكتاب ويبستر-ستراتون لأطفال بين 2 و8 سنوات، فأخذنا منه المبدأ لا التفاصيل{c("ws")}.',
 f'دراستا مقارنة الطريقتين شارك فيهما غرين نفسه، صاحب إحداهما{c("ollendick murrihy")}.',
 'الدراسات التي بُني عليها الدليل ما زالت بانتظار مراجعة مختص.'])+'</div>')
js='''(function(){var S=[
['المس أول إشارة','اعرضي ماء أو حركة أو استراحة قصيرة. قلّلي الطلبات الآن.','«تبدو متضايقًا. استراحة خمس دقائق؟»'],
['سلامة وهدوء','أبعدي ما يؤذي، وأبعدي الإخوة. صوت منخفض، ثم سكوت.','«أنا هنا. نتكلم بعد قليل.»'],
['لا تستعجلي','ابقي قريبة بلا أسئلة. ماء، أو جلوس هادئ. لا درس الآن.','«خذ وقتك.»'],
['الآن يمكن الكلام','سمّي الشعور، واذكري الحد، ثم اسأليه كيف يصلح ما حدث.','«كنتَ غاضبًا، وهذا مقبول. الكسر غير مقبول. كيف نصلحه؟»']];
S[0][0]='التقطي أول إشارة';
var o=document.getElementById('stageOut'),b=[].slice.call(document.querySelectorAll('#stageTool .chip'));
b.forEach(function(x){x.addEventListener('click',function(){b.forEach(function(y){y.setAttribute('aria-pressed',y===x);});var s=S[+x.dataset.s];o.innerHTML='<b>'+s[0]+'</b><br>'+s[1]+'<br><b>قولي:</b> '+s[2];});});})();'''.replace("['المس أول إشارة'","['التقطي أول إشارة'").replace("S[0][0]='التقطي أول إشارة';\n","")
css='''.talk{list-style:none;counter-reset:t;margin:18px 0 0;padding:0;display:grid;gap:14px}
.talk li{counter-increment:t;background:var(--card);border:1px solid var(--line);border-radius:24px;padding:18px 22px;display:grid;gap:8px;break-inside:avoid}
.talk li>b{font-family:var(--disp);font-size:22px;color:var(--sea)}.talk li>b::before{content:counter(t) ". "}
.talk q{quotes:"«" "»";background:color-mix(in srgb,var(--sea) 13%,var(--card));border-radius:16px 16px 16px 4px;padding:8px 16px;justify-self:start}
.talk q.kid{background:color-mix(in srgb,var(--sun) 22%,var(--card));justify-self:end;border-radius:16px 16px 4px 16px}
.talk span{color:var(--soft);font-size:16px}'''
open(G+'outbursts.html','w').write(page('outbursts','حين يعاند أو ينفجر','home',
 [('s-why','لماذا؟'),('s-steps','ثماني خطوات'),('s-talk','حوار بثلاث خطوات'),('s-words','جمل جاهزة'),('s-you','إن صرختِ أنتِ'),('s-differ','اختلاف الكتب'),('s-help','متى أستشير مختصًا'),('s-print','ورقة الثلاجة'),('s-refs','المصادر')],
 'دليل للأمهات · لطفل بعمر 11 سنة تقريبًا',('oppositional-defiant','الدراسة الأصلية في ADHD Wiki'),
 'حين يعاند <em>أو ينفجر</em>',f'طلب صغير يتحول إلى صراخ، ثم يندم هو وتتعبين أنتِ. هذا لا يعني أنه سيئ، ولا أنكِ أخطأتِ في تربيته. هنا ما يمكن فعله قبل اللحظة، وأثناءها، وبعدها{c("wOD wER")}.',
 hero,[('بلا لوم','لا له ولا لكِ. نبحث عمّا يصعب، لا عمّن أخطأ.'),('خطوة واحدة','لا تجرّبي الدليل كله. واحدة هذا الأسبوع تكفي.'),('بصراحة','حيث تختلف الكتب، نعرض الرأيين.')],
 main,'لا يلزم أن تنتهي كل لحظة صعبة بشكل جيد. يكفي أن تعودا إلى بعضكما بعدها.',
 'الدليل تبسيط لدراسات <a href="../#/concept/oppositional-defiant">العناد</a> · <a href="../#/concept/cant-vs-wont">لا يستطيع أم لا يريد</a> · <a href="../#/concept/emotion-regulation">تنظيم الانفعال</a> · <a href="../#/concept/repair">الإصلاح</a> في موقع ADHD Wiki.',R,js,css))
