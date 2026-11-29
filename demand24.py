# ---------------- DEMAND RUN 25 (29 Nov 2026): padel defence picker, racket lifespan checker, LTA rankings merge ----------------
# Executed from demand23.py (shares page(), quick(), href(), e(), AD, go(), AFF_ATTR, AFF_NOTE, _bq2, _cards).

# ---------- 1. PADEL DEFENCE (defence picker) ----------
# Evidence: 'how to defend smash padel', 'padel block volley', 'padel defence' 29 Nov 2026: LTA ClubSpark Ely Padel Club 'Master the block volley',
# The Padel School 'Defend the padel smash' + 'Block volleys' + 'Defending against spin', Padel Browser 'How to defend the smash' (28 Sep 2026),
# padelmagazine.fr 'How to defend an opponent's smash', padelshop '3 tips for better defense', Tienda Padel Point 'play opponents with a good smash',
# LTA Padel volleys + overheads tips. DEMAND.md A4. No defence page on the site (only lob / back glass pages).
df_in = [("flat", "Hard flat smash"), ("band", "Bandeja (slow, sliced)"), ("vib", "Víbora (sidespin)"), ("drive", "Hard ball at me at the net"), ("corner", "Ball into the back corner"), ("low", "Low ball at my feet")]
df_time = [("lots", "Plenty of time"), ("little", "Very little time")]
df = f'''<header class="hero"><div class="wrap"><h1>How to defend in padel: smashes, hard volleys and the back corner</h1>
<p class="lead">Pick what is coming at you and how much time you have. The defence picker tells you the safest answer (block, lob, let it off the glass or a soft low ball), where to stand, and the mistake to avoid. Then learn to read the smash before it is hit.</p>
{quick("Good padel defence is about keeping the point alive, not winning it. Against a hard flat smash, stand about a metre off the back glass, keep a relaxed grip and <strong>block</strong> it with a short movement, low and deep, or let it come off the glass first. Against a slow bandeja, don't block: hit a <strong>deep lob</strong> or a soft ball at the net players' feet. At the net against a hard ball, use a <strong>block volley</strong>: racket in front, no backswing, aim at the open space or the corners. When you have time, the high defensive lob is the best reset.", "2026-11-29")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="df">
<div>
{_bq2("df", "in", "What is coming at you?", df_in, "flat")}
{_bq2("df", "time", "How much time do you have?", df_time, "little")}
</div>
<aside class="result" id="df-out" aria-live="polite"><h2>Your defence</h2><p>Pick what is coming at you.</p></aside>
</div>
<p class="muted" style="margin-top:12px">General coaching advice in our own words. Your answers stay on this device.</p>
</div></section>
{AD.format("df-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What are the four ways to defend in padel?</h2></div>
<div class="tbl"><table><thead><tr><th>Defence</th><th>When to use it</th><th>Aim for</th></tr></thead><tbody>
<tr><td>Block</td><td>A fast ball with no time to swing: flat smash, hard volley, hard drive</td><td>Low and deep, or at the net players' feet</td></tr>
<tr><td>Defensive lob</td><td>When you have time: the best way to take the net back</td><td>High and deep, landing near the back glass</td></tr>
<tr><td>Let it off the glass</td><td>A ball that will bounce and come off the back or side glass</td><td>Wait for it to come out, then lob or play low</td></tr>
<tr><td>Soft low ball (chiquita)</td><td>When the net players stand close and you have a little time</td><td>Their feet, so they must volley up</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Step by step guides: <a href="{href("padel-lob.html")}">how to hit a lob</a>, <a href="{href("padel-back-glass.html")}">playing off the back glass</a>, <a href="{href("padel-chiquita.html")}">the chiquita</a> and <a href="{href("padel-volley.html")}">how to volley</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you defend a smash in padel?</h2></div><div class="grid">{_cards([
    ("Don't run at the ball", "The instinct is to rush forward and block a fast smash. Often it is better to wait: the ball may come off the back glass towards you and give you an easier shot."),
    ("Give the glass room", "Stand about a metre in front of the back glass, not against it. Against a flat smash, take another step back."),
    ("Turn side-on", "On a powerful smash, stay central until the last moment, then turn side-on with your back to the side fence and watch the ball past you before you hit."),
    ("Block, don't swing", "Hold the racket loosely, take no backswing and just put the face in the way. A low, deep block keeps the point alive."),
    ("Smash over the side wall?", "A smash that bounces high off the back glass can go over the side wall (por tres). Chase it out of the court only if your court and competition allow it: see <a href='" + href("out-of-court-play.html") + "'>out-of-court play</a>."),
    ("Keep it simple", "A safe, high lob or a low ball beats a trick shot. Make them hit one more overhead: many club teams miss after a few in a row."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you read the smash early?</h2></div>
<div class="tbl"><table><thead><tr><th>What you see</th><th>Likely shot</th><th>What to do</th></tr></thead><tbody>
<tr><td>They move backwards and hit the ball behind their head</td><td>Bandeja</td><td>Hold near the service line, then lob deep or play low</td></tr>
<tr><td>Shoulders side-on, racket comes edge first</td><td>Víbora</td><td>Move wider, to where the ball will come off the side glass</td></tr>
<tr><td>Feet planted, contact in front, body tense</td><td>Flat smash or por tres</td><td>Drop back, relax the grip, get ready to block</td></tr>
<tr><td>Player looks relaxed and loose</td><td>Often a fake or a soft drop</td><td>Stay central and be ready to move forward</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">The overheads explained: <a href="{href("bandeja-vs-vibora.html")}">bandeja vs víbora vs smash</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you hit a block volley in padel?</h2></div><div class="grid">{_cards([
    ("Read the hitter", "If the opponent likes to hit hard, get ready before they swing: racket up and in front."),
    ("Racket position", "Beginners keep a small gap between racket and chest for quicker reactions. Better players hold it closer to the chest, mostly on the backhand side."),
    ("Where to stand", "About one small step in front of the second post. Creep forward a little to cut off sharp angles."),
    ("Aim at space", "Block into open space or the corners. Don't try to win the point: defend now, attack on the next ball."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Defence drills you can do this week</h2></div><div class="grid">{_cards([
    ("Feed and block", "Your partner feeds hard balls from the net. You block 20 in a row low over the net, then 20 deep."),
    ("Glass rebound", "Your partner feeds high balls onto the back glass. Let each one come out, then lob it deep. Count clean lobs out of 10."),
    ("Lob under pressure", "Two players smash or bandeja, two defend. The defending pair only scores by hitting a lob that lands behind the service line."),
    ("Call it", "In every drill, call 'mine' or 'yours' before the bounce. The player the smash is aimed at commits; the partner covers the middle."),
], "Drill")}</div>
<p class="muted" style="margin-top:12px">More drills: <a href="{href("drills.html")}">padel drills planner</a>. Partner calls: <a href="{href("padel-communication.html")}">partner calls and the middle ball</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Win the net back</h3><p>The lob is your way back to the attack: <a href="{href("padel-lob.html")}">lob picker</a>.</p></div>
<div class="card"><h3>Where to stand</h3><p>Defending positions for both players: <a href="{href("positioning.html")}">where to stand in padel</a>.</p></div>
<div class="card"><h3>Tactics</h3><p>When to defend and when to attack: <a href="{href("padel-tactics.html")}">padel tactics trainer</a>.</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 29 Nov 2026: The Padel School "Defend the padel smash" (don't block and run at a fast smash; the ball may come back off the glass); LTA ClubSpark, Ely Padel Club "Master the block volley" (read body language, racket gap for beginners vs close to chest for better players, a small step in front of the second post, block into space and corners); Padel Browser "How to defend the smash in padel" (28 Sep 2026: reading bandeja, víbora and flat smash from feet and shoulders; block don't swing; about a metre off the back glass; lob against the bandeja; the player aimed at commits; drills); Padel Magazine "How to defend an opponent's smash" (tension vs relaxed hitter, turn side-on and watch the ball past, keep returns simple). Written in our own words.</p></div></section>'''
df_faq = [
    ("How do you defend a smash in padel?", "Stand about a metre off the back glass, keep a relaxed grip and block a hard smash with no backswing, low and deep. Often the best move is to wait and let it come off the glass first. Against a slower bandeja, answer with a deep lob instead of a block."),
    ("Should you lob or block in padel?", "Block when the ball is fast and you have no time to swing. Lob when you have time: a high, deep lob is the best way to push the net players back and take the net yourselves."),
    ("What is a block volley in padel?", "A volley with almost no swing: you hold the racket in front, relax your grip and let the pace of the ball do the work. It is used against hard balls at the net, aimed into open space or the corners."),
    ("Where should I stand when defending in padel?", "About a metre in front of the back glass, a little further back against a hard flat smash, and closer to the service line against a slow bandeja. Your partner covers the middle."),
    ("How do you defend a por tres smash?", "Stay well back and be ready to run. If the ball bounces over the side wall, you may chase it out of the court only where the court and competition allow out-of-court play; otherwise the point is lost."),
    ("How do you defend against good net players in padel?", "Keep the ball low at their feet or lob high and deep, and be patient. Don't try to hit through them: make them play one more overhead, and wait for a short ball to attack."),
]
page("padel-defence.html", "How to Defend in Padel: Smash, Block Volley + Defence Picker",
     "How to defend in padel: free defence picker for smashes, bandejas, víboras, hard volleys and corner balls, plus where to stand, the block volley and drills.",
     df, df_faq, "Padel defence")
