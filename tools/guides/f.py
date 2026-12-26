from lib import *
def wk(k,ar): return wiki(ar,k)
R={
"wSL":wk("sleep","النوم"),
"hiscock":{"t":"Hiscock H, Sciberras E, editors. Sleep and ADHD: an evidence-based guide to assessment and treatment. London: Academic Press; 2019. Chapters 3, 5, 8-10."},
"burdick":{"t":"Burdick D. ADHD: non-medication treatments and skills for children and teens. Eau Claire (WI): PESI Publishing; 2016. p. 198-216."},
"rapee":{"t":"Rapee RM, Wignall A, Spence SH, Cobham V, Lyneham HJ. Helping your anxious child. Oakland (CA): New Harbinger; 2022. Chapter 10."},
"paruthi":{"t":"Paruthi S, Brooks LJ, D'Ambrosio C, et al. Recommended amount of sleep for pediatric populations: a consensus statement of the American Academy of Sleep Medicine. J Clin Sleep Med. 2016;12(6):785-6.","u":"https://pmc.ncbi.nlm.nih.gov/articles/PMC4877308/"},
"trial":{"t":"Hiscock H, Sciberras E, Mensah F, et al. Impact of a behavioural sleep intervention on symptoms and sleep in children with attention deficit hyperactivity disorder, and parental mental health: randomised controlled trial. BMJ. 2015;350:h68. doi:10.1136/bmj.h68","u":"https://pmc.ncbi.nlm.nih.gov/articles/PMC4299655/"},
"cortese":{"t":"Cortese S, Faraone SV, Konofal E, Lecendreux M. Sleep in children with attention-deficit/hyperactivity disorder: meta-analysis of subjective and objective studies. J Am Acad Child Adolesc Psychiatry. 2009;48(9):894-908. [Abstract read]","u":"https://eprints.soton.ac.uk/380443"},
"carter":{"t":"Carter B, Rees P, Hale L, Bhattacharjee D, Paradkar MS. Association between portable screen-based media device access or use and sleep outcomes: a systematic review and meta-analysis. JAMA Pediatr. 2016;170(12):1202-8.","u":"https://pmc.ncbi.nlm.nih.gov/articles/PMC5380441/"},
}
def pstep(h,t,a,why=''):
    return step(h,t,a,why).replace('<b>جرّبي</b>','<b>جرّبوا</b>').replace('<b>تجنّبي</b>','<b>تجنّبوا</b>').replace('جرّبتُها','جرّبناها')
def psteps(l): return f'<div class="meter" aria-live="polite"><span id="mtxt">جرّبتم 0 من {len(l)}</span><div class="bar"><i id="mbar"></i></div></div>\n<div class="steps">\n'+'\n'.join(pstep(*x) for x in l)+'</div>'
def ppairs(l): return pairs(l).replace('جرّبي</small>','جرّبوا</small>')
hero='<div class="tool" style="margin-top:0" id="calc"><h3>متى ينبغي أن ينام؟</h3><p class="hint" style="margin:0">للأعمار 6 إلى 12: من 9 إلى 12 ساعة نوم.</p><label for="wake">متى يستيقظ للمدرسة؟</label><input type="time" id="wake" value="06:30"><div class="out" id="calcOut" aria-live="polite"></div></div>'
main=sec('s-why','لستم <span>وحدكم</span>',prose(
 f'أهل كثير من أطفال ADHD يشكون من النوم: تأخر، ومقاومة، وصعوبة في الصباح{c("cortese")}. ليس هذا دليلًا على أنكم قصّرتم.',
 f'النوم والأعراض يؤثر كل منهما في الآخر، ولا نعرف أيهما البداية{c("hiscock")}. لكن تحسين النوم يستحق المحاولة: في تجربة على 244 طفلًا، جلستان مع مختص ومكالمة خفضت مشكلات النوم الواضحة بعد 3 أشهر من 56% في المقارنة إلى 30%. وتحسنت أعراض ADHD قليلًا بتقرير الأهل، لا المعلمين{c("trial")}.'))
