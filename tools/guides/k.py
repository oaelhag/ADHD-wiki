from lib import *
R={"taylor":{"t":"Taylor JF. The survival guide for kids with ADHD. Updated ed. Minneapolis: Free Spirit; 2013."},
"shapiro":{"t":"Shapiro LE. The ADHD workbook for kids: helping children gain self-confidence, social skills & self-control. Oakland (CA): Instant Help Books; 2010."},
"wER":wiki("تنظيم الانفعال","emotion-regulation"),"wST":wiki("الوصمة","stigma"),
"betan":{"t":"Betancourt JL, Alderson RM, Roberts DK, Bullard CC. Self-esteem in children and adolescents with and without ADHD: a meta-analytic review. Clin Psychol Rev. 2024. doi:10.1016/j.cpr.2024.102394","u":"https://doi.org/10.1016/j.cpr.2024.102394"}}
hero='''<div class="light" id="light">
<div class="box" role="group" aria-label="إشارة المشاعر">
<button type="button" class="r" data-i="0" aria-pressed="false" aria-label="أحمر">أحمر</button>
<button type="button" class="y" data-i="1" aria-pressed="false" aria-label="أصفر">أصفر</button>
<button type="button" class="g" data-i="2" aria-pressed="false" aria-label="أخضر">أخضر</button>
</div>
<div class="say" id="say" aria-live="polite"><b>أي لون أنت الآن؟</b><p>اضغط على اللون.</p></div>
</div>'''
main=sec('s-know','أشياء <span>تهمك</span>',cards([
 ('أنت لست كسولًا ولا غبيًا','ADHD يعني أن الانتباه، أو الانتظار، أو الجلوس بهدوء أصعب عليك من غيرك. هذا ليس عيبًا فيك.'),
 ('لست السبب في مشاكل الكبار','إن كان في البيت تعب أو حزن أو سفر، فهذا ليس ذنبك.'),
 ('لا تصلح كل شيء وحدك','النظارة تساعد من لا يرى جيدًا. والأدوات تساعدك أنت أيضًا.'),
 ('الخطأ مسموح','الذي يتعلم يخطئ. المهم ماذا تفعل بعده.')]))
