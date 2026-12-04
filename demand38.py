# ---------------- DEMAND RUN 44 (4 Dec 2026): padel ankle sprain checker ----------------
# Executed from demand37.py (shares page(), quick(), href(), e(), AD, go(), AFF_ATTR, AFF_NOTE, _bq2, _cards).
# Evidence: SH5 in DEMAND.md ('padel ankle sprain', next in the injury checker series); search 4 Dec 2026
# 'padel ankle sprain recovery return to play' (ITF ankle sprain sheet, PAASS return-to-sport framework via Physiotutors,
# Physio-pedia, WebMD, tennis physio pages) and 'padel ankle sprain injury padel players most common' (5+ padel injury studies:
# PMC 2025 Portuguese and Spanish padel injury papers, Cumbria padel-related injuries review, Aspetar padel issue).
# /padel-injuries only had a 3-line ankle zone. Sources used: ITF, NHS, Aspetar, PAASS (BJSM 2021), Ottawa ankle rules.
an_what = [("out", "Rolled it: foot turned in, outside of ankle hurts"), ("in", "Foot turned out: inside of ankle hurts"),
           ("ball", "Stepped or landed on a ball"), ("twist", "Twisted on a planted foot")]
an_walk = [("ok", "I can walk almost normally"), ("limp", "I can walk, but with a limp"), ("no", "I can't take 4 steps on it")]
an_swell = [("small", "Little or no swelling"), ("some", "Clear swelling"), ("big", "Big swelling and bruising")]
an_when = [("new", "Today or in the last 2 days"), ("week", "3 days to 2 weeks ago"), ("old", "More than 2 weeks ago"),
           ("again", "It keeps going over")]
an_flags = ["I heard a crack or snap, or it feels broken",
            "The ankle or foot looks out of shape",
            "Pressing on the ankle bone tips or the outer middle of my foot really hurts",
            "My foot is numb, tingly, cold, pale or blue",
            "I have a fever or the ankle is hot and red without an injury"]
an_habits = ["I've sprained this ankle before",
             "My shoes are running shoes, or the soles are worn smooth",
             "Loose balls often stay on our side of the court",
             "I never do balance or calf exercises",
             "I skip the warm-up",
             "I play long sessions and get tired late on"]