DEMAND_PAGES += ["padel-defence.html"]

# ---------- 2. HOW LONG DOES A PADEL RACKET LAST? (lifespan checker) ----------
# Evidence: 'how often should you replace a padel racket' / 'how long does a padel racket last' 29 Nov 2026: Tienda Padel Point x7 articles
# ('how often change padel racket', 'when change padel racket' x5), Padel Speed (11 Jan 2026), Padel USA (16 May 2024), Justpadel, All for Padel (13 May 2025),
# Tennis Express (25 May 2026), PDH Sports 'signs it's time to replace'. Site only had a short H2 on /racket-care: this page now owns the query.
rl_freq = [("1", "Once a week or less"), ("2", "2 to 3 times a week"), ("4", "4 or more times a week")]
rl_style = [("social", "Social, relaxed"), ("comp", "Competitive, hard hitting")]
rl_core = [("soft", "Soft core"), ("hard", "Medium or hard core"), ("dk", "Don't know")]
rl_face = [("fg", "Fibreglass"), ("carbon", "Carbon"), ("dk", "Don't know")]
rl_store = [("good", "In a cover, indoors"), ("bad", "Sometimes in the car or sun")]
rl_signs = ["A crack in the frame or face", "A rattle inside", "A soft or dead spot on the face", "A chipped edge that shows the inside", "Less power than when it was new", "More vibration or a duller sound", "The rough face has worn smooth"]
rl = f'''<header class="hero"><div class="wrap"><h1>How long does a padel racket last? Lifespan checker</h1>
<p class="lead">Tell the checker how often and how hard you play, what your racket is made of and how old it is. It estimates a typical lifespan, how many months you may have left, and whether the signs you see mean keep playing, keep an eye on it, or replace it.</p>
{quick("Most racket guides say a padel racket lasts about <strong>2 to 3 years</strong> if you play once a week or less, <strong>12 to 18 months</strong> at 2 to 3 times a week, and <strong>6 to 12 months</strong> if you play 4 or more times a week or hit hard in competitions. The foam core slowly softens with every hit, so the racket loses power and feel over time. Replace it straight away if the frame or face cracks, it rattles inside, or a chipped edge shows the core. Less power, more vibration or a dull sound mean it is near the end.", "2026-11-29")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="rl">
<div>
{_bq2("rl", "freq", "How often do you play?", rl_freq, "2")}
{_bq2("rl", "style", "How do you play?", rl_style, "social")}
{_bq2("rl", "core", "What is the core?", rl_core, "dk")}
{_bq2("rl", "face", "What is the face made of?", rl_face, "dk")}
{_bq2("rl", "store", "Where do you keep it?", rl_store, "good")}
<div class="q"><h3><label for="rl-age">How old is it? (months)</label></h3><input class="search" id="rl-age" type="number" min="0" max="120" value="6" inputmode="numeric" style="margin:0;max-width:200px"></div>
<div class="q"><h3>What do you notice?</h3><ul class="check pick" id="rl-s">{"".join(f'<li><label><input type="checkbox" value="{i}"><span>{e(x)}</span></label></li>' for i, x in enumerate(rl_signs))}</ul></div>
</div>
<aside class="result" id="rl-out" aria-live="polite"><h2>Your racket</h2><p>Answer the questions to see an estimate.</p></aside>
</div>
<p class="muted" style="margin-top:12px">An estimate built from the ranges racket shops publish, adjusted by us for core, face and storage. Real rackets vary. Your answers stay on this device.</p>
</div></section>
{AD.format("rl-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How often should you replace a padel racket?</h2></div>
<div class="tbl"><table><thead><tr><th>How often you play</th><th>Typical lifespan</th></tr></thead><tbody>
<tr><td>Once a week or less</td><td>About 2 to 3 years (one shop says 10 to 14 months at 1 to 2 times a week)</td></tr>
<tr><td>2 to 3 times a week</td><td>About 12 to 18 months</td></tr>
<tr><td>4 or more times a week, or competitive</td><td>About 6 to 12 months; some players feel a change within a few months</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">These are guidelines, not rules. Ranges from racket shops (Padel Speed, Padel USA, Tennis Express, All for Padel, Justpadel). Shops sell rackets, so treat the shorter estimates with care: a racket that still feels good and shows no damage is fine to keep.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What are the signs a padel racket needs replacing?</h2></div><div class="grid">{_cards([
    ("Replace: a crack", "A crack in the frame or the face that grows, or a chipped edge that shows the foam or tube inside. The racket can break and may hit someone."),
    ("Replace: a rattle", "Something loose inside the racket. It usually means broken material inside the frame or core."),
    ("Replace: soft or dead spots", "Part of the face feels soft, or the ball 'sinks' into it like a trampoline on hard hits."),
    ("Near the end: less power", "The same swing sends the ball shorter and slower than when the racket was new."),
    ("Near the end: vibration and sound", "More vibration in your arm, or a duller sound on contact. A worn racket can add strain to the elbow: see <a href='" + href("padel-elbow.html") + "'>padel elbow</a>."),
    ("Not a reason by itself", "Scratched paint, a worn grip (change the <a href='" + href("padel-overgrip.html") + "'>overgrip</a>) or a smooth face. A worn rough face gives less spin, but the racket still works."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What makes a padel racket wear out faster?</h2></div><div class="grid">{_cards([
    ("Playing a lot, and hard", "The foam core compresses a little on every hit. More sessions and harder hits mean faster wear."),
    ("A soft core", "Soft cores feel great when new but can soften faster than hard ones (Padel USA)."),
    ("Fibreglass faces", "Racket guides say carbon usually lasts longer than fibreglass, which is softer."),
    ("Heat and cold", "A hot car in summer or a cold car in winter is hard on the foam. Keep it indoors in a cover."),
    ("Hitting the glass and the floor", "Scraping low balls and clashing with your partner chip the frame. Use protector tape: see <a href='" + href("racket-care.html") + "'>racket care</a>."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Is a cracked racket covered by the warranty?</h2></div>
<div class="card"><p>Often only if it is a defect. Brand warranties usually cover faults such as a crack in the edge with no sign of a hit, or layers coming apart. Damage from hitting the wall, the floor or your partner's racket, heat damage and normal softening with age are usually not covered. Keep your receipt and contact the shop with photos. Check the rules of your own brand and shop: they differ.</p></div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Time for a new racket?</h3><p>Pick the shape and weight first with the <a href="{href("racket-finder.html")}">racket finder</a>, then compare the core and face in the product details.</p><ul class="aff-links"><li><a href="{go("padel-rackets")}" {AFF_ATTR}>All rackets</a></li><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-teardrop-rackets")}" {AFF_ATTR}>Teardrop rackets</a></li><li><a href="{go("padel-diamond-rackets")}" {AFF_ATTR}>Diamond rackets</a></li><li><a href="{go("padel-black-friday-rackets")}" {AFF_ATTR}>Racket deals</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li></ul>{AFF_NOTE}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Make it last</h3><p>Cleaning, storage and protector tape: <a href="{href("racket-care.html")}">racket care and health check</a>.</p></div>
<div class="card"><h3>Upgrade or stay?</h3><p>Ready for more than a first racket? <a href="{href("intermediate-padel-racket.html")}">Intermediate racket check</a>.</p></div>
<div class="card"><h3>Good value</h3><p>New racket on a budget: <a href="{href("cheap-padel-rackets.html")}">cheap padel rackets</a>.</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 29 Nov 2026: Padel Speed "How often should I change my padel racket?" (11 Jan 2026: 2 to 3 years once a week or less, 12 to 18 months at 2 to 3 times a week, 6 to 12 months for frequent or competitive players; cracks, soft spots, vibration, chipped edges); Padel USA "When should you replace your padel racket" (16 May 2024: about 1 to 2 years at 2 to 3 times a week, foam compresses gradually, soft cores soften faster than hard, heat speeds wear, warranty covers defects not impact or age); Tennis Express "How long does a padel racquet last?" (25 May 2026: 12 to 18 months for frequent players, 2 to 3 years for casual); All for Padel (13 May 2025: 10 to 14 months at 1 to 2 times a week, 4 to 8 months for intensive use); Justpadel "How long does a padel racket last?" (carbon generally lasts longer than fibreglass). All are racket shops. The checker's adjustments for core, face and storage are our own estimate.</p></div></section>'''
rl_faq = [
    ("How long does a padel racket last?", "About 2 to 3 years if you play once a week or less, 12 to 18 months at 2 to 3 times a week, and 6 to 12 months if you play 4 or more times a week or hit hard in competitions. These are guidelines from racket shops, not rules."),
    ("How often should you change your padel racket?", "When it shows damage (a crack, a rattle, a soft spot or a chipped edge) or clearly loses power and feel. For a regular player that is often every 1 to 2 years."),
    ("How do I know if my padel racket is dead?", "The same swing gives less power, the ball feels like it sinks into the face, there is more vibration or a duller sound, or part of the face feels soft."),
    ("Can you play with a cracked padel racket?", "A crack in the paint is often only cosmetic. A crack in the frame or face that grows, a rattle or a chipped edge that shows the core means stop using it: it can break during play."),
    ("Do carbon padel rackets last longer?", "Usually, yes. Racket guides say carbon faces are stiffer and generally last longer than softer fibreglass ones. How often and how hard you play matters more."),
    ("Does a padel racket lose power over time?", "Yes. The foam core compresses a little with every hit, so a racket slowly gets softer and less lively, even with no visible damage."),
    ("Is padel racket damage covered by warranty?", "Usually only manufacturing defects, such as a crack with no sign of a hit or layers coming apart. Damage from hitting walls, the floor or another racket, heat damage and normal wear are usually not covered."),
]
page("how-long-does-a-padel-racket-last.html", "How Long Does a Padel Racket Last? Lifespan Checker",
     "How long does a padel racket last? Free checker estimates months left from how often you play, core, face and storage, plus the signs it needs replacing.",
     rl, rl_faq, "Racket lifespan")
DEMAND_PAGES += ["how-long-does-a-padel-racket-last.html"]
exec((ROOT / "demand25.py").read_text())