main+=sec('s-one','الأداة 1: <span>إشارة المرور</span>','''<div class="prose"><p>المشاعر القوية ليست سيئة. لكنها تأتي بسرعة. الإشارة تساعدك أن تلاحظها قبل أن تكبر.</p></div>
<div class="lanes">
<div class="lane g"><b>أخضر</b><p>أنا بخير. أكمل.</p></div>
<div class="lane y"><b>أصفر</b><p>بدأت أتضايق. أتوقف، وآخذ أنفاسًا بطيئة، وأقول: «أستطيع أن أنتظر».</p></div>
<div class="lane r"><b>أحمر</b><p>سأنفجر! أضم يدي، وأسكت، وأمشي إلى مكاني الهادئ.</p></div>
</div>
<div class="tool breathe"><h3>تدرّب على النفَس</h3><div class="ball" id="ball"><span id="btxt">جاهز؟</span></div>
<p style="text-align:center;margin:0"><button class="btn" id="bgo" type="button">ابدأ 5 أنفاس</button></p>
<p class="hint" style="text-align:center">تدرّب وأنت هادئ. إن دخت أو لم يعجبك، فتوقف.</p></div>''')
main+=sec('s-two','الأداة 2: <span>أحتاج استراحة</span>','''<div class="prose"><p>حين تصل إلى الأصفر، لا تهرب ولا تصرخ. قل هذه الجملة:</p></div>
<p class="bigsay">«بدأت أتضايق. أحتاج خمس دقائق، ثم أرجع.»</p>
<div class="three"><div><b>1. قلها</b>بصوت عادي، أو أشر بيدك.</div><div><b>2. اذهب</b>إلى مكان اتفقت عليه مع أهلك.</div><div><b>3. ارجع</b>فعلًا. هكذا يصدقونك في المرة القادمة.</div></div>
<p class="note">اتفق مع أهلك على الجملة والمكان <b>قبل</b> أن تحتاجهما.</p>''')
main+=sec('s-after','وإن <span>انفجرت</span>؟','''<div class="three"><div><b>اهدأ</b>اشرب ماء. خذ وقتك.</div><div><b>أصلح</b>قل: «أنا صرخت. كيف أصلحها؟» رتّب، أو ساعد، أو اعتذر.</div><div><b>فكّر</b>ما الذي حدث قبلها؟ ماذا أجرّب المرة القادمة؟</div></div>
<p class="bigsay" style="font-size:22px">فعلت شيئًا غير جيد. هذا لا يعني أنك شخص سيئ.</p>''')
opt=['أشرب ماء','أتنفس ببطء','أمشي أو أقفز','أرسم','أسمع شيئًا هادئًا','أضغط على كرة','أجلس وحدي قليلًا','أكلم أحدًا','ألعب مع قطة أو حيوان','أكتب ما ضايقني']
main+=sec('s-card','اصنع <span>بطاقتك</span>',f'''<div class="tool" id="cardTool" style="margin-top:0"><h3>ماذا يهدّئك أنت؟ اختر ثلاثة</h3>
<div class="chips" id="opts">{''.join(f'<button type="button" class="chip" style="--c:{["#0b7676","#6552bd","#c9402d","#2b6fae","#237a51"][i%5]}" aria-pressed="false">{x}</button>' for i,x in enumerate(opt))}</div>
<label for="place">مكاني الهادئ</label><input type="text" id="place" placeholder="مثل: كرسي النافذة">
<label for="person">أكلّم</label><input type="text" id="person" placeholder="أمي، أبي على الهاتف، خالي">
<div class="mycard" aria-live="polite"><b>بطاقتي</b><p>حين أتضايق: <span id="cA">...</span></p><p>مكاني: <span id="cP">...</span></p><p>أكلّم: <span id="cT">...</span></p></div>
<p class="hint">تبقى البطاقة على هذا الجهاز فقط. انسخها بيدك على الورقة، وعلّقها.</p></div>''')
main+=sec('s-talk','كلّم <span>شخصًا كبيرًا</span>','''<div class="care"><p style="margin:0">كلّم شخصًا كبيرًا تثق به، في البيت أو المدرسة أو على الهاتف، إذا:</p><ul>
<li>كنت حزينًا أو خائفًا أيامًا كثيرة.</li>
<li>ضايقك أحد، أو ضربك، أو طلب منك سرًا يزعجك.</li>
<li>فكرت أن تؤذي نفسك، أو تمنيت ألا تكون موجودًا. <b>قل ذلك الآن، حالًا، لشخص كبير. هذا ليس ذنبك.</b></li></ul>
<p style="margin:12px 0 0">إن لم يسمعك الأول، فاذهب إلى شخص آخر. واستمر حتى يساعدك أحد.</p></div>''')
main+=sec('s-adults','للكبار <span>فقط</span>','<div class="honest">'+ul([
 'اقرؤوه معه في جلستين أو ثلاث. لا تعطوه الدليل كعقاب بعد انفجار.',
 f'إشارة المرور وطلب الاستراحة من كتاب تيلور للأطفال{c("taylor")}. وفكرة الحديث المشجع للنفس عنده وعند شابيرو{c("taylor shapiro")}. والصياغة هنا من إعدادنا.',
 f'لم نجد تجربة تختبر هاتين الأداتين وحدهما. والكتب تختلف: هل تنتقل مهارات التهدئة إلى لحظة الغضب؟{c("wER")} لذلك ذكّروه بهدوء، ولا تلوموه إن نسي.',
 f'تقدير الذات أقل في المتوسط عند أطفال ADHD{c("betan")}. انتبهوا للألقاب، ولو مزاحًا{c("wST")}.',
 'حين يطلب الاستراحة فاقبلوها. إن رُفضت كثيرًا فقد لا يطلبها.',
 'إن لم يُشخَّص الطفل، فالأدوات تصلح له أيضًا. لا تستعملوا كلمة ADHD لقبًا له.',
 'إن تكلم عن إيذاء نفسه: ابقوا معه، واتصلوا بالطوارئ أو بمختص فورًا.',
 'هذا الدليل لم يراجعه مختص بعد.'])+'</div>')
