# ---------------- DEMAND RUN 24 (29 Nov 2026): padel for over 50s + starter planner, padel nutrition + match-day fuel planner, mixed doubles merge ----------------
# Executed from demand22.py (shares page(), quick(), href(), e(), AD, go(), AFF_ATTR, AFF_NOTE, _bq2, _cards).

# ---------- 1. PADEL FOR OVER 50s / SENIORS (starter planner) ----------
# Evidence: 'padel over 50 / older players' 28 Nov 2026: LTA Padel 'Padel for older people: from beginner to competition' (29 Apr 2026),
# Age UK 'why are so many over 60s hooked on padel' (reviewed Jan 2026), Saga magazine, Yours magazine 'in my 50s and addicted',
# Hello! 'over-40s can't stop playing', Tienda Padel Point x5 senior/veteran guides, Padel Speed 'retired people', okdiario 'over 60s'.
# No page on the site for this audience.
sn_age = [("50", "50 to 59"), ("60", "60 to 69"), ("70", "70 or older")]
sn_act = [("low", "Mostly inactive"), ("some", "Some activity (walks, gardening)"), ("fit", "Active (sport or gym weekly)")]
sn_goal = [("social", "Fun and friends"), ("fit", "Get fitter"), ("comp", "Play competitions")]
sn_joints = ["Knees", "Back", "Elbow or shoulder", "Balance or past falls", "A heart or lung condition"]
sn = f'''<header class="hero"><div class="wrap"><h1>Padel for seniors and over 50s: how to start safely and keep playing</h1>
<p class="muted" style="margin:-4px 0 10px"><a href="#first-month">First-month plan</a> · <a href="#week">Weekly planner</a> · <a href="#safe">Is padel safe?</a> · <a href="#joint">After a hip or knee replacement</a> · <a href="#arthritis">With arthritis</a> · <a href="#compare">Padel vs tennis vs pickleball</a> · <a href="#kit">Racket and shoes</a> · <a href="#age-group">Age group finder</a> · <a href="#events">Senior events</a> · <a href="#senior-world-cup">2026 Senior World Cup</a></p>
<p class="lead">Padel is one of the easiest racket sports to start later in life. Answer four questions and get a starting plan: how often and how long to play, which format to try first, what racket and shoes to look for, and how padel fits the weekly activity advice for your age.</p>
{quick("Yes, padel is one of the best racket sports for seniors and most people over 50, 60 and 70. It is played in doubles on a small court, the walls keep the ball in play, and placement matters more than power, so you don't need to be very fit to enjoy it. Start with a beginner lesson or a club intro session, play 1 to 2 times a week for 60 minutes, warm up every time, wear padel shoes and use a light, round racket with a soft feel. In the UK, age-group competitions run from 35+ up to 80+; the FIP Senior World Cup has 40+ to 60+ categories, and in 2026 Argentina won the men's title and Spain the women's. The biggest injury risk for older players is the calf and Achilles tendon, so leave a rest day between games at first. After a hip or knee replacement, many people return to doubles racket sports about 3 to 6 months after surgery, once their surgeon agrees. Arthritis does not usually rule padel out either: the NHS calls exercise one of the most important treatments for osteoarthritis.", "2026-12-30")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="sr">
<div>
{_bq2("sr", "age", "How old are you?", sn_age, "60")}
{_bq2("sr", "act", "How active are you now?", sn_act, "some")}
{_bq2("sr", "goal", "What do you want from padel?", sn_goal, "social")}
<div class="q"><h3>Anything to look after?</h3><ul class="check pick" id="sr-j">{"".join(f'<li><label><input type="checkbox" value="{i}"><span>{e(x)}</span></label></li>' for i, x in enumerate(sn_joints))}</ul></div>
</div>
<aside class="result" id="sr-out" aria-live="polite"><h2>Your padel start</h2><p>Answer the questions to see your plan.</p></aside>
</div>
<p class="muted" style="margin-top:12px">A general guide, not medical advice. If you have a heart, lung or joint condition, or haven't exercised for a long time, ask your GP or physio before you start. Your answers stay on this device.</p>
</div></section>
{AD.format("sr-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Why is padel popular with over 50s?</h2></div><div class="grid">{_cards([
    ("Quick to learn", "The court is small, the serve is underarm and the walls give you a second chance. Most beginners have long rallies in their first session."),
    ("Doubles, so less running", "You cover half a small court. You need less speed and stamina than in singles tennis or squash."),
    ("Placement beats power", "Solid rackets and a slower ball reward smart, steady shots. Experience and patience count."),
    ("Very sociable", "Four players, short breaks and club social sessions. LTA Padel points to it as a good way to meet people and feel less alone."),
    ("All year round", "Most UK courts are covered, so rain doesn't stop you. Cold or hot days: see <a href='" + href("padel-weather.html") + "'>padel weather</a>."),
    ("Good for health", "Regular padel counts as moderate to vigorous activity. Read the research on <a href='" + href("padel-benefits.html") + "'>padel benefits</a>."),
])}</div>
<div class="card" style="margin-top:14px"><h3>What older beginners say</h3><p>A 2026 study in the journal <em>Sociología del Deporte</em> interviewed new padel players aged 52 to 65 (average age 60) in Montgat, near Barcelona. They chose padel because it is easy to learn, playful and needs no advanced technique. They reported better physical and emotional health, more friends and a feeling of belonging to a club community. It is a small, qualitative study, so read it as players' experience, not proof of health effects.</p></div>
</div></section>
<section style="padding-top:0" id="first-month"><div class="wrap"><div class="sh"><h2>A gentle first month of padel for over 50s</h2><p class="muted">A simple build-up for a healthy beginner. Move to the next row only if you feel fine the day after playing.</p></div>
<div class="tbl"><table><thead><tr><th>Week</th><th>On court</th><th>Off court</th><th>Goal</th></tr></thead><tbody>
<tr><td>1</td><td>1 beginner lesson or club intro, about 60 minutes</td><td>2 brisk walks</td><td>Learn the grip, the underarm serve and the score</td></tr>
<tr><td>2</td><td>1 session of 60 minutes with players of your level</td><td>1 short leg and balance session (10 to 15 min)</td><td>Long rallies, let the ball come off the back glass</td></tr>
<tr><td>3</td><td>1 to 2 sessions of 60 minutes, a rest day between</td><td>1 to 2 strength and balance sessions</td><td>Play your first social games</td></tr>
<tr><td>4</td><td>2 sessions of 60 to 90 minutes, a rest day between</td><td>2 strength and balance sessions</td><td>Try a social Americano or a mix-in</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Why this shape: the WHO advises adults to get 150 to 300 minutes of moderate activity a week plus muscle strengthening on 2 or more days, and adults 65 and over to add balance and strength activity on 3 or more days. Two 60-minute games plus short strength sessions fits that well. Warm up with the <a href="{href("warm-up.html")}">warm-up timer</a> and build a short routine with the <a href="{href("padel-workout.html")}">workout builder</a>. Stop and get help for chest pain, unusual breathlessness or dizziness.</p></div></section>
<section style="padding-top:0" id="week"><div class="wrap"><div class="sh"><h2>How many days a week should a senior play padel? Plan your week</h2><p class="muted">Tap the days you play. The planner fills the other days with strength, balance, walks and rest, and checks your week against the WHO activity advice for your age.</p></div>
<div class="quiz" id="swp">
<div>
{_bq2("swp", "age", "Your age", [("50", "50 to 64"), ("65", "65 or over")], "65")}
<div class="q"><h3>Days you play padel</h3><div class="opts" id="swp-days" role="group" aria-label="Days you play padel">{"".join(f'<button type="button" class="opt" data-d="{i}" aria-pressed="{"true" if i in (1, 5) else "false"}">{d}</button>' for i, d in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]))}</div></div>
{_bq2("swp", "len", "How long is each game?", [("60", "60 min"), ("90", "90 min")], "60")}
{_bq2("swp", "eff", "How hard do you play?", [("social", "Social, relaxed"), ("comp", "Competitive")], "social")}
{_bq2("swp", "stage", "How long have you played?", [("new", "Under 3 months"), ("reg", "3 months or more")], "new")}
</div>
<aside class="result" id="swp-out" aria-live="polite"><h2>Your padel week</h2><p>Tap the days you play.</p></aside>
</div>
<p class="muted" style="margin-top:12px">How we count: the WHO advises adults to get 150 to 300 minutes of moderate activity a week (or 75 to 150 minutes of vigorous activity, or a mix), muscle strengthening on 2 or more days, and adults 65 and over to add balance and strength activity on 3 or more days. We count about 75% of a social game and 85% of a competitive game as active time, count competitive minutes as vigorous (1 vigorous minute = 2 moderate minutes, from the WHO's ranges) and count a brisk walk as 30 moderate minutes. It is our own simple estimate, not medical advice. For a detailed check of padel alone, use the <a href="{href("padel-benefits.html")}">weekly activity check on padel benefits</a>.</p></div></section>
<section style="padding-top:0" id="safe"><div class="wrap"><div class="sh"><h2>Is padel safe for older players? Look after your calves and Achilles</h2><p class="muted">Padel is safe for most healthy older people who build up slowly. The injury doctors talk about most is the Achilles tendon, because padel has many quick starts, stops and lunges.</p></div>
<div class="grid">{_cards([
    ("Achilles ruptures are rising", "A Swedish study of 53,688 Achilles tendon ruptures (BMJ Open Sport and Exercise Medicine, 2024) found the rate rose 45% from 2002 to 2021, and the median age rose from 44 to 50. The authors say the padel boom could be part of the reason: padel court bookers in Sweden grew from about 34,000 to 540,000 between 2017 and 2021."),
    ("Older players are part of the picture", "Karolinska Institutet (May 2025) reported a 25% rise in Achilles ruptures in Sweden since 2017, with over 75% in men. The researcher said padel is a high-risk sport for the Achilles and that many new players are older and “sometimes perhaps overambitious”. No one has yet measured exactly how many ruptures padel causes."),
    ("Know the warning sign", "Mayo Clinic and Cambridge University Hospitals (NHS) both describe a rupture as feeling like you were kicked or hit in the calf, with sudden pain. Mayo adds a pop or snap and trouble pushing off or standing on your toes. Stop playing and see a doctor straight away."),
])}</div>
<div class="tbl" style="margin-top:16px"><table><thead><tr><th>What helps</th><th>How to do it</th><th>Why</th></tr></thead><tbody>
<tr><td>Build up slowly</td><td>Add no more than about 10% a week to how long, how hard and how often you play (Mayo Clinic advice)</td><td>Tendons get stronger more slowly than muscles and fitness</td></tr>
<tr><td>Rest day between games</td><td>For the first months, avoid padel on two days in a row</td><td>Gives calves and tendons time to recover; the planner above warns you</td></tr>
<tr><td>Calf strength</td><td>Calf raises and calf stretches 2 to 3 times a week; hold a stretch 30 to 60 seconds, no bouncing</td><td>Mayo Clinic lists calf stretching and strengthening as the main way to lower the risk</td></tr>
<tr><td>Warm up every time</td><td>10 minutes: easy jogging on the spot, side steps, a few lunges, then short rallies</td><td>Cold calves and quick first steps are a bad mix; use the <a href="{href("warm-up.html")}">warm-up timer</a></td></tr>
<tr><td>Padel shoes</td><td>Herringbone or mixed sole that grips sandy turf</td><td>Fewer slips and twists; see <a href="{href("padel-shoes.html")}">padel shoes</a></td></tr>
<tr><td>Know your medicines</td><td>Ask your GP or pharmacist if you take fluoroquinolone antibiotics or have had steroid injections near the ankle</td><td>Mayo Clinic lists both as risk factors for a rupture</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Sore calf, knee or back after games? Use the <a href="{href("padel-injuries.html")}">padel injuries guide</a>, the <a href="{href("padel-knee-pain.html")}">knee pain checker</a> or the <a href="{href("padel-back-pain.html")}">back pain checker</a>. A general guide, not medical advice.</p></div></section>
<section style="padding-top:0" id="joint"><div class="wrap"><div class="sh"><h2>Can you play padel after a hip or knee replacement?</h2><p class="muted">Often yes, once your surgeon clears you. Hospitals and surgeons usually allow doubles racket sports like pickleball and tennis about 3 to 6 months after a hip or knee replacement, starting gently in doubles. We found no study or guideline about padel itself, so treat padel like doubles tennis or pickleball and let your surgeon decide.</p></div>
<div class="quiz" id="jrp">
<div>
{_bq2("jrp", "joint", "Which joint was replaced?", [("hip", "Hip"), ("knee", "Knee")], "knee")}
{_bq2("jrp", "time", "How long since your operation?", [("6w", "Under 6 weeks"), ("3m", "6 to 12 weeks"), ("6m", "3 to 6 months"), ("12m", "6 to 12 months"), ("1y", "Over a year")], "6m")}
<div class="q"><h3>Tick what is true today</h3><ul class="check pick" id="jrp-c"><li><label><input type="checkbox" value="ok"><span>My surgeon has said racket sports are fine</span></label></li><li><label><input type="checkbox" value="pt"><span>My physio has finished or cleared my rehab</span></label></li><li><label><input type="checkbox" value="lunge"><span>Lunges, split squats and side steps feel easy</span></label></li><li><label><input type="checkbox" value="walk"><span>I can walk 30 minutes without pain or a limp</span></label></li><li><label><input type="checkbox" value="before"><span>I played padel before the operation</span></label></li></ul></div>
</div>
<aside class="result" id="jrp-out" aria-live="polite"><h2>Your next step</h2><p>Answer the questions to see where you are.</p></aside>
</div>
<div class="tbl" style="margin-top:16px"><table><thead><tr><th>Source</th><th>What it says</th><th>Sport</th></tr></thead><tbody>
<tr><td>Hospital for Special Surgery, New York (2024)</td><td>Many surgeons allow a return with precautions, on average about 3 to 6 months after surgery; full strength can take up to a year. Have a lesson first, start in doubles, wear court shoes with a good tread</td><td>Pickleball</td></tr>
<tr><td>Baptist Health, USA (2025)</td><td>Surgeons typically allow a return within 3 to 6 months; start with doubles so you cover less court; do not push through pain</td><td>Pickleball</td></tr>
<tr><td>Fiona Stanley Fremantle Hospitals, Western Australia (2025)</td><td>Golf and exercise bikes from about 6 weeks; higher-impact sport such as tennis from about 3 months; contact sports not advised</td><td>Tennis</td></tr>
<tr><td>Survey of German hip surgeons (Arch Orthop Trauma Surg, 2021)</td><td>About 82% of surgeons supported a return to sport after a hip replacement; for high-impact sport most wanted good training first, and about a third advised against it</td><td>Sport in general</td></tr>
<tr><td>Padel</td><td>No study, guideline or federation advice found (checked 25 Dec 2026)</td><td>-</td></tr>
</tbody></table></div>
<h3 style="margin-top:22px">What is different about padel after a joint replacement?</h3>
<p>This part is our own view, not medical advice. Padel is doubles on a small court, like the doubles play the sources above allow. But it has a few moves to practise slowly before you play matches: low lunges for balls near the glass, turning to play the ball off the back wall, and quick stops at the net. Start with rallies and drills, keep your feet moving in small steps instead of stretching for wide balls, let your partner take the lobs over your head, and do not run outside the court or dive. Sandy turf can grip or slide, so wear padel shoes. If the replaced joint swells, hurts or feels unstable, stop and call your surgeon or physio.</p></div></section>
<section style="padding-top:0" id="arthritis"><div class="wrap"><div class="sh"><h2>Can you play padel with arthritis?</h2><p class="muted">Usually yes, if you build up slowly. The NHS calls exercise "one of the most important treatments" for osteoarthritis, and a sports doctor at the Hospital for Special Surgery in New York says exercise does not cause arthritis or make it worse. Some ache during or after a game is normal; sharp pain, a swollen joint or a knee that gives way are signs to stop and get it checked.</p></div>
<div class="quiz" id="oa">
<div>
{_bq2("oa", "during", "How did the joint feel while you played?", [("fine", "Fine"), ("ache", "A dull ache I could play through"), ("sharp", "Sharp pain or getting worse")], "fine")}
{_bq2("oa", "next", "How is it the next day?", [("same", "Same as usual"), ("stiff", "Stiffer, settles in a day or two"), ("worse", "Still worse after 2 days"), ("swell", "Swollen, hot or giving way")], "same")}
{_bq2("oa", "now", "How long do you play now?", [("30", "About 30 minutes"), ("60", "About 60 minutes"), ("90", "90 minutes or more")], "60")}
</div>
<aside class="result" id="oa-out" aria-live="polite"><h2>Your next session</h2><p>Answer the questions after a game to see what to change.</p></aside>
</div>
<p class="muted" style="margin-top:12px">Use it the day after each game. A general guide based on NHS and hospital advice, not medical advice; your GP or physio knows your joints.</p>
<h3 style="margin-top:22px">Which padel moves load the joints most, and what to do instead?</h3>
<div class="tbl"><table><thead><tr><th>Padel move</th><th>Joint that feels it</th><th>Easier option while you build up</th></tr></thead><tbody>
<tr><td>Deep lunge for a low ball near the glass</td><td>Knee, hip</td><td>Take two small steps and let the ball come off the glass to a higher point</td></tr>
<tr><td>Sudden stop and change of direction at the net</td><td>Knee, ankle</td><td>Stay a step further back and split-step early so you move before the ball arrives</td></tr>
<tr><td>Running back for a lob</td><td>Knee, hip, Achilles</td><td>Agree before the game that your partner takes lobs over your head</td></tr>
<tr><td>Turning to play off the back glass</td><td>Hip, lower back</td><td>Turn with small foot steps, not by twisting on a planted foot</td></tr>
<tr><td>Hard smash or bandeja</td><td>Shoulder, elbow, hand</td><td>Play a slower bandeja or lob back; a soft, light racket helps</td></tr>
<tr><td>Gripping the racket tight</td><td>Hand, wrist (hand arthritis)</td><td>Add an overgrip for a thicker, softer handle and relax your grip between shots</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:16px">{_cards([
    ("Warm up every time", "Arthritic joints are often stiff at first. HSS suggests moving warm-ups like mini squats, calf raises and hip swings before you play."),
    ("Make your legs strong", "Strong thighs and hips take load off the knee. NHS physio leaflets list sit-to-stand, bridges and heel raises 2 to 3 times a week."),
    ("Choose your games", "Play doubles with people of your level, start with about 30 to 60 minutes and leave a rest day between games."),
    ("Shoes that cushion", "The NHS says shoes with shock-absorbing soles ease pressure on joints. Padel shoes also grip the turf so you slip less."),
])}</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 30 Dec 2026: NHS "Osteoarthritis: treatment" (exercise "one of the most important treatments"; too much too quickly may harm joints; shock-absorbing shoes; extra weight makes symptoms worse) and "Living with osteoarthritis"; Hospital for Special Surgery "Is pickleball good for the knees?" (J. N. Robinson, MD, 22 May 2023: exercise does not cause arthritis or make it worse, back off if pain gets intense, soreness that settles quickly is not a problem, get care if the knee gives way or swells, warm-up ideas); Baptist Health "Pickleball and osteoarthritis" (25 Sep 2025: talk to your doctor first, stretch, supportive shoes, build up slowly, listen to your body); Hinge Health "Pickleball knee pain" (reviewed by physical therapists, 22 Aug 2025: start around 30 minutes with rest days, see a clinician if swelling does not improve within a few days or symptoms last over a week); Berkshire Healthcare NHS "Knee osteoarthritis" (discomfort during or after exercise is normal, reduce intensity if it becomes unmanageable, strength exercises 2 to 3 times a week); Royal Orthopaedic Hospital NHS "Osteoarthritis exercise and physiotherapy" (osteoarthritis is not caused by too much exercise; rest when a joint is inflamed); Sherwood Forest Hospitals NHS "Osteoarthritis care plan" (flare-ups usually settle in a few days). We found no study on padel and arthritis, so this advice is from guidance on exercise and pickleball. The checker and the move table are our own.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do I start playing padel at 50, 60 or 70?</h2></div><div class="grid">{_cards([
    ("Book a beginner lesson", "Many clubs run intro sessions and sessions for older age groups. Clubs usually lend you a racket and balls. Find options in <a href='" + href("padel-lessons.html") + "'>padel lessons</a>."),
    ("Ask to be matched", "Ask club staff to pair you with players of a similar age and level. Booking apps also let you filter by level: see <a href='" + href("padel-booking-apps.html") + "'>padel booking apps</a>."),
    ("Learn the basics first", "The rules in 2 minutes: <a href='" + href("rules.html") + "'>padel rules</a>. A day-by-day start: <a href='" + href("padel-beginner-plan.html") + "'>30-day beginner plan</a>."),
    ("Warm up every time", "10 minutes of easy movement before you hit hard. Use the <a href='" + href("warm-up.html") + "'>warm-up timer</a> and stretch afterwards with the <a href='" + href("padel-cool-down.html") + "'>cool-down timer</a>."),
    ("Build up slowly", "Add one session at a time. If something aches the next day, keep the load the same for a week. Sore knees? Try the <a href='" + href("padel-knee-pain.html") + "'>knee pain checker</a>."),
    ("Know your level", "After a few weeks, find your level with the <a href='" + href("level-calculator.html") + "'>level calculator</a> so matches stay close and fun."),
])}</div></div></section>
<section style="padding-top:0" id="compare"><div class="wrap"><div class="sh"><h2>Padel, tennis or pickleball: which is best for seniors?</h2><p class="muted">All three suit older players. The right one depends on how much you want to run and whether you like the walls.</p></div>
<div class="tbl"><table><thead><tr><th></th><th>Padel</th><th>Tennis (doubles)</th><th>Pickleball (doubles)</th></tr></thead><tbody>
<tr><td>Court size</td><td>20 x 10 m</td><td>23.77 x 10.97 m</td><td>13.41 x 6.10 m</td></tr>
<tr><td>Space per player</td><td>About 50 m²</td><td>About 65 m²</td><td>About 20 m²</td></tr>
<tr><td>Serve</td><td>Underarm, ball hit at or below the waist</td><td>Usually overarm</td><td>Underarm</td></tr>
<tr><td>Walls</td><td>Yes: the ball can be played off the glass</td><td>No</td><td>No</td></tr>
<tr><td>Ball</td><td>Pressurised, a little slower than tennis</td><td>Pressurised, fastest of the three</td><td>Light plastic with holes, slowest</td></tr>
<tr><td>Learning curve</td><td>Rallies in the first session</td><td>Slowest: serve and long rallies take time</td><td>Rallies in the first session</td></tr>
<tr><td>Usually best for</td><td>Social doubles with more rally time thanks to the walls</td><td>Former tennis players who still enjoy running</td><td>The least running, very small court</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Space per player is the court area divided by four players. Full detail: <a href="{href("padel-vs-tennis-vs-pickleball.html")}">padel vs tennis vs pickleball</a> and <a href="{href("court-sizes-compared.html")}">court sizes compared</a>.</p></div></section>
<section style="padding-top:0" id="kit"><div class="wrap"><div class="sh"><h2>What padel racket and shoes are best for older players?</h2></div>
<div class="tbl"><table><thead><tr><th>Choice</th><th>Usually best for older beginners</th><th>Why</th></tr></thead><tbody>
<tr><td>Shape</td><td>Round</td><td>Biggest sweet spot, most control, easiest on the arm</td></tr>
<tr><td>Weight</td><td>Light: about 340 to 360 g</td><td>Less strain on the elbow and shoulder; easier to react at the net</td></tr>
<tr><td>Balance</td><td>Low (towards the handle)</td><td>Feels lighter and easier to move</td></tr>
<tr><td>Core and face</td><td>Soft EVA or foam core, fibreglass face</td><td>Softer feel, less vibration, more forgiving</td></tr>
<tr><td>Shoes</td><td>Padel shoes with a herringbone or mixed sole</td><td>Grip on sandy turf; running shoes slip and twist</td></tr>
<tr><td>Balls</td><td>A fresh tube for matches</td><td>Old balls bounce low, so you bend more</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Work out your exact weight with the <a href="{href("padel-racket-weight.html")}">racket weight calculator</a>, or compare shapes on <a href="{href("padel-racket-shapes.html")}">racket shapes</a>. Arm already sore? Read <a href="{href("padel-elbow.html")}">padel elbow</a>. Ready for your first event? See <a href="{href("first-padel-tournament.html")}">your first padel tournament</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="aff-box"><h3>Gentle kit for a good start</h3><p>Look for a round racket around 340 to 360 g with a soft core, and padel shoes with a grippy sole. Check each racket's weight, balance and core on the product page.</p><ul class="aff-links"><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-shoes")}" {AFF_ATTR}>Padel shoes</a></li><li><a href="{go("padel-balls")}" {AFF_ATTR}>Padel balls</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li></ul>{AFF_NOTE}</div></div></section>
<section style="padding-top:0" id="age-group"><div class="wrap"><div class="sh"><h2>Which senior padel age group can I play in?</h2><p class="muted">Senior age groups go by the age you reach in the year, not your age on the day of the event. Enter your year of birth to see your groups.</p></div>
<div class="quiz" id="sag">
<div>
<div class="q"><h3><label for="sag-y">Your year of birth</label></h3><input class="search" id="sag-y" type="number" inputmode="numeric" min="1920" max="2010" value="1966" style="margin:0;max-width:200px"></div>
{_bq2("sag", "yr", "Which year do you want to play?", [("2026", "2026"), ("2027", "2027"), ("2028", "2028")], "2027")}
</div>
<aside class="result" id="sag-out" aria-live="polite"><h2>Your age groups</h2><p>Enter your year of birth.</p></aside>
</div>
<div class="tbl" style="margin-top:16px"><table><thead><tr><th>Age reached in the year</th><th>FIP senior groups (2026)</th><th>LTA Padel senior rankings</th></tr></thead><tbody>
<tr><td>35 to 39</td><td>None yet (+35 was dropped in 2026)</td><td>None yet</td></tr>
<tr><td>40 to 44</td><td>40+</td><td>40+</td></tr>
<tr><td>45 to 49</td><td>40+, 45+</td><td>40+</td></tr>
<tr><td>50 to 54</td><td>40+, 45+, 50+</td><td>40+, 50+</td></tr>
<tr><td>55 to 59</td><td>40+ to 55+</td><td>40+, 50+</td></tr>
<tr><td>60 or more</td><td>40+ to 60+</td><td>40+, 50+, 60+</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">How we count: the LTA says your competition age group "is determined by your year of birth" for seniors (35+), and the LTA Padel GB seniors selection policy asks players to reach the category's age "on their birthday" in that year. A "+" group is for that age or older; whether you may also enter a younger senior group depends on the event, so check its entry rules. LTA age-group events themselves run from 35+ up to 80+.</p></div></section>
<section style="padding-top:0" id="events"><div class="wrap"><div class="sh"><h2>Are there padel competitions for over 50s?</h2><p class="muted">Yes. In the UK there is a full senior pathway, from first events to international championships.</p></div>
<div class="tbl"><table><thead><tr><th>Competition</th><th>Age groups</th><th>Notes</th></tr></thead><tbody>
<tr><td>LTA age-group events</td><td>35+ up to 80+</td><td>Men and women, all year. Graded 5 (new to competition) to 1 (advanced)</td></tr>
<tr><td>LTA senior rankings</td><td>40+, 50+, 60+</td><td>Men's and women's rankings</td></tr>
<tr><td>LTA Padel National Championships</td><td>50+ and 60+ draws</td><td>First held in December 2025 in Bristol</td></tr>
<tr><td>UK Padel County Championships</td><td>40+, 50+, 60+</td><td>Men's, women's and mixed draws</td></tr>
<tr><td>Legends Padel</td><td>60+</td><td>Events for older players</td></tr>
<tr><td>UK Padel Four Nations</td><td>40+, 50+, 60+</td><td>England, Scotland, Wales and Ireland teams</td></tr>
<tr><td>FIP European and World senior championships</td><td>Age groups by FIP</td><td>Every two years</td></tr>
</tbody></table></div>
<h3 style="margin-top:22px">Is there a padel world championship for seniors?</h3>
<p>Yes: the FIP Senior World Cup, a national-team event for older players. Each country sends men's and women's teams with one pair per age group.</p>
<div class="tbl"><table><thead><tr><th>Edition</th><th>Host</th><th>Age groups</th><th>Size</th></tr></thead><tbody>
<tr><td>1st, 2018</td><td>Estepona, Spain</td><td>-</td><td>-</td></tr>
<tr><td>2nd, 2022</td><td>Las Vegas, USA</td><td>-</td><td>16 teams</td></tr>
<tr><td>3rd, 2024</td><td>La Nucía, Spain</td><td>+35, +40, +45, +50, +55</td><td>24 teams, 600+ players, 31 countries</td></tr>
<tr><td>4th, 14 to 19 Sep 2026</td><td>Buenos Aires, Argentina</td><td>40+, 45+, 50+, 55+, 60+</td><td>32 teams; winners Argentina (men), Spain (women)</td></tr>
</tbody></table></div>
<h3 style="margin-top:22px" id="senior-world-cup">Who won the 2026 FIP Senior World Cup?</h3>
<p>Argentina won the men's title at home and Spain won the women's title for the fourth edition in a row. Finals day was Saturday 19 September 2026 in Buenos Aires. Each tie is played as several matches, one pair per age group.</p>
<div class="tbl"><table><thead><tr><th></th><th>Men</th><th>Women</th></tr></thead><tbody>
<tr><td>Champion</td><td>Argentina</td><td>Spain</td></tr>
<tr><td>Final</td><td>Argentina 3-2 Spain (Argentina came back from 1-2 down)</td><td>Spain 3-0 USA</td></tr>
<tr><td>Third place</td><td>France 3-0 Italy</td><td>Netherlands 3-1 Belgium</td></tr>
<tr><td>Semi-finals</td><td>Argentina 4-0 Italy; Spain 3-0 France</td><td>USA 3-2 Belgium; Spain 4-0 Netherlands</td></tr>
<tr><td>Earlier titles</td><td>Argentina also won in 2024 (La Nucía)</td><td>Spain also won in 2018, 2022 and 2024</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">The USA women reached their first Senior World Cup final. The older FIP rules listed 60+ only as a possible unofficial draw; in 2026 it became one of the five age groups and +35 was dropped. Follow the pro game on the <a href="{href("padel-rankings.html")}">padel ranking</a> and the national-team <a href="{href("padel-world-cup.html")}">Padel World Cup</a>. New to competing? Start with a social <a href="{href("americano.html")}">Americano</a> or a club <a href="{href("padel-league.html")}">league</a> first.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Get stronger off court</h3><p>Two short strength sessions a week protect knees and back: <a href="{href("padel-workout.html")}">padel workout builder</a>.</p></div>
<div class="card"><h3>Avoid common injuries</h3><p>Calves, knees, elbows and backs: <a href="{href("padel-injuries.html")}">padel injuries and prevention</a>.</p></div>
<div class="card"><h3>Fuel and drink well</h3><p>What to eat and drink on match day: <a href="{href("padel-nutrition.html")}">padel nutrition planner</a>.</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 29 Nov, 6 Dec, 13 Dec, 19 Dec and 25 Dec 2026: Hospital for Special Surgery "Pickleball after knee or hip replacement" (I. Félix, PT, 8 Apr 2024: return with precautions, on average about 3 to 6 months, up to a year for full strength, lesson first, start with doubles, shoes with tread) and "Sports after knee or hip replacement" (20 May 2024: hip recovery about 4 to 6 weeks, knee about 6 to 10 weeks); Baptist Health "Returning to pickleball after joint replacement surgery" (12 Jun 2025: months 3 to 6, start with doubles, don't push through pain) and "Is pickleball safe after orthopedic surgeries?" (22 Oct 2025: 3 to 6 months, up to a year for full strength and balance); Fiona Stanley Fremantle Hospitals Group (WA Health) "Resuming activity after joint replacement" (updated 13 May 2025: golf and exercise bikes from 6 weeks, tennis from about 3 months, no contact sports); Vu-Han et al., "Recommendations for return to sports after total hip arthroplasty are becoming less restrictive as implants improve", Arch Orthop Trauma Surg 2021 (81.9% of surgeons in favour of return to sport; high-impact: 52% with adequate training, 34% not recommended);WHO Europe physical activity fact sheet (150 to 300 min moderate or 75 to 150 min vigorous a week, strength on 2+ days, balance and strength on 3+ days for 65+); Svedman et al., "Acute Achilles tendon ruptures between 2002-2021", BMJ Open Sport and Exercise Medicine 2024 (53,688 ruptures, incidence +45%, median age 44 to 50, padel bookers 33,990 to 540,000 in 2017 to 2021); Karolinska Institutet news "Drastic increase in Achilles tendon injuries" (27 May 2025); Mayo Clinic "Achilles tendon rupture" (symptoms, risk factors, prevention, 10% rule); Cambridge University Hospitals NHS "Achilles tendon rupture" patient information (Jan 2025); FIP "Argentina triumph with comeback in Buenos Aires. Spain make it four straight women's titles" (20 Sep 2026: finals and third-place results, Spain women 2018, 2022, 2024, 2026, Argentina men 2024 and 2026); FIP "Day5, Spain reach two finals. Argentina chase home glory, USA aim to make history" (19 Sep 2026: semi-final scores, USA women's first final); LTA support centre "What age groups am I able to play in?" (age group by year of birth, seniors 35+); LTA Padel GB Seniors Major Championship selection policy (v1.2, Feb 2024: reach the category age on your birthday in the year); LTA Padel rankings page (senior lists by age group, best six results in 52 weeks); FIP "Argentina to host the first FIP Senior World Cup" (16 Apr 2026: 4th edition, Buenos Aires 14 to 19 Sep 2026, 32 teams, age groups 40+ to 60+, earlier editions Estepona 2018, Las Vegas 2022 with 16 teams, La Nucía 2024 with 24); FIP "Six hundred players at the FIP Seniors World Padel Championships in La Nucía" (14 Apr 2024: 600+ players, 31 countries, +35 to +55); FIP Seniors World Championships regulation (Rev.4: +35 to +55, 60+ only unofficial); Tahull Fort, "Padel as a social phenomenon among players aged over 50" (Sociología del Deporte, 2026); court sizes from the FIP, ITF and USA Pickleball rules (see our court pages); LTA Padel "Padel for older people: from beginner to competition" (29 Apr 2026: low impact, short learning curve, doubles, sociable; intro and older age-group sessions; ask staff to match you; age-group events 35+ to 80+, grades 5 to 1, senior rankings 40+/50+/60+, National Championships 50+ and 60+ first held Dec 2025 in Bristol, County Championships 40+/50+/60+ incl. mixed, Legends Padel 60+, Four Nations 40+/50+/60+, FIP senior championships every two years); Age UK "What is padel and why are so many over 60s hooked on it?" (reviewed Jan 2026: placement over power, covered courts, equipment lent by clubs, take lessons, stretch before and after); WHO guidelines on physical activity (2020: 150 to 300 minutes moderate or 75 to 150 minutes vigorous a week, muscle strengthening on 2+ days, and for 65+ balance and strength activities on 3+ days); NHS "Physical activity guidelines for older adults" (strength, balance and flexibility on at least 2 days a week). Racket advice matches our <a href="{href("padel-elbow.html")}">arm-friendly racket guide</a>. The planner and wording are our own.</p></div></section>'''
sn_faq = [
    ("Is padel good for over 50s?", "Yes, for most people. It is doubles on a small court, the walls keep the ball in play and placement matters more than power. It is sociable and counts as moderate to vigorous activity. Start slowly and warm up every time."),
    ("Can you start padel at 60 or 70?", "Yes. Many clubs run beginner intro sessions and sessions for older age groups. If you have a heart, lung or joint condition, or haven't exercised for a long time, ask your GP first."),
    ("Is padel easier than tennis for older players?", "Usually yes. The court is smaller, the serve is underarm, you only cover half the court and the walls give you a second chance, so rallies come quickly."),
    ("What racket should an older beginner use?", "A light round racket of about 340 to 360 g with a low balance, a soft EVA or foam core and a fibreglass face. It is forgiving and easier on the elbow and shoulder."),
    ("How often should over 50s play padel?", "Start with 1 to 2 sessions of about 60 minutes a week, with a day of rest between. Add more slowly if you feel fine the next day, and add strength and balance work on other days."),
    ("Are there padel competitions for over 50s?", "Yes. In the UK, LTA age-group events run from 35+ to 80+, with senior rankings for 40+, 50+ and 60+, a National Championships with 50+ and 60+ draws, and County Championships with mixed draws."),
    ("What age is senior padel?", "It depends on the event. FIP senior world events in 2026 use 40+, 45+, 50+, 55+ and 60+ age groups. In the UK, LTA age-group events start at 35+ and go up to 80+, with senior rankings for 40+, 50+ and 60+. For social play there is no age limit."),
    ("Is padel or pickleball better for seniors?", "Both suit older players. Pickleball has the smallest court and least running. Padel has a slightly bigger court, but the walls keep the ball in play, so rallies last longer and it is very sociable. Try both and pick the one you enjoy."),
    ("Is there a padel world championship for seniors?", "Yes. The FIP Senior World Cup is a national-team event. The 2026 edition was in Buenos Aires from 14 to 19 September with 32 teams and age groups from 40+ to 60+."),
    ("How should a senior start padel in the first month?", "Week 1: one lesson or intro session. Week 2: one 60-minute game plus a short leg and balance session. Weeks 3 to 4: build to two 60 to 90 minute sessions with a rest day between, plus two short strength sessions."),
    ("What age group can I play in senior padel?", "It goes by the age you reach in the year, using your year of birth. If you turn 50 at any time in 2027, you can play 50+ events all through 2027. The FIP senior groups in 2026 were 40+, 45+, 50+, 55+ and 60+; LTA Padel senior rankings are 40+, 50+ and 60+."),
    ("Who won the 2026 FIP Senior World Cup?", "Argentina won the men's title, beating Spain 3-2 in the final in Buenos Aires on 19 September 2026. Spain won the women's title, beating the USA 3-0, their fourth Senior World Cup title in a row. France (men) and the Netherlands (women) took third place."),
    ("Can a 65-year-old play in a 50+ padel event?", "A 50+ group is for players aged 50 or older, so a 65-year-old meets the age rule. Some events limit you to one age group or have their own entry rules, so check the event page before you enter."),
    ("Is padel good for 70 year olds?", "Yes, many people play padel in their 70s. Choose doubles with players of your level, start with one 60-minute session a week, use a light round racket and padel shoes, and ask your GP first if you have a heart, lung or joint condition. In the UK, age-group events go up to 80+."),
    ("How many times a week should a senior play padel?", "Start with 1 to 2 games of about 60 minutes a week with a rest day between them. Two social games plus a couple of brisk walks reach the WHO's 150 minutes of moderate activity. Add strength work on 2 days, and if you are 65 or over, balance and strength activity on 3 days."),
    ("Is padel safe for older people?", "Yes, for most healthy older people who build up slowly. The injury to watch is the Achilles tendon: Swedish researchers link part of a rise in Achilles ruptures to the padel boom. Warm up, strengthen your calves, wear padel shoes and leave a rest day between games at first."),
    ("Can you play padel two days in a row over 60?", "It is better not to in your first months. A rest day lets your calves and Achilles tendon recover. Once you have played regularly for a few months without soreness, back-to-back days are fine for many people if the second game is easy."),
    ("What does an Achilles rupture feel like in padel?", "Most people feel as if they were kicked or hit in the back of the calf, with sudden pain near the heel. Some hear a pop or snap and then find it hard to push off or stand on their toes. Stop playing and see a doctor straight away."),
    ("Can you play padel after a hip replacement?", "Often yes, once your surgeon agrees. Surgeons and hospitals usually allow doubles racket sports such as pickleball and tennis about 3 to 6 months after a hip replacement. There is no padel-specific guideline yet, so start with gentle doubles rallies and build up slowly."),
    ("Can you play padel after a knee replacement?", "Many people do, once their surgeon and physio clear them. Hospitals usually allow doubles pickleball or tennis about 3 to 6 months after a knee replacement, and full strength can take up to a year. Practise lunges and low balls slowly before playing matches."),
    ("How long after a joint replacement can I play padel?", "Usually about 3 to 6 months, based on hospital advice for pickleball and tennis. Walk well without a limp, finish your rehab, get your surgeon's clearance, then start with a lesson or easy doubles. Stop if the joint swells, hurts or feels unstable."),
    ("Can you play padel with arthritis?", "Usually yes. The NHS says exercise is one of the most important treatments for osteoarthritis, and sports doctors say exercise does not make arthritis worse. Play doubles at your level, warm up, start with 30 to 60 minutes and leave a rest day between games. Ask your GP or physio if you are unsure."),
    ("Is it normal for my knee to ache after padel with arthritis?", "Some ache or stiffness that settles within a day or two is normal and is not a sign of damage. Play a bit shorter next time if it bothers you. Sharp pain, a hot or swollen joint, a knee that gives way, or pain that is still worse after a few days are reasons to rest and get it checked."),
    ("Can you play padel with arthritis in your hands?", "Often yes. A light racket with a soft core, a thicker handle with an overgrip and a relaxed grip between shots all reduce the load on your fingers and wrist. If your hand swells or the pain stays after play, rest it and ask your GP or a hand physio."),
    ("Is padel bad for your knees when you're older?", "Not by itself, but quick stops and lunges load the knees. Build up slowly, strengthen your legs, wear padel shoes and use the knee pain checker if you get pain."),
]
page("padel-for-seniors.html", "Padel for Seniors and Over 50s: Is It Safe? + Weekly Planner",
     "Padel for seniors and over 50s, 60s and 70s: is it safe, how often to play (weekly planner), a first-month plan, best racket and 2026 Senior World Cup results.",
     sn, sn_faq, "Padel for over 50s")
