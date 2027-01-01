# ---------------- DEMAND RUN 25 (29 Nov 2026): padel defence picker, racket lifespan checker, LTA rankings merge ----------------
# Executed from demand23.py (shares page(), quick(), href(), e(), AD, go(), AFF_ATTR, AFF_NOTE, _bq2, _cards).

# ---------- 1. PADEL DEFENCE (defence picker) ----------
# Evidence: 'how to defend smash padel', 'padel block volley', 'padel defence' 29 Nov 2026: LTA ClubSpark Ely Padel Club 'Master the block volley',
# The Padel School 'Defend the padel smash' + 'Block volleys' + 'Defending against spin', Padel Browser 'How to defend the smash' (28 Sep 2026),
# padelmagazine.fr 'How to defend an opponent's smash', padelshop '3 tips for better defense', Tienda Padel Point 'play opponents with a good smash',
# LTA Padel volleys + overheads tips. DEMAND.md A4. No defence page on the site (only lob / back glass pages).
# 26 Dec 2026 striking distance 2nd pass: defence mistakes checker (#fix) + 7-row table + 4 FAQs
DF_FIX = [
 ("short", "My defensive lobs land short and get smashed", "You hit late, from an off-balance position, or with only the wrist, so the ball has no height or length.", "Get to the ball early, knees bent, and meet it in front of your body. Lift with the whole arm, not the wrist, and aim high to the far back corner so it lands past their service line.", "Lob targets: a partner feeds from the net; score only lobs that land behind the service line. 3 sets of 10."),
 ("glass", "Balls off the back glass jam me", "You stand against the glass or face it, so there is no room when the ball comes out.", "Wait about 1 m in front of the glass, turn side-on early and let the ball come out and drop before you play it.", "Glass rebound: a partner feeds high onto the back glass; let each ball come out, then lob it deep. Count clean lobs out of 10."),
 ("hard", "I go for winners from the back and miss", "Trying to win the point from defence. Hard balls also come back off their glass, so even a good one often returns.", "Defend now, attack later: lob, block low or play a soft ball at their feet. Make them hit one more overhead and wait for a short ball.", "Patience rally: from the back, you may only lob or play low. Win the point only if they miss. Play to 7."),
 ("late", "I am always late on fast smashes", "Racket low, legs straight, and you only react once the ball is hit.", "Racket up in front, knees bent, grip relaxed. Read the hitter (feet planted, contact in front means a flat smash: take a step back) and do a small split step as they hit.", "Feed and block: a partner hits hard balls from the net; block 20 in a row low over the net, then 20 deep."),
 ("middle", "Balls go past us down the middle", "Both players wait for the other, or both go for it, because nobody called the ball.", "Agree before the match who takes the middle (many pairs give it to the player with the forehand there). Call 'mine' or 'yours' before the bounce; the other player covers behind.", "Call it: in every defence drill, call each middle ball before the bounce. A point is lost if no one calls."),
 ("feet", "Balls land at my feet when I move forward", "You move up too early or stop in the transition zone between the service line and the net.", "Defend from behind the service line. Move forward only when your lob has gone over them, and move together with your partner, without stopping halfway.", "Lob and move: one pair at the net, one at the back. The back pair may move up only after a lob passes over the net pair."),
 ("never", "We defend well but never win the net back", "Your lobs are not deep enough to push them back, or you are slow to move up when they are.", "Aim lobs deeper and to the backhand corner. When they turn and run back, both of you move forward at once. Mix in a chiquita so they cannot just wait for the lob.", "Defend the net game: the back pair scores double for every point won after taking the net. First to 10, swap ends."),
]
_dff_rows = "".join(f'<tr><th scope="row">{e(b)}</th><td>{e(c)}</td><td>{e(f)}</td></tr>' for _, b, c, f, _d in DF_FIX)
DF_FIX_HTML = f'''<section style="padding-top:0" id="fix"><div class="wrap"><div class="sh"><h2>Padel defence mistakes: what goes wrong and how to fix it</h2><p class="muted">Quick answer: most points lost in defence come from seven habits: short lobs, standing on the glass, going for winners, a low racket, nobody taking the middle, stopping in the transition zone, and moving up too late. Pick what keeps happening to you to see the likely cause, the fix and a drill.</p></div>
<div class="quiz" id="dff" data-df='{e(json.dumps({k: [b, c, f, d] for k, b, c, f, d in DF_FIX}, ensure_ascii=False))}'>
<div class="card">{_bq2("dff", "m", "What keeps happening when you defend?", [(k, b) for k, b, *_ in DF_FIX], "short")}</div>
<aside class="result" id="dff-out" aria-live="polite"><span class="pill b">Defence fix</span><h2 id="dff-h" style="margin-top:10px"></h2><p id="dff-c"></p><p id="dff-f"></p><p id="dff-d" class="wr-src"></p></aside></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption class="muted" style="text-align:left;padding:10px 0">Seven padel defence mistakes: the usual cause and the fix</caption><thead><tr><th scope="col">What keeps happening</th><th scope="col">Usual cause</th><th scope="col">Fix</th></tr></thead><tbody>{_dff_rows}</tbody></table></div>
<p class="muted" style="margin-top:12px">General coaching advice in our own words; a coach who watches you play can tell you which one is yours. More problems, outside defence: <a href="{href("fix-my-padel.html")}">fix my padel</a>. Deeper lobs: <a href="{href("padel-lob.html")}">how to hit a lob</a>. Middle balls: <a href="{href("padel-communication.html")}">partner calls</a>.</p>
<p class="muted" style="margin-top:10px;font-size:.9rem">Sources, read 26 Dec 2026: The Padel School "The three most common padel tactics errors" (hitting too hard comes back off the glass; no man's land; start a step behind the service line and move as a pair); Tienda Padel Point "Mistakes when defending in padel" and "Common mistakes when training the defensive lob" (late or unbalanced contact, wrist-only lobs, short lobs, poor rebound reading, no partner communication); LTA ClubSpark, Ely Padel Club "How to deal with lobs in padel" (read the lob early, turn sideways, recover position).</p></div></section>'''
df_faq_fix = [
    ("What are the most common padel defence mistakes?", "Short defensive lobs, standing too close to the back glass, going for winners from the back, a low racket and straight legs, nobody taking the middle ball, stopping in the transition zone, and moving up too late after a good lob."),
    ("Why do my defensive lobs land short in padel?", "Usually because you hit late or off balance, or lift with only the wrist. Get to the ball early, meet it in front of you and lift with the whole arm, aiming high to the far back corner so it lands past the service line."),
    ("Why do I get balls at my feet when I come forward after defending?", "You are moving up too early or stopping between the service line and the net. Only move forward when your lob has gone over the net pair, and go with your partner all the way to the net."),
    ("Who takes the middle ball in padel defence?", "Agree it before you play. Many pairs give it to the player who has the forehand in the middle. Call 'mine' or 'yours' before the bounce, and the other player covers behind."),
]
# 1 Jan 2027 striking distance 3rd pass: can you win points from defence? match data + defence scorecard (#df-data / #dfsc)
# Prieto-Lage et al. (2024) Applied Sciences 14(15) 6642: 980 points, WPT Menorca Master Final 2020 men, first-serve points, section 3.2
DF_T1 = [("Short (up to 6 shots)", 71, 29), ("Medium (about 7 to 12 shots)", 57, 43), ("Long (13 shots or more)", 47, 53)]
for _n, _a, _b in DF_T1:
    assert _a + _b == 100