js='''(function(){
var T=[['أحمر: سأنفجر','ضم يديك. اسكت. امشِ إلى مكانك الهادئ.'],['أصفر: بدأت أتضايق','توقف. أنفاس بطيئة. وقل: «أحتاج خمس دقائق، ثم أرجع».'],['أخضر: أنا بخير','ممتاز. هذا أفضل وقت لتتدرّب على الأدوات.']];
var bs=[].slice.call(document.querySelectorAll('#light button')),say=document.getElementById('say');
bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.setAttribute('aria-pressed',x===b);});var t=T[+b.dataset.i];say.innerHTML='<b>'+t[0]+'</b><p>'+t[1]+'</p>';});});
var ball=document.getElementById('ball'),bt=document.getElementById('btxt'),go=document.getElementById('bgo'),tm=null;
function stop(m){clearTimeout(tm);tm=null;ball.className='ball';bt.textContent=m;go.textContent='ابدأ 5 أنفاس';}
go.addEventListener('click',function(){if(tm){stop('جاهز؟');return;}go.textContent='توقف';var n=0;
 (function inn(){if(n===5){stop('أحسنت');return;}n++;ball.className='ball in';bt.textContent='خذ نفَسًا '+n;tm=setTimeout(function(){ball.className='ball outb';bt.textContent='أخرجه ببطء';tm=setTimeout(inn,5000);},4000);})();});
var K='kid-card',st={a:[],p:'',t:''};try{st=Object.assign(st,JSON.parse(localStorage.getItem(K)||'{}'));}catch(e){}
var ch=[].slice.call(document.querySelectorAll('#opts .chip')),pl=document.getElementById('place'),pe=document.getElementById('person');
function r(){ch.forEach(function(c){c.setAttribute('aria-pressed',st.a.indexOf(c.textContent)>=0);});
 document.getElementById('cA').textContent=st.a.join('، ')||'...';document.getElementById('cP').textContent=st.p||'...';document.getElementById('cT').textContent=st.t||'...';try{localStorage.setItem(K,JSON.stringify(st));}catch(e){}}
ch.forEach(function(c){c.addEventListener('click',function(){var i=st.a.indexOf(c.textContent);if(i>=0)st.a.splice(i,1);else{if(st.a.length===3)st.a.shift();st.a.push(c.textContent);}r();});});
pl.value=st.p;pe.value=st.t;pl.addEventListener('input',function(){st.p=pl.value.trim();r();});pe.addEventListener('input',function(){st.t=pe.value.trim();r();});r();
})();'''
css='''body.kid{font-size:19px}
body.kid .hero{background:linear-gradient(160deg,color-mix(in srgb,var(--sun) 32%,var(--bg)),var(--bg) 75%)}
.light{display:flex;gap:20px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:30px;padding:18px}
.light .box{background:#17324d;border-radius:26px;padding:12px;display:grid;gap:10px;flex:none}
.light button{width:74px;height:74px;border-radius:50%;border:0;cursor:pointer;font-family:var(--disp);font-weight:600;font-size:17px;color:#17324d;opacity:.45;transition:opacity .2s,transform .2s}
.light button[aria-pressed=true]{opacity:1;transform:scale(1.08)}
.light .r{background:#ff8d7c}.light .y{background:#f7c862}.light .g{background:#6fd0a0}
.light:not(:has([aria-pressed=true])) button{opacity:.9}
.say b{font-family:var(--disp);font-size:24px}.say p{margin:4px 0 0}
.lanes{display:grid;gap:12px;margin-top:14px}.lane{border-radius:22px;padding:14px 20px;border-inline-start:14px solid var(--k);background:color-mix(in srgb,var(--k) 18%,var(--card));break-inside:avoid}
.lane b{font-family:var(--disp);font-size:22px}.lane p{margin:0}.lane.g{--k:#3fae78}.lane.y{--k:#eab03a}.lane.r{--k:#ee6a58}
.ball{width:150px;height:150px;margin:26px auto 34px;border-radius:50%;background:color-mix(in srgb,var(--sea) 30%,var(--card));display:grid;place-items:center;text-align:center;font-weight:600;transition:transform 1s}
.ball.in{transform:scale(1.28);transition:transform 4s ease-in-out}.ball.outb{transform:scale(.9);transition:transform 5s ease-in-out}
.bigsay{font-family:var(--disp);font-weight:800;font-size:clamp(24px,5vw,34px);line-height:1.5;color:var(--sea);background:var(--card);border:3px solid var(--sea);border-radius:28px 28px 28px 6px;padding:16px 24px;margin:16px 0}
.three{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin:14px 0}.three>div{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:14px 20px;break-inside:avoid}
.three b{display:block;font-family:var(--disp);font-size:22px;color:var(--lilac)}
.mycard{border:3px dashed var(--sun);border-radius:24px;padding:14px 20px;margin-top:16px}.mycard b{font-family:var(--disp);font-size:24px}.mycard p{margin:4px 0}.mycard span{font-weight:600;color:var(--sea)}'''
open(G+'kid-tools.html','w').write(page('kid-tools','أدواتي أنا','kid',
 [('s-know','أشياء تهمك'),('s-one','إشارة المرور'),('s-two','أحتاج استراحة'),('s-after','إن انفجرت'),('s-card','بطاقتك'),('s-talk','كلّم كبيرًا'),('s-print','للطباعة'),('s-adults','للكبار')],
 'دليل لك أنت · من 9 إلى 12 سنة تقريبًا',('emotion-regulation','للكبار: الدراسة الأصلية'),'أدواتي <em>أنا</em>',
 'أحيانًا تغضب بسرعة، أو تنسى، أو لا تستطيع أن تنتظر. هنا أداتان فقط. جرّب واحدة اليوم.',
 hero,[('قصير','تقرؤه في عشر دقائق.'),('أنت تختار','ما لا يعجبك اتركه.'),('لك وحدك','ليس امتحانًا، ولا أحد يعطيك درجة.')],
 main,'أنت تتعلم. وهذا يكفي اليوم.','دليل للأطفال من موقع ADHD Wiki.',R,js,css))