DEMAND_PAGES += ["padel-for-seniors.html"]

# ---------- 2. PADEL NUTRITION (match-day fuel planner) ----------
# Evidence: 'what to eat before padel' 28 Nov 2026: Tienda Padel Point x10 nutrition articles (before match, tournament energy, long rallies,
# FAQ 'what to eat before paddle'), Padel Pro Shop x2 ('food tips before a padel match', 'nutrition tips before a match'), Jean Galea
# 'eat before and after padel', LTA 'Nutrition guide: what to eat on competition day', Clif Bar tennis nutrition. No page on the site.
nu = f'''<header class="hero"><div class="wrap"><h1>What to eat before and after padel: match-day fuel planner</h1>
<p class="lead">Enter when your match starts and how long you will play. The planner gives you a simple timeline: when to eat your main meal, a snack, what to drink on court and how to recover, with easy food ideas for each step.</p>
{quick("Eat a meal based on carbohydrate (porridge, pasta, rice, a sandwich) about <strong>2 to 3 hours before</strong> you play, and avoid lots of fat or fibre just before. Have a small easy snack such as a banana about an hour before if you are hungry. Sip water at each change of ends. For long matches or tournament days, keep simple carb snacks courtside (banana, dried fruit, a cereal bar). After playing, have carbs plus some protein and drink to replace sweat, especially if you play again within 24 hours.", "2026-11-29")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="nu">
<div>
<div class="q"><h3><label for="nu-t">Match start time</label></h3><input class="search" id="nu-t" type="time" value="18:00" style="margin:0;max-width:200px"></div>
{_bq2("nu", "len", "How long will you play?", [("60", "60 minutes"), ("90", "90 minutes"), ("120", "2 hours"), ("day", "Tournament day (several matches)")], "90")}
{_bq2("nu", "heat", "How warm is it?", [("cool", "Cool or indoors"), ("warm", "Warm"), ("hot", "Hot (25°C / 77°F or more)")], "cool")}
{_bq2("nu", "next", "Playing again within 24 hours?", [("no", "No"), ("yes", "Yes")], "no")}
</div>
<aside class="result" id="nu-out" aria-live="polite"><h2>Your match-day plan</h2><p>Enter your start time.</p></aside>
</div>
<p class="muted" style="margin-top:12px">General guidance for healthy adults, not personal diet advice. If you have diabetes, a food allergy or another medical condition, follow your own doctor's or dietitian's advice. Your answers stay on this device.</p>
</div></section>
{AD.format("nu-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What should I eat before playing padel?</h2></div>
<div class="tbl"><table><thead><tr><th>When</th><th>What</th><th>Easy ideas</th></tr></thead><tbody>
<tr><td>2 to 3 hours before</td><td>A main meal, mostly carbohydrate, with some protein</td><td>Porridge with fruit; cereal with banana; pasta salad with chicken; rice with chicken; a tuna wrap</td></tr>
<tr><td>About 1 hour before</td><td>A small, easy snack if you are hungry</td><td>A banana; yoghurt with fruit; a rice cake with honey</td></tr>
<tr><td>Just before</td><td>Water, not a big meal</td><td>A few sips of water</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Just before playing, avoid big portions and very fatty, spicy or high-fibre food: they digest slowly and can upset your stomach when you run and lunge.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What should I eat and drink during a padel match?</h2></div><div class="grid">{_cards([
    ("Sip at changes of ends", "Padel has a short break every two games. Take a few sips of water each time, rather than a lot at once."),
    ("Long matches: add carbs", "For a long match or several matches in a day, keep simple carb snacks courtside: bananas, dried fruit, cereal bars or a jam or honey sandwich."),
    ("Test gels and drinks first", "Energy gels, bars and sports drinks are an option, but try them in training first. Some upset the stomach."),
    ("Hot day? Drink more", "You sweat more in the heat, so drink more and take shade at breaks. See <a href='" + href("padel-weather.html") + "'>playing padel in the heat</a>."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What should I eat after padel?</h2></div>
<div class="tbl"><table><thead><tr><th>Goal</th><th>What</th><th>Easy ideas</th></tr></thead><tbody>
<tr><td>Refuel</td><td>Carbohydrate</td><td>Rice, pasta, bread, potatoes, fruit</td></tr>
<tr><td>Repair muscles</td><td>Some protein</td><td>Egg or tuna sandwich; chicken with rice; yoghurt; flavoured milk</td></tr>
<tr><td>Rehydrate</td><td>Fluids, plus salts after a very sweaty session</td><td>Water; milk; a sports drink after long, hot matches</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Playing again tomorrow, or later today? Eat your recovery food soon after you come off court: there may be only about 12 hours between matches. Then stretch with the <a href="{href("padel-cool-down.html")}">cool-down timer</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do I know if I'm drinking enough?</h2></div><div class="grid">{_cards([
    ("Check the colour", "The NHS says pale yellow pee is a sign you are drinking enough. Dark yellow, strong-smelling pee means drink more."),
    ("Don't wait for thirst on hot days", "Start the match well hydrated by drinking during the day, not only on court."),
    ("Signs to stop", "Dizziness, a headache, feeling very tired or confused on a hot day can be signs of dehydration or heat exhaustion. Stop, cool down and drink."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>How much energy do you burn?</h3><p>Work it out for your weight and match: <a href="{href("padel-calories.html")}">padel calories calculator</a>.</p></div>
<div class="card"><h3>How long will you be on court?</h3><p>Plan food and drink for your format: <a href="{href("padel-match-length.html")}">match length calculator</a>.</p></div>
<div class="card"><h3>Warm up properly</h3><p>Ten minutes that lower injury risk: <a href="{href("warm-up.html")}">warm-up timer</a>.</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 29 Nov 2026: LTA "Nutrition guide: what to eat on competition day" (main meal 2 to 3 hours before, focus on carbohydrate, avoid too much fibre; meal and snack examples; simple carb snacks courtside during matches; test gels, bars and drinks first; after play carbs plus protein with fluids and electrolytes; about 12 hours between matches on back-to-back days); NHS "Water, drinks and your health" and "Dehydration" (pale yellow pee, signs of dehydration); NHS "Heat exhaustion and heatstroke" (signs and cooling down); Padel Pro Shop "Food tips before a padel match" and Tienda Padel Point nutrition guides (light carbohydrate meal before, avoid heavy fatty food, hydrate before and during). Food ideas are examples, written in our own words.</p></div></section>'''
nu_faq = [
    ("What should I eat before padel?", "A meal based on carbohydrate, such as porridge, pasta, rice or a sandwich, about 2 to 3 hours before. If you are hungry closer to the match, a banana or yoghurt about an hour before. Avoid big, fatty or high-fibre meals just before playing."),
    ("How long before padel should I eat?", "About 2 to 3 hours before for a main meal, and up to about an hour before for a small snack. A bigger meal needs more time."),
    ("What should I drink during a padel match?", "Water, in small sips at each change of ends. For long or hot matches, a sports drink can help replace salts, but test it in training first."),
    ("What should I eat after padel?", "Carbohydrate plus some protein, such as chicken with rice, an egg or tuna sandwich, or yoghurt and fruit, and enough fluid. Eat soon after if you play again within 24 hours."),
    ("Is a banana good before padel?", "Yes. It is easy to digest and gives quick carbohydrate, so it is a good snack before a match or between matches on a tournament day."),
    ("What should I eat on a padel tournament day?", "A carb-based breakfast 2 to 3 hours before your first match, simple carb snacks between and during matches (bananas, dried fruit, cereal bars), plenty of water, and a proper meal with carbs and protein after your last match."),
    ("Should I play padel on an empty stomach?", "For a short, easy session many people feel fine, but for a hard match or a long session you will usually play better after a light carb snack or a meal 2 to 3 hours before."),
]
page("padel-nutrition.html", "What to Eat Before and After Padel: Match-Day Fuel Planner",
     "What to eat before, during and after padel: free match-day planner with meal times, snacks, drinks and recovery food for 60-minute games to tournament days.",
     nu, nu_faq, "Padel nutrition")
DEMAND_PAGES += ["padel-nutrition.html"]
exec((ROOT / "demand24.py").read_text())
