# ---------------- DEMAND RUN 43 (4 Dec 2026): padel lower back pain checker ----------------
# Executed from demand36.py (shares page(), quick(), href(), e(), AD, _bq2, _cards).
# Evidence: 'padel lower back pain causes exercises physio' (4 Dec 2026): Tienda Padel Point x3 lumbar articles
# ('lumbar stability guide', 'preventing back injuries: core', 'lumbar overload prevention'), Padel Magazine physio article,
# ITF 'lower back pain' sheet, LTA club 'preventing lower back pain', Blackroll x2, White House Clinic 'common padel injuries'
# (lower back 4th most reported). SH3 in DEMAND.md asked for ITF + 1 clinical source: ITF + NHS + NHS Leeds + HSS + physio.
bk_where = [("one", "Low back, one side"), ("middle", "Low back, across the middle"),
            ("leg", "Low back plus pain down the buttock or leg"), ("stiff", "Stiff all over, worse in the morning")]
bk_when = [("twist", "Twisting: glass shots, smashes, serves"), ("bend", "Bending low: chiquitas, low volleys, picking balls up"),
           ("arch", "Arching back: overheads and reaching for lobs"), ("after", "After playing, or the next morning")]
bk_how = [("slow", "Slowly, over days or weeks"), ("shot", "Suddenly, on one shot or movement"), ("fall", "After a fall or a hard knock")]
bk_flags = ["Numbness, tingling or weakness in both legs",
            "Loss of feeling around the genitals or bottom",
            "Trouble peeing, or peeing or pooing yourself",
            "I feel hot, shivery or unwell, or have a fever",
            "Severe pain that started suddenly or is getting worse fast",
            "It is worse at night, or I have lost weight without trying"]
bk_habits = ["I play more than I did 2 months ago",
             "I sit for long hours at work or driving",
             "I bend from the back for low balls, not my knees",
             "I swing with my arms and back, not my hips and legs",
             "I rarely do core or trunk exercises",
             "I skip the warm-up or cool-down"]
