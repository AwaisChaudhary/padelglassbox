# ---------------- DEMAND RUN 42 (4 Dec 2026): padel wrist pain checker ----------------
# Executed from demand35.py (shares page(), quick(), href(), e(), AD, _bq2, _cards).
# Evidence: 'padel wrist pain causes exercises physio' (4 Dec 2026): Tienda Padel Point x5 wrist articles ('padel wrist syndrome',
# 'when to see a physiotherapist', 'persistent wrist pain'), Esprit Padel Shop 'wrist pain in padel' x3 locales (Oct 2026),
# Rehaboteket physio blog 'wrist pain in racket sports' (Jun 2026), London Bridge Orthopaedics 'padel, tennis and gym training:
# why wrist injuries are on the rise' (Jun 2026), Hinge Health physical therapists 'tennis wrist pain' x5 locales (May 2026).
# We had elbow, knee and shoulder pages; SH2 in DEMAND.md asked for a physio/hospital source + 1 more: 3 clinical + 2 padel sources.
wr_where = [("thumb", "Thumb side"), ("little", "Little-finger side"),
            ("back", "Back of the wrist"), ("palm", "Palm side, with tingling in the fingers")]
wr_when = [("hit", "When I hit: forehands, volleys, off-centre balls"), ("grip", "When I grip or twist (racket, jar, door handle)"),
           ("after", "After playing, or the next morning"), ("push", "Pushing up or pressing (press-ups, gym)")]
wr_how = [("slow", "Slowly, over days or weeks"), ("shot", "Suddenly, on one shot"), ("fall", "After a fall onto my hand")]
wr_flags = ["The wrist looks a different shape, or is badly swollen",
            "I can't move the wrist or grip at all",
            "Numbness or pins and needles that won't go away",
            "It clicks, clunks or feels unstable",
            "It hurts at night or when resting",
            "It is hot and red, or I feel feverish"]
wr_habits = ["I play more than I did 2 months ago",
             "I squeeze the racket hard all the time",
             "My grip feels thin, or I have never checked the size",
             "My racket is heavy, head-heavy or stiff for me",
             "I flick the wrist on volleys, smashes or glass shots",
             "I do gym lifts with my wrist bent back under load"]
