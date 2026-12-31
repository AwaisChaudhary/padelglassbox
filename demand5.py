# ---------------- DEMAND RUN 8 (27 Nov 2026): padel lob guide + lob/answer pickers, overgrip change calculator ----------------
# Executed from demand4.py (shares page(), quick(), href(), e(), AD, go(), AFF_ATTR, AFF_NOTE, _bq2).

# ---------- 1. PADEL LOB: HOW TO HIT IT + LOB PICKER + 'FACING A LOB' PICKER ----------
lb_steps = [
    ("1", "Get under the ball", "Prepare like any groundstroke, but bend your knees and get low so you meet the ball below its middle."),
    ("2", "Open the racket face", "Tilt the face up a little more than for a drive. The open face gives height, not a big swing."),
    ("3", "Swing low to high", "Move the racket up through the ball and push up with your legs. Do not jump or lift your whole body."),
    ("4", "Finish high", "End with the racket above your head, pointing where you want the ball to go. A high finish gives a deep lob."),
]
lb_step_html = "".join(f'<div class="card"><span class="pill b">Step {a}</span><h3 style="margin-top:10px">{e(b)}</h3><p>{e(c)}</p></div>' for a, b, c in lb_steps)
lb_err = [
    ("Lobbing off balance", "A lob hit while stretched or running usually lands short. When you are in trouble, a higher, safer lob is better than a fast one."),
    ("Lifting the whole body", "Jumping up for height makes the ball fly long. Bend the knees, stay down and let the legs push up."),
    ("Too short", "A lob that lands before the service line is an easy smash. Aim past the service line."),
    ("Too flat", "A low lob is easy to intercept and bounces hard off the back glass, giving your opponents an easy ball."),
    ("Always down the line", "Cross-court is longer, so you have more room for error. Use down the line as a surprise."),
]
lb_err_html = "".join(f'<div class="card"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in lb_err)

# 25 Dec 2026 striking distance 2nd pass: lob height calculator (#lbh) + lob drills (#lb-drills). Geometry is our own estimate.
import math as _lbm
def _lob_min(p=2.5, H=180, jump=0.0, h=8.0, L=8.5, m=0.5, y0=0.8):
    R = 1.33 * H / 100 + 0.35 + jump + m
    lin = lambda x: y0 + (x + h) * (-y0 / (L + h))
    k = min((R - lin(xc)) / ((xc + h) * (xc - L)) for xc in (p, p + 1.0))
    y = lambda x: lin(x) + k * (x + h) * (x - L)
    ap = max((-h + i * (L + h) / 2000 for i in range(2001)), key=y)
    t = (L + h) / _lbm.sqrt(9.81 / (-2 * k))
    return y(ap), t
def _lbh_row(p):
    c = "".join(f"<td>{_lob_min(p=p, H=H, jump=j)[0]:.1f} m <span class=\"muted\">({_lob_min(p=p, H=H, jump=j)[1]:.1f} s)</span></td>" for H, j in ((170, 0), (185, 0), (185, 0.45)))
    return f"<tr><td>{p:g} m</td>{c}</tr>"
_lbh_q = lambda i, lab, opts, on: f'<div class="q"><h3>{lab}</h3><div class="opts" id="lbh-{i}" role="group" aria-label="{lab}">' + "".join(f'<button class="opt" type="button" data-v="{v}" aria-pressed="{"true" if v == on else "false"}">{t}</button>' for v, t in opts) + '</div></div>'
lb_height = f'''<section style="padding-top:0" id="height"><div class="wrap"><div class="sh"><h2>How high should a padel lob be? The lob height calculator</h2><p class="muted">Coaches say "high enough to go over their heads", but nobody gives a number. Set how tall the net player is, where they stand and where you want the lob to land. The calculator works out the lowest lob that still passes over their reach, even after one step back, and how long it stays in the air.</p></div>
<div class="gen" id="lbh">
<div class="gen-main"><div class="card">
<div class="q"><h3><label for="lbh-p">The net player stands this far from the net: <b id="lbh-pv">2.5 m</b></label></h3><input id="lbh-p" type="range" min="1.5" max="4" step="0.5" value="2.5" style="width:100%;accent-color:#1d55e6"><p class="muted" style="margin:6px 0 0">Most club players volley from about 2 to 3 m. Further back is harder to lob.</p></div>
<div class="q"><h3><label for="lbh-H">The net player's height: <b id="lbh-Hv">180 cm</b></label></h3><input id="lbh-H" type="range" min="155" max="200" step="5" value="180" style="width:100%;accent-color:#1d55e6"></div>
{_lbh_q("j", "Can they jump for it?", [("0", "No jump"), ("0.25", "Small jump"), ("0.45", "Big jump")], "0")}
{_lbh_q("h", "I hit the lob from", [("9.5", "Near my back glass (9.5 m from the net)"), ("8", "Behind my service line (8 m)"), ("6", "Inside my service line (6 m)")], "8")}
{_lbh_q("L", "I want it to land", [("7.5", "Just past their service line (7.5 m)"), ("8.5", "Deep (8.5 m)"), ("9.5", "Very deep, near the glass (9.5 m)")], "8.5")}
{_lbh_q("m", "Safety margin over their racket", [("0", "None (just over)"), ("0.5", "0.5 m"), ("1", "1 m (windy or a tall smasher)")], "0.5")}
</div></div>
<aside class="gen-side"><div class="result" id="lbh-out" aria-live="polite"><h2 id="lbh-t"></h2><p id="lbh-a"></p><p id="lbh-x" class="wr-src"></p></div></aside>
</div>
<div class="card" style="margin-top:18px;padding:14px"><svg id="lbh-svg" viewBox="0 0 420 200" role="img" aria-labelledby="lbh-cap" style="width:100%;display:block">
<rect x="0" y="0" width="420" height="200" fill="#0c1a3d" rx="8"/>
<line x1="10" y1="60" x2="410" y2="60" stroke="#e8f84a" stroke-width="1" stroke-dasharray="5 4" opacity=".7"/>
<text x="14" y="54" font-size="9" fill="#e8f84a">6 m: lowest clear height the FIP allows indoors</text>
<line x1="10" y1="180" x2="410" y2="180" stroke="#7a8ba8" stroke-width="2"/>
<line x1="210" y1="180" x2="210" y2="162.4" stroke="#e4eef6" stroke-width="3"/>
<line x1="10" y1="180" x2="10" y2="120" stroke="#7a8ba8" stroke-width="3"/><line x1="410" y1="180" x2="410" y2="120" stroke="#7a8ba8" stroke-width="3"/>
<text x="214" y="194" font-size="9" fill="#e4eef6">net</text><text x="14" y="194" font-size="9" fill="#e4eef6">your glass</text><text x="406" y="194" font-size="9" fill="#e4eef6" text-anchor="end">their glass</text>
<line id="lbh-np" x1="260" y1="180" x2="260" y2="120" stroke="#ff8a5c" stroke-width="4" stroke-linecap="round"/>
<polyline id="lbh-path" fill="none" stroke="#e8f84a" stroke-width="2.5" points=""/>
<circle id="lbh-ap" r="4" fill="#e8f84a" cx="0" cy="0"/><text id="lbh-apt" font-size="10" fill="#e8f84a" text-anchor="middle" x="0" y="0"></text>
</svg><p id="lbh-cap" class="muted" style="font-size:.85rem;margin:6px 0 0">Side view to scale (20 x 9 m). Orange line: the net player's reach with racket. Yellow: your lob.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption style="text-align:left;padding:10px 0;font-weight:700">Lowest safe lob height (and time in the air), hit from 8 m behind the net, landing 8.5 m past it, 0.5 m over their reach</caption><thead><tr><th scope="col">Net player stands</th><th scope="col">1.70 m player, no jump</th><th scope="col">1.85 m player, no jump</th><th scope="col">1.85 m player, big jump</th></tr></thead><tbody>
{"".join(_lbh_row(d) for d in (1.5, 2, 2.5, 3, 4))}
</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>What the numbers say</h3><p>A lob that peaks at about 4 to 4.5 m passes most club net players standing 2 to 3 m from the net. Each metre they stand further back needs about half a metre to a metre more height. Higher than the minimum buys time, but outdoors it drifts in wind, and too high indoors can hit the roof.</p></div>
<div class="card"><h3>Fast lob vs high lob</h3><p>The lowest result is your fast (attacking) lob: about 1.6 to 1.8 s in the air, so they have little time to turn. A high defensive lob of 6 to 7 m takes longer and gives your pair time to get back into position.</p></div>
<div class="card"><h3>Mind the roof</h3><p>The FIP rules ask for at least 6 m of clear height over the court. A lob that touches the ceiling or a light before it bounces loses the point (FIP 13.1(g)), so in a low hall aim deeper, not higher.</p></div>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">How it works (our own estimate, not a lab test): reach with a racket = about 1.33 x body height (a common rule of thumb for standing reach) + 0.35 m of racket above the hand + the jump you pick. The lob is hit at 0.8 m and must stay above that reach where the player stands and one step (1 m) behind. The path is a simple curve under gravity with no air drag. A real padel ball slows down in the air, so real lobs need a little more height and stay up a little longer. Net 0.88 m in the middle and 6 m minimum clear height from the FIP Rules of Padel 2026.</p></div></section>
<section style="padding-top:0" id="lb-drills"><div class="wrap"><div class="sh"><h2>Padel lob drills: five ways to practise the lob</h2><p class="muted">Start with drill 1 alone or with one feeder, then add pressure. Log each set in the <a href="#lbt">lob tracker</a> above.</p></div>
<div class="tbl"><table><thead><tr><th scope="col">Drill</th><th scope="col">Set-up</th><th scope="col">Set</th><th scope="col">What it trains</th></tr></thead><tbody>
<tr><td>1. Target zone</td><td>Put cones or towels between their service line and back glass. Lob from the baseline at the cones.</td><td>20 balls, cross-court then down the line</td><td>Depth and aim</td></tr>
<tr><td>2. Height line</td><td>Ask a partner to stand at the net with the racket up (or picture a line 4 m high). Every lob must pass above it and still land in the zone.</td><td>15 balls, then a partner steps back 1 m</td><td>Height without going long</td></tr>
<tr><td>3. Lob on the move</td><td>A feeder sends balls wide to the corners. Move, set your feet and lob cross-court.</td><td>3 sets of 8, rest 1 minute</td><td>Lobbing when rushed</td></tr>
<tr><td>4. Lob vs attack</td><td>One player at the net smashes or volleys, the other lobs only. Swap roles every 5 balls.</td><td>4 rounds each</td><td>Choosing high or fast under pressure</td></tr>
<tr><td>5. Two up, two back</td><td>One pair at the net, one at the back. The net pair feed, the back pair lob to win the net, and the point is played out.</td><td>First to 10 points, swap every 2 points</td><td>The lob in a real point</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Drill ideas checked 25 Dec 2026 against LTA Padel "Tips to play and improve padel lobs" (two up, two back, first to 10), The Padel School "Mastering the padel lob" (cones past the service line, two-on-two games with more lobs; too high can go out in wind) and PadelPoint lob exercise guides (lob on the move, a height marker to clear, lob vs attack with roles swapped every five shots). Set sizes and the height line are our own suggestions. More sessions in the <a href="{href("drills.html")}">drills planner</a>.</p></div></section>'''

# 31 Dec 2026 striking distance 3rd pass: do lobs work? pro lob data + lob scorecard (#lob-data / #lbs)
import json as _lbj
LBS = {"men": {"pass": 24.5, "reach": 69.8, "err": 5.7}, "women": {"pass": 30.5, "reach": 62.1, "err": 7.4}, "all": {"pass": 28.3, "reach": 64.6, "err": 6.7}}
def _lbs_in(id_, lab, v):
    return f'<div class="q"><h3><label for="{id_}">{lab}</label></h3><input class="search" id="{id_}" type="number" min="0" max="300" value="{v}" inputmode="numeric"></div>'
LBS_SEC = f'''<section style="padding-top:0" id="lob-data"><div class="wrap"><div class="sh"><h2>Does the lob work? What pro match data says</h2><p class="muted">Short answer: yes, but not the way most players think. In a study of the 2021 World Padel Tour Master Final, only about 1 in 4 men's lobs and 3 in 10 women's lobs got past the pair at the net, and fewer than 1 in 10 lobs was an error. The rest were reached with a smash, bandeja or volley. The lob almost never wins the point by itself: its job is to push the other pair back and win you the net.</p></div>
<div class="gen" id="lbs" data-b="{e(_lbj.dumps(LBS))}">
<div class="gen-main"><div class="card">
<p class="muted" style="margin-top:0"><b>Your lob scorecard.</b> In a match or a two-up-two-back game, count every lob you play in one of three groups. A friend can tally them, or count them in the <a href="{href("padel-match-tracker.html")}">match tracker</a> notes.</p>
<div class="grid" style="gap:12px">
{_lbs_in("lbs-p", "Got past them (they had to turn and run back)", 6)}
{_lbs_in("lbs-r", "They reached it (smash, bandeja, víbora or volley)", 12)}
{_lbs_in("lbs-e", "Errors (out, net, too short to stay in play)", 2)}
</div>
{_bq2("lbs", "t", "Compare with", [("men", "Men's pro tour"), ("women", "Women's pro tour")], "men")}
</div></div>
<aside class="gen-side"><div class="result" id="lbs-out" aria-live="polite"><h2 id="lbs-h">Your lobs vs the pros</h2><p id="lbs-pr"></p><p id="lbs-x" class="wr-src"></p></div></aside>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt" style="min-width:600px"><caption style="text-align:left;padding:10px 0;font-weight:700">How pro lobs turned out, and where they were hit from (296 lobs, WPT Master Final 2021)</caption><thead><tr><th scope="col">What we look at</th><th scope="col">Men (106 lobs)</th><th scope="col">Women (190 lobs)</th><th scope="col">All</th></tr></thead><tbody>
<tr><th scope="row">Got past the net pair</th><td>24.5%</td><td>30.5%</td><td>28.3%</td></tr>
<tr><th scope="row">Reached by the net pair</th><td>69.8%</td><td>62.1%</td><td>64.6%</td></tr>
<tr><th scope="row">Error</th><td>5.7%</td><td>7.4%</td><td>6.7%</td></tr>
<tr><th scope="row">Hit from the back third of the court</th><td>67.9%</td><td>90.5%</td><td>82.2%</td></tr>
<tr><th scope="row">Hit from the middle third</th><td>30.2%</td><td>9.5%</td><td>16.8%</td></tr>
<tr><th scope="row">Down the line</th><td>55.7%</td><td>54.2%</td><td>54.5%</td></tr>
<tr><th scope="row">Cross-court</th><td>44.3%</td><td>45.8%</td><td>45.1%</td></tr>
<tr><th scope="row">Hit with the forehand (dominant side)</th><td>58.5%</td><td>54.2%</td><td>55.6%</td></tr>
<tr><th scope="row">Played on a key point</th><td>32.1%</td><td>25.8%</td><td>27.9%</td></tr>
</tbody></table><p class="muted" style="font-size:.85rem">Source: Sánchez-Alcaraz and others (2023), Padel Scientific Journal, tables 3 and 4. For all 296 lobs: 48.5% were hit straight after the bounce, 32.3% after the back glass, 9.4% after a double wall, 5.4% after the side glass and 4.0% as a volley. Shares are rounded, so some rows do not add up to exactly 100%.</p></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>A reached lob is not a failed lob</h3><p>Even the best players see two out of three lobs taken by the net pair. What matters is how they take it: a deep lob forces a careful bandeja from near the back, not a winning smash. If your lobs get smashed away, they are too short, not too few.</p></div>
<div class="card"><h3>Lobs win the net, not the point</h3><p>In a second study of the same event (1,927 points), only 2 points ended with a lob winner, while 189 ended with a lob error. Another study of the 2018 women's finals found the lob was the shot most linked with winning the attacking position, and that the rally usually went on after it. Play the lob, then move up.</p></div>
<div class="card"><h3>Pros lob from the back, and use the line</h3><p>Most pro lobs come from deep in the court, after the bounce or off the back glass. Pros go down the line slightly more than cross-court. For club players, cross-court still gives more room for error, so make it your default and use the line when the net player is close or leaning.</p></div>
</div>
<div class="card" style="margin-top:18px"><h3>How we check these numbers</h3><p>Last checked 31 Dec 2026. Main source: Sánchez-Alcaraz, Llin, González-Moreno, Martínez-Gallego and Sánchez-Pay, "Análisis de la acción del globo en pádel masculino y femenino profesional: estudio piloto" (analysis of the lob in men's and women's professional padel: a pilot study), Padel Scientific Journal vol. 1, pp. 39-54 (2023): 296 lobs from the men's and women's finals of the World Padel Tour Master Final, Madrid 2021. It is a pilot study of two matches, so read the numbers as a guide, not a law. Second source: Sánchez-Alcaraz, Muñoz, Sánchez-Pay, Martín-Miguel, Piedra and Barriocanal, "Análisis de los golpes ganadores y errores en pádel profesional", RICCAFD 11(3), pp. 85-97 (2022): 1,927 points from 14 matches of the same event (lob: 2 winners, 189 errors). Third: Escudero-Tena, Fernández-Cortés, García-Rubio and Ibáñez, "Use and Efficacy of the Lob to Achieve the Offensive Position in Women's Professional Padel", International Journal of Environmental Research and Public Health 17(11) 4061 (2020), 2018 WPT women's finals. The scorecard verdicts are our own advice. Club matches look different from the pro tour, so compare your own numbers over time.</p></div>
</div></section>
'''
lb = f'''<header class="hero"><div class="wrap"><h1>Padel lob: how to hit a lob in padel, where to aim it and how to answer one.</h1>
<p class="lead">The lob is the shot that wins the net back, and the most common way to answer a pair at the net. Below: which lob to play, a lob tracker to log where your lobs land in practice, the two lob types, the technique, the lob rules with FIP rule numbers, and what to do when the lob comes at you.</p>
{quick("A padel lob is a high, soft shot over the opponents at the net, hit from low to high with an open racket face so it bounces past their service line and dies before their back glass. To pass a club net player at 2 to 3 m it needs to peak at about 3.5 to 4.5 m (our calculator below). Play a high lob to defend and buy time, or a lower, faster lob over a player who is too close to the net to attack, and aim it cross-court for the most room. In pro padel only about 1 in 4 lobs gets past the net pair, and lobs almost never win the point directly: use the lob to win the net, then move up.", "2026-12-31")}
<p class="muted" style="margin-top:12px">Jump to: <a href="#lbp">lob picker</a> · <a href="#lbt">lob tracker</a> · <a href="#types">types of lob</a> · <a href="#height">how high?</a> · <a href="#lb-drills">lob drills</a> · <a href="#how">how to hit it</a> · <a href="#rules">lob rules</a> · <a href="#lbd">facing a lob</a> · <a href="#lob-data">does the lob work?</a></p></div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="lbp">
<div class="card"><h2 style="font-size:1.3rem;margin-bottom:4px">Which lob should I play?</h2><p class="muted" style="margin-top:0">Three quick questions about the ball you are hitting.</p>
{_bq2("lbp", "opp", "Where are your opponents?", [("net", "Both at the net"), ("mid", "One at the net, one back"), ("back", "Both at the back")], "net")}
{_bq2("lbp", "bal", "How is your balance?", [("set", "Set, with time"), ("rush", "Rushed or stretched"), ("glass", "Playing it off the back glass")], "set")}
{_bq2("lbp", "opp2", "How tall and fast are they at the net?", [("tall", "Tall or quick smashers"), ("avg", "Average"), ("short", "Shorter or slow to move back")], "avg")}</div>
<aside class="result" id="lbp-out" aria-live="polite"><h2 id="lbp-h"></h2><p id="lbp-p"></p><p id="lbp-t" class="wr-src"></p></aside>
</div></section>
<section style="padding-top:0" id="lbt"><div class="wrap"><div class="sh"><h2>Lob tracker: where do your lobs land?</h2><p class="muted">In practice, tap where each lob bounced on their half, or use the buttons when it never bounced in. The tracker shows how many of your lobs were deep enough, how many were short and how many went cross-court. It is saved on this device only.</p></div>
<div class="grid" style="align-items:start;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
<div class="card"><div class="seg" id="lbt-side" role="group" aria-label="Which side do you hit from?" style="background:var(--deep);flex-wrap:wrap"><button type="button" data-v="L" aria-pressed="true">I play on the left</button><button type="button" data-v="R" aria-pressed="false">I play on the right</button></div>
<svg id="lbt-svg" viewBox="0 0 240 262" role="img" aria-labelledby="lbt-cap" style="width:100%;max-width:340px;display:block;margin:14px auto 0;cursor:crosshair;touch-action:manipulation">
<rect x="20" y="20" width="200" height="200" fill="#1e46c8" rx="2"/>
<rect x="20" y="20" width="200" height="61" fill="rgba(232,248,74,.18)"/>
<rect x="20" y="20" width="200" height="200" fill="none" stroke="#7a8ba8" stroke-width="4"/>
<g stroke="#fff" stroke-width="1.5" fill="none"><line x1="20" y1="81" x2="220" y2="81"/><line x1="120" y1="81" x2="120" y2="220"/></g>
<line x1="12" y1="220" x2="228" y2="220" stroke="#e4eef6" stroke-width="3"/>
<text x="20" y="12" font-size="9" fill="#4d5d80">Their back glass</text>
<text x="120" y="54" text-anchor="middle" font-size="9" fill="#e8f84a">good depth: past the service line</text>
<text x="120" y="96" text-anchor="middle" font-size="8" fill="#e4eef6">their service line (6.95 m from the net)</text>
<text x="120" y="160" text-anchor="middle" font-size="9" fill="#e4eef6" opacity=".8">short: they can smash</text>
<text x="120" y="234" text-anchor="middle" font-size="9" fill="#4d5d80">net</text>
<text x="120" y="252" text-anchor="middle" font-size="9" fill="#4d5d80">You lob from this side</text>
<g id="lbt-dots"></g></svg>
<p id="lbt-cap" class="muted" style="font-size:.85rem;text-align:center;margin:6px 0 0">Top view of their 10 x 10 m half, to scale. Tap where the lob bounced.</p>
<div class="seg" role="group" aria-label="Lobs that did not bounce in" style="background:var(--deep);flex-wrap:wrap;margin-top:12px"><button type="button" id="lbt-long">Out: hit glass or fence first</button><button type="button" id="lbt-cut">Cut off: smashed or volleyed</button></div>
<div class="seg" role="group" aria-label="Tracker controls" style="background:var(--deep);flex-wrap:wrap;margin-top:8px"><button type="button" id="lbt-undo">Undo last</button><button type="button" id="lbt-reset">Start again</button></div></div>
<aside class="result" id="lbt-out" aria-live="polite" style="margin:0"><h2 id="lbt-h">Log your first lob</h2><div class="tbl"><table><tbody id="lbt-rows"></tbody></table></div><p id="lbt-tip" class="wr-src" style="margin-top:10px"></p></aside>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">How to use it: play "two up, two back" or have a partner feed you 20 balls, and log every lob. A good club target is most lobs past the service line and very few cut off. The service line is 6.95 m from the net (FIP court rules). The zones are a coaching guide, not a rule: a ball is only out if it hits their glass or fence before it bounces.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Where should a padel lob land?</h2><p class="muted">The target zone, as LTA Padel coaches it.</p></div>
<div class="grid">
<div class="card"><h3>Past the service line</h3><p>The ball should bounce between the service line and the back glass. That pushes the net pair all the way back and makes a strong smash hard.</p></div>
<div class="card"><h3>Before the back glass</h3><p>If it hits the back glass without bouncing, it is out. Land it short of the glass and let it come off the wall slowly.</p></div>
<div class="card"><h3>High enough</h3><p>A high lob clears the players' reach and loses speed off the glass, so it stays close to the wall and is hard to play.</p></div>
<div class="card"><h3>Cross-court first</h3><p>The diagonal is the longest line on the court, so a cross-court lob has more room to land in. See the court sizes in <a href="{href("court-dimensions.html")}">court dimensions</a>.</p></div>
</div></div></section>
<section style="padding-top:0" id="types"><div class="wrap"><div class="sh"><h2>Types of lob in padel: high lob vs fast lob</h2><p class="muted">Coaches split the lob into two main types. Pick by your balance and by how close the net player stands.</p></div>
<div class="tbl"><table><caption class="muted" style="text-align:left;padding-bottom:6px">Padel lob types compared</caption><thead><tr><th scope="col">Lob</th><th scope="col">Also called</th><th scope="col">When to play it</th><th scope="col">Height and target</th><th scope="col">Risk</th></tr></thead><tbody>
<tr><td>High lob</td><td>Defensive lob</td><td>You are rushed, stretched or under pressure, or the net pair are tall and quick</td><td>Very high, deep, cross-court; bounce past the service line</td><td>Too high outdoors in wind and it can float out; too short and it is smashed</td></tr>
<tr><td>Fast lob</td><td>Attacking lob</td><td>You are set and an opponent stands close to the net with space behind them</td><td>Lower and quicker, just over their reach; follow it to the net</td><td>Too low and they volley or smash it</td></tr>
<tr><td>Lob return of serve</td><td>Lob return</td><td>High after a serve down the middle (the T); fast and attacking off an easy serve that does not reach the side glass</td><td>Over the server's partner at the net, cross-court</td><td>A short return gives the server's pair an easy overhead</td></tr>
<tr><td>Lob off the back glass</td><td>Lob after the glass</td><td>The ball has come off your back glass and the other pair are at the net</td><td>Let it drop, stay low and lift it high and deep</td><td>Rushing it before it drops makes it hard to control</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Not sure which one? The <a href="#lbp">lob picker</a> above decides from your balance and their position. How to return serve with a lob, step by step: <a href="{href("padel-return-of-serve.html")}">padel return of serve</a>. Lobs that come off the glass: <a href="{href("padel-back-glass.html")}">playing off the back glass</a>.</p></div></section>
{lb_height}
{AD.format("lb-mid")}
<section id="how"><div class="wrap"><div class="sh"><h2>How do you hit a lob in padel?</h2><p class="muted">Four steps. Use a continental grip, as in our <a href="{href("padel-grip.html")}">grip guide</a>.</p></div>
<div class="grid">{lb_step_html}</div>
<p class="muted" style="margin-top:12px">Practise it: balance the ball on your racket, drop it and tap it up, then tap it up in rallies with a partner before you try full lobs. Then play "two up, two back": one pair at the net, one at the back, first to 10 points, swap every two points. More ideas in the <a href="{href("drills.html")}">drills planner</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Common lob mistakes</h2></div><div class="grid">{lb_err_html}</div></div></section>
<section style="padding-top:0" id="rules"><div class="wrap"><div class="sh"><h2>Padel lob rules: what is allowed?</h2><p class="muted">The calls that come up most on a lob, from the FIP Rules of Padel (in force 1 Jan 2026).</p></div>
<div class="tbl"><table><thead><tr><th scope="col">What happens on your lob</th><th scope="col">Call</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>It bounces on their side, then hits their back glass or fence</td><td>In play: they may return it off the wall before it bounces again</td><td>12.3, 14.1(c)</td></tr>
<tr><td>It hits their back glass or fence before bouncing on their ground</td><td>Out: you lose the point</td><td>13.1(g)</td></tr>
<tr><td>It bounces on their side and goes out over the back wall</td><td>Your point on every court, even with out-of-court play</td><td>13.1(e)</td></tr>
<tr><td>It bounces and leaves over the side wall or through a door</td><td>Your point, unless out-of-court play is on and they reach it before its 2nd bounce outside</td><td>13.1(d), 13.1(e), 16</td></tr>
<tr><td>Indoors, it touches the ceiling or a light before bouncing on their side</td><td>You lose the point</td><td>13.1(g)</td></tr>
<tr><td>It bounces on their side first, then touches the ceiling or a light</td><td>Good shot: your point unless they return it</td><td>14.1(d)</td></tr>
<tr><td>It clips the net in the rally and drops over</td><td>In play</td><td>14.1(e)</td></tr>
<tr><td>You play it off your own back glass, and it goes over the net</td><td>Good shot</td><td>14.1(b)</td></tr>
<tr><td>It touches your own metal fence on the way</td><td>You lose the point</td><td>13.1(l)</td></tr>
<tr><td>It bounces, then sticks in their fence or lands on top of the wall</td><td>Your point</td><td>15.1</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Every wall call in one place: <a href="{href("wall-rules.html")}">padel wall rules</a>. Ball leaving the court: <a href="{href("out-of-court-play.html")}">out-of-court play</a>. All the rules: <a href="{href("rules.html")}">padel rules</a>.</p></div></section>
<section><div class="wrap quiz" id="lbd">
<div class="card"><h2 style="font-size:1.3rem;margin-bottom:4px">Facing a lob: which shot do I play?</h2><p class="muted" style="margin-top:0">Turn sideways as soon as you see your opponent get under the ball, then pick your shot.</p>
{_bq2("lbd", "dep", "How deep is the lob?", [("short", "Short, near the service line"), ("mid", "Middle"), ("deep", "Deep, over my head")], "mid")}
{_bq2("lbd", "side", "Which side is it on? (right-hander)", [("fh", "Forehand side"), ("bh", "Backhand side")], "fh")}</div>
<aside class="result" id="lbd-out" aria-live="polite"><h2 id="lbd-h"></h2><p id="lbd-p"></p><p id="lbd-t" class="wr-src"></p></aside>
</div></section>
{LBS_SEC}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How to beat a pair that lobs a lot</h2></div><div class="grid">
<div class="card"><h3>Read it early</h3><p>When an opponent gets low with an open face, a lob is coming. Turn sideways and take your first step back before they hit, not after.</p></div>
<div class="card"><h3>Do not crowd the net</h3><p>Standing too close makes every lob a winner. Stay about 2 to 2.5 metres from the net, as in <a href="{href("positioning.html")}">where to stand</a>.</p></div>
<div class="card"><h3>Keep the net with a bandeja</h3><p>On middle lobs, play a controlled <a href="{href("bandeja-vs-vibora.html")}">bandeja</a> deep to the corner and move forward again, instead of a risky smash.</p></div>
<div class="card"><h3>Swap and cover</h3><p>If a lob goes over your partner, cross behind them and take it, and they move across. Call "switch" early: see <a href="{href("padel-communication.html")}">partner calls</a>.</p></div>
<div class="card"><h3>Let the deep ones go</h3><p>A deep lob that will hit the back glass is often easier after the glass. Run back, let it come off the wall and lob back yourself to win the net again.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>When should you lob in padel?</h2></div><div class="grid">
<div class="card"><h3>When both opponents are at the net</h3><p>The lob is the main way to move them back so your pair can take the net. Learn the rest of the plan in <a href="{href("padel-tactics.html")}">padel tactics</a>. When to lob and when to block: <a href="{href("padel-defence.html")}">defence picker</a>.</p></div>
<div class="card"><h3>When you need time</h3><p>A high defensive lob buys time to get back into position after a hard ball. See <a href="{href("positioning.html")}">where to stand</a>.</p></div>
<div class="card"><h3>Against tired or slow players</h3><p>Lobs make the net pair turn and run back again and again. Over a match, that tires them out.</p></div>
<div class="card"><h3>Not when they are both back</h3><p>If both opponents are already at the back, a lob just gives them the net. Play a low ball or a <a href="{href("padel-chiquita.html")}">chiquita</a> at their feet instead. See <a href="{href("shots.html")}">padel shots</a>.</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 27 Nov 2026: LTA Padel "Tips to play and improve padel lobs" (technique, target past the service line and before the back glass, height, cross-court margin, the two up two back drill); The Padel School "The Padel Lob" (low preparation, high finish, errors: off balance and lifting the body) and "How to deal with lobs" (recognise early, turn sideways, shot by depth and side). Checked 10 Dec 2026 for the types table, tracker and rules: The Padel School "Two types of padel lobs" (high defensive lob vs fast attacking lob), "When to use the lob return" (high lob after a serve to the T, attacking lob off an easy serve that misses the side glass) and "Mastering the padel lob" (too low is smashed, too high can go out in wind; target cones past the service line); HEAD "Beginner's guide to padel shots" (lob return on an easy ball; a short lob gives a smash); FIP Rules of Padel 2026 (service line 6.95 m from the net; rules table). Advice in our own words; the picker and tracker are our own tools.</p></div></section>'''
lb_faq = [
    ("How do you hit a good lob in padel?", "Get low, open the racket face and swing from low to high, pushing up with your legs and finishing with the racket above your head. Aim past the service line and before the back glass."),
    ("Where should a padel lob land?", "Between the service line and the back glass on your opponents' side. Cross-court gives you the most room."),
    ("Is the lob an attacking or defensive shot?", "Both. A high, safe lob defends and buys time. A lower, faster lob over a net player who is too close can win the point or the net."),
    ("Should I lob cross-court or down the line?", "Mostly cross-court, because the diagonal is longer and gives more margin. Down the line works as a surprise."),
    ("What do you do against a lob in padel?", "Turn sideways early and move back. Short lobs can be smashed or hit with a víbora; middle lobs suit a bandeja or víbora; deep lobs are often best let past onto the back glass and played from there."),
    ("How do you play against a team that lobs a lot?", "Turn and step back early, do not stand too close to the net, keep the net with controlled bandejas, swap sides with your partner when a lob goes over them, and let very deep lobs come off the back glass."),
    ("Why do my lobs go out?", "Usually you lift your whole body, swing too hard, or hit while off balance. Stay low, use your legs, slow the swing and aim higher rather than longer."),
]
lb_faq += [
    ("How high should a padel lob be?", "High enough to pass over the net player's racket, even after they take a step back. For a club player of about 1.80 m standing 2.5 m from the net, our calculator puts the lowest safe lob at about 4 m at its peak, landing past their service line. A defensive lob is usually higher to buy time."),
    ("How long is a padel lob in the air?", "About 1.6 to 1.8 seconds for a low, fast lob and longer for a high defensive lob, by our simple estimate without air drag. A real padel ball slows down in the air, so real lobs stay up a little longer."),
    ("Can a lob be too high in padel?", "Yes. Outdoors, a very high lob drifts in the wind and can land out. Indoors, a lob that touches the ceiling or a light before it bounces on their side loses the point (FIP 13.1(g)); the rules ask for at least 6 m of clear height over the court."),
    ("What is the best drill to practise the lob in padel?", "Start with target practice: cones between their service line and back glass, 20 lobs cross-court. Then play two up, two back: one pair at the net, one at the back lobbing to win the net, first to 10 points and swap every two points."),
    ("What are the two types of lob in padel?", "The high (defensive) lob and the fast (attacking) lob. The high lob goes very high and deep to buy time when you are under pressure. The fast lob is lower and quicker, played over a net player who stands too close, so your pair can take the net."),
    ("Is it a point if a lob bounces and goes over the back wall?", "Yes. If your lob bounces on their side and then leaves the court over the back wall, you win the point on every court, even where out-of-court play is allowed (FIP rule 13.1(e))."),
    ("Can a lob hit the ceiling in padel?", "Not before it bounces. A lob that touches the ceiling, a light or anything above the court before bouncing on the other side loses the point. If it bounces on their side first and then touches the ceiling, it is a good shot."),
    ("When should you lob the return of serve?", "Lob high when the serve comes down the middle, because a fast return gives the server's pair an easy angle. Play a faster, attacking lob off an easy serve that does not reach the side glass, and follow it to the net with your partner."),
    ("Do lobs win points in padel?", "Very rarely by themselves. In a study of 1,927 points from the 2021 World Padel Tour Master Final, only 2 points ended with a lob winner and 189 with a lob error. The lob's value comes after it: it pushes the net pair back so your pair can take the net and win the point from there."),
    ("How often does a lob get past the net players in pro padel?", "About 28% of the time. In 296 lobs from the 2021 Master Final, 24.5% of men's and 30.5% of women's lobs got past the pair at the net, about two in three were reached and played back, and 6.7% were errors."),
    ("Do pro padel players lob a lot?", "Yes. Studies of World Padel Tour finals found the lob was the most used shot to take the net back, and in the 2018 women's finals it was the shot most linked with winning the attacking position. Most pro lobs are hit from the back of the court, after the bounce or off the back glass."),
    ("Do pros lob cross-court or down the line?", "Both, with the line slightly ahead: 54.5% down the line and 45.1% cross-court in 296 lobs from the 2021 Master Final. Club players get more margin cross-court, so use it as the default and keep the line for when the net player stands close."),
]
page("padel-lob.html", "Padel Lob: How to Hit a Lob in Padel (Types, Rules, Tracker)",
     "Padel lob explained: how to hit a lob in padel, where it should land, high vs fast lob, the lob rules (FIP 2026) and a free tracker for your practice.",
     lb, lb_faq, "Padel lob")

# ---------- 2. PADEL OVERGRIP: WHEN TO CHANGE IT (CALCULATOR) ----------
og_signs = [
    ("Slippery when dry", "The surface feels smooth or shiny even with dry hands."),
    ("Hand slides on volleys", "The racket turns or slips in your hand on hard balls."),
    ("Stays damp", "It is still wet between points or the next day."),
    ("Torn or loose", "Gaps, tears, or the top edge coming off the tape."),
    ("Dark, stained or smelly", "Sweat stains and smell come from dirt and bacteria."),
    ("Thinner than before", "It feels flat and hard, with less cushion."),
]
og_sign_html = '<ul class="check og-signs">' + "".join(f'<li><label><input type="checkbox" data-ogs="1"><span><b>{e(a)}.</b> {e(b)}</span></label></li>' for a, b in og_signs) + "</ul>"
og = f'''<header class="hero"><div class="wrap"><h1>How often should you change your padel overgrip?</h1>
<p class="lead">A fresh overgrip stops the racket turning in your hand and costs less than a can of balls. Use the calculator to see how often to change yours, how many you need a year and what it costs, then check the signs that it is worn out.</p>
{quick("Change your padel overgrip about every 8 to 12 hours of play, which is roughly once a week if you play 2 or 3 times a week. Change it sooner if it feels slippery when dry, stays damp or tears. Heavy sweat, heat and humidity can halve its life, and competitive players often fit a new one every 2 or 3 matches or before each match. Even if you play rarely, change it at least every two months.", "2026-11-27")}</div></header>
<section style="padding-top:10px"><div class="wrap gen" id="ogc">
<div class="gen-main"><div class="card">
<h2 style="font-size:1.6rem">Overgrip change calculator</h2>
<p class="muted" style="margin-top:0">An estimate from shop and maker guidance. Your hands decide in the end: use the checklist below too.</p>
<div class="gen-nums"><div class="q"><h3><label for="og-n">Sessions per week</label></h3><input class="search" id="og-n" type="number" min="0.25" max="14" step="0.5" value="2" inputmode="decimal"></div>
<div class="q"><h3><label for="og-len">Session length</label></h3><select class="search" id="og-len"><option value="1">60 min</option><option value="1.5" selected>90 min</option><option value="2">120 min</option></select></div></div>
{_bq2("og", "sweat", "How much do your hands sweat?", [("1.2", "Hardly"), ("1", "Normal"), ("0.6", "A lot")], "1")}
{_bq2("og", "clim", "Where do you play?", [("1", "Indoors or cool"), ("0.8", "Outdoors, warm"), ("0.5", "Hot and humid")], "1")}
{_bq2("og", "lvl", "How do you play?", [("1", "Social"), ("0.6", "Competitive"), ("0.3", "Matches I really care about")], "1")}
<div class="gen-nums"><div class="q"><h3><label for="og-p">Price per overgrip</label></h3><input class="search" id="og-p" type="number" min="0" step="0.1" value="2.5" inputmode="decimal"></div>
<div class="q"><h3><label for="og-cur">Currency</label></h3><select class="search" id="og-cur"><option value="£">£</option><option value="€">€</option><option value="$">$</option><option value="AED ">AED</option></select></div></div>
</div></div>
<aside class="gen-side"><div class="lb" aria-live="polite"><h2>Your result</h2><p id="og-h" style="font-size:1.5rem;font-weight:700;color:var(--ball);margin:0 0 8px"></p><p id="og-p2" style="margin:0 0 10px"></p><p id="og-y" style="margin:0 0 10px"></p><p id="og-tip" class="wr-src" style="margin:0"></p></div></aside>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Is my overgrip worn out?</h2><p class="muted">Tick what you notice. One tick: change it soon. Two or more: change it today.</p></div>
<div class="card" id="ogs">{og_sign_html}<p id="ogs-out" style="margin:14px 0 0;font-weight:700"></p></div></div></section>
{AD.format("og-mid")}
<section><div class="wrap"><div class="sh"><h2>Overgrip vs replacement grip</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col"></th><th scope="col">Overgrip</th><th scope="col">Replacement (base) grip</th></tr></thead><tbody>
<tr><td>What it is</td><td>A thin wrap that goes on top of the grip</td><td>The thicker, cushioned grip under it, fixed to the handle</td></tr>
<tr><td>Job</td><td>Tack, sweat and a little thickness</td><td>Shape, cushion and handle size</td></tr>
<tr><td>Change it</td><td>Every 8 to 12 hours of play, or sooner</td><td>Every 2 to 3 months if you play several times a week; about once a season if you play now and then</td></tr>
<tr><td>Weight added</td><td>About 8 g each</td><td>Already counted in the racket's weight</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Want a thicker handle? One overgrip builds it a little; two make it clearly thicker. Overlapping more as you wrap also adds thickness. An overgrip adds weight at the handle, so the racket feels a little more head-light: see <a href="{href("racket-balance.html")}">racket weight and balance</a>. How to fit one, step by step: <a href="{href("padel-grip.html")}">how to hold a padel racket</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Tacky or dry overgrip?</h2></div><div class="grid">
<div class="card"><h3>Tacky</h3><p>Sticky to the touch. Suits most players and dry or cool conditions, and lasts well when your hands stay dry.</p></div>
<div class="card"><h3>Dry (absorbent)</h3><p>Soaks up sweat. Suits players with very sweaty hands and hot, humid courts, but expect to change it more often.</p></div>
<div class="card"><h3>Thin or thick</h3><p>Thinner keeps more feel of the ball. Thicker adds cushion against vibration and builds up the handle.</p></div>
<div class="card"><h3>Make it last</h3><p>Dry your hands with a towel or wristband between points, air your bag after play and don't leave the racket in a damp place. See <a href="{href("racket-care.html")}">racket care</a>.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Stock up on overgrips</h3><p>If you change one every week, a multi-pack costs less per grip than buying singles. Pick tacky for normal hands, absorbent if you sweat a lot.</p><ul class="aff-links"><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Padel overgrips</a></li><li><a href="{go("padel-balls")}" {AFF_ATTR}>Padel balls</a></li><li><a href="{go("padel-rackets")}" {AFF_ATTR}>Rackets</a></li></ul>{AFF_NOTE}</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 27 Nov 2026: Padel USA "How often should you change your padel overgrip?" (26 Oct 2026: every 8 to 12 hours, about weekly at 2-3 sessions a week, heat and humidity can halve its life, signs it is finished, one vs two overgrips); Tienda Padel Point "Change grip and overgrip: optimal frequency" (recreational every 4-6 matches, competitive every 2-3, base grip every 2-3 months or once a season, signs and care); HEAD "How to place an overgrip on a padel racquet" (depends on play, sweat and type; at least every two months; advanced players before every match); Zona de Padel (overgrip about 8 g). The calculator is our own estimate built on these ranges, not a maker's formula.</p></div></section>'''
og_faq = [
    ("How often should I change my padel overgrip?", "About every 8 to 12 hours of play, roughly once a week if you play 2 or 3 times a week. Sooner if it is slippery, damp or torn, and at least every two months even if you hardly play."),
    ("How do I know my overgrip needs changing?", "It feels smooth or slippery when your hands are dry, the racket turns in your hand, it stays damp, it is torn or coming loose, or it is dark and smells."),
    ("How often do pro padel players change their overgrip?", "Many fit a new one before every match, and on hot days some change it during the match."),
    ("Should I put an overgrip on a new padel racket?", "Yes, most players do. The base grip lasts longer under an overgrip, and you can pick the tack and thickness you like."),
    ("Can I put two overgrips on a padel racket?", "Yes. Two make the handle clearly thicker. Each adds about 8 g at the handle."),
    ("How often should I change the base grip?", "About every 2 to 3 months if you play several times a week, or once a season if you play now and then, or when it goes flat or hard."),
]
page("padel-overgrip.html", "How Often to Change a Padel Overgrip: Calculator + Signs",
     "How often to change a padel overgrip (about every 8 to 12 hours of play): a free calculator for your sessions, sweat and climate, plus worn-out signs.",
     og, og_faq, "Padel overgrip")

DEMAND_PAGES += ["padel-lob.html", "padel-overgrip.html"]
exec((ROOT / "demand6.py").read_text())
