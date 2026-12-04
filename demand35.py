# ---------------- DEMAND RUN 41 (3 Dec 2026): padel shoulder pain checker ----------------
# Evidence: 'padel injury prevention exercises shoulder' + 'padel overhead shoulder pain smash bandeja physio' (3 Dec 2026):
# Benenden Hospital 'How to resolve padel shoulder', HCA Healthcare UK padel injuries, Aspetar Journal 'Prevention of padel injuries',
# Padel New Zealand 'Injury prevention in padel', The Padel Paper physio (Paul Deane), padel.fyi shoulder exercises, Whitehouse Clinic,
# Padelspeed, padel-rules mini-site, Tienda Padel Point x7 shoulder articles. We had /padel-elbow and /padel-knee-pain but no shoulder page.
sh_where = [("front", "Front or top of the shoulder"), ("side", "Outside, down the upper arm"),
            ("back", "Back of the shoulder or shoulder blade"), ("deep", "Deep inside, hard to point to")]
sh_when = [("over", "Overheads: bandeja, víbora, smash, serve"), ("after", "After playing, or the next day"),
           ("night", "At night, or lying on that side"), ("all", "Most of the time")]
sh_how = [("slow", "Slowly, over days or weeks"), ("shot", "Suddenly, on one shot"), ("fall", "After a fall or hitting the wall")]
sh_flags = ["You can't lift or move your arm",
            "The shoulder or arm looks a different shape, or is badly swollen",
            "Pins and needles or numbness in the arm that won't go away",
            "The shoulder is hot or red, or you feel hot and shivery",
            "The pain is sudden and very bad",
            "Chest pain, or pain spreading to your arm, back, neck or jaw"]
sh_habits = ["I play more often than I did 2 months ago",
             "I usually skip the warm-up",
             "I don't do any shoulder or upper-back strength work",
             "I try to smash almost every high ball",
             "My racket is heavy or head-heavy for me"]