_df_t1 = "".join(f'<tr><th scope="row">{e(n)}</th><td>{a}%</td><td><b>{b}%</b></td></tr>' for n, a, b in DF_T1)
DF_T2 = [("Short rallies", "under 5%", "36%", "74%"), ("Medium rallies", "13%", "39%", "74%"), ("Long rallies", "35%", "61%", "92%")]
_df_t2 = "".join(f'<tr><th scope="row">{e(n)}</th><td>{a}</td><td>{b}</td><td><b>{c}</b></td></tr>' for n, a, b, c in DF_T2)
# Courel-Ibanez, Sanchez-Alcaraz, Canas (2017) J Hum Kinet 55:161-169 (PMC5304268): 1,527 rallies, 10 men's matches, WPT Masters Finals 2013, tables 1-2
DF_T3 = [("Average length of the points they won", "10.4 s", "8.4 s"), ("Points won from the back of the court", "11.0 s", "8.9 s"), ("Points won after 11 seconds", "124", "69"), ("Unforced errors in the first 4 seconds", "74", "127")]
_df_t3 = "".join(f'<tr><th scope="row">{e(n)}</th><td>{a}</td><td>{b}</td></tr>' for n, a, b in DF_T3)
assert 74 + 127 == 201 and round(100 * 201 / 496) == 41
DFSC = {"short": 29, "med": 43, "long": 53, "ue_w": 74, "ue_l": 127}
def _dfsc_in(id_, lab, v):
    return f'<div class="q"><h3><label for="{id_}">{lab}</label></h3><input class="search" id="{id_}" type="number" min="0" max="500" value="{v}" inputmode="numeric"></div>'