bk = f'''<header class="hero"><div class="wrap"><h1>Padel lower back pain: what it could be and what helps</h1>
<p class="lead">Tell the checker where your back hurts, which movement sets it off and how it started. It shows the pattern sports doctors and physios most often link with it, what to change now and when to get help. Tick your habits for tips that stop it coming back. It is general information, not a diagnosis.</p>
{quick("Most lower back pain from padel is a <strong>muscle or ligament strain</strong> from twisting, bending low and reaching back for overheads, often after playing more than usual. The International Tennis Federation says about <strong>95%</strong> of low back pain has no serious cause. Keep gently active instead of resting in bed (no more than 2 days), use heat for stiffness, start easy back and core exercises after 2 or 3 days, and bend your knees, not your back, on low balls. The NHS says back pain usually improves within <strong>a few weeks</strong>. Call <strong>999</strong> or go to A&amp;E if you have numbness or weakness in both legs, numbness around your bottom or genitals, or bladder or bowel changes.", "2026-12-04")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="bkp">
<div>
{_bq2("bkp", "where", "Where does it hurt?", bk_where, "one")}
{_bq2("bkp", "when", "What sets it off?", bk_when, "twist")}
{_bq2("bkp", "how", "How did it start?", bk_how, "slow")}
<div class="q"><h3>Do any of these apply?</h3><ul class="check" id="bkp-flags">{"".join(f'<li><label><input type="checkbox"><span>{e(x)}</span></label></li>' for x in bk_flags)}</ul></div>
<div class="q"><h3>Your habits (optional)</h3><ul class="check" id="bkp-habits">{"".join(f'<li><label><input type="checkbox"><span>{e(x)}</span></label></li>' for x in bk_habits)}</ul></div>
</div>
<aside class="result" id="bkp-out" aria-live="polite"><h2>Your back</h2><p>Pick where it hurts, what sets it off and how it started.</p></aside>
</div>
<p class="muted" style="margin-top:12px">The checker never replaces a doctor or physiotherapist. It only matches common patterns described by the ITF, the NHS and physiotherapists. Your answers stay on this device.</p>
</div></section>
{AD.format("bkp-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Why does padel hurt your lower back?</h2><p class="muted">Lower back pain is one of the four most reported problem areas in padel studies, with the elbow, knee and shoulder. A physiotherapist writing for Padel Magazine puts it at almost 15% of padel injuries.</p></div><div class="grid">{_cards([
    ("Twist, bend and arch, again and again", "Padel asks the low back to rotate, bend forward and arch back, often in the same rally. Glass shots and serves twist it, chiquitas and low volleys bend it, and smashes and bandejas arch it. The ITF names this mix of rotation, bending and arching as the main load on tennis players' backs too."),
    ("Too much, too soon", "Going from one game a week to several, a tournament weekend or a camp loads the back muscles faster than they can adapt. NHS Leeds lists a sudden change in activity as a common trigger."),
    ("Bending from the back", "Reaching down for low balls with straight legs puts the work on the back. Bending the knees and staying low with the legs spreads the load."),
    ("Arm-only swings", "When the hips and legs don't turn, the low back twists more to make up the power. Turning the hips and shoulders together is kinder on the back."),
    ("Weak or tight trunk and hips", "The ITF lists muscle weakness and imbalance among the main causes. Tight hips and a weak core leave the low back doing more than its share."),
    ("Sitting all day, then playing", "Long hours at a desk or driving, then a cold start on court, is a common pattern. Warm up for at least 10 minutes and change position often during the day."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Common lower back problems in padel players</h2><p class="muted">Only an examination (and sometimes a scan) can tell them apart. Most back pain is the first type.</p></div>
<div class="tbl"><table><thead><tr><th>Problem</th><th>What it feels like</th><th>Typical start</th><th>What usually helps</th></tr></thead><tbody>
<tr><td>Muscle or ligament strain (non-specific back pain)</td><td>Sharp or dull ache, often on one side, worse when you move; muscles may spasm</td><td>After a twist or a heavy week, or the next morning</td><td>Keep moving gently, heat, painkillers if needed, easy exercises from day 2 or 3; usually better in a few weeks</td></tr>
<tr><td>Stiff, overloaded back</td><td>Stiffness across the low back, worse in the morning or after sitting</td><td>Slowly, with more padel or more sitting</td><td>Movement, warm-ups, core and hip work, building up playing time slowly</td></tr>
<tr><td>Disc bulge or slipped disc</td><td>Back pain plus pain, tingling or numbness down one buttock or leg (sciatica); can be worse coughing or sneezing</td><td>Suddenly on a bend or twist, or slowly</td><td>Often settles with time and activity; see a GP or physio, and get urgent help for the red flags below</td></tr>
<tr><td>Joint irritation (facet joints)</td><td>Pain on one side, worse arching back or twisting, for example on smashes</td><td>Slowly, with many overheads</td><td>Fewer overheads for a while, more bandejas, trunk strength; see a physio if it lasts</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">NHS Leeds notes that about 40% of people over 30 and 50% over 40 have disc bulges on a scan with no pain at all, and that most disc prolapses shrink over time. A scan result is only part of the story.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What can I do at home for back pain from padel?</h2></div><div class="grid">{_cards([
    ("Keep moving", "Stay as active as you can with daily tasks and walking. The NHS and the ITF both advise against bed rest; the ITF says no more than 2 days. Pain when you move does not mean you are causing harm."),
    ("Heat for stiffness, ice for a fresh strain", "A heat pack or hot water bottle wrapped in a towel eases stiffness and spasm. An ice pack wrapped in a towel can help a fresh strain. Never put either straight on the skin."),
    ("Painkillers, if you need them", "The NHS says anti-inflammatory painkillers such as ibuprofen may help but don't suit everyone, and paracetamol alone is not recommended for back pain. Ask a pharmacist if you are unsure."),
    ("Easy exercises after 2 or 3 days", "Start gentle back and core exercises (below) once the sharpest pain eases, usually after 2 or 3 days. Stop any exercise that makes the pain clearly worse."),
    ("Change position often", "Get up and move every half an hour if you sit at work. Walking, swimming, yoga and pilates may also help, the NHS says."),
    ("Play smaller, not never", "When you go back on court, skip smashes and deep glass shots at first, and keep games short. Build back up over a couple of weeks."),
])}</div></div></section>
<section style="padding-top:0" id="exercises"><div class="wrap"><div class="sh"><h2>Lower back exercises for padel players</h2><p class="muted">Exercises the ITF, NHS physios and padel physios suggest for low back pain. Move slowly and keep any pain mild (about 3 out of 10 or less) and gone by the next day. The reps are a common starting point, not a prescription.</p></div>
<div class="tbl"><table><thead><tr><th>Exercise</th><th>What it does</th><th>How</th><th>Start with</th></tr></thead><tbody>
<tr><td>Knee rolls</td><td>Gentle twist for a stiff back</td><td>Lie on your back, knees bent and together. Let both knees roll slowly to one side, then the other.</td><td>10 to 15 each way</td></tr>
<tr><td>Cat-cow</td><td>Bending and arching without load</td><td>On hands and knees, slowly round your back up, then let it dip down.</td><td>10 to 15 slow reps</td></tr>
<tr><td>Bridge</td><td>Glutes and low back working together</td><td>Lie on your back, knees bent. Push through your heels and lift your hips until knees, hips and shoulders line up. Lower slowly.</td><td>3 x 10</td></tr>
<tr><td>Bird dog</td><td>Trunk control while arms and legs move</td><td>On hands and knees, reach one arm forward and the opposite leg back. Keep your back still. Swap sides.</td><td>3 x 10 (5 each side)</td></tr>
<tr><td>Plank</td><td>Deep core strength</td><td>On forearms and toes (or knees), body in a straight line. Breathe normally.</td><td>3 x 15 seconds</td></tr>
<tr><td>Straight and oblique crunch</td><td>Front and side of the trunk, the muscles that control twisting</td><td>Lie on your back, knees bent. Curl your shoulders a little off the floor and hold 3 seconds; then curl towards one knee, then the other.</td><td>2 x 10</td></tr>
<tr><td>Low back stretch</td><td>Loosens the low back after play</td><td>Hold the edge of a table, sit back into a squat and let your back round and hang.</td><td>2 or 3 x 20 to 30 seconds</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Do the strength exercises at least twice a week, as the ITF advises, and keep going after the pain has gone: that is what stops it coming back. More core and hip work: the <a href="{href("padel-workout.html")}">padel workout builder</a>. Stretch after games with the <a href="{href("padel-cool-down.html")}">cool-down stretch timer</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which padel shots hurt the back most, and what to change?</h2></div>
<div class="tbl"><table><thead><tr><th>Shot or move</th><th>What often goes wrong</th><th>What to try</th></tr></thead><tbody>
<tr><td>Smash and víbora</td><td>Arching far back under a deep lob</td><td>Get under the ball early with side steps; play a <a href="{href("bandeja-vs-vibora.html")}">bandeja</a> on deep lobs, which needs less arching. See <a href="{href("padel-smash.html")}">how to smash</a>.</td></tr>
<tr><td>Balls off the back glass</td><td>Twisting the back while the feet stay still</td><td>Move your feet, turn side-on early and turn hips and shoulders together. See <a href="{href("padel-back-glass.html")}">playing off the back glass</a>.</td></tr>
<tr><td>Low volleys and chiquitas</td><td>Bending from the waist with straight legs</td><td>Bend the knees and widen your stance; keep your chest up</td></tr>
<tr><td>Serve</td><td>Bending and twisting at the same time</td><td>Bend the knees to drop the ball, not the back; the padel serve is underarm and needs little power</td></tr>
<tr><td>Picking up balls</td><td>Dozens of straight-leg bends per session</td><td>Squat down, or use the racket and foot to lift balls</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0" id="return"><div class="wrap"><div class="sh"><h2>When can I play padel again with back pain?</h2><p class="muted">A common step-by-step return. Move on only when the last step causes no more than mild pain during, and none the day after.</p></div>
<div class="tbl"><table><thead><tr><th>Step</th><th>What you do</th><th>Move on when</th></tr></thead><tbody>
<tr><td>1. Settle it</td><td>Keep moving, heat, walking; no bed rest beyond 2 days</td><td>Daily tasks and walking feel mostly fine</td></tr>
<tr><td>2. Exercises</td><td>Knee rolls and cat-cow, then bridges, bird dogs and planks</td><td>You can do them with little or no pain</td></tr>
<tr><td>3. Easy hitting</td><td>Soft rallies from a small area, no smashes, no deep glass shots</td><td>A 30-minute session feels fine the next day</td></tr>
<tr><td>4. Short games</td><td>Friendly games, bandejas instead of smashes, fewer lobs chased back</td><td>Two weeks without a flare</td></tr>
<tr><td>5. Full play</td><td>Build back to your normal week one session at a time</td><td>Keep core work going twice a week</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">The ITF's return advice for tennis players is the same idea: start hitting in a small area, add serves, overheads and wide balls last, and build up slowly. If pain comes back every time you play, see a physio instead of managing it match by match.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>When should I see a doctor about back pain?</h2></div>
<div class="tbl"><table><thead><tr><th>What you notice</th><th>What to do (UK)</th></tr></thead><tbody>
<tr><td>Numbness, tingling or weakness in both legs; loss of feeling around the genitals or bottom; trouble peeing or bowel changes; chest pain; pain after a serious accident</td><td>Call <strong>999</strong> or go to A&amp;E now</td></tr>
<tr><td>You feel hot, shivery or unwell, or severe pain started suddenly or is getting worse fast</td><td>Urgent GP appointment or <strong>NHS 111</strong></td></tr>
<tr><td>Pain or tingling down one leg to the foot, or a weak leg</td><td>See a GP or sports doctor soon</td></tr>
<tr><td>Not better after a few weeks; stops daily activities; worse at night; lost weight without trying; worse when coughing or sneezing</td><td>See a GP</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Outside the UK, use your local emergency number and health service.</p>
<p class="muted" style="margin-top:14px">Other sore spots? Try the <a href="{href("padel-knee-pain.html")}">knee</a>, <a href="{href("padel-shoulder-pain.html")}">shoulder</a> and <a href="{href("padel-wrist-pain.html")}">wrist</a> pain checkers, or see every area in <a href="{href("padel-injuries.html")}">padel injuries and prevention</a>. Warm up first with the <a href="{href("warm-up.html")}">warm-up timer</a>.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 4 Dec 2026: International Tennis Federation "Lower back pain" injury sheet (Nov 2019: rotation, bending and arching on the serve; posture, muscle imbalance, overuse; about 95% of low back pain has no specific cause; no bed rest beyond 2 days; see a doctor for shooting leg pain, tingling, numbness or weakness; knee rolls, cat-cow, bridge, crunches, ball balance; warm up and cool down 10 minutes; trunk exercises at least twice a week; return from a small hitting area); NHS "Back pain" (reviewed 5 Mar 2026: usually improves within a few weeks; stay active; ibuprofen may help, paracetamol alone not recommended; ice or heat in a towel; walking, swimming, yoga, pilates; GP, 111 and 999 lists); Leeds Community Healthcare NHS Trust "New and undiagnosed back problems" (Apr 2026: keep gently active, avoid bed rest, warmth, cat-cow and knee rolls 10-15 times, disc bulges on MRI in 40% over 30 and 50% over 40, most disc prolapses shrink); Padel Magazine, physiotherapist Alan Bugarin "How to treat lower back pain in padel" (almost 15% of padel injuries; mostly muscle or ligament; rest no more than 2-3 days; exercises from 2-3 days; 3 x 10 reps, plank 3 x 15 s); Hospital for Special Surgery (Jan 2024: overuse, fatigue, dynamic warm-up, slow return); Dahmen et al., BMJ Open Sport and Exercise Medicine 2023 (padel injury review: elbow, knee, shoulder, lower back). The checker, tables and steps are our own summary in our own words, not medical advice.</p></div></section>'''
bk_faq = [
    ("Why does my lower back hurt after padel?", "Usually because the back muscles and ligaments are overloaded by twisting on glass shots, bending low for volleys and arching back for smashes, often after playing more than usual. Most of this pain is a strain with no serious cause and settles within a few weeks."),
    ("Is padel bad for your back?", "Not by itself, but lower back pain is one of the four most reported problem areas in padel studies. Warming up, bending your knees for low balls, turning your hips with your shoulders and doing core work twice a week all lower the load."),
    ("Should I play padel with lower back pain?", "Rest from padel for a few days, but keep moving: walking and daily tasks help, and the ITF says no more than 2 days of bed rest. Go back with soft rallies and no smashes, and stop if the pain builds."),
    ("What exercises help lower back pain from padel?", "Knee rolls and cat-cow for stiffness, then bridges, bird dogs, planks and crunches for strength. Start 2 or 3 days after the sharpest pain eases and do the strength work at least twice a week."),
    ("Heat or ice for back pain from padel?", "Heat wrapped in a towel is best for stiffness and muscle spasm. Ice wrapped in a towel can help a fresh strain in the first couple of days. Never put either straight on the skin."),
    ("How long does a back strain from padel take to heal?", "The NHS says back pain usually improves within a few weeks. Return at about half your usual padel, with smashes added last, and build up over a couple of weeks."),
    ("Can a smash hurt your lower back?", "Yes. Arching far back under a deep lob loads the joints at the back of the spine. Move under the ball early and play a bandeja on deep lobs, which needs less arching."),
    ("When is back pain an emergency?", "Call 999 or go to A&E if you have numbness, tingling or weakness in both legs, loss of feeling around the genitals or bottom, trouble peeing or bowel changes, chest pain, or pain after a serious accident."),
]
page("padel-back-pain.html", "Padel Lower Back Pain: Causes, Exercises + Back Pain Checker",
     "Padel lower back pain explained: twisting, bending and smashes. Free checker by where and when it hurts, core exercises, a return plan and when to see a doctor.",
     bk, bk_faq, "Padel back pain")
DEMAND_PAGES += ["padel-back-pain.html"]
exec((ROOT / "demand38.py").read_text())