main+=sec('s-doctor','قبل أي خطة: علامات <span>للطبيب</span>','<div class="care">'+ul([
 'شخير عالٍ متكرر، أو توقف في النفس أثناء النوم.',
 'إحساس مزعج في الساقين مساءً يخف بالحركة.',
 'نعاس شديد نهارًا مع أنه ينام ساعات كافية.',
 'مشي أثناء النوم أو رعب ليلي متكرر.',
 'أرق جديد بعد بدء دواء أو تغييره.',
 '<b>حزن شديد أو قلق شديد أو أي كلام عن إيذاء نفسه:</b> الطوارئ أو مختص فورًا، ولا يُترك وحده.'])+f'<p style="margin:10px 0 0">بعضها أمراض نوم قد تشبه ADHD، ويفحصها الطبيب{c("hiscock wSL")}.</p></div>')
main+=sec('s-cause','لماذا <span>لا ينام</span>؟',prose('«لا ينام» له أسباب مختلفة، ولكل سبب علاج.')+cards([
 ('لا توجد حدود واضحة',f'كل ليلة تفاوض. يحتاج روتينًا وكلامًا واحدًا من الوالدين{c("hiscock")}.'),
 ('خائف أو قلق',f'يفكر أو يخاف الظلام. اسمعوا خوفه أولًا، وتدرجوا معه خطوة خطوة{c("hiscock rapee")}.'),
 ('ساعته متأخرة',f'لا ينعس مهما حاولتم. نقدّم الموعد قليلًا قليلًا مع ضوء الصباح{c("hiscock")}.'),
 ('تعب لا يظهر',f'بعض الأطفال يزيدون حركة حين ينعسون{c("hiscock burdick")}. هذا احتمال لا حكم.')]))
main+=sec('s-steps','سبع خطوات <span>صغيرة</span>',prose('ابدؤوا بالأولى والثانية. أضيفوا الباقي واحدة كل بضعة أيام.')+psteps([
 ('سجّلوا أسبوعين',f'وقت السرير، ووقت النوم، والاستيقاظات، والصباح، والشاشة{c("hiscock burdick")}.','الحكم من ليلة واحدة سيئة.'),
 ('ثبّتوا الاستيقاظ',f'الوقت نفسه تقريبًا كل يوم، حتى في العطلة{c("burdick hiscock")}.','نوم طويل يوم العطلة «للتعويض».'),
 ('روتين قصير بنفس الترتيب',f'30 إلى 60 دقيقة هادئة بنور خافت. مكتوب أو مرسوم ليراه{c("hiscock burdick")}.','أن يكون الروتين أوامر من غرفة أخرى. ابقوا قريبين.'),
 ('الأجهزة خارج الغرفة',f'وأوقفوا الشاشة قبل النوم بساعة على الأقل{c("hiscock burdick")}. وجود الجهاز في الغرفة وحده ارتبط بنوم أقصر{c("carter")}.','سحب مفاجئ عند السرير. اتفقوا نهارًا.'),
 ('غرفة للنوم',f'مظلمة وهادئة ومعتدلة البرودة، وبلا أضواء أجهزة{c("burdick")}. وإن خاف من الظلام فنور خافت، ثم خففوه بالتدريج.','غرفة النوم مكان للعقاب.'),
 ('صباح مضيء',f'ضوء النهار وحركة بعد الاستيقاظ{c("hiscock")}.','بدء اليوم بالصراخ. جهزوا الملابس من المساء.'),
 ('قدّموا الموعد بالتدريج',f'إن كان ينام متأخرًا، قدّموا الموعد نحو 15 دقيقة كل بضعة أيام{c("hiscock")}.','«من الليلة تنام الثامنة» وهو ينام منتصف الليل.')]))
main+=sec('s-night','بعد أن أطفأنا <span>النور</span>',ppairs([('«للمرة العاشرة، نم!»','«وقت النوم. أنا قريب. أمرّ عليك بعد خمس دقائق.»'),
 ('«لا يوجد شيء تخاف منه»','«أنت خائف. الليلة أجلس عند الباب، لا داخل الغرفة.»'),
 ('«ماء؟ حمّام؟ مرة أخرى؟»','«الماء بجانبك. الحمّام قبل النور. هذا اتفاقنا.»')])
 +prose(f'للطفل الذي يقوم كثيرًا دون خوف: أعيدوه بهدوء وبأقل كلام، وزيدوا المدة بين المرات{c("burdick")}. ويمكن نجمة لكل عشر دقائق هدوء في السرير{c("burdick")}.',
 f'أما الخائف فلا تتجاهلوه. اصنعوا معه سلّمًا: تجلسون قربه، ثم عند الباب، ثم خارج الغرفة{c("rapee")}.')
 +'<p class="note">الجمل أعلاه اقتراح منا ولم تُختبر.</p>')
