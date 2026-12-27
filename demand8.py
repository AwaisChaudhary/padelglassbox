# ---------------- DEMAND RUN 11 (27 Nov 2026): padel weather checker (rain, cold, wind, heat), padel elbow arm-load check ----------------
# Executed from demand7.py (shares page(), quick(), href(), e(), AD, go(), AFF_ATTR, AFF_NOTE, _bq2, _cards).

# ---------- 1. PADEL WEATHER: RAIN, COLD, WIND, HEAT ----------
wx_rain = [
    ("Light drizzle", "Often playable on a well-drained outdoor court, if the venue allows it and the turf, glass and your grip still feel safe. Expect a slower, lower game."),
    ("Steady rain", "Water collects on the glass and the turf. The ball skids low off the walls and you lose grip on turns. Most players stop or move indoors."),
    ("Puddles or standing water", "Stop. Standing water is where slips happen, and the bounce becomes random."),
    ("Snow or ice", "Do not play. On snow the ball no longer bounces properly, and ice on turf is dangerous."),
    ("Thunder or lightning", "Stop at once and go inside a building or a closed car. Wait 30 minutes after the last thunder. An open-sided padel roof is not shelter."),
]
wx_cold = [
    ("Balls go dead", "In the cold, padel balls lose bounce and feel slower. Smashes stay in the court and volleys die near the back glass. Keep balls in your bag, not in a cold car, and open a new tube if they feel flat."),
    ("Dress in layers", "It is easier to take a layer off than to add one. Bring a spare dry top in case of a shower."),
    ("Warm up for longer", "Plan about 15 minutes to warm up and 15 to cool down, so a one-hour booking needs about 90 minutes of your time. Cold and wet raise the injury risk."),
    ("Protect your arm", "Dead, damp balls make your arm work harder. Light band work for the wrist, elbow and shoulder before you play helps. See <a href=\"{pe}\">padel elbow</a>."),
]
wx_wind = [
    ("Keep lobs lower", "Above the glass the wind moves the ball much more. A high lob can drift half a court. Play lower, flatter lobs, or keep the ball under the glass height."),
    ("Watch the direction", "Playing into the wind, you can lob harder. With the wind behind you, lobs fly long, so take pace off."),
    ("Let more balls bounce", "Overheads are hard to time in gusts. Letting a ball come off the glass is often safer than a smash."),
    ("Stay patient", "The other pair hate the wind too. Fewer risky shots usually wins windy points."),
]
wx_heat = [
    ("Faster, bouncier game", "Warm air makes balls and glass livelier. The ball comes off the walls faster and lobs travel further."),
    ("Book early or late", "Midday sun on glass courts gets very hot. Early morning or evening slots are cooler."),
    ("Drink and rest", "Bring more water than you think, use the change of ends to drink in the shade, and stop if you feel dizzy or sick. General advice, not medical advice."),
    ("Use the sun", "If the sun is in an opponent's eyes, a lob is a good option. Courts often run end to end, so the sun can move along the court during a session."),
]
pe_link = href("padel-elbow.html")
wx_cold = [(a, b.replace("{pe}", pe_link)) for a, b in wx_cold]
wx = f'''<header class="hero"><div class="wrap"><h1>Can you play padel in the rain? A weather checker for rain, cold, wind and heat.</h1>
<p class="lead">Tell the checker what the court and sky look like. It says play, play with care, wait or stop, and what to bring: the right balls, layers, a towel and shoes. Then read how rain, cold, wind and heat change the game.</p>
{quick("You can play padel in light drizzle on a well-drained outdoor court if the venue allows it and the turf and glass still feel safe, but stop if it rains steadily, if water stands on the court, if anyone slips, or at the first thunder. Wet glass is slippery and the ball skids low off it; soaked balls get heavy and dead. After light rain a modern court is often playable in 15 to 30 minutes: press a towel into the turf, and if it comes up wet, wait. In cold weather balls lose bounce, so warm up for about 15 minutes and dress in layers.", "2026-11-30")}</div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="wxc">
<div class="card"><h2 style="font-size:1.3rem;margin-bottom:4px">Can we play right now?</h2><p class="muted" style="margin-top:0">Five quick questions about the court and the weather.</p>
{_bq2("wxc", "court", "What kind of court?", [("in", "Indoor"), ("cov", "Covered, open sides"), ("out", "Outdoor")], "out")}
{_bq2("wxc", "rain", "Rain right now", [("dry", "Dry"), ("after", "Stopped in the last hour"), ("drizzle", "Light drizzle"), ("rain", "Steady rain"), ("pool", "Puddles on court"), ("snow", "Snow or ice")], "dry")}
{_bq2("wxc", "temp", "Temperature", [("freeze", "Below 5°C (41°F)"), ("cold", "5 to 12°C"), ("mild", "12 to 25°C"), ("warm", "25 to 32°C"), ("hot", "Above 32°C (90°F)")], "mild")}
{_bq2("wxc", "wind", "Wind", [("calm", "Calm"), ("breeze", "Breezy"), ("strong", "Strong gusts")], "calm")}
{_bq2("wxc", "storm", "Thunder or lightning?", [("no", "No"), ("yes", "Yes, heard or seen")], "no")}</div>
<aside class="result" id="wxc-out" aria-live="polite"><span class="pill" id="wxc-pill"></span><h2 id="wxc-h" style="margin-top:10px"></h2><p id="wxc-p"></p><h3 style="font-size:1rem;margin:14px 0 6px">Bring and do</h3><ul id="wxc-kit"></ul><p id="wxc-t" class="wr-src"></p></aside>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Can you play padel in the rain?</h2><p class="muted">It depends on how much rain, and on the court. Indoor courts are not affected.</p></div>
<div class="grid">{_cards(wx_rain)}</div>
<p class="muted" style="margin-top:14px">Why rain matters: a padel court is artificial grass with sand brushed in, and the sand is what lets you slide and stop. Water makes that grip unpredictable, and wet glass is slippery for both feet and ball. A wet ball can also slip on the racket face. Many clubs close outdoor courts in heavy rain, so check the booking app's cancellation rules: see <a href="{href("padel-booking-apps.html")}">padel booking apps</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How long after rain can you play padel?</h2></div><div class="grid">
<div class="card"><h3>Modern court: 15 to 30 minutes</h3><p>A newer court with good drainage is often playable 15 to 30 minutes after light rain stops.</p></div>
<div class="card"><h3>Older court: hours</h3><p>Older turf or poor drainage can hold water for hours. Look for dark, shiny patches near the service lines and in the corners.</p></div>
<div class="card"><h3>The towel test</h3><p>Press a dry towel into the turf near the service line. If it comes up wet, the court is not ready yet.</p></div>
<div class="card"><h3>Dry the glass</h3><p>Wipe the glass at ball height with a towel. Wet glass makes the ball slide down instead of bouncing out.</p></div>
</div></div></section>
{AD.format("wx-mid")}
<section id="winter"><div class="wrap"><div class="sh"><h2>Playing padel in winter and cold weather</h2></div><div class="grid">{_cards(wx_cold)}</div></div></section>
<section style="padding-top:0" id="winter-tactics"><div class="wrap"><div class="sh"><h2>How do you change your game for winter padel?</h2><p class="muted">A cold, heavy ball and damp glass change which shots win points. Guides from LTA Padel and coaching schools point to the same few changes.</p></div>
<div class="tbl"><table><thead><tr><th>Shot or habit</th><th>In summer</th><th>In winter</th></tr></thead><tbody>
<tr><td>Smash</td><td>A flat smash can bounce out of the court</td><td>The ball rarely leaves the court and comes back slowly off the glass. Hit a bandeja more often, or aim a deep smash that lands past the service line.</td></tr>
<tr><td>Defence off the back glass</td><td>The ball comes off the glass with pace</td><td>It comes off low, slow and short. Stand a step closer to the glass and bend your knees early.</td></tr>
<tr><td>Wet or fogged glass</td><td>Rebounds are easy to read</td><td>The ball slides down damp glass. Wipe it before you play, play fewer shots into the glass and come to the net more.</td></tr>
<tr><td>Pace</td><td>Power wins points</td><td>A heavy ball punishes your arm. Play with patience, depth and placement instead of hitting harder.</td></tr>
<tr><td>Lobs</td><td>A normal lob carries deep</td><td>Cold balls travel less, so lob a little deeper than feels right.</td></tr>
<tr><td>First games</td><td>Play your normal game</td><td>Use the first two games to see how the ball and glass behave before you take risks.</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:14px">
<div class="card"><h3>Keep the balls warm</h3><p>Balls stored in a cold car feel flat. Keep the tube indoors, carry it in your bag or jacket, and swap in fresh balls sooner than in summer. A cold ball gets much of its bounce back once it warms up.</p></div>
<div class="card"><h3>Start the warm-up inside</h3><p>Raise your pulse with a jog or moving drills before you go on court, then use dynamic stretches, not static holds. Keep moving between rallies instead of standing still. Hit plenty of easy balls before your first smash.</p></div>
<div class="card"><h3>Hands and grip</h3><p>Cold, damp hands grip too hard. Fit a fresh <a href="{href("padel-overgrip.html")}">overgrip</a>, keep your hands warm between games and dry them on a towel at each change of ends.</p></div>
<div class="card"><h3>Dark evenings</h3><p>In winter most outdoor games are under lights. Only play when the floodlights are on and bright enough to follow the ball, because misjudged balls lead to trips and falls.</p></div>
<div class="card"><h3>Frost on the court</h3><p>Water, not the air temperature, is the real limit. Frost or ice on the turf is a hard stop. Do not throw salt on a court: ask the club, as it can damage the turf and drainage.</p></div>
<div class="card"><h3>Protect your racket</h3><p>Cold makes the foam core stiffer. Do not leave the racket in the car overnight; see <a href="{href("racket-care.html")}">racket care</a> and <a href="{href("padel-bags.html")}">thermal bags</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you play padel in the wind?</h2></div><div class="grid">{_cards(wx_wind)}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Playing padel in hot weather</h2></div><div class="grid">{_cards(wx_heat)}</div><p class="muted" style="margin-top:12px">What to eat and drink on a hot match day: <a href="{href("padel-nutrition.html")}">padel nutrition planner</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What happens to padel balls in the rain, cold and heat?</h2></div>
<div class="tbl"><table><thead><tr><th>Condition</th><th>What the ball does</th><th>What to do</th></tr></thead><tbody>
<tr><td>Cold (under about 12°C)</td><td>Less bounce, feels slow and dead</td><td>Keep the tube warm in your bag; use a fresh tube</td></tr>
<tr><td>Heat (over about 25°C)</td><td>Bouncier and faster, flies further</td><td>Lower lobs; store balls out of the sun</td></tr>
<tr><td>Wet or soaked</td><td>Heavier, bounces low, may never fully recover</td><td>Use them only for practice once dry, or retire them</td></tr>
<tr><td>Strong wind</td><td>Drifts above the glass</td><td>Keep the ball low; some players prefer a heavier, newer ball</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">When balls are finished in any weather: <a href="{href("padel-balls.html")}">when to change padel balls</a>. Wet shoes: dry them at room temperature, never on a radiator or in a dryer, and check the sole: one that is fine on dry turf can slide on wet turf. See <a href="{href("padel-shoes.html")}">padel shoes</a>. Before a cold session, use the <a href="{href("warm-up.html")}">warm-up timer</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="aff-box"><h3>Kit for cold and wet days</h3><p>A fresh tube of balls, shoes with good tread and a few overgrips (they get slippery when damp) make the biggest difference outdoors in winter.</p><ul class="aff-links"><li><a href="{go("padel-balls")}" {AFF_ATTR}>Padel balls</a></li><li><a href="{go("padel-shoes")}" {AFF_ATTR}>Padel shoes</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li><li><a href="{go("padel-bags")}" {AFF_ATTR}>Bags</a></li></ul>{AFF_NOTE}</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 27 Nov 2026 (winter tactics added 30 Nov 2026 from LTA Padel "Top five tips for playing padel in winter" (bandeja and deeper winter smash, wet glass, floodlights), The Padel School "Playing in cold conditions" (heavier balls, change balls sooner, use the walls, patience over power, dynamic warm-up) and Padel Browser "Playing padel in cold weather" (10 Aug 2026: low back-glass rebound, glass fog, rotate two tubes, frost as a hard stop, no salt)): LTA Padel "Top five tips for playing padel in winter" (layers, spare top, check the court has dried, slippery glass, stop if it rains or snows or someone slips, about 15 minutes to warm up and cool down, balls lose bounce in the cold, band work for the arm, floodlights); Padel Browser "Playing padel in the rain" (22 Sep 2026: sand-filled turf and traction, standing water, 15 to 30 minutes after light rain, towel test, glass rebound, soaked balls, drying shoes, the US National Weather Service thunder rule); The Padel School "How weather affects padel" (light rain on artificial grass, wet glass, cold and hot balls, wind above the glass, sun and lobs); Tienda Padel Point wet-balls FAQ (Mar 2026: wet balls heavier, pressure and temperature); Justpadel "Can you play padel in the rain?" (snow, moisture and rackets). Advice in our own words; the checker is our own summary, not venue or safety rules. Always follow your club's decision.</p></div></section>'''
wx_faq = [
    ("Can you play padel in the rain?", "In light drizzle on a well-drained outdoor court, often yes, if the venue allows it and the court still feels safe. Stop in steady rain, if water stands on the court, if anyone slips, or at the first thunder. Indoor courts are not affected."),
    ("Is padel cancelled if it rains?", "It depends on the club. Many close outdoor courts in heavy rain or move you indoors. Check the club's or booking app's weather and cancellation rules before you go."),
    ("How long after rain can you play padel?", "A modern, well-drained court is often playable 15 to 30 minutes after light rain stops; an older court can take hours. Press a towel into the turf: if it comes up wet, wait."),
    ("Can you play padel in winter?", "Yes. Dress in layers, warm up for about 15 minutes, use a fresh tube of balls because cold balls lose bounce, and check the court is dry. Stop if it rains or snows or the surface gets slippery."),
    ("How should you smash in winter padel?", "Hit fewer flat smashes, because cold, heavy balls rarely bounce out of the court and come back slowly. Use the bandeja more, or aim a deep smash that lands past the service line so the ball comes off the glass low and fast."),
    ("How do you keep padel balls warm in winter?", "Store them indoors, not in the car, and carry the tube in your bag or jacket. Some players rotate two tubes, one in play and one warming. Change to fresh balls sooner than in summer."),
    ("Why do padel balls feel dead in the cold?", "Padel balls are pressurised. In the cold the air inside has less push, so the ball bounces less and feels slower. In heat it is the opposite: they fly faster."),
    ("Can you play padel in the wind?", "Yes, but lobs and overheads get hard above the glass. Keep the ball lower, take pace off lobs with the wind behind you and let more balls come off the glass."),
]
page("padel-weather.html", "Can You Play Padel in the Rain? Weather Checker",
     "Can you play padel in the rain, cold or wind? Free checker says play, wait or stop, plus how long after rain, winter tips, wind tactics and what balls do.",
     wx, wx_faq, "Padel weather")