wr = f'''<header class="hero"><div class="wrap"><h1>Padel wrist pain: what it could be and what helps</h1>
<p class="lead">Tell the checker which side of the wrist hurts, when, and how it started. It shows the problem hand specialists and physios most often link with that pattern, what to change now and when to get it checked. Tick your habits for tips that stop it coming back. It is general information, not a diagnosis.</p>
{quick("Most padel wrist pain is <strong>tendon overload</strong> from playing more than your wrist is used to, gripping too hard, a grip that is too thin, a heavy or stiff racket, or flicking the wrist on shots. Pain on the <strong>little-finger side</strong> can be the TFCC (a cartilage pad) and pain on the <strong>thumb side</strong> is often a tendon problem. Cut back your playing for a while instead of stopping completely, relax your grip, check your grip size, and start light wrist and forearm strength work. See a doctor or physio if it lasts more than <strong>2 weeks</strong>, or straight away after a fall onto your hand, if it looks out of shape, clicks or gives way, or you have numbness.", "2026-12-04")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="wp">
<div>
{_bq2("wp", "where", "Where does it hurt most?", wr_where, "little")}
{_bq2("wp", "when", "When does it hurt?", wr_when, "hit")}
{_bq2("wp", "how", "How did it start?", wr_how, "slow")}
<div class="q"><h3>Do any of these apply?</h3><ul class="check" id="wp-flags">{"".join(f'<li><label><input type="checkbox"><span>{e(x)}</span></label></li>' for x in wr_flags)}</ul></div>
<div class="q"><h3>Your habits (optional)</h3><ul class="check" id="wp-habits">{"".join(f'<li><label><input type="checkbox"><span>{e(x)}</span></label></li>' for x in wr_habits)}</ul></div>
</div>
<aside class="result" id="wp-out" aria-live="polite"><h2>Your wrist</h2><p>Pick where it hurts, when and how it started.</p></aside>
</div>
<p class="muted" style="margin-top:12px">The checker never replaces a doctor, physio or hand therapist. It only matches common patterns described by a hand surgery clinic, physiotherapists and padel coaches. Your answers stay on this device.</p>
</div></section>
{AD.format("wp-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Why does padel hurt your wrist?</h2></div><div class="grid">{_cards([
    ("Too much, too soon", "Every source we read puts a sudden rise in playing time first. Going from one game a week to four, or adding a tournament weekend, loads the tendons faster than they can adapt."),
    ("Gripping too hard", "A tight grip all rally long keeps the forearm and wrist tendons working the whole time. Physical therapists cite a review that found a very tight grip raises the pressure in the wrist by about a fifth. Squeeze only at contact: set yours with the <a href='" + href("padel-grip.html") + "#pressure'>grip pressure meter</a>."),
    ("Grip too thin", "A handle that is too small makes you squeeze harder to stop the racket turning. One or two overgrips is the cheapest fix. Check yours in <a href='" + href("padel-grip.html") + "'>how to hold a padel racket</a>."),
    ("Heavy, head-heavy or stiff racket", "More weight at the top of the racket and a hard frame send more shock and twist into the wrist, most of all on off-centre hits. Read <a href='" + href("racket-balance.html") + "'>racket weight and balance</a>."),
    ("Wrist flicks", "Letting the wrist bend back at impact, flicking volleys, smashing with the wrist bent forward, or hitting glass balls too close to your body all load the small wrist joints. A firm wrist and a swing from the shoulder and body is safer."),
    ("Falls and the gym", "Falling onto an outstretched hand when you dive or slip is a common way to sprain or break a wrist. Hand surgeons also see more wrist pain from gym lifts done with the wrist bent back under heavy load, on top of padel."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Common padel wrist problems</h2><p class="muted">What hand surgeons and physios most often see in racket players. Only an examination (and sometimes a scan) can tell them apart.</p></div>
<div class="tbl"><table><thead><tr><th>Problem</th><th>Where it hurts</th><th>Typical start</th><th>What usually helps</th></tr></thead><tbody>
<tr><td>Wrist tendinopathy (tendinitis)</td><td>Front or back crease of the wrist, or the thumb side; worse gripping and hitting</td><td>Slowly, after playing or lifting more</td><td>Less load for a while (not total rest), a relaxed grip, then graded strength work; often 6 to 12 weeks</td></tr>
<tr><td>TFCC injury (triangular fibrocartilage complex)</td><td>Little-finger side; worse on forehands, serves, twisting and pushing up; may click or feel unstable</td><td>Slowly from repeated twisting, or suddenly on a fall</td><td>Get it checked by a doctor or hand therapist, especially if it clicks or gives way</td></tr>
<tr><td>Wrist sprain (ligament)</td><td>Across the wrist; pain, swelling and weakness</td><td>A fall, a mishit or a sudden twist</td><td>Protect and rest it short term; see a doctor if it doesn't ease in a few days</td></tr>
<tr><td>Carpal tunnel syndrome (nerve)</td><td>Palm side, with tingling or numbness in the thumb and first fingers</td><td>Slowly; often worse at night</td><td>See a GP or physio; don't just play through numbness</td></tr>
<tr><td>Ganglion cyst</td><td>A smooth lump, often on the back of the wrist; can ache</td><td>Slowly</td><td>Often harmless, but have any new lump checked</td></tr>
<tr><td>Hidden fracture or stress injury</td><td>Deep or thumb-side pain after a fall, or pain that keeps building</td><td>A fall onto the hand, or slowly from overload</td><td>Get it checked the same day after a fall: some breaks don't show at first</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What can I do at home for wrist pain from padel?</h2></div><div class="grid">{_cards([
    ("Cut the load, don't stop moving", "Hand specialists say complete rest is rarely the answer for tendon pain. Play less, shorter and softer for a while, and skip the shots that hurt, but keep using the hand for daily tasks."),
    ("Don't play through pain", "Playing is fine if it stays mild during the game and isn't worse the next day. If it builds during a match, stop."),
    ("Ice first, then heat", "Ice wrapped in a towel helps in the first two or three days of a flare-up. After that, gentle heat can ease stiffness. Either can help after play."),
    ("Relax the grip", "Hold the racket loosely between shots and only firm up at contact. Add an overgrip if the handle feels thin, and change it when it gets slippery. See <a href='" + href("padel-overgrip.html") + "'>when to change an overgrip</a>."),
    ("Warm the wrist up", "Before the first rally: a minute of wrist circles and bending the wrist up and down, then easy hitting. Use the <a href='" + href("warm-up.html") + "'>warm-up timer</a>."),
    ("Short-term support", "A strap, sleeve or support can help for a short time while it settles. It is a short-term aid, not a fix. The strength work below is what makes the wrist tougher."),
])}</div></div></section>
<section style="padding-top:0" id="exercises"><div class="wrap"><div class="sh"><h2>Wrist exercises for padel players</h2><p class="muted">The exercises physical therapists use most for racket-sport wrists. Start with no weight or a very light one, move slowly, and keep any pain mild (about 3 out of 10 or less) and gone by the next day. The sets and reps are a common starting point, not a prescription.</p></div>
<div class="tbl"><table><thead><tr><th>Exercise</th><th>What it trains</th><th>How</th><th>Start with</th></tr></thead><tbody>
<tr><td>Wrist extension (curl up)</td><td>Muscles on the back of the forearm</td><td>Forearm on a table, palm down, hand over the edge. Lift the hand up, then lower it slowly.</td><td>2 x 12, light weight or band</td></tr>
<tr><td>Wrist flexion (curl)</td><td>Muscles on the palm side of the forearm</td><td>Same position, palm up. Curl the hand up, then lower slowly.</td><td>2 x 12, light weight or band</td></tr>
<tr><td>Slow lowering</td><td>Tendon strength</td><td>Lift with both hands, then lower with the sore hand over about 5 seconds.</td><td>2 x 10</td></tr>
<tr><td>Ball squeeze</td><td>Grip strength</td><td>Squeeze a padel ball or soft stress ball for 3 to 5 seconds, then let go fully.</td><td>2 x 10</td></tr>
<tr><td>Towel wringing</td><td>Forearm twist (pronation and supination)</td><td>Hold a rolled towel with both hands and wring it one way, then the other.</td><td>2 x 10 each way</td></tr>
<tr><td>Forearm stretches</td><td>Flexibility of both forearm sides</td><td>Arm straight, gently pull the hand down (back of forearm), then up (palm side) with the other hand.</td><td>2 x 20 s each way</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Do them 2 or 3 times a week. Add shoulder and shoulder-blade work too, since a strong shoulder takes load off the wrist: see the <a href="{href("padel-shoulder-pain.html")}#exercises">shoulder exercises</a> and the <a href="{href("padel-workout.html")}">padel workout builder</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which padel shots hurt the wrist most, and what to change?</h2></div>
<div class="tbl"><table><thead><tr><th>Shot</th><th>What often goes wrong</th><th>What to try</th></tr></thead><tbody>
<tr><td>Volley</td><td>Flicking the wrist to add pace, or a floppy wrist at contact</td><td>Short punch with a firm wrist, racket head above the hand. See <a href="{href("padel-volley.html")}">how to volley</a>.</td></tr>
<tr><td>Forehand with topspin</td><td>Rolling the wrist over hard to make spin</td><td>Swing low to high from the shoulder and body; use slice more often</td></tr>
<tr><td>Smash and víbora</td><td>Snapping the wrist forward with the wrist already bent</td><td>Let the body and arm make the power; the bandeja needs less wrist. See <a href="{href("bandeja-vs-vibora.html")}">bandeja vs víbora</a>.</td></tr>
<tr><td>Balls off the back glass</td><td>Letting the ball get too close, then rescuing it with the wrist</td><td>Move away from the glass early and turn side-on. See <a href="{href("padel-back-glass.html")}">playing off the back glass</a>.</td></tr>
<tr><td>Off-centre hits</td><td>The racket twists in your hand and jars the wrist</td><td>Watch the ball onto the racket; a round, head-light racket has a bigger sweet spot</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0" id="return"><div class="wrap"><div class="sh"><h2>When can I play padel again after a wrist injury?</h2><p class="muted">A common step-by-step return. Move on only when the last step causes no pain during or the day after.</p></div>
<div class="tbl"><table><thead><tr><th>Step</th><th>What you do</th><th>Move on when</th></tr></thead><tbody>
<tr><td>1. Settle it</td><td>Less load, no painful shots, daily use of the hand, ice or heat</td><td>Gripping a cup or door handle is mostly pain-free</td></tr>
<tr><td>2. Strength</td><td>The exercises above, slowly getting heavier</td><td>You can do them with little or no pain</td></tr>
<tr><td>3. Easy hitting</td><td>Soft rallies from the back, no volleys at pace, no smashes</td><td>A 30-minute session feels fine the next day</td></tr>
<tr><td>4. Half your usual padel</td><td>Return at about half your normal playing time; volleys and overheads back in, short games</td><td>Two weeks without a flare</td></tr>
<tr><td>5. Full play</td><td>Build back to your normal week, one extra session at a time</td><td>Keep the strength work going 2 times a week</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">A hand surgery clinic says wrist tendonitis often takes <strong>6 to 12 weeks</strong> with the right treatment and that graded loading works better than complete rest. If the pain comes back quickly at any step, drop back one step and get advice.</p>
<p class="muted" style="margin-top:14px">Sore elbow too? See <a href="{href("padel-elbow.html")}">padel elbow</a>. Shoulder? Try the <a href="{href("padel-shoulder-pain.html")}">shoulder pain checker</a>. Every body area: <a href="{href("padel-injuries.html")}">padel injuries and prevention</a>. Thinking about a lighter racket? The <a href="{href("racket-finder.html")}">racket finder</a> asks about arm pain first.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 4 Dec 2026: London Bridge Orthopaedics (hand and wrist surgery clinic) "Padel, tennis and gym training: why wrist injuries are on the rise" (Jun 2026: tendinopathy, TFCC on the little-finger side with clicking or instability, sprains after falls, ganglion cysts, hidden fractures and stress injuries; sudden load rises, gripping, topspin, volleys, off-centre hits, heavy rackets, wrong grip size, wrist-extended gym lifts; load change rather than complete rest, graded tendon loading, tendonitis often 6-12 weeks; see a specialist after 2 weeks or with swelling, weakness, a fall, clicking, numbness or pain every time you play); Hinge Health physical therapists "How to treat tennis wrist pain" (updated 28 May 2026: tendonitis, sprain, carpal tunnel; overuse, grip size, string tension and tight grip, about 20% more wrist pressure from a very tight grip; ice first 48-72 hours then heat; compression as a short-term fix; resisted wrist extension and flexion, wrist stretches, towel wringing, grip squeezes); Rehaboteket physiotherapist "Wrist pain in racket sports" (1 Jun 2026: overloaded tendons, load increases, technique, grip size, heavier racket or stiffer setup, playing through fatigue; reduce load, warm up, build gradually; seek care for acute, increasing or long-lasting pain); Esprit Padel "Wrist pain in padel: causes and solutions" (Oct 2026: wrist bending at impact, late reaches, bent-wrist smashes, glass shots close to the body, head-heavy or stiff rackets, thin grips; overgrips, wrist warm-up, slow lowering, ball squeezes, return at about half your usual volume). The checker, tables and return steps are our own summary in our own words, not medical advice.</p></div></section>'''
wr_faq = [
    ("Why does my wrist hurt after padel?", "Most often because the wrist and forearm tendons are overloaded: playing more than usual, gripping the racket too hard, a grip that is too thin, a heavy or stiff racket, or flicking the wrist on volleys and smashes. Cut back for a while, relax your grip and start light wrist strength work."),
    ("What does pain on the little-finger side of the wrist mean?", "In racket players it is often the TFCC, a cartilage pad on the little-finger side, or a tendon there. It tends to hurt on forehands, twisting and pushing up, and may click. Get it checked by a doctor or hand therapist if it lasts, clicks or feels unstable."),
    ("Should I play padel with a sore wrist?", "Only if the pain stays mild while you play and isn't worse the next day. Play shorter and softer, skip the shots that hurt and don't play through pain that builds. Hand specialists say less load usually works better than complete rest."),
    ("Can a padel grip that is too small cause wrist pain?", "Yes. A thin handle makes you squeeze harder to control the racket, which loads the wrist and forearm. Adding one or two overgrips is a cheap way to make the handle thicker."),
    ("Can a padel racket cause wrist pain?", "It can add to it. Heavy, head-heavy and stiff rackets send more twist and shock into the wrist, most of all on off-centre hits. A lighter, more head-light racket can feel easier while you recover."),
    ("What exercises help wrist pain from padel?", "Physical therapists often use wrist extension and flexion curls with a light weight or band, slow lowering, ball squeezes, towel wringing and forearm stretches, 2 or 3 times a week. Keep any pain mild."),
    ("How long does a padel wrist injury take to heal?", "Mild overload can settle in a couple of weeks. A hand surgery clinic says wrist tendonitis often takes 6 to 12 weeks with the right treatment. Return at about half your usual playing time and build up."),
    ("When should I see a doctor about wrist pain?", "If it lasts more than about 2 weeks or comes back every time you play, and straight away after a fall onto your hand, or if the wrist is swollen, out of shape, clicks or gives way, is weak when you grip, or you have numbness or tingling."),
]
page("padel-wrist-pain.html", "Padel Wrist Pain: Causes, Exercises + Wrist Pain Checker",
     "Padel wrist pain explained: tendon overload, TFCC, grip size and racket factors. Free checker by where and when it hurts, physio exercises and a return plan.",
     wr, wr_faq, "Padel wrist pain")
DEMAND_PAGES += ["padel-wrist-pain.html"]
exec((ROOT / "demand37.py").read_text())