DF_DATA = f'''<section style="padding-top:0" id="df-data"><div class="wrap"><div class="sh"><h2>Can you win points from defence in padel? What match data says</h2><p class="muted">Short answer: yes, if you are patient. In a study of 980 points at a men's World Padel Tour final, the returning pair (the pair that starts the point at the back) won only 29% of short rallies but 53% of rallies of 13 shots or more. Points are still mostly won close to the net: when the returning pair's last shot came from near the net they won 74% to 92% of those points, against 35% or less from the back. So defend to survive, then win the net back and finish there.</p></div>
<div class="gen" id="dfsc" data-c="{e(json.dumps(DFSC))}">
<div class="gen-main"><div class="card">
<p class="muted" style="margin-top:0"><b>Your defence scorecard.</b> In one match or practice set, count every point where your pair was pushed to the back and had to defend. Sort each one into one of the four boxes. A friend can tally, or use the <a href="{href("padel-match-tracker.html")}">match tracker</a>.</p>
<div class="grid" style="gap:12px">
{_dfsc_in("dfsc-e", "Lost early: we missed in our first 2 or 3 balls at the back", 4)}
{_dfsc_in("dfsc-l", "Lost later: they finally won it with a smash or volley", 5)}
{_dfsc_in("dfsc-n", "We won the net back (lob went over them)", 4)}
{_dfsc_in("dfsc-w", "We won the point from the back (their error or our winner)", 2)}
</div></div></div>
<aside class="gen-side"><div class="result" id="dfsc-out" aria-live="polite"><h2 id="dfsc-h">Your defence</h2><p id="dfsc-p"></p><p id="dfsc-x" class="wr-src"></p></div></aside>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt" style="min-width:480px"><caption style="text-align:left;padding:10px 0;font-weight:700">Who wins the point as the rally gets longer? (first-serve points, men's pro final)</caption><thead><tr><th scope="col">Rally length</th><th scope="col">Serving pair (starts at the net)</th><th scope="col">Returning pair (starts at the back)</th></tr></thead><tbody>
{_df_t1}
</tbody></table><p class="muted" style="font-size:.85rem">Source: Prieto-Lage, Reguera-López-de-la-Osa, Durán-Rodríguez, Silva-Pinto, Argibay-González and Gutiérrez-Santiago (2024), <i>Applied Sciences</i> 14(15) 6642, section 3.2: 980 points from 7 matches (quarter-finals on) of the 2020 World Padel Tour Master Final in Menorca, men. The serving pair's figures are the paper's; the returning pair's are the rest of 100%. The paper's text and tables differ slightly on where "medium" starts (6 or 7 shots).</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt" style="min-width:560px"><caption style="text-align:left;padding:10px 0;font-weight:700">Returning pair: chance of winning the point, by where their last shot was hit</caption><thead><tr><th scope="col">Rally</th><th scope="col">Back (back glass to service line)</th><th scope="col">Middle (service line to 3 m from the net)</th><th scope="col">Net (last 3 m)</th></tr></thead><tbody>
{_df_t2}
</tbody></table><p class="muted" style="font-size:.85rem">Source: same study, section 3.2 (first-serve points). For short rallies from the back the paper gives 0.5% in its text and a slightly higher figure in its table, so we show "under 5%". Zones as described in the paper's table 1.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt" style="min-width:480px"><caption style="text-align:left;padding:10px 0;font-weight:700">Match winners vs match losers: patience in numbers (1,527 rallies)</caption><thead><tr><th scope="col">Measure</th><th scope="col">Pairs that won the match</th><th scope="col">Pairs that lost the match</th></tr></thead><tbody>
{_df_t3}
</tbody></table><p class="muted" style="font-size:.85rem">Source: Courel-Ibáñez, Sánchez-Alcaraz and Cañas (2017), "Game performance and length of rally in professional padel players", <i>Journal of Human Kinetics</i> 55, 161-169, tables 1 and 2: 10 men's matches at the 2013 World Padel Tour Masters Finals. About 40% of all 496 unforced errors came in the first 4 seconds of a rally, and most of those were made by the losing pairs.</p></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Survive the first balls</h3><p>Losing pairs made far more quick unforced errors. The first 2 or 3 balls at the back are for getting the ball back deep, not for winners.</p></div>
<div class="card"><h3>Long points favour the defender</h3><p>The longer the rally, the less the net pair's edge. In rallies of 13 shots or more the returning pair won just over half, so one more lob is often the right shot.</p></div>
<div class="card"><h3>But finish at the net</h3><p>From the back the returning pair won 35% at best; from the net, 74% to 92%. Defence buys time; a deep lob that gets you to the net is what wins the point.</p></div>
</div>
<div class="card" style="margin-top:18px"><h3>How we check these numbers</h3><p>Last checked 1 Jan 2027. Both studies are of professional men's matches (2013 and 2020), so read them as a guide for club play, not a rule. The returning pair is not always defending, but in padel the server usually goes to the net, so it is the closest measure of "starting the point in defence" we found. We found no study that counts how often club or women's pairs win the net back. The scorecard's levels are our own guide.</p></div>
</div></section>
'''
df_faq_data = [
    ("Can you win points from defence in padel?", "Yes, but mostly by winning the net back first. In a study of a men's pro final, the pair starting at the back won 53% of rallies of 13 shots or more, but only 35% or less of points whose last shot they hit from the back, against 74% to 92% from near the net."),
    ("Do long rallies help the defending pair in padel?", "Yes. In the same study the returning pair won 29% of short rallies (up to 6 shots), 43% of medium ones and 53% of long ones. The longer you keep the ball in play, the smaller the net pair's edge."),
    ("Do winning padel pairs play longer points?", "In 10 men's matches at the 2013 World Padel Tour Masters Finals, the points won by match winners lasted 10.4 seconds on average against 8.4 seconds for the losers, and winners scored 124 points after 11 seconds against 69."),
    ("When do most unforced errors happen in padel?", "Early. About 40% of unforced errors in the 2013 Masters Finals study came in the first 4 seconds of a rally, and losing pairs made 127 of those against 74 for winning pairs. Go for depth, not winners, on your first balls in defence."),
]
df_in = [("flat", "Hard flat smash"), ("band", "Bandeja (slow, sliced)"), ("vib", "Víbora (sidespin)"), ("drive", "Hard ball at me at the net"), ("corner", "Ball into the back corner"), ("low", "Low ball at my feet")]
df_time = [("lots", "Plenty of time"), ("little", "Very little time")]
df = f'''<header class="hero"><div class="wrap"><h1>Padel defence: how to defend a smash, block a hard ball and lob back</h1>
{quick("Good padel defence keeps the point alive until you can win back the net: stand about a metre in front of the back glass, behind the service line, relaxed and side-on, and let fast smashes come off the glass before you play them. Then answer with a <strong>high, deep lob</strong> when you have time, a <strong>block</strong> (no backswing, low and deep) when you don't, or a soft ball at the net players' feet against a slow bandeja. In a men's pro final the pair starting at the back won just 29% of short rallies but 53% of rallies of 13 shots or more: patience pays.", "2027-01-01")}
<p class="lead" style="margin-top:12px">Below: a court drawing of where the two defenders stand, a defence picker for each attacking shot, a smash defence tracker for practice, how to read the overhead early, the block volley, the FIP rules that matter when you defend, a defence mistakes checker, drills and what match data says about winning points from defence, with a scorecard.</p>
<p class="muted" style="margin-top:12px">Jump to: <a href="#where">where to stand</a> · <a href="#df">defence picker</a> · <a href="#dft">defence tracker</a> · <a href="#smash">defend a smash</a> · <a href="#read">read the overhead</a> · <a href="#block">block volley</a> · <a href="#rules">rules</a> · <a href="#fix">defence mistakes</a> · <a href="#drills">drills</a> · <a href="#df-data">does defence win points?</a></p></div></header>
<section style="padding-top:10px" id="where"><div class="wrap"><div class="sh"><h2>Where should you stand when defending in padel?</h2><p class="muted">Top view of your half, simplified (10 m from net to back glass, 10 m wide). The service line is 6.95 m from the net, 3.05 m from the back glass.</p></div>
<div class="card"><svg viewBox="0 0 640 360" role="img" aria-label="Top view of one padel half. The net is at the top, the back glass at the bottom. Two defenders stand side by side about one metre in front of the back glass, behind the service line. The area between the service line and about two metres from the net is marked as the transition zone, where you should not stop. A curved arrow shows a lob going high over the net players." style="width:100%;display:block">
<rect x="0" y="0" width="640" height="360" rx="12" fill="#0b1530"/>
<rect x="120" y="20" width="400" height="320" fill="#1d4f8f" stroke="#9cc4ea" stroke-width="2"/>
<rect x="120" y="20" width="400" height="6" fill="#e4eef6"/>
<text x="320" y="16" font-family="Onest, sans-serif" font-size="11" fill="#e4eef6" text-anchor="middle">net</text>
<rect x="120" y="84" width="400" height="154" fill="#ff8a8a" opacity=".13"/>
<text x="320" y="165" font-family="Onest, sans-serif" font-size="12" fill="#ffb3b3" text-anchor="middle">transition zone: move through it, don't stop here</text>
<path d="M120 238H520" stroke="#e4eef6" stroke-width="2"/>
<path d="M320 26V238" stroke="#e4eef6" stroke-width="2" opacity=".8"/>
<text x="526" y="242" font-family="Onest, sans-serif" font-size="11" fill="#e4eef6">service line</text>
<text x="526" y="256" font-family="Onest, sans-serif" font-size="10" fill="#e4eef6" opacity=".75">3.05 m from glass</text>
<rect x="120" y="336" width="400" height="6" fill="#9cc4ea"/>
<text x="320" y="356" font-family="Onest, sans-serif" font-size="11" fill="#9cc4ea" text-anchor="middle">back glass</text>
<rect x="120" y="270" width="400" height="40" fill="#4be08a" opacity=".2"/>
<text x="20" y="290" font-family="Onest, sans-serif" font-size="11" fill="#4be08a">defending band</text>
<text x="20" y="304" font-family="Onest, sans-serif" font-size="10" fill="#4be08a" opacity=".85">about 1-2 m off glass</text>
<circle cx="225" cy="296" r="13" fill="#e8f84a"/><text x="225" y="300" font-family="Onest, sans-serif" font-size="11" fill="#0b1530" text-anchor="middle">A</text>
<circle cx="415" cy="296" r="13" fill="#e8f84a"/><text x="415" y="300" font-family="Onest, sans-serif" font-size="11" fill="#0b1530" text-anchor="middle">B</text>
<path d="M240 296H400" stroke="#e8f84a" stroke-width="1.5" stroke-dasharray="4 4"/>
<text x="320" y="290" font-family="Onest, sans-serif" font-size="10" fill="#e8f84a" text-anchor="middle">level, about 4-5 m apart</text>
<path d="M415 282Q470 120 380 30" fill="none" stroke="#e8f84a" stroke-width="2" stroke-dasharray="7 5"/>
<text x="440" y="70" font-family="Onest, sans-serif" font-size="11" fill="#e8f84a">deep lob over the net pair</text>
<text x="20" y="40" font-family="Onest, sans-serif" font-size="10" fill="#e4eef6" opacity=".8">10 m wide</text>
</svg>
<p class="muted" style="margin:10px 0 0;font-size:.9rem">Court sizes: FIP (20 x 10 m, service line 6.95 m from the net). The "defending band" and spacing are coaching guides, not rules: stand closer to the glass against a fast flat smash, a step or two further forward against a slow bandeja or a ball hit from above the head (it bounces further from the glass). Stay level with your partner and move up through the transition zone together once your lob is over them.</p></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="quiz" id="df">
<div>
{_bq2("df", "in", "What is coming at you?", df_in, "flat")}
{_bq2("df", "time", "How much time do you have?", df_time, "little")}
</div>
<aside class="result" id="df-out" aria-live="polite"><h2>Your defence</h2><p>Pick what is coming at you.</p></aside>
</div>
<p class="muted" style="margin-top:12px">General coaching advice in our own words. Your answers stay on this device.</p>
</div></section>
<section style="padding-top:0" id="dft"><div class="wrap"><div class="sh"><h2>Smash defence tracker</h2><p class="muted">In practice or a friendly match, pick the overhead you faced, then tap what happened. The tracker shows how many you kept alive for each shot, your best run and what to work on. Saved on this device only.</p></div>
<div class="grid" style="align-items:start;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
<div class="card"><h3 style="margin-bottom:6px">What did they hit?</h3>
<div class="seg" id="dft-type" role="group" aria-label="Overhead you faced" style="background:var(--deep);flex-wrap:wrap"><button type="button" data-v="flat" aria-pressed="true">Flat smash</button><button type="button" data-v="band" aria-pressed="false">Bandeja</button><button type="button" data-v="vib" aria-pressed="false">Víbora</button><button type="button" data-v="x3" aria-pressed="false">Smash for x3 / x4</button></div>
<h3 style="margin:14px 0 6px">What happened?</h3>
<div class="seg" role="group" aria-label="Result of your defence" style="background:var(--deep);flex-wrap:wrap"><button type="button" data-dft="lob">Kept alive: lob</button><button type="button" data-dft="low">Kept alive: block or low ball</button><button type="button" data-dft="err">I missed (net or out)</button><button type="button" data-dft="win">Winner past me</button><button type="button" data-dft="they">They missed it</button></div>
<div class="seg" role="group" aria-label="Tracker controls" style="background:var(--deep);flex-wrap:wrap;margin-top:10px"><button type="button" id="dft-undo">Undo last</button><button type="button" id="dft-reset">Start again</button></div></div>
<aside class="result" aria-live="polite" style="margin:0"><h2 id="dft-h">Log your first overhead</h2><div class="tbl"><table><tbody id="dft-rows"></tbody></table></div><p id="dft-tip" class="wr-src" style="margin-top:10px"></p></aside>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">"Kept alive" means your ball went back over the net in play. "They missed it" counts the overheads that went in the net or out, so you can see how often patience alone wins the point. Our own practice tool, not an official statistic.</p></div></section>
{AD.format("df-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What are the four ways to defend in padel?</h2></div>
<div class="tbl"><table><thead><tr><th>Defence</th><th>When to use it</th><th>Aim for</th></tr></thead><tbody>
<tr><td>Block</td><td>A fast ball with no time to swing: flat smash, hard volley, hard drive</td><td>Low and deep, or at the net players' feet</td></tr>
<tr><td>Defensive lob</td><td>When you have time: the best way to take the net back</td><td>High and deep, landing near the back glass</td></tr>
<tr><td>Let it off the glass</td><td>A ball that will bounce and come off the back or side glass</td><td>Wait for it to come out, then lob or play low</td></tr>
<tr><td>Soft low ball (chiquita)</td><td>When the net players stand close and you have a little time</td><td>Their feet, so they must volley up</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Step by step guides: <a href="{href("padel-lob.html")}">how to hit a lob</a>, <a href="{href("padel-back-glass.html")}">playing off the back glass</a>, <a href="{href("padel-chiquita.html")}">the chiquita</a> and <a href="{href("padel-volley.html")}">how to volley</a>.</p></div></section>
<section style="padding-top:0" id="smash"><div class="wrap"><div class="sh"><h2>How do you defend a smash in padel?</h2></div><div class="grid">{_cards([
    ("Don't run at the ball", "The instinct is to rush forward and block a fast smash. Often it is better to wait: the ball may come off the back glass towards you and give you an easier shot."),
    ("Give the glass room", "Stand about a metre in front of the back glass, not against it. Against a flat smash, take another step back."),
    ("Turn side-on", "On a powerful smash, stay central until the last moment, then turn side-on with your back to the side fence and watch the ball past you before you hit."),
    ("Block, don't swing", "Hold the racket loosely, take no backswing and just put the face in the way. A low, deep block keeps the point alive."),
    ("Smash over the side wall?", "A smash that bounces high off the back glass can go over the side wall (por tres). Chase it out of the court only if your court and competition allow it: see <a href='" + href("out-of-court-play.html") + "'>out-of-court play</a>."),
    ("Keep it simple", "A safe, high lob or a low ball beats a trick shot. Make them hit one more overhead: many club teams miss after a few in a row."),
    ("Watch the contact height", "A smash hit at about chest height tends to stay low and deep: stay near the glass. A ball hit from high above the head tends to bounce further from the glass: take a step forward."),
    ("Touch it, don't hit it", "A ball coming off the glass is already travelling back towards the net. You rarely need to add pace: a smooth low-to-high swing that just sends it over is enough."),
])}</div></div></section>
<section style="padding-top:0" id="read"><div class="wrap"><div class="sh"><h2>How do you read the smash early?</h2></div>
<div class="tbl"><table><thead><tr><th>What you see</th><th>Likely shot</th><th>What to do</th></tr></thead><tbody>
<tr><td>They move backwards and hit the ball behind their head</td><td>Bandeja</td><td>Hold near the service line, then lob deep or play low</td></tr>
<tr><td>Shoulders side-on, racket comes edge first</td><td>Víbora</td><td>Move wider, to where the ball will come off the side glass</td></tr>
<tr><td>Feet planted, contact in front, body tense</td><td>Flat smash or por tres</td><td>Drop back, relax the grip, get ready to block</td></tr>
<tr><td>Player looks relaxed and loose</td><td>Often a fake or a soft drop</td><td>Stay central and be ready to move forward</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">The overheads explained: <a href="{href("bandeja-vs-vibora.html")}">bandeja vs víbora vs smash</a>.</p></div></section>
<section style="padding-top:0" id="block"><div class="wrap"><div class="sh"><h2>How do you hit a block volley in padel?</h2></div><div class="grid">{_cards([
    ("Read the hitter", "If the opponent likes to hit hard, get ready before they swing: racket up and in front."),
    ("Racket position", "Beginners keep a small gap between racket and chest for quicker reactions. Better players hold it closer to the chest, mostly on the backhand side."),
    ("Where to stand", "About one small step in front of the second post. Creep forward a little to cut off sharp angles."),
    ("Aim at space", "Block into open space or the corners. Don't try to win the point: defend now, attack on the next ball."),
])}</div></div></section>
<section style="padding-top:0" id="rules"><div class="wrap"><div class="sh"><h2>Padel rules that matter when you defend</h2><p class="muted">From the FIP Rules of Padel (in force 1 Jan 2026), seen from the defending side.</p></div>
<div class="tbl"><table><thead><tr><th scope="col">What happens</th><th scope="col">Call</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>Their smash bounces on your side, then hits your back or side glass</td><td>In play: you may return it off the wall before it bounces again</td><td>12.3, 14.1(c)</td></tr>
<tr><td>You hit the ball into your own back glass and it goes over the net (contrapared)</td><td>Good shot</td><td>14.1(b)</td></tr>
<tr><td>Your shot touches your own metal fence on the way over</td><td>You lose the point</td><td>13.1(l)</td></tr>
<tr><td>Their smash bounces and goes out over your back wall (x4)</td><td>Their point on every court, even with out-of-court play</td><td>13.1(e)</td></tr>
<tr><td>It bounces and leaves over the side wall or through a door (x3)</td><td>Their point, unless out-of-court play is on and you reach it before its 2nd bounce outside</td><td>13.1(d), 13.1(e), 16</td></tr>
<tr><td>It bounces, kicks off your glass and spins back over the net</td><td>Their shot is good: you may reach over the net to play it, if you touch nothing</td><td>14.1(g)</td></tr>
<tr><td>Their smash hits your glass or fence before bouncing on your ground</td><td>Out: your point</td><td>13.1(g)</td></tr>
<tr><td>Their smash bounces, then sticks in your fence or lands on top of the wall</td><td>Their point</td><td>15.1</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Every wall call: <a href="{href("wall-rules.html")}">padel wall rules</a>. Chasing x3 smashes: <a href="{href("out-of-court-play.html")}">out-of-court play</a>.</p></div></section>
{DF_FIX_HTML}
<section style="padding-top:0" id="drills"><div class="wrap"><div class="sh"><h2>Defence drills you can do this week</h2></div><div class="grid">{_cards([
    ("Feed and block", "Your partner feeds hard balls from the net. You block 20 in a row low over the net, then 20 deep."),
    ("Glass rebound", "Your partner feeds high balls onto the back glass. Let each one come out, then lob it deep. Count clean lobs out of 10."),
    ("Lob under pressure", "Two players smash or bandeja, two defend. The defending pair only scores by hitting a lob that lands behind the service line."),
    ("Call it", "In every drill, call 'mine' or 'yours' before the bounce. The player the smash is aimed at commits; the partner covers the middle."),
    ("Extra bounce, then none", "A partner stands just in front of you and feeds slow, deep balls past the service line onto the back glass, forehand and backhand at random. Start by allowing an extra bounce, then take it away."),
    ("Defend the net game", "One pair at the net, one at the back. The back pair starts with a lob; the net pair must land a bandeja past the service line, then play the point out. Swap ends every two points; first to 10."),
], "Drill")}</div>
<p class="muted" style="margin-top:12px">More drills: <a href="{href("drills.html")}">padel drills planner</a>. Partner calls: <a href="{href("padel-communication.html")}">partner calls and the middle ball</a>.</p></div></section>
{DF_DATA}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Win the net back</h3><p>The lob is your way back to the attack: <a href="{href("padel-lob.html")}">lob picker</a>.</p></div>
<div class="card"><h3>Where to stand</h3><p>Defending positions for both players: <a href="{href("positioning.html")}">where to stand in padel</a>.</p></div>
<div class="card"><h3>Tactics</h3><p>When to defend and when to attack: <a href="{href("padel-tactics.html")}">padel tactics trainer</a>.</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 29 Nov 2026: The Padel School "Defend the padel smash" (don't block and run at a fast smash; the ball may come back off the glass); LTA ClubSpark, Ely Padel Club "Master the block volley" (read body language, racket gap for beginners vs close to chest for better players, a small step in front of the second post, block into space and corners); Padel Browser "How to defend the smash in padel" (28 Sep 2026: reading bandeja, víbora and flat smash from feet and shoulders; block don't swing; about a metre off the back glass; lob against the bandeja; the player aimed at commits; drills); Padel Magazine "How to defend an opponent's smash" (tension vs relaxed hitter, turn side-on and watch the ball past, keep returns simple). Read 11 Dec 2026: LTA Padel "How to play off the back glass" (use the glass against a fast volley or smash; ready position, turn side-on, prepare early, little steps, low-to-high swing; a slower ball means moving closer to the glass; little pace needed; extra-bounce drill); LTA Padel "Overheads: bandeja and the smash" (defend-the-net game); Padelshop "3 tips for better defense" (23 Mar 2022: defend behind the service line, never stop in the middle; chest-height smash = stay near the glass, smash from above the head = move forward); Esprit Padel "Tips for improving your defensive game" (17 May 2024: don't run straight at the ball, lob to buy time, communicate). Court sizes and rule numbers: FIP Rules of Padel 2026, as checked for our court dimensions (9 Dec) and wall rules (9 Dec) pages. Written in our own words; the drawing, picker and tracker are our own.</p></div></section>'''
df_faq = [
    ("How do you defend a smash in padel?", "Stand about a metre off the back glass, keep a relaxed grip and block a hard smash with no backswing, low and deep. Often the best move is to wait and let it come off the glass first. Against a slower bandeja, answer with a deep lob instead of a block."),
    ("Should you lob or block in padel?", "Block when the ball is fast and you have no time to swing. Lob when you have time: a high, deep lob is the best way to push the net players back and take the net yourselves."),
    ("What is a block volley in padel?", "A volley with almost no swing: you hold the racket in front, relax your grip and let the pace of the ball do the work. It is used against hard balls at the net, aimed into open space or the corners."),
    ("Where should I stand when defending in padel?", "About a metre in front of the back glass, a little further back against a hard flat smash, and closer to the service line against a slow bandeja. Your partner covers the middle."),
    ("How do you defend a por tres smash?", "Stay well back and be ready to run. If the ball bounces over the side wall, you may chase it out of the court only where the court and competition allow out-of-court play; otherwise the point is lost."),
    ("How do you defend against good net players in padel?", "Keep the ball low at their feet or lob high and deep, and be patient. Don't try to hit through them: make them play one more overhead, and wait for a short ball to attack."),
    ("Can you hit the ball against your own back glass in padel?", "Yes. Under FIP rule 14.1(b) you may play the ball into your own back or side glass and it is good if it then goes over the net. This shot is called the contrapared. Hitting your own metal fence on the way over loses the point (13.1(l))."),
    ("What is the transition zone in padel?", "The middle part of your half, roughly between the service line and about 2 m from the net. If you stop there, the net pair can hit the ball at your feet. Defend behind the service line, and move through the middle together with your partner when your lob is over them."),
    ("Is defence important in padel?", "Yes. Padel walls keep many balls in play, so points are rarely won by one hard shot. The pair that keeps the ball alive longer and lobs well usually wins back the net and forces mistakes, especially at club level."),
    ("Padel defence or padel defense?", "Same thing: defence is the British spelling and defense the American one. Both mean keeping the point alive from the back of the court until you can take the net."),
]
page("padel-defence.html", "Padel Defence: How to Defend a Smash, Block and Lob",
     "Padel defence: where to stand, how to defend a smash, the block volley and defensive lob, FIP rules, the 7 most common mistakes, plus a defence picker.",
     df, df_faq + df_faq_fix + df_faq_data, "Padel defence")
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