sh = f'''<header class="hero"><div class="wrap"><h1>Padel shoulder pain: what it could be and what helps</h1>
<p class="lead">Tell the checker where your shoulder hurts, when, and how it started. It shows the problem physios most often link with that pattern, what to do now and when to get it checked. Tick your habits to get tips to stop it coming back. It is general information, not a diagnosis.</p>
{quick("Most padel shoulder pain is <strong>overload of the rotator cuff</strong>, the four small muscles and tendons that keep the ball of the shoulder in place. Lots of overheads (bandejas, smashes, serves), a sudden rise in how much you play, weak shoulder and shoulder-blade muscles and no warm-up are the usual causes. Ease off overheads, keep the arm moving gently, use ice for short spells, and start band exercises such as external rotation once the pain settles. See a GP or physio if it is not better in about 2 weeks. Go to A&amp;E if you can't move your arm, it changed shape, you have numbness that won't go away, or the pain is sudden and very bad. Call 999 if you also have chest pain.", "2026-12-03")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="sh">
<div>
{_bq2("sh", "where", "Where does it hurt most?", sh_where, "front")}
{_bq2("sh", "when", "When does it hurt?", sh_when, "over")}
{_bq2("sh", "how", "How did it start?", sh_how, "slow")}
<div class="q"><h3>Do any of these apply?</h3><ul class="check" id="sh-flags">{"".join(f'<li><label><input type="checkbox"><span>{e(x)}</span></label></li>' for x in sh_flags)}</ul></div>
<div class="q"><h3>Your habits (optional)</h3><ul class="check" id="sh-habits">{"".join(f'<li><label><input type="checkbox"><span>{e(x)}</span></label></li>' for x in sh_habits)}</ul></div>
</div>
<aside class="result" id="sh-out" aria-live="polite"><h2>Your shoulder</h2><p>Pick where it hurts, when and how it started.</p></aside>
</div>
<p class="muted" style="margin-top:12px">The checker never replaces a doctor or physio. It only matches common patterns described by NHS guidance, sports medicine journals and padel physios. Your answers stay on this device.</p>
</div></section>
{AD.format("sh-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Why does padel hurt your shoulder?</h2></div><div class="grid">{_cards([
    ("Lots of overheads", "Padel has more high balls than tennis because the walls keep lobs in play. Every bandeja, víbora, smash and high volley lifts the arm above the head at speed, and the shoulder is not built for hundreds of those a week."),
    ("Too much, too soon", "Sports doctors and physios name a fast rise in weekly playing time as the main cause of injury in amateur players. Two games a week to five is a big jump for a tendon."),
    ("Weak cuff and shoulder blade", "The rotator cuff holds the joint steady and the muscles around the shoulder blade give it a stable base. If they are weak or tired, the tendons get squeezed and irritated."),
    ("Lost inside rotation", "Overhead players often lose some ability to turn the arm inwards (doctors call it GIRD) and the shoulder blade can stop moving smoothly. Both raise the load on the front and top of the shoulder."),
    ("Arm-only swings", "Hitting a smash with just the arm, with the ball behind your head, or reaching late for a ball puts the work on the shoulder instead of the legs and trunk."),
    ("No warm-up, cold arm", "Going straight into hard overheads is a known risk. Doctors say even a few minutes of warm-up is better than none."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Common padel shoulder problems</h2><p class="muted">What physios and sports doctors most often see in overhead racket players.</p></div>
<div class="tbl"><table><thead><tr><th>Problem</th><th>Where it hurts</th><th>Typical start</th><th>What usually helps</th></tr></thead><tbody>
<tr><td>Rotator cuff tendinopathy (tendinitis)</td><td>Front or outside of the shoulder, sometimes down the upper arm; worse on overheads and lifting</td><td>Slowly, after playing more</td><td>Fewer overheads for a while, then gradual band and weight exercises</td></tr>
<tr><td>Shoulder impingement and bursitis</td><td>Top or outside of the shoulder; a painful arc when you lift the arm to the side; often sore lying on it</td><td>Slowly, with lots of overheads</td><td>Rest from overheads, then rotator cuff and shoulder-blade strength; a physio can check your movement</td></tr>
<tr><td>Shoulder blade and rotation problems (scapular dyskinesis, GIRD)</td><td>Back of the shoulder or a vague ache; the shoulder feels tired or weak</td><td>Slowly; often found alongside the problems above</td><td>Shoulder-blade exercises and a posterior capsule stretch such as the sleeper stretch, taught by a physio</td></tr>
<tr><td>Rotator cuff tear or labrum (SLAP) injury</td><td>Deep or front pain, weakness, clicking or catching</td><td>Suddenly on one shot, after a fall, or slowly in older players</td><td>Stop overheads and get it checked</td></tr>
<tr><td>Dislocation or joint sprain (AC joint)</td><td>Top of the shoulder or the whole joint; may look out of shape</td><td>A fall or running into the glass</td><td>Go to A&amp;E if it looks out of shape or you can't move the arm</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What can I do at home for shoulder pain?</h2></div><div class="grid">{_cards([
    ("Stop the overheads", "Keep playing only if it doesn't hurt, and play the high balls as lobs or soft bandejas instead of smashes. Stop if the pain gets worse during a game."),
    ("Keep it moving gently", "Total rest makes a shoulder stiff. Keep moving the arm through the range that doesn't hurt, and avoid lifting heavy things or reaching above your head."),
    ("Ice or heat", "Ice wrapped in a towel for up to 20 minutes, a few times a day, helps a new or sore flare-up. Some people prefer gentle heat for stiffness."),
    ("Painkillers", "The NHS suggests paracetamol or ibuprofen for shoulder pain. Follow the packet and ask a pharmacist if you're not sure they suit you."),
    ("Sleep position", "If it hurts at night, sleep on the other side or on your back with a pillow under the sore arm."),
    ("Give it 2 weeks", "Most shoulder pain gets better in about 2 weeks. If it doesn't, or it keeps coming back, see a GP or physio. In much of the UK you can refer yourself to an NHS physio."),
])}</div></div></section>
<section style="padding-top:0" id="exercises"><div class="wrap"><div class="sh"><h2>Shoulder exercises for padel players</h2><p class="muted">The exercises padel physios use most. Do them 2 or 3 times a week, slowly, with a light band or weight. Pain during an exercise should stay mild (about 3 out of 10 or less) and settle by the next day.</p></div>
<div class="tbl"><table><thead><tr><th>Exercise</th><th>What it trains</th><th>How</th><th>Start with</th></tr></thead><tbody>
<tr><td>Band external rotation</td><td>Rotator cuff (back of the cuff)</td><td>Elbow at your side, bent to 90°. Turn the hand out against a band, then back slowly.</td><td>3 x 12 each arm</td></tr>
<tr><td>Band internal rotation</td><td>Rotator cuff (front of the cuff)</td><td>Same position, band from the other side. Turn the hand in across your belly.</td><td>3 x 12 each arm</td></tr>
<tr><td>Prone T and Y raises</td><td>Muscles around the shoulder blade</td><td>Lie face down. Lift straight arms out to a T, then to a Y, thumbs up. Squeeze the shoulder blades.</td><td>2 x 10 each shape, no weight</td></tr>
<tr><td>Single-arm band pull-down</td><td>Lats and shoulder-blade control</td><td>Pull a band from above your head down to your side, keeping the shoulder low.</td><td>3 x 12 each arm</td></tr>
<tr><td>Kneeling single-arm press</td><td>Shoulder strength overhead</td><td>Kneel tall, press a light weight overhead, keep ribs down. Only when overheads don't hurt.</td><td>3 x 8 each arm</td></tr>
<tr><td>Sleeper stretch</td><td>Inside rotation (back of the joint)</td><td>Lie on the sore side, arm out at 90°, gently push the forearm down with the other hand. Ask a physio first.</td><td>3 x 30 s</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Build these into a full plan with the <a href="{href("padel-workout.html")}">padel workout builder</a>. Before every game, use the <a href="{href("warm-up.html")}">warm-up timer</a>: 15 to 20 minutes with arm circles, shoulder rotations, shadow swings and easy hitting before any smash.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do I protect my shoulder on overheads?</h2></div><div class="grid">{_cards([
    ("Use the bandeja more", "The bandeja is a controlled overhead with low power. You don't need to smash every high ball; most points are won by keeping the net. See <a href='" + href("bandeja-vs-vibora.html") + "'>bandeja vs víbora vs smash</a>."),
    ("Get under the ball", "Turn side-on early and move your feet so the ball is in front of you, around eye height or a little higher, not behind your head. Reaching back late is the classic shoulder overload."),
    ("Legs and trunk first", "Power comes from turning the body and pushing through the legs, then the arm. Trying to hit hard with the arm alone loads the cuff."),
    ("Lob instead when tired", "Late in a long match, play a lob or a soft overhead rather than forcing a smash. Tired shoulder muscles control the joint less well."),
    ("Check your racket", "A heavy or head-heavy racket, or a grip that is too small, adds load with every swing. Check yours with the <a href='" + href("racket-balance.html") + "'>weight and balance decoder</a> or the <a href='" + href("padel-racket-weight.html") + "'>racket weight calculator</a>."),
    ("Build up slowly", "Add one extra session at a time. If your shoulder aches the next day, keep the load the same for a week before adding more."),
])}</div></div></section>
<section style="padding-top:0" id="return"><div class="wrap"><div class="sh"><h2>When can I play padel again after a shoulder injury?</h2><p class="muted">A common step-by-step return. Move to the next step only when the last one causes no pain during or the day after.</p></div>
<div class="tbl"><table><thead><tr><th>Step</th><th>What you do</th><th>Move on when</th></tr></thead><tbody>
<tr><td>1. Calm it down</td><td>No overheads. Gentle movement, ice, and holding exercises (push against a wall without moving)</td><td>Daily tasks and sleep are mostly pain-free</td></tr>
<tr><td>2. Strength</td><td>Band rotations, T and Y raises, pull-downs, slowly getting heavier</td><td>You can do them with little or no pain</td></tr>
<tr><td>3. Ground strokes</td><td>Forehands, backhands, low volleys and wall play. Still no overheads</td><td>A full session feels fine the next day</td></tr>
<tr><td>4. Soft overheads</td><td>Shadow swings, then soft bandejas and high volleys, a few at a time</td><td>No pain the day after</td></tr>
<tr><td>5. Full play</td><td>Smashes and serves last; short matches first</td><td>Normal games for 2 weeks without a flare</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">How long this takes varies a lot. For overhead tendon problems, sports medicine studies use rehab plans of 12 weeks to 6 months, while doctors working with top padel players report that 6 to 8 weeks can be enough when the problem started recently. A physio can set the right pace for you.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How common are shoulder injuries in padel?</h2></div>
<p>Padel injuries are common. A review in the Aspetar sports medicine journal (2023) reports studies where about two in three players (65.6%) said they had been injured playing, with about 2.75 injuries per 1,000 hours of play. In those studies the lower limb (41%) and the elbow (lateral epicondyle tendinopathy, over 20% of injuries) were the most often hurt; A 2023 review of 8 studies with 2,022 players (BMJ Open Sport &amp; Exercise Medicine) ranked the shoulder third, after the elbow and the knee, with most shoulder pain coming from overheads. Neither review gives a reliable percentage for the shoulder alone, so we don't quote one. More numbers: <a href="{href("padel-injuries.html")}">how common padel injuries are</a>.</p>
<p class="muted" style="margin-top:14px">Sore elbow too? See <a href="{href("padel-elbow.html")}">padel elbow</a>. Sore knees? Try the <a href="{href("padel-knee-pain.html")}">knee pain checker</a>. Every body area: <a href="{href("padel-injuries.html")}">padel injuries and prevention</a>.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 3 Dec 2026: Benenden Hospital "How to resolve padel shoulder and get back on the court" (physiotherapy, Apr 2025, reviewed Jul 2025: overuse, rotator cuff tendinitis, impingement and tears, weak cuff and deltoid, skipped warm-ups; external rotation, single-arm pull-down, prone hold; shadow swings in the warm-up); HCA Healthcare UK "Avoiding padel injuries" (Dr Leon Creaney: overhead serves, smashes and volleys load the shoulder, doing too much too soon, warm-up, ongoing pain, swelling, weakness or restricted movement need assessment); Aspetar Sports Medicine Journal vol. 12 "Prevention of padel injuries" (2023: rotator cuff tendinopathy, bursitis, SLAP, scapular dyskinesis, GIRD, sleeper stretch, racket weight and grip size, pain up to 3-4/10 during tendon loading, 6-8 weeks vs 12 weeks to 6 months, injury figures from García-Fernández 2019 and Valério 2022); Padel New Zealand "Injury prevention in padel" (rotator cuff and scapular work, 15-20 minute warm-up with arm circles and shoulder rotations, build frequency gradually); The Padel Paper "The Padel Physio: shoulder pain" (Paul Deane, Jun 2025: rotator cuff-related shoulder pain, band rotations, landmine and kneeling presses, prone T/V); NHS "Shoulder pain" (keep moving, ice, paracetamol or ibuprofen, most get better in about 2 weeks, when to see a GP, go to A&amp;E or call 999). BMJ Open Sport &amp; Exercise Medicine 2023 review of padel injuries (body-area order). Bandeja technique from LTA Padel "Overheads: the bandeja and the smash". The checker, tables and return steps are our own summary in our own words, not medical advice.</p></div></section>'''
sh_faq = [
    ("Why does my shoulder hurt after padel?", "Most often because the rotator cuff tendons are overloaded by lots of overheads (bandejas, smashes, serves), especially after playing more than usual or skipping the warm-up. Ease off overheads, keep the arm moving gently and start shoulder strength work once it settles."),
    ("Is padel bad for your shoulders?", "Not by itself, but padel has many overhead shots, so the shoulder takes a lot of load. Building up slowly, warming up, strength work for the rotator cuff and shoulder blade, and not smashing every high ball keep the risk low."),
    ("Should I play padel with shoulder pain?", "Only if it doesn't hurt while you play and isn't worse the next day. Play high balls as lobs or soft bandejas instead of smashes. Stop if the pain gets worse during the game, and rest if you can't lift your arm without pain."),
    ("What exercises help shoulder pain from padel?", "Padel physios often use band external and internal rotation, prone T and Y raises, single-arm band pull-downs and, later, a kneeling single-arm press. A physio may add the sleeper stretch. Start light and keep pain mild."),
    ("How long does padel shoulder take to heal?", "Mild overload often settles in about 2 weeks. Tendon problems from overheads can take 6 to 8 weeks of rehab, and sometimes 3 to 6 months. Get it checked if it isn't better in 2 weeks."),
    ("Can a heavy padel racket cause shoulder pain?", "It can add to it. Sports doctors list racket weight and grip size among the things that change load on the arm. A lighter or less head-heavy racket may feel easier while your shoulder recovers."),
    ("When should I see a doctor about shoulder pain?", "See a GP or physio if it isn't better after about 2 weeks or keeps coming back. Go to A&E if the pain is sudden and very bad, you can't move your arm, it changed shape, or you have numbness or pins and needles that won't go away. Call 999 if you also have chest pain."),
    ("Which padel shot is hardest on the shoulder?", "The flat or topspin smash and the serve-like overheads, because they lift the arm high and fast. A well-timed bandeja with the ball in front of you is easier on the shoulder."),
]
page("padel-shoulder-pain.html", "Padel Shoulder Pain: Causes, Exercises + Shoulder Checker",
     "Padel shoulder pain explained: rotator cuff, impingement and overhead overload. Free checker by where and when it hurts, physio exercises and a return plan.",
     sh, sh_faq, "Padel shoulder pain")
DEMAND_PAGES += ["padel-shoulder-pain.html"]
exec((ROOT / "demand36.py").read_text())