an = f'''<header class="hero"><div class="wrap"><h1>Padel ankle sprain: how bad is it and when can you play?</h1>
<p class="lead">Rolled your ankle on court? Tell the checker how it happened, whether you can walk and how swollen it is. It shows how serious it looks, what to do at this stage, and the next step back to padel. Tick your habits for tips that stop it happening again. It is general information, not a diagnosis.</p>
{quick("Most padel ankle sprains happen when the foot turns in on a quick change of direction or on a loose ball, hurting the ligaments on the <strong>outside</strong> of the ankle. Stop playing, then for the first <strong>2 to 3 days</strong> rest it, use ice wrapped in a towel, a compression bandage and keep it raised. The NHS says most sprains feel better within about <strong>2 weeks</strong>, but bad ones can need up to <strong>8 weeks</strong> before running. The ITF advises tape or a lace-up brace when you go back, and full matches only after <strong>2 weeks</strong> of practice games without problems. Go to A&amp;E or an urgent treatment centre if you can't take 4 steps, heard a crack or the ankle looks out of shape.", "2026-12-04")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="ank">
<div>
{_bq2("ank", "what", "How did it happen?", an_what, "out")}
{_bq2("ank", "walk", "Can you walk on it?", an_walk, "limp")}
{_bq2("ank", "swell", "How swollen is it?", an_swell, "some")}
{_bq2("ank", "when", "When did it happen?", an_when, "new")}
<div class="q"><h3>Do any of these apply?</h3><ul class="check" id="ank-flags">{"".join(f'<li><label><input type="checkbox"><span>{e(x)}</span></label></li>' for x in an_flags)}</ul></div>
<div class="q"><h3>Your habits (optional)</h3><ul class="check" id="ank-habits">{"".join(f'<li><label><input type="checkbox"><span>{e(x)}</span></label></li>' for x in an_habits)}</ul></div>
</div>
<aside class="result" id="ank-out" aria-live="polite"><h2>Your ankle</h2><p>Pick how it happened, how you walk and how swollen it is.</p></aside>
</div>
<p class="muted" style="margin-top:12px">The checker never replaces a doctor or physiotherapist. It only matches common patterns described by the ITF, the NHS and sports physios. Your answers stay on this device.</p>
</div></section>
{AD.format("ank-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Why do ankle sprains happen in padel?</h2><p class="muted">Leg injuries are the biggest group in padel. A 2023 review in the Aspetar Sports Medicine Journal says about 4 or 5 in every 10 padel injuries are in the lower limb, and that at least half of players can expect some injury in a season.</p></div><div class="grid">{_cards([
    ("Quick changes of direction", "Padel is short sprints, stops and side steps in a small box. When you push off or land with the foot turned in, your weight rolls onto the outside edge and stretches or tears the outer ligaments. The ITF calls this the most common ankle injury in racket sport."),
    ("Loose balls on court", "Stepping on a ball is a classic way to go over. The ITF lists clearing balls off court as a basic prevention step. Pocket spare balls or push them to the back fence between points."),
    ("Shoes that don't grip or support", "Running shoes have little side support and the wrong sole for sand turf. Worn soles slide and then catch. Padel or court shoes with the right sole for your surface help."),
    ("Late in the match", "The ITF notes that most injuries happen late in matches or late in the day, when legs are tired and footwork gets sloppy."),
    ("A sprain you had before", "An ankle that has gone over once is more likely to go again, especially if balance and strength were never trained back. That is why the rehab steps below matter more than the rest days."),
    ("Close to the glass and fence", "Reaching for wide balls near the walls means landing in awkward positions on one foot. Move your feet early instead of lunging at the last second."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How bad is my sprained ankle?</h2><p class="muted">Doctors grade sprains by how much the ligaments are stretched or torn. Only an examination can tell for sure; this is the usual picture.</p></div>
<div class="tbl"><table><thead><tr><th>How it looks</th><th>Walking</th><th>Swelling and bruising</th><th>What it usually means</th></tr></thead><tbody>
<tr><td>Mild</td><td>Almost normal, a little sore</td><td>Little swelling</td><td>Ligaments stretched. Self-care, then the rehab steps</td></tr>
<tr><td>Moderate</td><td>Limping, hard to push off</td><td>Clear swelling, bruising after a day or two</td><td>Partial tear likely. Self-care and rehab; see a physio if it is slow</td></tr>
<tr><td>Severe</td><td>Can't take 4 steps, or the ankle feels loose</td><td>Big swelling, wide bruising</td><td>Possible complete tear or fracture. Get it checked the same day</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Doctors often use the Ottawa ankle rules to decide on an X-ray: pain at the ankle bone tips or the outer middle of the foot when pressed, or not being able to take 4 steps right after the injury and in the clinic. If that sounds like you, get checked. Pain on the inside of the ankle is less common (the ITF says 5 to 10% of sprains) and is worth a check too.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What should I do in the first 2 to 3 days?</h2></div><div class="grid">{_cards([
    ("Stop playing", "Don't play on. Get off court and look at it. Walking it off can turn a mild sprain into a bad one."),
    ("Compression first", "Put a compression bandage on straight away. The ITF says it matters even more than ice. Take it off at night and if your toes go numb, cold or pale."),
    ("Ice in a towel", "Ice or a bag of frozen peas wrapped in a towel for 10 to 20 minutes, every 2 to 3 hours on day one. Never straight on the skin."),
    ("Keep it raised", "Rest with the ankle above the level of your heart as much as you can. It lets the swelling drain."),
    ("Avoid heat and alcohol", "The NHS advises no heat, alcohol, running or massage for the first 3 days, as they can make swelling worse."),
    ("Walk as pain allows", "After the first day or two, start walking a little, heel to toe. Crutches for the first few days can help if you limp badly. Painkillers can help; ask a pharmacist."),
])}</div></div></section>
<section style="padding-top:0" id="exercises"><div class="wrap"><div class="sh"><h2>Ankle sprain exercises for padel players</h2><p class="muted">Based on the ITF's three-stage ankle plan. Start when the worst pain and swelling have settled, usually after 2 to 5 days. Keep any pain mild and gone by the next day.</p></div>
<div class="tbl"><table><thead><tr><th>Stage</th><th>Exercise</th><th>How</th><th>Start with</th></tr></thead><tbody>
<tr><td>1. Movement</td><td>Ankle circles and alphabet</td><td>Sit, lift the foot and draw slow circles or the letters A to Z with your toes</td><td>10 to 20 each way</td></tr>
<tr><td>1. Movement</td><td>Towel slide</td><td>Seated, slide a towel forward and back under the foot</td><td>1 to 2 minutes</td></tr>
<tr><td>1. Strength</td><td>Band push-outs</td><td>Elastic band round the foot, push the foot outwards against it (this trains the muscles that stop you rolling over)</td><td>2 to 3 x 10 to 20</td></tr>
<tr><td>1. Balance</td><td>Single-leg stand</td><td>Stand on the injured leg near a wall. When easy, close your eyes or stand on a cushion</td><td>3 x 30 seconds</td></tr>
<tr><td>2. Strength</td><td>Calf raises</td><td>Rise up on both toes, then on the injured leg only. Lower slowly</td><td>3 x 10 to 15</td></tr>
<tr><td>2. Control</td><td>Quick feet and skipping</td><td>Small fast steps on the spot, then skipping on a soft surface, from 1 minute up to 10</td><td>1 minute, build up</td></tr>
<tr><td>2. Power</td><td>Jog, stop, sprint, hop</td><td>Jogging, then starts and stops, then short sprints, side steps and small hops</td><td>Short blocks, build up</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Swimming or cycling for 15 to 30 minutes a day keeps you fit while the ankle heals, the ITF suggests. Keep the balance and calf work going twice a week for good: that is what protects the ankle from the next sprain. More leg work: the <a href="{href("padel-workout.html")}">padel workout builder</a>.</p></div></section>
<section style="padding-top:0" id="return"><div class="wrap"><div class="sh"><h2>When can I play padel again after an ankle sprain?</h2><p class="muted">Go by what the ankle can do, not by the calendar. Move on only when the last step causes no more than mild pain during, and none the next day.</p></div>
<div class="tbl"><table><thead><tr><th>Step</th><th>What you do</th><th>Move on when</th></tr></thead><tbody>
<tr><td>1. Settle it</td><td>Compression, ice, raise it, short walks (first 2 to 5 days)</td><td>You walk without a limp</td></tr>
<tr><td>2. Rehab</td><td>Stage 1 and 2 exercises above</td><td>Single-leg calf raises and a 30-second single-leg balance feel normal</td></tr>
<tr><td>3. Move like padel</td><td>Jogging, side steps, split steps, short sprints and stops</td><td>Quick direction changes don't hurt or feel wobbly</td></tr>
<tr><td>4. Easy hitting</td><td>Tape or a lace-up brace. Rallies from a small area, then volleys and overheads; the ITF says to be careful with wide balls and jumps</td><td>A full practice session feels fine the next day</td></tr>
<tr><td>5. Practice games</td><td>Friendly games with the brace or tape</td><td>The ITF suggests 2 weeks of practice games without problems before real matches</td></tr>
<tr><td>6. Full play</td><td>Back to your normal padel</td><td>Keep the brace or tape for about 3 months, and the balance work for good</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">A 2021 international consensus on return to sport after ankle sprains (the PAASS framework, British Journal of Sports Medicine) checks five things before you go back: pain, ankle movement and strength, how stable and confident you feel, balance and control, and sport-type tasks like hopping, cutting and a full training session. A physio can test these for you.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Should I wear an ankle brace or tape for padel?</h2></div><div class="grid">{_cards([
    ("After a sprain: yes, for a while", "The ITF advises tape, a lace-up brace or a higher shoe for the first 3 months back. It says this lowers the chance of spraining it again and does not weaken the ankle."),
    ("Brace or tape?", "Tape needs someone who knows how to apply it and loosens during play. A lace-up brace is easy to put on yourself and reuse. Either is fine; pick what feels secure in your shoe."),
    ("Not a replacement for rehab", "A brace protects the ankle while it gets stronger. Balance and calf exercises are what fix the weakness underneath."),
    ("Never sprained it?", "There is no need to brace a healthy ankle by default. Good shoes, a warm-up and clearing balls off court do more."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>When should I see a doctor about a sprained ankle?</h2></div>
<div class="tbl"><table><thead><tr><th>What you notice</th><th>What to do (UK)</th></tr></thead><tbody>
<tr><td>You heard a crack, the ankle or foot looks out of shape, you can't put weight on it, or the foot is numb, pale, blue or cold</td><td>Go to an urgent treatment centre or A&amp;E now</td></tr>
<tr><td>Severe pain, or pain when you press the ankle bone tips or the outer middle of the foot</td><td>Same-day check (urgent treatment centre or <strong>NHS 111</strong>) for a possible X-ray</td></tr>
<tr><td>Not getting better after about 2 weeks of self-care, or the ankle keeps giving way</td><td>See a GP or physiotherapist</td></tr>
<tr><td>The ankle is hot, red and swollen and you feel unwell, without an injury</td><td>Call <strong>NHS 111</strong> or see a GP the same day</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Outside the UK, use your local emergency number and health service.</p>
<p class="muted" style="margin-top:14px">Other sore spots? Try the <a href="{href("padel-knee-pain.html")}">knee</a>, <a href="{href("padel-back-pain.html")}">back</a>, <a href="{href("padel-shoulder-pain.html")}">shoulder</a> and <a href="{href("padel-wrist-pain.html")}">wrist</a> pain checkers, the <a href="{href("padel-injuries.html")}#calf-strain">calf strain</a> and <a href="{href("padel-injuries.html")}#heel-pain">heel pain</a> sections, or every area in <a href="{href("padel-injuries.html")}">padel injuries and prevention</a>. Train your feet with the <a href="{href("padel-footwork.html")}">footwork trainer</a> and warm up with the <a href="{href("warm-up.html")}">warm-up timer</a>.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 4 Dec 2026: International Tennis Federation "Ankle sprain" injury sheet (Nov 2019: foot turning in on the outside ligaments, the most common racket-sport injury; inside-ankle sprains 5-10%; first 48 hours rest, compression first, ice 10-15 minutes in a towel, elevation; rehab after 2-5 days; circles, towel slide, band eversion 10-20, single-leg balance, swim or cycle 15-30 minutes; calf raises, skipping 1 up to 10-15 minutes, jog-stop-sprint; tape or lace-up brace for 3 months, does not weaken the ankle; 2 weeks of practice matches before full play; clear balls off court, most injuries late in matches); NHS "Sprains and strains" (PRICE for 2 to 3 days, no heat, alcohol, running or massage for 3 days; most feel better in about 2 weeks; avoid strenuous exercise such as running for up to 8 weeks; A&amp;E or urgent treatment centre for a crack, out-of-shape joint, can't bear weight, numbness or colour change); Eirale and de Gasperis "Injuries in padel", Aspetar Sports Medicine Journal vol 12 (Mar 2023: lower limb about 4-5 in 10 padel injuries, 50-87% season injury risk); Smith et al. PAASS framework, British Journal of Sports Medicine 2021 (5 return-to-sport domains, summarised by Physiotutors); Stiell et al. Ottawa ankle rules (first published 1992). The checker, tables and steps are our own summary in our own words, not medical advice.</p></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Shoes that grip your court</h3><p>Worn or wrong shoes are one of the easiest ankle risks to fix. Padel shoes with a herringbone or omni sole grip sand turf without catching. See the <a href="{href("padel-shoes.html")}">padel shoe finder</a> for what to look for.</p><ul class="aff-links"><li><a href="{go("padel-shoes")}" {AFF_ATTR}>Padel shoes</a></li><li><a href="{go("padel-balls")}" {AFF_ATTR}>Padel balls</a></li></ul>{AFF_NOTE}</div></div></section>'''
an_faq = [
    ("How long does a sprained ankle from padel take to heal?", "The NHS says most sprains feel better within about 2 weeks, but a bad one can need up to 8 weeks before strenuous exercise such as running. In padel, go back step by step and play about 2 weeks of practice games without problems before real matches, as the ITF advises."),
    ("Can I play padel with a sprained ankle?", "Not in the first days. Rest it with compression, ice and elevation for 2 to 3 days, then do the rehab steps. Go back on court only when you can walk without a limp, do single-leg calf raises and change direction without pain, wearing tape or a brace."),
    ("Should I wear an ankle brace for padel after a sprain?", "Yes, for a while. The ITF advises tape, a lace-up brace or a higher shoe for the first 3 months back, and says this lowers the risk of spraining it again without weakening the ankle."),
    ("How do I know if my ankle is broken or sprained?", "You can't be sure without an examination. Get it checked the same day if you heard a crack, it looks out of shape, you can't take 4 steps, or pressing the ankle bone tips or the outer middle of your foot really hurts. These are the signs doctors use to decide on an X-ray."),
    ("Ice or heat for a sprained ankle?", "Ice wrapped in a towel, 10 to 20 minutes at a time, plus a compression bandage and keeping it raised in the first 2 to 3 days. The NHS advises no heat, alcohol, running or massage for the first 3 days."),
    ("What exercises help a sprained ankle?", "Ankle circles, band push-outs and single-leg balance first, then calf raises, quick feet and skipping, then jogging, sprints, side steps and hops. Keep balance and calf work going twice a week to stop it happening again."),
    ("How do you avoid rolling your ankle in padel?", "Wear padel or court shoes with grip for your surface and replace worn soles, clear loose balls off your side between points, warm up with side steps and quick feet, train balance, and move your feet early instead of lunging late."),
    ("Why does my ankle keep giving way after a sprain?", "Often because balance and strength were never fully trained back, so the ankle stays unstable. Do the balance and calf exercises for longer, wear a brace for padel, and see a physio if it keeps happening."),
]
page("padel-ankle-sprain.html", "Padel Ankle Sprain: Recovery Time, Exercises + Checker",
     "Rolled your ankle playing padel? Free checker by how it happened, walking and swelling, plus first aid, rehab exercises, brace advice and a return plan.",
     an, an_faq, "Padel ankle sprain")
DEMAND_PAGES += ["padel-ankle-sprain.html"]
exec((ROOT / "demand39.py").read_text())