# ---------- 2. PADEL ELBOW ----------
# 28 Dec 2026 striking distance 1st pass: exercises + return-to-padel planner (#return)
# Sources read 28 Dec 2026: Berkshire Healthcare NHS FT "Lateral elbow tendinopathy" (Feb 2026); Leicestershire Partnership NHS Trust
# "Tennis elbow" (2026); NHS Borders / Right Decisions "Tennis elbow" physio leaflet (reviewed Oct 2025); Sherwood Forest Hospitals NHS FT
# "Tennis elbow" (Oct 2025); ITF "Injury clinic: tennis elbow" (27 Apr 2022, staged return order for tennis). The padel ladder and the
# move-up rule are our own adaptation of the ITF order, labelled as such.
PE_LADDER = [
    ("1", "Mini padel", "Soft forehands and backhands from the service lines, about 10 to 15 minutes.", "Contact in front of you, relaxed grip."),
    ("2", "Rallies from the back", "Cross-court rallies at medium pace. Forehands first, backhands gently, two hands if that feels easier. No balls off the glass yet.", "Short swing, firm wrist at contact."),
    ("3", "Back glass and slice", "Add balls off the back glass and slice backhands, still at low pace.", "Step back early so you never hit late or behind you."),
    ("4", "Volleys", "Soft block volleys first, then deeper volleys to the corners.", "Let the racket meet the ball; do not swing at it."),
    ("5", "Overheads and serve", "Bandeja and víbora first, then flat smashes. Serve and return.", "Overheads and backhands load the arm most, so they come last."),
    ("6", "Practice match", "One easy friendly or americano round with rests between games.", "Stop if the pain comes back during play."),
    ("7", "Full matches", "Back to your usual games, adding one session a week at a time.", "Keep the exercises going for a few more weeks."),
]
PE_EX = [
    ("Slow wrist lowering", "Forearm on a table, palm down, light weight. Lift the wrist with your other hand, then lower it slowly on its own.", "About 10 times, 2 to 3 times a day (Leicestershire); NHS Borders: hold 3 to 5 s, lower slowly, 5 to 10 times, 2 to 3 times a day."),
    ("Wrist hold (isometric)", "Keep the wrist still while your other hand presses against the back of it. Press harder as it gets easier.", "No set dose: little and often (Berkshire). A good first exercise when moving hurts."),
    ("Grip squeeze", "Squeeze a soft ball as firmly as you can without making the pain worse.", "30 seconds, 5 to 10 times a day (NHS Borders)."),
    ("Forearm turns", "Hold a hammer or stick with the thumb up, then slowly turn the palm down and up.", "5 to 10 times, 2 to 3 times a day (NHS Borders)."),
    ("Forearm stretch", "Arm straight in front, palm down, gently bend the wrist down with the other hand.", "Hold 10 to 20 seconds, a few times, 2 to 3 times a day (NHS leaflets vary)."),
]
PE_TIME = [
    ("Clear improvement with the right exercises", "8 to 12 weeks", "Leicestershire Partnership NHS Trust"),
    ("Most cases settle without surgery", "6 to 12 months", "Sherwood Forest Hospitals NHS FT"),
    ("Settles on its own in 80 to 90% of people", "1 to 2 years", "Berkshire Healthcare NHS FT"),
    ("Can last", "Over a year", "NHS Borders; NHS (tennis elbow)"),
]
_pe_lad_rows = "".join(f'<tr><th scope="row">{n}. {e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for n, a, b, c in PE_LADDER)
_pe_ex_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in PE_EX)
_pe_t_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in PE_TIME)
PE_RETURN = f'''<section style="padding-top:0" id="return"><div class="wrap"><div class="sh"><h2>How do you come back to padel after tennis elbow?</h2><p class="muted">Quick answer: rest from what hurts, do daily forearm exercises, and go back to padel only when everyday gripping no longer hurts. Then climb a 7-step ladder, from soft mini padel to full matches, moving up only when a step felt fine during play and the next morning.</p></div>
<div class="quiz" id="ept" data-steps='{e(json.dumps([[a, b] for n, a, b, c in PE_LADDER], ensure_ascii=False))}'>
<div class="card"><h2 style="font-size:1.2rem;margin:0 0 4px">Return-to-padel planner</h2><p class="muted" style="margin-top:0">Five questions about your elbow today. It tells you which step to be on and what to do this week.</p>
{_bq2("ept", "pain", "Pain in everyday life", [("none", "None"), ("light", "Only when gripping hard or lifting"), ("daily", "In daily tasks (cup, door handle)"), ("night", "At rest or at night")], "light")}
{_bq2("ept", "dur", "How long have you had it?", [("new", "Under 2 weeks"), ("mid", "2 to 12 weeks"), ("long", "Over 3 months")], "mid")}
{_bq2("ept", "ex", "Your forearm exercises", [("no", "Not started"), ("ache", "Mild ache that settles within 1 to 2 hours"), ("easy", "Easy and pain-free"), ("worse", "They make it worse")], "no")}
{_bq2("ept", "hit", "Last time you hit a ball", [("none", "Not played since"), ("fine", "Fine during play and next morning"), ("sore", "Sore the next day")], "none")}
{_bq2("ept", "step", "Highest step you played without pain", [("0", "None yet"), ("1", "1"), ("2", "2"), ("3", "3"), ("4", "4"), ("5", "5"), ("6", "6")], "0")}
{_bq2("ept", "flag", "Numbness, weakness or pain spreading down the arm?", [("no", "No"), ("yes", "Yes")], "no")}</div>
<aside class="result" id="ept-out" aria-live="polite"><span class="pill" id="ept-pill"></span><h2 id="ept-h" style="margin-top:10px"></h2><p id="ept-p"></p><ol id="ept-l" style="padding-left:20px;color:#d6e0fb;display:grid;gap:8px"></ol><p class="wr-src">A guide, not a diagnosis. If you are unsure, ask a GP or physiotherapist. Rackets for a sore arm: <a href="#racket">what to look for</a>.</p></aside></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption class="muted" style="text-align:left;padding:10px 0">The 7-step return-to-padel ladder (our padel version of the ITF return order for tennis elbow)</caption><thead><tr><th scope="col">Step</th><th scope="col">What you play</th><th scope="col">Focus</th></tr></thead><tbody>{_pe_lad_rows}</tbody></table></div>
<h3 style="margin:26px 0 8px" id="exercises">Which exercises help padel elbow?</h3>
<p class="muted" style="margin-top:0">Graded strengthening is the main treatment in NHS physio leaflets. Start light, add load slowly, and keep going for weeks, not days. Mild discomfort is fine if it settles soon after you stop; if an exercise makes your symptoms clearly worse, do fewer or rest it for a couple of days.</p>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><caption class="muted" style="text-align:left;padding:10px 0">Forearm exercises for tennis elbow from NHS leaflets, with the dose each one gives</caption><thead><tr><th scope="col">Exercise</th><th scope="col">How</th><th scope="col">How much</th></tr></thead><tbody>{_pe_ex_rows}</tbody></table></div>
<h3 style="margin:26px 0 8px" id="how-long">How long does padel elbow take to heal?</h3>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><caption class="muted" style="text-align:left;padding:10px 0">Recovery times for tennis elbow given by NHS sources (they measure different things)</caption><thead><tr><th scope="col">What they say</th><th scope="col">Time</th><th scope="col">Source</th></tr></thead><tbody>{_pe_t_rows}</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Which shots hurt most?</h3><p>Backhands usually hurt first with tennis elbow (ITF), and in padel so do late balls off the back glass. That is why they come late on the ladder, and why a shoulder turn on the <a href="{href("padel-backhand.html")}">backhand</a> matters.</p></div>
<div class="card"><h3>Rest is not doing nothing</h3><p>Keep fit while the arm settles: legs, core and cardio. The <a href="{href("padel-workout.html")}">padel workout builder</a> can skip arm work. Rest the arm from what hurts, not from all activity.</p></div>
<div class="card"><h3>See someone if</h3><p>you get numbness, weakness or pain spreading down the arm, the pain is getting worse even though you changed what you do, or it is no better after 2 weeks of self-care (NHS). Pain at night or at rest is also worth checking.</p></div>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Sources, read 28 Dec 2026: Berkshire Healthcare NHS FT "Lateral elbow tendinopathy" (Feb 2026: isometric and slow-lowering exercises, little and often, should not significantly increase symptoms, 80-90% settle over 1-2 years); Leicestershire Partnership NHS Trust "Tennis elbow" (2026: graded strengthening, stretch 10 s x 3, slow lowering 10 times 2-3 times a day, improvement after 8-12 weeks, when to see a GP or physio); NHS Borders "Tennis elbow" physio leaflet (reviewed Oct 2025: wrist curl, hammer turns, squeeze ball, should be fairly pain free); Sherwood Forest Hospitals NHS FT "Tennis elbow" (Oct 2025: mild discomfort that settles within 1-2 hours, most settle in 6-12 months); ITF "Injury clinic: tennis elbow" (Apr 2022: stage 2 return order mini-tennis, baseline, slice, volleys, all backhands, smash and serve, practice match, match; backhands usually hurt). The planner, the padel ladder and the move-up rule are our own, in our own words, and are not medical advice.</p></div></section>'''
pe_causes = [
    ("Late contact", "Hitting the ball beside or behind your body, often after it comes off the back glass, makes the forearm do the work instead of your legs and shoulders."),
    ("Wristy backhands", "Short backhands where the wrist flicks over the ball load the tendons on the outside of the elbow. Turn your shoulders and keep the wrist firm."),
    ("Gripping too tight", "Squeezing the handle all the time keeps the forearm muscles tense on every shot. Hold it at about 3 or 4 out of 10 between shots."),
    ("Off-centre hits", "Mishits send more vibration into the wrist and elbow. This is common while technique is new."),
    ("A racket that is heavy for you", "A heavy or head-heavy (high balance) racket is more weight to swing and stop on every shot."),
    ("A very stiff racket", "A hard core and stiff face pass on more shock. Softer foam cores absorb more of it."),
    ("Too much, too soon", "Going from one game a week to four, or long sessions without rest days, gives the tendons no time to adapt."),
]
pe = f'''<header class="hero"><div class="wrap"><h1>Padel elbow: why it happens and the arm-load check.</h1>
<p class="lead">Pain on the outside of the elbow is the most common padel complaint. Answer eight questions about your racket, your shots and how much you play. The check shows which habits load your arm most and what to change first.</p>
{quick("Padel elbow is tennis elbow (lateral epicondylitis) caused by padel: pain on the outside of the elbow from overloaded forearm tendons, most often linked to late contact, wristy backhands, a tight grip and a racket that is heavy, head-heavy or stiff for you. Rest from what hurts, do daily forearm exercises, and come back through short, easy sessions; NHS leaflets say most people improve within 8 to 12 weeks of the right exercises, but it can last a year or more. For a sore arm, look at about 340 to 360 g, low balance (under about 260 mm) and a soft core, and see a GP if it is no better after 2 weeks of self-care.", "28 Dec 2026")}
<p class="muted" style="margin-top:8px">Jump to: <a href="#pec">arm-load check</a> · <a href="#racket">best racket for tennis elbow</a> · <a href="#return">return-to-padel planner</a> · <a href="#exercises">exercises</a> · <a href="#how-long">how long it lasts</a></p></div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="pec">
<div class="card"><h2 style="font-size:1.3rem;margin-bottom:4px">Arm-load check</h2><p class="muted" style="margin-top:0">Pick what fits you best. Not sure? Choose "not sure".</p>
{_bq2("pec", "wt", "Racket weight", [("light", "Under 355 g"), ("mid", "355 to 370 g"), ("heavy", "Over 370 g"), ("x", "Not sure")], "x")}
{_bq2("pec", "bal", "Racket balance", [("low", "Low / head-light"), ("med", "Medium"), ("high", "High / head-heavy (diamond)"), ("x", "Not sure")], "x")}
{_bq2("pec", "core", "How does the racket feel?", [("soft", "Soft"), ("med", "Medium"), ("hard", "Hard / stiff")], "med")}
{_bq2("pec", "grip", "How tight do you hold the handle?", [("relax", "Relaxed between shots"), ("tight", "Tight all the time")], "relax")}
{_bq2("pec", "late", "Do you hit balls beside or behind you, e.g. after the back glass?", [("rare", "Rarely"), ("some", "Sometimes"), ("often", "Often")], "some")}
{_bq2("pec", "bh", "Your backhand", [("turn", "I turn my shoulders"), ("wrist", "Mostly arm and wrist")], "turn")}
{_bq2("pec", "load", "How much do you play?", [("same", "About the same as usual"), ("more", "A lot more than a month ago")], "same")}
{_bq2("pec", "pain", "Elbow pain right now?", [("no", "No"), ("some", "After playing"), ("yes", "During play or daily life")], "no")}</div>
<aside class="result" id="pec-out" aria-live="polite"><span class="pill" id="pec-pill"></span><h2 id="pec-h" style="margin-top:10px"></h2><p id="pec-p"></p><ol id="pec-list"></ol><p id="pec-t" class="wr-src"></p></aside>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What causes padel elbow?</h2><p class="muted">Usually several small things together, not one shot.</p></div>
<div class="grid">{_cards(pe_causes)}</div></div></section>
{AD.format("pe-mid")}
<section id="racket"><div class="wrap"><div class="sh"><h2>What is the best padel racket for tennis elbow?</h2><p class="muted">No racket cures it. Shop and coach guides broadly agree on these starting points; it makes sense, but studies have not proven it.</p></div>
<div class="tbl"><table><thead><tr><th>Feature</th><th>Easier on the elbow</th><th>Harder on the elbow</th></tr></thead><tbody>
<tr><td>Weight</td><td>About 340 to 360 g, if you can still swing it smoothly</td><td>Over about 370 g</td></tr>
<tr><td>Balance</td><td>Low (head-light), under about 260 mm</td><td>High (head-heavy), over about 270 mm</td></tr>
<tr><td>Shape</td><td>Round: big sweet spot, fewer mishits</td><td>Diamond: small sweet spot, weight in the head</td></tr>
<tr><td>Core</td><td>Soft foam (EVA soft) or soft rubber</td><td>Hard EVA</td></tr>
<tr><td>Face</td><td>Fibreglass, or carbon with a soft core</td><td>Stiff high-K carbon with a hard core</td></tr>
<tr><td>Grip</td><td>A fresh overgrip, so you don't need to squeeze (check with the <a href="{href("padel-grip.html")}#pressure">grip pressure meter</a>)</td><td>A worn, slippery grip</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">One caution: a racket that is far too light can make you swing harder to get pace, so go light but not extreme. Full detail in <a href="{href("racket-balance.html")}">racket weight and balance</a> and <a href="{href("padel-racket-materials.html")}">carbon vs fibreglass</a>, or let the <a href="{href("racket-finder.html")}">racket finder</a> pick a shape for you (choose "sometimes" for sore arms). A worn grip? <a href="{href("padel-overgrip.html")}">When to change your overgrip</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you stop padel elbow coming back?</h2></div><div class="grid">
<div class="card"><h3>Meet the ball in front</h3><p>Move your feet so you hit in front of your body. Off the back glass, step back and let the ball come to you. See <a href="{href("padel-back-glass.html")}">playing off the back glass</a>.</p></div>
<div class="card"><h3>Turn for backhands</h3><p>Use your shoulders and a firm wrist rather than a flick. Check the continental grip in the <a href="{href("padel-grip.html")}">grip guide</a>.</p></div>
<div class="card"><h3>Warm up the forearm</h3><p>Wrist circles, light band work and easy rallies before you hit hard. Use the <a href="{href("warm-up.html")}">warm-up timer</a>; in winter take longer: <a href="{href("padel-weather.html")}">cold-weather padel</a>.</p></div>
<div class="card"><h3>Strengthen slowly</h3><p>Forearm strength work, such as slow wrist-extensor exercises with a light band or weight 2 to 3 times a week, is widely recommended. Ask a physio which exercises suit you.</p></div>
<div class="card"><h3>Build up gradually</h3><p>Add one session a week at a time and keep rest days. A <a href="{href("padel-training-plan.html")}">training plan</a> helps you spread the load.</p></div>
<div class="card"><h3>Use fresh balls</h3><p>Dead, flat or damp balls need more effort to hit. See <a href="{href("padel-balls.html")}">when to change balls</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you treat padel elbow?</h2></div><div class="grid">
<div class="card"><h3>Rest from what hurts</h3><p>The NHS advises resting from the movements that make it worse. Playing through pain can slow recovery.</p></div>
<div class="card"><h3>At home</h3><p>NHS self-care includes painkillers such as paracetamol or an anti-inflammatory gel, and a hot or cold pack wrapped in a towel for up to 20 minutes every 2 to 3 hours. A forearm strap may help.</p></div>
<div class="card"><h3>See a GP or physio</h3><p>If it is no better after 2 weeks of self-care, see a GP. A physiotherapist can give a tailored exercise plan. It often improves within weeks, but it can last much longer.</p></div>
<div class="card"><h3>Coming back</h3><p>Start with short, easy sessions, a lighter or softer racket if yours is heavy, and stop if the pain returns. A brace eases symptoms but does not fix the cause.</p></div>
</div>
<p class="muted" style="margin-top:14px">Knee, back, calf and shoulder too: the full <a href="{href("padel-injuries.html")}">padel injuries guide</a> and its prevention check. This page is general information and does not replace advice from a doctor or physiotherapist. Outside the UK, follow your local health service.</p></div></section>
{PE_RETURN}
<section style="padding-top:0"><div class="wrap"><div class="aff-box"><h3>Arm-friendly gear</h3><p>Round rackets are usually the lightest-feeling and most forgiving. Check each one's weight (about 340 to 360 g), balance (low) and core (soft) on the product page before you buy.</p><ul class="aff-links"><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-rackets")}" {AFF_ATTR}>All rackets</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li><li><a href="{go("padel-balls")}" {AFF_ATTR}>Fresh balls</a></li></ul>{AFF_NOTE}</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 27 Nov 2026: NHS "Tennis elbow" (what it is, rest, painkillers or gel, hot or cold packs, strap, GP after 2 weeks, how long it lasts; same facts as our injuries guide); The Padel Paper "Prevention, diagnosis and treatment of tennis elbow in padel players" (28 Aug 2023, physiotherapist author: grip size, heavy or head-heavy rackets, backhand wrist position, warm-up, forearm strength); Justpadel "The least chance of a padel arm" (19 Jan 2022: contact beside or behind the body, short wristy backhands, cushioning, round light rackets, rest); Esprit Padel "Epicondylitis in padel" (2 Sep 2026: tight grip, off-centre contact, too light can mean harder swings, low balance, stiffness, eccentric exercises 2-3 times a week, braces). Advice in our own words; the check is our own summary, not a diagnosis.</p></div></section>'''
pe_faq = [
    ("What is padel elbow?", "Padel elbow is the padel name for tennis elbow (lateral epicondylitis): pain on the outside of the elbow caused by overloaded forearm tendons from repeated gripping and wrist movement."),
    ("What is the best padel racket for tennis elbow?", "Look for a racket that is light but not extreme (about 340 to 360 g), low balance (under about 260 mm), a round shape for a bigger sweet spot, and a soft core. No racket cures it, so fix technique and rest too."),
    ("Can I play padel with tennis elbow?", "It is better to rest from what makes it worse. The NHS advises rest, painkillers or gel and hot or cold packs, and seeing a GP if it is no better after 2 weeks. Come back with short, easy sessions."),
    ("Does a heavy padel racket cause tennis elbow?", "A racket that is heavy or head-heavy for you adds load on every swing, so it is a common factor. But a racket that is far too light can make you swing harder. Choose one you can swing smoothly."),
    ("How long does padel elbow last?", "It often gets better within a few weeks of rest, but the NHS says tennis elbow can last much longer, sometimes more than a year. Coming back too fast is a common reason it returns."),
    ("How long should I rest from padel with tennis elbow?", "Rest from padel and other gripping that hurts until everyday tasks such as lifting a cup are pain-free and your forearm exercises feel easy. That is often a few weeks. Then come back step by step, starting with soft mini padel, rather than going straight into matches."),
    ("What exercises help padel elbow?", "NHS physio leaflets use graded forearm strengthening: wrist holds against your other hand, slowly lowering a light weight with the palm down, forearm turns with a hammer, a grip squeeze and a gentle forearm stretch, done 2 to 3 times a day. Mild discomfort is fine if it settles soon after."),
    ("How do I return to padel after tennis elbow?", "Climb in steps: mini padel from the service lines, rallies from the back, balls off the glass and slice, volleys, then overheads and the serve, a practice match and finally full matches. Move up only when a step felt fine during play and the next morning; if it is sore the next day, go back one step."),
    ("Which padel shots hurt most with tennis elbow?", "Backhands usually hurt first, especially wristy or late ones, and so do balls hit late off the back glass and overheads. Bring these back last and use a shoulder turn and a firm wrist instead of a wrist flick."),
    ("Does an elbow brace help padel elbow?", "A forearm strap or brace may ease the pain while you play, but it does not fix the cause. Combine it with rest, better technique and arm-friendly gear."),
]
page("padel-elbow.html", "Padel Elbow: Causes, Exercises, Best Racket + Return Plan",
     "Padel elbow (tennis elbow): causes, NHS-based exercises, a return-to-padel planner, the best racket weight and balance for a sore arm, and an arm-load check.",
     pe, pe_faq, "Padel elbow")

DEMAND_PAGES += ["padel-weather.html", "padel-elbow.html"]
exec((ROOT / "demand9.py").read_text())