main+=sec('s-med','الدواء <span>والميلاتونين</span>','<div class="care">'+ul([
 f'لا تبدؤوا ميلاتونين أو مكملًا أو دواء نوم من عندكم{c("wSL")}.',
 f'بعض أدوية ADHD قد تؤخر النوم. سجلوا ما تلاحظون، ولا تغيّروا الدواء أو وقته دون الطبيب{c("hiscock")}.'])+'</div>')
main+=sec('s-honest','بصراحة: ماذا <span>نعرف</span>؟','<div class="honest">'+ul([
 f'أثر البرنامج في التجربة تناقص: بعد 6 أشهر صار الفرق أصغر وغير مؤكد{c("trial")}. وكان مع مختص، لا من دليل مقروء.',
 'أغلب أدلة العادات المفردة من أطفال بلا ADHD.',
 f'ساعات النوم المذكورة توصية خبراء للأعمار 6 إلى 12{c("paruthi")}، وحاجة كل طفل تختلف.',
 'المصادر تختلف: ساعة أم ساعتان بلا شاشة؟ ولا دليل يحسم.',
 'مناداة الطفل ليلًا: بعض الكتب تقترح التجاهل، ولا يصلح للخائف.',
 'الدليل بانتظار مراجعة مختص.'])+'</div>')
js='''(function(){
var w=document.getElementById('wake'),o=document.getElementById('calcOut');
function f(m){m=((m%1440)+1440)%1440;var h=Math.floor(m/60),n=m%60,p=h<12?'صباحًا':'مساءً',x=h%12||12;return x+':'+(n<10?'0':'')+n+' '+p;}
try{var s=localStorage.getItem('sleep-wake');if(s)w.value=s;}catch(e){}
function u(){if(!w.value){o.textContent='أدخلوا وقت الاستيقاظ.';return;}var a=w.value.split(':'),m=+a[0]*60+ +a[1],late=m-540;
o.textContent='لينال 9 ساعات على الأقل، ينبغي أن يغفو قبل '+f(late)+'. ابدؤوا الروتين قبل الموعد الذي تختارونه بـ45 دقيقة تقريبًا. وإن كان ينام أبعد من ذلك كثيرًا، فقدّموا بالتدريج.';
try{localStorage.setItem('sleep-wake',w.value);}catch(e){}}
w.addEventListener('input',u);u();
})();'''
h=page('sleep','نوم أهدأ','school',
 [('s-why','لستم وحدكم'),('s-doctor','علامات للطبيب'),('s-cause','لماذا لا ينام'),('s-steps','سبع خطوات'),('s-night','بعد إطفاء النور'),('s-med','الدواء'),('s-honest','ماذا نعرف'),('s-print','ورقة الثلاجة'),('s-refs','المصادر')],
 'دليل للوالدين',('sleep','الدراسة الأصلية في ADHD Wiki'),'نوم <em>أهدأ</em>',
 'ليالٍ طويلة، وصباح صعب. هنا خطوات بسيطة لطفل في عمر المدرسة: نعرف السبب، ثم نثبّت الروتين.',
 hero,[('السبب أولًا','«لا ينام» له أسباب.'),('الثبات','الترتيب نفسه كل ليلة.'),('بصراحة','التحسن غالبًا متواضع، لكنه يستحق.')],
 main,'لا نحتاج ليلة مثالية. نحتاج ليلة متوقعة، يعرف فيها الطفل ما يأتي بعد ماذا.',
 'الدليل تبسيط لدراسة <a href="../#/concept/sleep">النوم</a> في موقع ADHD Wiki.',R,js)
h=h.replace('data-key="sleep"','data-key="sleep" data-g="p"')
open(G+'sleep.html','w').write(h)
