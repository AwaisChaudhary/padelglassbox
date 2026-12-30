# ---------------- SKILLS: how to serve + serve tracker, padel tactics trainer, improvement guide hub (26 Nov 2026, DEMAND P3, I5, I6) ----------------
# Executed from build.py after improve.py (shares page(), quick(), href(), e(), AD, go(), AFF_ATTR, AFF_NOTE, json).
# Sources: LTA Padel "How to serve in padel: expert tips"; Padel Browser "How to serve in padel"; The Padel School "How to win a padel point";
# HEAD "Padel tactics to improve your game"; FIP rules as already used on /serve-rules. Coaching advice is general, in our own words.

# ---------- court drawing (top view, 10 x 20 m, 10 px per m, our side at the bottom) ----------
def court_svg(us=(), them=(), ball=None, arrow=None, label=""):
    P = 8
    X = lambda x: P + x * 10
    Y = lambda y: P + y * 10
    s = [f'<svg class="tc-svg" viewBox="0 0 116 216" role="img" aria-label="{e(label)}">',
         f'<rect x="{X(0)}" y="{Y(0)}" width="100" height="200" rx="2" fill="#1f5fd1" stroke="#cfe0ff" stroke-width="1.6"/>',
         f'<line x1="{X(0)}" y1="{Y(10)}" x2="{X(10)}" y2="{Y(10)}" stroke="#fff" stroke-width="2.4"/>',
         f'<line x1="{X(0)}" y1="{Y(3.05)}" x2="{X(10)}" y2="{Y(3.05)}" stroke="#fff" stroke-width=".9"/>',
         f'<line x1="{X(0)}" y1="{Y(16.95)}" x2="{X(10)}" y2="{Y(16.95)}" stroke="#fff" stroke-width=".9"/>',
         f'<line x1="{X(5)}" y1="{Y(3.05)}" x2="{X(5)}" y2="{Y(16.95)}" stroke="#fff" stroke-width=".9"/>']
    if arrow:
        (x1, y1), (x2, y2) = arrow
        s.append(f'<line x1="{X(x1)}" y1="{Y(y1)}" x2="{X(x2)}" y2="{Y(y2)}" stroke="#e8f84a" stroke-width="1.6" stroke-dasharray="4 3"/>')
    for x, y in them:
        s.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="5.5" fill="#ff9b78" stroke="#0b1530" stroke-width="1.2"/>')
    for i, (x, y) in enumerate(us):
        s.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="5.5" fill="#fff" stroke="#0b1530" stroke-width="1.2"/><text x="{X(x)}" y="{Y(y) + 2.6}" text-anchor="middle" font-size="7" font-weight="700" fill="#0b1530">{"Y" if i == 0 else "P"}</text>')
    if ball:
        s.append(f'<circle cx="{X(ball[0])}" cy="{Y(ball[1])}" r="2.6" fill="#e8f84a" stroke="#0b1530" stroke-width=".8"/>')
    s.append("</svg>")
    return "".join(s)

# ---------- 1. HOW TO SERVE + SERVE PRACTICE TRACKER ----------
SV_TARGETS = [("wide", "Wide (side glass)"), ("body", "At the body"), ("t", "Down the T (centre)")]
SV_RESULTS = [("hit", "Hit the target", "in"), ("in", "In the box, missed target", "in"), ("net", "Fault: into the net", "f"),
              ("long", "Fault: long (past service line)", "f"), ("wide", "Fault: wide or wrong box", "f"), ("mesh", "Fault: hit the fence", "f"), ("foot", "Fault: foot or height", "f")]
SV_TIPS = {
    "net": "Most of your faults go into the net. Let the ball drop to about knee height, keep contact just below the waist, and swing low to high so the ball clears the net by about half a metre.",
    "long": "Most faults are long. Slow down to about two thirds of your full pace and add a little slice. Placement beats power on the padel serve.",
    "wide": "Most faults are wide or in the wrong box. Turn your front shoulder to the target box before you drop the ball, and drop it in the same place each time, just in front of your front foot.",
    "mesh": "Your serves bounce in and then hit the metal fence. That is a fault. Aim a little further from the side, so the ball reaches the glass, not the mesh.",
    "foot": "Foot or height faults. Stand clearly behind the service line, keep at least one foot on the ground, and hit at or below the waist. Check the details on the serve rules page.",
}
sv_tgt = "".join(f'<button type="button" class="opt" data-v="{k}" aria-pressed="{"true" if i == 0 else "false"}">{e(t)}</button>' for i, (k, t) in enumerate(SV_TARGETS))
sv_res = "".join(f'<button type="button" class="btn sm{" lime" if k == "hit" else (" ghost" if c == "f" else "")}" data-r="{k}">{e(t)}</button>' for k, t, c in SV_RESULTS)
sv_js = {"t": dict(SV_TARGETS), "r": {k: [t, c] for k, t, c in SV_RESULTS}, "tip": SV_TIPS}

def box_svg():
    # our service box seen from the server's side (opponents' right-hand box): 5 m wide x 6.95 m deep
    return ('<svg class="sv-box" viewBox="0 0 240 200" role="img" aria-label="Diagram of the three padel serve targets in the service box: wide near the side glass, at the body, and down the T near the centre line">'
            '<rect x="20" y="20" width="200" height="139" fill="#1f5fd1" stroke="#cfe0ff" stroke-width="2"/>'
            '<line x1="220" y1="20" x2="220" y2="159" stroke="#fff" stroke-width="2"/><text x="120" y="14" text-anchor="middle" font-size="11" fill="currentColor">Service line (far end of the box)</text>'
            '<text x="120" y="176" text-anchor="middle" font-size="11" fill="currentColor">Net</text><line x1="10" y1="160" x2="230" y2="160" stroke="currentColor" stroke-width="3"/>'
            '<text x="14" y="95" font-size="10" fill="currentColor" transform="rotate(-90 14 95)" text-anchor="middle">Side glass</text>'
            '<text x="232" y="95" font-size="10" fill="currentColor" transform="rotate(90 232 95)" text-anchor="middle">Centre line</text>'
            '<rect x="24" y="24" width="52" height="46" rx="6" fill="#e8f84a" opacity=".85"/><text x="50" y="51" text-anchor="middle" font-size="11" font-weight="700" fill="#0b1530">Wide</text>'
            '<rect x="94" y="24" width="52" height="46" rx="6" fill="#ff9b78" opacity=".85"/><text x="120" y="51" text-anchor="middle" font-size="11" font-weight="700" fill="#0b1530">Body</text>'
            '<rect x="164" y="24" width="52" height="46" rx="6" fill="#fff" opacity=".9"/><text x="190" y="51" text-anchor="middle" font-size="11" font-weight="700" fill="#0b1530">T</text>'
            '<text x="120" y="110" text-anchor="middle" font-size="10" fill="#cfe0ff">Aim for the back third of the box</text></svg>')

def _svq(name, title, opts, on):
    b = "".join(f'<button type="button" class="opt" data-v="{val}" aria-pressed="{"true" if val == on else "false"}">{e(lab)}</button>' for val, lab in opts)
    return f'<div class="q"><h3>{e(title)}</h3><div class="opts" data-svp="{name}" role="group" aria-label="{e(title)}">{b}</div></div>'

sv = f'''<header class="hero"><div class="wrap"><h1>Padel serve: how to serve in padel, where to aim, who serves and the rules.</h1>
<p class="lead">Everything about the padel serve in one place: a 6-step technique, a serve picker that tells you where to aim, a "who serves now?" finder, the FIP rules for 2026 in plain English, and a tracker to measure your serve percentage.</p>
<p class="muted" style="margin:10px 0 0"><a href="#sv">Serve tracker</a> · <a href="#svp">Serve picker</a> · <a href="#sv-spin">Slice, side-spin, topspin</a> · <a href="#sv-form">Where your partner stands</a> · <a href="#sv-df">Double faults: big or safe first serve?</a> · <a href="#sso">Who serves now?</a> · <a href="#sv-wrong">Served out of turn?</a> · <a href="#sv-rules">Serve rules</a> · <a href="#sv-tennis">Padel vs tennis serve</a></p>
{quick("The padel serve is an underarm shot: you bounce the ball behind the service line and hit it at or below waist height, diagonally into the opponent's service box. You get two attempts, and placement matters more than power. To serve well, stand sideways with a continental grip, drop the ball just in front of your front foot, swing short and low to high, aim deep (wide into the side glass, at the body or down the T), then move up to the net. Most club players use a slice (backspin) first serve, because it stays low after the bounce. One player serves the whole game, starting from the right and switching sides every point, and the four players take turns game by game in an order fixed for the set. Two faults in a row (a double fault) lose the point: with 80% of first serves and 90% of second serves in, that is 2 double faults per 100 serve points. Your partner usually waits at the net in the other half (conventional formation); in the Australian formation they stand on your side and you run across after the serve, and pro pairs use each on about half of their serve points.", "2026-12-30")}
<p class="muted" style="margin-top:8px;font-size:.9rem">Last updated 30 Dec 2026. Rules checked against the FIP Rules of Padel in force from 1 Jan 2026. Technique is general coaching advice in our own words.</p>
</div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="sv">
<div class="card">
<h2 style="font-size:1.3rem;margin-bottom:4px">Serve practice tracker</h2>
<p class="muted" style="margin-top:0">Pick a target, serve, then tap what happened. Do 10 serves per target.</p>
<div class="q"><h3>Target</h3><div class="opts" id="sv-tgt" role="group" aria-label="Serve target">{sv_tgt}</div></div>
<div class="q"><h3>What happened?</h3><div class="btns sv-res" id="sv-res" style="margin:0">{sv_res}</div></div>
<div class="btns" style="margin:6px 0 0"><button class="btn ghost sm" type="button" id="sv-undo">Undo last</button><button class="btn lime sm" type="button" id="sv-save">Finish and save session</button><button class="btn ghost sm" type="button" id="sv-reset">Clear this session</button></div>
<p class="muted" style="margin:12px 0 0;font-size:.92rem">Saved on this device only. Put a towel or a cone in each target zone if you can.</p>
</div>
<aside class="result" id="sv-out" aria-live="polite"><h2>This session</h2><p id="sv-sum"></p><div id="sv-bars"></div><p id="sv-tip"></p><p class="wr-src">Next: <a href="{href("serve-rules.html")}" style="color:#e8f84a">Serve rules checker</a> · <a href="{href("drills.html")}" style="color:#e8f84a">Drills planner</a> · <a href="{href("padel-tactics.html")}" style="color:#e8f84a">Tactics trainer</a></p>
<div class="btns" style="margin:10px 0 0"><button class="btn sm" type="button" id="sv-copy">Copy summary</button></div></aside>
</div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:860px"><div class="card"><h2 style="font-size:1.3rem;margin-top:0">My serve sessions</h2><div id="sv-hist"></div><p class="muted" id="sv-hempty">No saved sessions yet.</p></div></div></section>
<script>window.SERVE={json.dumps(sv_js, ensure_ascii=False)};</script>
{AD.format("sv-mid")}
<section><div class="wrap"><div class="sh"><h2>How do you serve in padel, step by step?</h2></div><div class="grid">
<div class="card"><h3>1. Stand sideways</h3><p>Stand behind the service line, on the right half for the first point of each game. Turn your front shoulder toward the box you are serving into. Feet about shoulder-width apart, knees soft.</p></div>
<div class="card"><h3>2. Use a continental grip</h3><p>Hold the racket like a hammer, the same grip as for volleys. See <a href="{href("padel-grip.html")}">how to hold a padel racket</a>.</p></div>
<div class="card"><h3>3. Drop, don't toss</h3><p>Drop the ball beside your body, just in front of your front foot. Let it bounce once. Do not throw it up: the ball must bounce before you hit it.</p></div>
<div class="card"><h3>4. Hit at or below the waist</h3><p>Wait for the ball to start falling, around knee to thigh height. Contact must be at or below your waist, with at least one foot on the ground.</p></div>
<div class="card"><h3>5. Short swing, low to high</h3><p>A compact swing that moves from low to high. Power comes from moving your weight from the back foot to the front foot, not from a big arm swing.</p></div>
<div class="card"><h3>6. Move to the net</h3><p>Follow the serve forward to your volley spot, about 2 to 2.5 m from the net. The serve is your way to take the net, where most points are won. Then: <a href="{href("padel-volley.html")}">how to volley</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Where should you aim your padel serve?</h2><p class="muted">Aim deep, into the back third of the box. Then pick one of three targets.</p></div>
<div class="grid" style="align-items:center"><div class="card" style="text-align:center">{box_svg()}</div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Target</th><th scope="col">Why</th></tr></thead><tbody>
<tr><td>Wide, into the side glass</td><td>The ball bounces off the side glass and the receiver has to turn. Works at every level.</td></tr>
<tr><td>At the body (hip)</td><td>The receiver has no room to swing and often plays a weak, high return.</td></tr>
<tr><td>Down the T</td><td>Lands near the centre line, often on the receiver's backhand. Narrows their angles.</td></tr>
<tr><td>Mix them</td><td>Change target and speed so the receiver cannot settle.</td></tr>
</tbody></table></div></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which padel serve should I hit? Serve picker</h2><p class="muted">Tell it the situation. It picks a target, a serve type, a pace and what to do next.</p></div></div>
<div class="wrap quiz" id="svp">
<div class="card">
{_svq("n", "Which serve?", [("1", "First serve"), ("2", "Second serve")], "1")}
{_svq("box", "Which box are you serving into?", [("r", "From the right (first point of the game)"), ("l", "From the left")], "r")}
{_svq("hand", "The receiver is", [("rh", "Right-handed"), ("lh", "Left-handed")], "rh")}
{_svq("weak", "What do you know about the receiver?", [("bh", "Weaker backhand"), ("glass", "Struggles off the side glass"), ("att", "Attacks easy balls"), ("x", "Not sure yet")], "x")}
{_svq("lvl", "Your level", [("b", "Beginner"), ("i", "Improver"), ("a", "Advanced")], "i")}
{_svq("pt", "The point", [("n", "Normal point"), ("big", "Big point (40-40, game or set point)")], "n")}
</div>
<aside class="result" id="svp-out" aria-live="polite"><h2 id="svp-h">Your serve</h2><p id="svp-t"></p><p id="svp-k"></p><p id="svp-p"></p><p id="svp-f" class="wr-src"></p></aside>
</div></section>
<section style="padding-top:0" id="sv-df"><div class="wrap"><div class="sh"><h2>Double faults in padel: big first serve or safe first serve?</h2><p class="muted">A double fault is two serve faults in a row, and it loses the point (FIP rules 7 and 13.1). This calculator compares two first-serve plans with your own numbers and shows which one wins you more serve points.</p></div></div>
<div class="wrap quiz" id="sdf">
<div class="card">
<h3 style="margin-top:0">Plan A: safe first serve</h3>
<div class="q"><h3><label for="sdf-a1">First serves in: <b id="sdf-a1-v">85%</b></label></h3><input id="sdf-a1" class="cal-range" type="range" min="30" max="100" step="5" value="85" data-u="%"><p class="muted" style="margin:6px 0 0;font-size:.9rem">Out of every 10 first serves, how many land in? Count them with the serve tracker above.</p></div>
<div class="q"><h3><label for="sdf-aw">Points won when it goes in: <b id="sdf-aw-v">55%</b></label></h3><input id="sdf-aw" class="cal-range" type="range" min="20" max="90" step="5" value="55" data-u="%"><p class="muted" style="margin:6px 0 0;font-size:.9rem">Of the points where this first serve lands in, how many do you and your partner win?</p></div>
<h3>Plan B: bigger first serve</h3>
<div class="q"><h3><label for="sdf-b1">First serves in: <b id="sdf-b1-v">60%</b></label></h3><input id="sdf-b1" class="cal-range" type="range" min="30" max="100" step="5" value="60" data-u="%"><p class="muted" style="margin:6px 0 0;font-size:.9rem">A faster or riskier first serve usually lands in less often.</p></div>
<div class="q"><h3><label for="sdf-bw">Points won when it goes in: <b id="sdf-bw-v">60%</b></label></h3><input id="sdf-bw" class="cal-range" type="range" min="20" max="90" step="5" value="60" data-u="%"><p class="muted" style="margin:6px 0 0;font-size:.9rem">It may win more points when it does land in.</p></div>
<h3>Your second serve (same for both plans)</h3>
<div class="q"><h3><label for="sdf-s2">Second serves in: <b id="sdf-s2-v">92%</b></label></h3><input id="sdf-s2" class="cal-range" type="range" min="50" max="100" step="1" value="92" data-u="%"><p class="muted" style="margin:6px 0 0;font-size:.9rem">Many club players land 9 in 10 second serves.</p></div>
<div class="q"><h3><label for="sdf-sw">Points won on second serve: <b id="sdf-sw-v">45%</b></label></h3><input id="sdf-sw" class="cal-range" type="range" min="20" max="80" step="5" value="45" data-u="%"><p class="muted" style="margin:6px 0 0;font-size:.9rem">Usually lower than on a first serve, because the receiver can attack it.</p></div>
<div class="q"><h3><label for="sdf-n">Points you serve in a match: <b id="sdf-n-v">30</b></label></h3><input id="sdf-n" class="cal-range" type="range" min="10" max="80" step="1" value="30" data-u=""><p class="muted" style="margin:6px 0 0;font-size:.9rem">A two-set match is often 16 to 24 games; each player serves about 1 game in 4, and a game is often 4 to 8 points. Our rough guide, not an official figure.</p></div>
<p class="muted" style="font-size:.88rem;margin:10px 0 0">The starting numbers are only an example. Put in your own from the <a href="#sv">serve tracker</a> or the <a href="{href("padel-match-tracker.html")}">match tracker</a>.</p>
</div>
<aside class="result" id="sdf-out" aria-live="polite"><h2 id="sdf-h">Which plan wins more?</h2><dl class="spec"><dt>Plan A</dt><dd id="sdf-ra"></dd><dt>Plan B</dt><dd id="sdf-rb"></dd></dl><p id="sdf-v"></p><p id="sdf-t" class="wr-src"></p></aside>
</div>
<div class="wrap"><div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption style="text-align:left;padding:10px 0;font-weight:700">Double faults per 100 serve points</caption><thead><tr><th scope="col">1st serves in</th><th scope="col">2nd 70%</th><th scope="col">2nd 80%</th><th scope="col">2nd 90%</th><th scope="col">2nd 95%</th></tr></thead><tbody><tr><th scope="row">50%</th><td>15.0</td><td>10.0</td><td>5.0</td><td>2.5</td></tr><tr><th scope="row">60%</th><td>12.0</td><td>8.0</td><td>4.0</td><td>2.0</td></tr><tr><th scope="row">70%</th><td>9.0</td><td>6.0</td><td>3.0</td><td>1.5</td></tr><tr><th scope="row">80%</th><td>6.0</td><td>4.0</td><td>2.0</td><td>1.0</td></tr><tr><th scope="row">90%</th><td>3.0</td><td>2.0</td><td>1.0</td><td>0.5</td></tr></tbody></table></div>
<p class="muted" style="margin-top:12px;font-size:.92rem">How it works: a double fault needs both serves to miss, so double faults = first-serve misses x second-serve misses. Serve points won = (first serves in x points won on first serve) + (first serves missed x second serves in x points won on second serve). This is simple maths on your own numbers, not a study of pro players. To miss fewer serves, see <a href="#sv-miss">why you keep missing your serve</a>.</p>
<div class="grid" style="margin-top:14px">
<div class="card"><h3>What counts as a serve fault?</h3><p>Ball not bounced in your half of the box, contact above the waist, a foot on the line, a miss when you try to hit it, landing outside the box, or touching the fence after the bounce (FIP rules 6 and 7). Check one serve in the <a href="{href("serve-rules.html")}">serve rules checker</a>.</p></div>
<div class="card"><h3>Is a net serve a fault?</h3><p>No. A serve that clips the net and lands in the box is replayed. After a net on the first serve you still have two serves (FIP 9.2). See the <a href="{href("net-rules.html")}">net rules</a>.</p></div>
<div class="card"><h3>Big points: lean to the safe plan</h3><p>At 40-40 or on a set point a double fault costs the most. Keep the first serve in and win the point from the net. Plan it with the <a href="{href("padel-mental-game.html")}">pressure plan</a>.</p></div>
</div></div></section>
<section style="padding-top:0" id="sso-s"><div class="wrap"><div class="sh"><h2>Who serves in padel? Who serves now finder</h2><p class="muted">Lost track of whose serve it is? Enter the serve order and the score. It shows who serves, from which side, who receives and whether you change ends after this game (FIP rules 5.1, 6.5, 6.8, 8.2).</p></div>
<div class="gen" id="sso">
<div class="gen-main"><div class="card">
<div class="q"><h3>Serve order this set</h3><div class="gen-nums">
<label class="muted" style="font-size:.9rem">Our pair, serves first<input class="search" id="sso-a1" value="You" maxlength="20"></label>
<label class="muted" style="font-size:.9rem">Our pair, serves second<input class="search" id="sso-a2" value="Partner" maxlength="20"></label>
<label class="muted" style="font-size:.9rem">Their pair, serves first<input class="search" id="sso-b1" value="Opponent 1" maxlength="20"></label>
<label class="muted" style="font-size:.9rem">Their pair, serves second<input class="search" id="sso-b2" value="Opponent 2" maxlength="20"></label>
</div></div>
<div class="q"><h3>Who served the first game of this set?</h3><div class="opts" id="sso-f" role="group" aria-label="Who served the first game of the set"><button class="opt" type="button" data-v="a" aria-pressed="true">Our pair</button><button class="opt" type="button" data-v="b" aria-pressed="false">Their pair</button></div></div>
<div class="q"><h3>Games in this set</h3><div class="gen-nums">
<label class="muted" style="font-size:.9rem">Our pair<select class="search" id="sso-ga">{"".join(f'<option value="{i}">{i}</option>' for i in range(8))}</select></label>
<label class="muted" style="font-size:.9rem">Their pair<select class="search" id="sso-gb">{"".join(f'<option value="{i}">{i}</option>' for i in range(8))}</select></label>
</div></div>
<div class="q"><h3><label for="sso-p">Score in this game</label></h3><select class="search" id="sso-p">
<option value="0">0-0 (first point)</option><option value="1">15-0 or 0-15</option><option value="2">15-15, 30-0 or 0-30</option><option value="3">30-15, 15-30, 40-0 or 0-40</option><option value="4">30-30, 40-15 or 15-40</option><option value="5">40-30 or 30-40</option><option value="6">40-40 (deuce)</option><option value="7">Advantage</option></select></div>
<div class="q"><h3>At 40-40 you play</h3><div class="opts" id="sso-d" role="group" aria-label="Deuce format"><button class="opt" type="button" data-v="adv" aria-pressed="true">Advantage</button><button class="opt" type="button" data-v="gold" aria-pressed="false">Golden point</button><button class="opt" type="button" data-v="star" aria-pressed="false">Star Point</button></div></div>
</div></div>
<aside class="gen-side"><div class="result" id="sso-out" aria-live="polite"><h2 id="sso-r"></h2><p id="sso-w"></p><p id="sso-x"></p><p id="sso-e"></p><p class="wr-src" id="sso-n"></p></div></aside>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption style="text-align:left;padding:10px 0;font-weight:700">The serve order in a padel set (the pair that serves first is pair A)</caption><thead><tr><th scope="col">Game</th><th scope="col">Who serves</th><th scope="col">Change ends after it?</th></tr></thead><tbody>
<tr><td>1</td><td>Pair A, first server</td><td>Yes (no rest)</td></tr>
<tr><td>2</td><td>Pair B, first server</td><td>No</td></tr>
<tr><td>3</td><td>Pair A, second server</td><td>Yes (up to 90 s)</td></tr>
<tr><td>4</td><td>Pair B, second server</td><td>No</td></tr>
<tr><td>5</td><td>Pair A, first server again</td><td>Yes</td></tr>
<tr><td>6, 7, 8 ...</td><td>Same order of four, round and round</td><td>After every odd game</td></tr>
<tr><td>6-6</td><td>Tie-break: next player in the order serves 1 point, then 2 each</td><td>Every 6 points</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>One server per game</h3><p>The same player serves every point of a game. The first point is served from the right half, then the server switches sides after every point (rule 6.5).</p></div>
<div class="card"><h3>The order is fixed for the set</h3><p>Before each set, each pair may choose which partner serves first. Once the order starts, it cannot change until the next set (rule 6.8).</p></div>
<div class="card"><h3>Receivers keep their sides too</h3><p>In the first game of each set the receiving pair decides who receives first. That player receives the first serve of every game for the rest of the set (rules 8.2, 8.3).</p></div>
</div>
<p class="muted" style="margin-top:14px">The tie-break has its own order: see <a href="{href("tie-break.html")}">who serves in a padel tie-break</a>. Keeping score as you go: the <a href="{href("score.html")}">padel score keeper</a>.</p></div></section>
<section style="padding-top:0" id="sv-wrong"><div class="wrap"><div class="sh"><h2>What if someone serves out of turn or from the wrong side?</h2><p class="muted">It happens in club games all the time. Here is what the FIP rules say. Points already played stay as they are.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Mistake</th><th scope="col">What you do</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>The wrong player serves, found during the game</td><td>The right server takes over as soon as you notice. Points already won count. A single first-serve fault by the wrong server is not counted.</td><td>6.9</td></tr>
<tr><td>The wrong player serves, found after the game ended</td><td>Leave it. Keep the new order until the end of the set.</td><td>6.9</td></tr>
<tr><td>Serving from the wrong side</td><td>Correct it as soon as you notice. All points count, and a fault on the first serve still counts.</td><td>6.7</td></tr>
<tr><td>The wrong partner receives</td><td>Keep the changed order until the end of that game (or tie-break), then go back to the order you chose at the start of the set.</td><td>8.4</td></tr>
<tr><td>Forgot to change ends</td><td>Change as soon as you notice. Points already won count. If a first serve was already a fault, the server has one serve left.</td><td>5.3</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0" id="sv-rules"><div class="wrap"><div class="sh"><h2>Padel serve rules (FIP 2026)</h2><p class="muted">The official rules in plain English. Want a ruling on one serve? Use the <a href="{href("serve-rules.html")}">serve rules checker</a>.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Rule</th><th scope="col">What it means</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>Where to stand</td><td>Start behind the service line (the rule says "one foot behind the service line"), between the centre line and the side wall, and stay there until you hit the ball. Your feet must not touch the service line or the centre line.</td><td>6.1, 6.3</td></tr>
<tr><td>Bounce first</td><td>Bounce the ball in your own half of the box. Since the 2026 wording, the ball must not cross the service line before you hit it.</td><td>6.2</td></tr>
<tr><td>Height</td><td>Hit the ball at or below waist level, with at least one foot on the ground. No overhead or jump serves.</td><td>6.4</td></tr>
<tr><td>Direction</td><td>Diagonally into the receiver's service box. The lines count as in.</td><td>6.5, 7.1</td></tr>
<tr><td>Two serves</td><td>If the first serve is a fault you get a second. Two faults in a row lose the point. A missed swing is a fault.</td><td>7.1, 13.1</td></tr>
<tr><td>Glass or fence</td><td>After bouncing in the box the serve may hit the glass and stays in play. If it touches the metal fence before the second bounce, it is a fault.</td><td>7.1</td></tr>
<tr><td>Net serve</td><td>A serve that touches the net or posts and lands in the box (without then touching the fence) is replayed. On a first serve you replay the whole point with two serves; on a second serve you get one more second serve.</td><td>9.1, 9.2</td></tr>
<tr><td>Receiver not ready</td><td>Wait until the receiver is ready. A serve to a receiver who was not ready is replayed, but a receiver who tries to return cannot claim this.</td><td>6.10, 6.11</td></tr>
<tr><td>Serve hits the receiver</td><td>If the serve hits the receiver (or their racket) before it bounces, the server wins the point.</td><td>8.5</td></tr>
<tr><td>Who serves first</td><td>A coin toss decides who serves first. At the start of each set, a pair chooses which partner serves first, and that order stays for the set.</td><td>4.1, 6.8</td></tr>
<tr><td>Serve order</td><td>One player serves the whole game. Pairs take turns game by game, in an order of four players that stays fixed for the set. You may change it only at the start of a new set.</td><td>6.8</td></tr>
<tr><td>Who receives</td><td>The receiving pair decides who receives first in the first game of the set. That player receives the first point of every game until the set ends.</td><td>8.2, 8.3</td></tr>
<tr><td>Wrong server or wrong side</td><td>Fix it as soon as you notice. Points already played count. See the table above for the details.</td><td>6.7, 6.9</td></tr>
<tr><td>Time</td><td>No more than 20 seconds between points.</td><td>2.4</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px;font-size:.92rem">Golden point and Star Point change who receives at 40-40, not how you serve: see <a href="{href("golden-point-star-point.html")}">golden point vs Star Point</a>. Local leagues and social games may play simpler rules.</p></div></section>
<section style="padding-top:0" id="sv-tennis"><div class="wrap"><div class="sh"><h2>Padel serve vs tennis serve</h2><p class="muted">Coming from tennis? The serve is the biggest change.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col"></th><th scope="col">Padel serve</th><th scope="col">Tennis serve</th></tr></thead><tbody>
<tr><td>Motion</td><td>Underarm or side-arm, ball at or below the waist</td><td>Overhead, from a high toss</td></tr>
<tr><td>Bounce before hitting</td><td>Yes, always</td><td>No</td></tr>
<tr><td>Attempts</td><td>Two</td><td>Two</td></tr>
<tr><td>Service box</td><td>5 m wide, 6.95 m deep</td><td>4.115 m wide, 6.40 m deep</td></tr>
<tr><td>After it lands</td><td>Can bounce off the glass and stay in play; fence is a fault</td><td>No walls</td></tr>
<tr><td>Aces</td><td>Rare: the glass gives the receiver a second chance</td><td>Common at good level</td></tr>
<tr><td>Main job</td><td>Start the point safely and take the net</td><td>Win the point or set up the next shot</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px;font-size:.92rem">Box sizes: our <a href="{href("court-dimensions.html")}">padel court dimensions</a> and <a href="{href("tennis-court-dimensions.html")}">tennis court dimensions</a>. Picking a first racket as a tennis player: <a href="{href("padel-racket-for-tennis-players.html")}">padel racket for tennis players</a>.</p></div></section>
<section style="padding-top:0" id="sv-spin"><div class="wrap"><div class="sh"><h2>What types of serve are there in padel? Flat, slice, side-spin and topspin</h2>
<p class="muted">There are four spins: flat, slice (backspin), side-spin and topspin. Most club players use a steady slice for the first serve and a flat or soft slice serve to the middle of the box for the second. Tap a serve to see how to hit it and what the ball does after the bounce.</p></div>
<div class="card" id="svs">
<div class="opts" id="svs-t" role="group" aria-label="Type of serve"><button class="opt" type="button" data-v="flat" aria-pressed="false">Flat</button><button class="opt" type="button" data-v="slice" aria-pressed="true">Slice (backspin)</button><button class="opt" type="button" data-v="side" aria-pressed="false">Side-spin</button><button class="opt" type="button" data-v="top" aria-pressed="false">Topspin</button><button class="opt" type="button" data-v="body" aria-pressed="false">Body serve</button></div>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;margin-top:14px">
<figure style="margin:0"><svg id="svs-side" viewBox="0 0 600 190" role="img" aria-label="Side view of the serve" style="width:100%;height:auto;display:block"></svg><figcaption class="muted" style="font-size:.85rem">Side view: server on the left, net in the middle, back glass on the right.</figcaption></figure>
<figure style="margin:0"><svg id="svs-top" viewBox="0 0 600 300" role="img" aria-label="Top view of the serve" style="width:100%;height:auto;display:block"></svg><figcaption class="muted" style="font-size:.85rem">Top view: serving from the right, across into the receiver's box (yellow).</figcaption></figure>
</div>
<div id="svs-out" aria-live="polite" style="margin-top:12px"></div>
<p class="muted" style="font-size:.85rem;margin:8px 0 0">The drawings show the typical shape of each serve, not measured ball paths. Heights after the bounce depend on pace, spin, the ball and the court.</p>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:14px"><table class="mt"><caption class="muted" style="text-align:left;padding:10px 0 0">How to hit each padel serve (right-hander, forehand)</caption><thead><tr><th scope="col">Serve</th><th scope="col">Racket face</th><th scope="col">Swing</th><th scope="col">After the bounce</th><th scope="col">Use it for</th></tr></thead><tbody>
<tr><td>Flat</td><td>Square to the target</td><td>Short, low to high, finish toward the target</td><td>Medium height, easy to read</td><td>Learning; a safe second serve to the middle of the box</td></tr>
<tr><td>Slice (backspin)</td><td>Slightly open (tilted back)</td><td>Forward and a little down, brushing under the back of the ball</td><td>Stays low, also off the glass</td><td>First serve for improvers and club players</td></tr>
<tr><td>Side-spin</td><td>Slightly open</td><td>Brush across the back of the ball, not just under it</td><td>Curves wide, then kicks off the side glass</td><td>A wide first serve once your slice is steady</td></tr>
<tr><td>Topspin</td><td>Slightly closed</td><td>Brush up the back of the ball, low to high</td><td>Jumps up, so it is easier to attack</td><td>A rare surprise only</td></tr>
<tr><td>Body serve</td><td>Square or slightly open</td><td>Flat or slice, aimed at the receiver's hip</td><td>Cramps the receiver's swing</td><td>Any level, now and then</td></tr>
</tbody></table></div>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin-top:14px">
<div class="card"><h3>Is spin allowed?</h3><p>Yes. The FIP rules (rule 6) only say where you stand, where the ball bounces, and that you hit it at or below the waist with one foot on the ground. They say nothing about spin, so any spin is legal.</p></div>
<div class="card"><h3>Learn in this order</h3><p>Flat first, until 8 in 10 land in. Then slice. Then side-spin wide into the glass. Keep topspin for a surprise: it bounces up into the receiver's best hitting height.</p></div>
<div class="card"><h3>Slice from the backhand?</h3><p>Some players find a backhand slice serve easier to control. It is legal: the rules do not say which side to hit with. Try 10 of each in the <a href="#sv">serve tracker</a> and keep the one that lands more often.</p></div>
</div>
<p class="muted" style="margin-top:12px;font-size:.88rem">Checked 25 Dec 2026. Spin effects: HEAD "How to serve in padel" (slice stays low after the bounce; topspin bounces up, use it as a surprise; a flat second serve to the centre of the box; backhand slice can be easier) and Red Bull "Padel: how to serve" (brush slightly under the ball for backspin, contact just below the waist, back-to-front swing; updated 28 Oct 2026). Placement over power and the side glass serve: LTA Padel "How to serve in padel". Legality: FIP "Rules of Padel" in force from 1 Jan 2026, rules 6.1 to 6.4 (no rule on spin). The side-spin swing is our own coaching description: we found no official or two-source description of it.</p>
</div></section>
<section style="padding-top:0" id="sv-form"><div class="wrap"><div class="sh"><h2>Where does your partner stand when you serve? Conventional vs Australian formation</h2>
<p class="muted">In the usual (conventional) formation your partner waits at the net in the other half of the court, and you run forward to cover your own half. In the Australian formation your partner stands at the net on the same side as you, and after the serve you run across to the empty half. Pick a formation and a side to see who covers what.</p></div>
<div class="card" id="svf">
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px">
<div class="q" style="margin:0"><h3>Formation</h3><div class="opts" id="svf-f" role="group" aria-label="Serve formation"><button class="opt" type="button" data-v="conv" aria-pressed="true">Conventional</button><button class="opt" type="button" data-v="aus" aria-pressed="false">Australian</button></div></div>
<div class="q" style="margin:0"><h3>Serving from</h3><div class="opts" id="svf-s" role="group" aria-label="Serving side"><button class="opt" type="button" data-v="r" aria-pressed="true">Right box</button><button class="opt" type="button" data-v="l" aria-pressed="false">Left box</button></div></div>
</div>
<figure style="margin:14px 0 0"><svg id="svf-svg" viewBox="0 0 600 316" role="img" aria-label="Top view of the serve formation" style="width:100%;height:auto;display:block"></svg><figcaption class="muted" style="font-size:.85rem">Top view. Your side is on the left, the net in the middle. S = server, P = server's partner, R = receiver. Yellow arrow: where the server runs after the serve. Dashed lines: the two main returns.</figcaption></figure>
<div id="svf-out" aria-live="polite" style="margin-top:12px"></div>
<p class="muted" style="font-size:.85rem;margin:8px 0 0">Positions are drawn to scale on a 10 x 20 m court but are typical starting spots, not measured ones. No source gives an exact distance for the partner; see <a href="{href("positioning.html")}">where to stand in padel</a> for net distances.</p>
</div>
<div class="card" style="margin-top:14px" id="svf-pick"><h3 style="margin-top:0">Which formation should we use? 3 questions</h3>
<div class="q"><h3>Does one of you play clearly better from one side (left or right)?</h3><div class="opts" id="svf-q1" role="group" aria-label="Side preference"><button class="opt" type="button" data-v="y" aria-pressed="false">Yes</button><button class="opt" type="button" data-v="n" aria-pressed="true">No, we are similar on both</button></div></div>
<div class="q"><h3>Your level</h3><div class="opts" id="svf-q2" role="group" aria-label="Level"><button class="opt" type="button" data-v="b" aria-pressed="true">Beginner</button><button class="opt" type="button" data-v="c" aria-pressed="false">Club player</button><button class="opt" type="button" data-v="a" aria-pressed="false">Advanced</button></div></div>
<div class="q"><h3>Can the server get across the court fast after serving?</h3><div class="opts" id="svf-q3" role="group" aria-label="Server speed"><button class="opt" type="button" data-v="y" aria-pressed="false">Yes</button><button class="opt" type="button" data-v="n" aria-pressed="true">Not really</button></div></div>
<div class="result" id="svf-res" aria-live="polite"></div>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:14px"><table class="mt"><caption class="muted" style="text-align:left;padding:10px 0 0">How often players use each formation (share of points served)</caption><thead><tr><th scope="col">Players studied</th><th scope="col">Conventional</th><th scope="col">Australian</th><th scope="col">Points</th></tr></thead><tbody>
<tr><td>Pro men, Premier Padel 2023 (Mauro et al. 2026)</td><td>52.3%</td><td>47.7%</td><td>3,537</td></tr>
<tr><td>National-level players, Spain (Ramón-Llin et al. 2021)</td><td>53.1%</td><td>46.9%</td><td>1,082</td></tr>
<tr><td>Beginners, Spain (Ramón-Llin et al. 2021)</td><td>83.5%</td><td>16.5%</td><td>1,066</td></tr>
</tbody></table></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:14px"><table class="mt"><caption class="muted" style="text-align:left;padding:10px 0 0">What the Australian formation asks of the server (Ramón-Llin et al. 2021, averages per serve)</caption><thead><tr><th scope="col">Measure</th><th scope="col">Level</th><th scope="col">Conventional</th><th scope="col">Australian</th></tr></thead><tbody>
<tr><td>Distance the server runs before the return</td><td>National level</td><td>2.48 m</td><td>2.97 m</td></tr>
<tr><td>Distance the server runs before the return</td><td>Beginners</td><td>1.69 m</td><td>2.49 m</td></tr>
<tr><td>Server's top speed</td><td>National level</td><td>2.69 m/s</td><td>3.21 m/s</td></tr>
<tr><td>Server's top speed</td><td>Beginners</td><td>1.74 m/s</td><td>2.43 m/s</td></tr>
<tr><td>Server's distance from the net when the receiver hits</td><td>National level</td><td>5.04 m</td><td>5.12 m</td></tr>
<tr><td>Server's distance from the net when the receiver hits</td><td>Beginners</td><td>6.54 m</td><td>6.11 m</td></tr>
</tbody></table></div>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin-top:14px">
<div class="card"><h3>Is it legal?</h3><p>Yes. FIP rule 3.2 lets the server's partner stand anywhere on their own side. Only the server has a fixed spot: behind the service line, in the half they serve from. A serve that hits your partner is a fault.</p></div>
<div class="card"><h3>The real cost: more running</h3><p>In the study above, Australian servers ran about 0.5 m further at national level and 0.8 m further as beginners, and had to move faster. The authors say this can upset the server's balance on the first volley.</p></div>
<div class="card"><h3>Pros use both</h3><p>Pro pairs serve with each formation on about half of points. One coaching site says most pros use the Australian; the two match studies we found do not show that, so we go with the counted numbers.</p></div>
</div>
<p class="muted" style="margin-top:12px;font-size:.88rem">How we check: read 30 Dec 2026. Ramón-Llin J. et al., "Comparison of service tactic formation on players' movements and point outcome between national and beginner level padel", PLoS ONE 16(10): e0250225, 2021 (formation shares, server distance and speed, 18 matches); Mauro M. et al., "How serve tactics shape game dynamics in professional men's padel", Perceptual and Motor Skills 133(3), 2026 (3,537 points, 41 Premier Padel matches in 2023; author postprint on cris.unibo.it); The Padel School "Serve formation: where to stand?" (server starts next to the T and crosses; use it when one player is clearly better on one side); All for Padel "How to serve: backhand or forehand?" (31 Aug 2023: one side left empty, more distance to cover). Partner position rule: FIP Rules of Padel 2026, rule 3.2. The 3-question picker is our own advice built from these sources, not a study result.</p>
</div></section>
<section style="padding-top:0" id="sv-miss"><div class="wrap"><div class="sh"><h2>Why do I keep missing my padel serve?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Problem</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Into the net</td><td>Contact too low or swing too flat</td><td>Let it drop to knee height, swing low to high</td></tr>
<tr><td>Long</td><td>Too much power</td><td>Serve at about two thirds pace, add slice</td></tr>
<tr><td>Wide or wrong box</td><td>Body facing the net, drop in a different place each time</td><td>Shoulder to the target, same drop spot</td></tr>
<tr><td>Bounces in, then hits the fence</td><td>Aiming too close to the side</td><td>Aim a little further in, so it reaches the glass</td></tr>
<tr><td>Foot fault</td><td>Standing on the line or jumping</td><td>Stand clearly behind the line, one foot down</td></tr>
<tr><td>Easy to attack</td><td>High and soft into the middle of the box</td><td>Low over the net, deep, to a target</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel serve drills</h2></div><div class="grid">
<div class="card"><h3>10 per target</h3><p>Serve 10 balls at each of the three targets and log them above. Repeat on the left side. Watch your "hit the target" number grow week by week.</p></div>
<div class="card"><h3>First-serve percentage</h3><p>Serve 20 first serves at match pace. Aim to get at least 8 in 10 in. If you are under that, slow down before you add spin.</p></div>
<div class="card"><h3>Serve and get to the net</h3><p>Put a marker about one racket length from the centre line, level with the second post of the side fence. Serve, then reach the marker before the return. Five in a row wins.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Check a serve</h3><p>Was it in? Answer 3 questions in the <a href="{href("serve-rules.html")}">serve rules checker</a>.</p></div>
<div class="card"><h3>After the serve</h3><p>Learn what to play next in common situations with the <a href="{href("padel-tactics.html")}">padel tactics trainer</a>.</p></div>
<div class="card"><h3>Count your faults in matches</h3><p>Log serve errors with the rest of your game in the <a href="{href("padel-match-tracker.html")}">match tracker</a>.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Serve practice gear</h3><p>A basket of fresh balls makes serve practice quicker, and a control racket helps you place the ball.</p><ul class="aff-links"><li><a href="{go("padel-balls")}" {AFF_ATTR}>Padel balls</a></li><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round (control) rackets</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li></ul>{AFF_NOTE}</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Rules checked 7 Dec 2026 against the FIP "Rules of Padel" (padelfip.com, in force from 1 Jan 2026: rules 2.4, 4.1, 6.1 to 6.11, 7.1, 8.5, 9.1, 9.2, 13.1); serve order, receiving order, wrong server, wrong side and change of ends re-checked 13 Dec 2026 against the same FIP PDF (rules 2.5, 5.1 to 5.3, 6.5, 6.7 to 6.9, 8.2 to 8.4, rule 1 options 2 and 3); 2026 changes as reported by Padel Magazine ("FIP 2026 regulations: the main changes") and Bounce ("Padel serve rules explained"). Sources, checked 26 Nov 2026: LTA Padel "How to serve in padel: expert tips" (underarm, diagonal, bounce first; placement over power; serve deep; side glass works at all levels; serve-and-net-marker drill); Padel Browser "How to serve in padel" (continental grip, sideways stance, drop in front of the front foot, weight transfer, flat/slice/side-spin/body serves, T/wide/body targets, about two-thirds pace, 80% first-serve goal). Rule points match our <a href="{href("serve-rules.html")}">serve rules page</a> (FIP rules). Double fault section added 19 Dec 2026, checked against the FIP "Rules of Padel" PDF (rules 6.4, 6.6, 7 (a) to (f), 9.2, 13.1); the calculator and table are our own maths. The FIP text says "at or below the waist level" and does not define the waist. The tracker, tips and wording are our own.</p></div></section>'''
sv_faq = [
    ("How do you serve in padel?", "Stand behind the service line, drop the ball and let it bounce once, then hit it at or below waist height into the service box diagonally opposite. Use a short, low-to-high swing and move to the net after the serve."),
    ("Is the padel serve underarm?", "Yes. You must hit the ball at or below waist height, so the serve is underarm or side-arm. Overhead and jump serves are not allowed."),
    ("Where should I aim my padel serve?", "Deep in the box, at one of three targets: wide into the side glass, at the receiver's body, or down the T near the centre line. Mix targets and speed."),
    ("How many serves do you get in padel?", "Two. If the first is a fault, you serve again. Two faults in a row lose the point. A serve that clips the net and lands in the box is replayed."),
    ("Does a net serve count in padel?", "No, it is replayed. Under FIP rule 9, a serve that touches the net or posts and lands in the right box is a 'net' serve. On a first serve the whole point is replayed with two serves; on a second serve you get one more second serve. If it lands out, or lands in and then touches the metal fence, it is a fault."),
    ("Who serves first in padel?", "A coin toss decides which pair serves first. At the start of each set, the serving pair chooses which partner serves first, and the order stays the same for the whole set. Each game starts with a serve from the right side."),
    ("Can a padel serve hit the side glass?", "Yes. After the serve bounces in the box it may hit the side or back glass and stays in play, and serving wide into the side glass is one of the best targets. If it touches the metal fence before the second bounce, it is a fault."),
    ("What counts as waist height on a padel serve?", "The FIP rule says the ball must be hit at or below waist level at the moment of contact, with at least one foot on the ground. The rulebook does not name an exact body point; the top of the hip bone is the usual guide. If in doubt, hit lower, around knee to thigh height."),
    ("What is the difference between a padel serve and a tennis serve?", "The padel serve is underarm: you bounce the ball and hit it at or below the waist. The tennis serve is overhead from a toss. Both give you two attempts, but in padel the serve can come off the glass, so aces are rare and the serve is mainly a way to take the net."),
    ("How long do you have to serve in padel?", "Under FIP rules there are at most 20 seconds between points, so the serve must be hit within that time. You must also wait until the receiver is ready."),
    ("Should I serve hard in padel?", "Usually not. Very few padel serves are unreturnable, so placement and getting to the net matter more than speed. Many players serve at about two thirds pace with slice."),
    ("Do you serve from the right or the left in padel?", "From the right first. Every game starts with a serve from the right half of the court, then the server switches sides after every point: right, left, right, left. So at 15-0 or 0-15 you serve from the left, and at 15-15 from the right again."),
    ("Does the same player serve the whole game in padel?", "Yes. One player serves every point of a game. The next game is served by a player from the other pair, and the four players take turns in an order that stays the same for the whole set."),
    ("Can you change who serves first between sets in padel?", "Yes. Before each new set, each pair may choose which partner serves first. Once the set starts, the order is fixed until the next set (FIP rule 6.8). The receiving pair can also change who receives on which side at the start of a new set."),
    ("What happens if the wrong player serves in padel?", "As soon as you notice, the player who should be serving takes over. Points already played count. If you only notice after the game has finished, keep the new order until the end of the set (FIP rule 6.9)."),
    ("What is a double fault in padel?", "Two serve faults in a row on the same point. The server loses the point (FIP rules 7 and 13.1). Missing the ball when you try to hit it counts as a fault, but a serve that clips the net and lands in the box is replayed, not a fault."),
    ("How many double faults is normal in padel?", "It depends on your two serve percentages. With 80% of first serves in and 90% of second serves in, you double fault about 2 times per 100 serve points, so less than once in a typical club match. Multiply your first-serve misses by your second-serve misses to get your own number."),
    ("Should I hit a big first serve in padel?", "Only if the extra points you win when it lands in are worth more than the extra second serves and double faults. For most club players a high first-serve percentage (8 in 10 or more) wins more points. Test your own numbers with the double fault calculator on this page."),
    ("Can you serve with a backhand in padel?", "The FIP rules do not say which stroke to use. The serve is legal if you bounce the ball in your half of the box, hit it at or below the waist with one foot on the ground, and keep your feet off the lines. Almost all players serve with the forehand because it is easier to control."),
    ("How do you hit a slice serve in padel?", "Open the racket face a little (tilt it back), drop the ball beside your front foot, and swing forward and slightly down so the strings brush under the back of the ball. Hit it at or below the waist and finish toward the target. The backspin keeps the ball low after the bounce and off the glass, which makes it harder to attack."),
    ("Is a spin serve legal in padel?", "Yes. The FIP rules (rule 6) say where the server stands, that the ball must bounce in your half of the box first, and that you hit it at or below waist level with at least one foot on the ground. There is no rule about spin, so slice, side-spin and topspin serves are all legal."),
    ("Should you use topspin on a padel serve?", "Only now and then as a surprise. Topspin makes the ball jump up after the bounce, into the height where the receiver can attack it. A slice or flat serve that stays low is the safer choice for most points."),
    ("What is the best second serve in padel?", "A steady flat or soft slice serve at about two thirds pace, aimed deep toward the middle of the box. It lands in far more often than a wide serve, and a double fault gives away the point for free."),
    ("Where does the server's partner stand in padel?", "Usually at the net, in the other half of the court from the server. This is the conventional formation: the partner covers the down-the-line return and the server runs forward to cover their own half. FIP rule 3.2 lets the partner stand anywhere on their own side, so the Australian formation (same half as the server) is also legal."),
    ("What is the Australian formation in padel?", "The server's partner stands at the net on the same side as the server, leaving the other half empty. The server starts near the centre line and, after serving, runs across to the empty half to cover the down-the-line return. Pairs use it mostly when one player is clearly better on one side and wants to end up there."),
    ("Do pro padel players use the Australian formation?", "Yes, often. In a study of 3,537 points from 41 Premier Padel men's matches in 2023, pairs served in the Australian formation on 47.7% of points and in the conventional formation on 52.3%. National-level players in a 2021 study were almost the same (46.9% Australian), while beginners used it on only 16.5% of points."),
    ("Is the Australian formation good for beginners?", "Usually not yet. The server has to run further and faster across the court before the return (about 0.8 m further for beginners in one study), which makes the first volley harder. Learn to serve and move forward in the conventional formation first, then try the Australian formation once your serve lands 8 in 10."),
    ("What is a good first-serve percentage in padel?", "Aim to get at least 8 in 10 first serves in. Missing first serves gives away free pressure on your second serve."),
]
page("how-to-serve-padel.html", "Padel Serve: How to Serve in Padel, Rules and Who Serves",
     "Padel serve: how to serve in padel in 6 steps, where to aim, who serves, the FIP 2026 serve rules, double faults, plus a free serve picker and tracker.",
     sv, sv_faq, "Padel serve")

# ---------- 2. PADEL TACTICS TRAINER ----------
# Scenario: (title, situation, us positions, them positions, ball, arrow, options[(text, correct)], why)
TAC = [
    ("Both opponents at the net",
     "You are deep at the back. Both opponents are close to the net and you are under pressure.",
     [(3, 18.8), (7.5, 17.5)], [(3, 7.6), (7, 7.6)], (3.2, 18.2), ((3.2, 18.2), (7, 2)),
     [("Drive it hard straight at them", 0), ("Lob it deep over them", 1), ("Hit a fast ball down the middle", 0)],
     "A deep lob over the net players is the best way out of trouble. It pushes them back, and you and your partner can move up and take the net."),
    ("You have time, they are at the net",
     "Both opponents are at the net, but the ball comes to you slowly at a nice height near your service line.",
     [(3, 16), (7, 17.5)], [(3, 7.8), (7, 7.8)], (3, 15.6), ((3, 15.6), (5, 9)),
     [("A soft, low ball at their feet", 1), ("A hard flat drive into the back glass", 0), ("A short drop shot", 0)],
     "A soft ball that dips at their feet (often called a chiquita) forces them to volley up. Then you and your partner move forward."),
    ("Easy high ball near the net",
     "You and your partner are at the net. The opponents are deep and you get a high, slow ball close to the net.",
     [(3, 12.5), (7, 12.5)], [(3, 18.8), (7, 18.8)], (3, 12), ((3, 12), (1, 1.5)),
     [("Play a safe bandeja to keep the point going", 0), ("Smash it: this is the ball to finish", 1), ("Lob it back", 0)],
     "Go for the winner only on an easy ball like this one. A high, slow ball near the net is the time to finish the point.",),
    ("Medium lob over you",
     "You are at the net. A medium lob goes over your head toward the back corner. You can reach it, but you are moving back.",
     [(3, 13.2), (7, 12.5)], [(3, 2), (7, 2.5)], (3.3, 15), ((3.3, 15), (1.5, 2)),
     [("Bandeja to their deep corner", 1), ("Full power smash", 0), ("Let it go and run to the back glass", 0)],
     "A controlled bandeja deep to the corner keeps you at the net. Smashing a ball that is behind you usually gives the opponents an easy ball off the glass."),
    ("Deep lob you can't reach",
     "You are at the net and a high lob lands deep in your back corner. You cannot reach it in the air.",
     [(3, 13), (7, 13)], [(3, 2.5), (7, 2.5)], (2, 18.6), ((3, 13), (2.2, 18.2)),
     [("Jump and try a smash anyway", 0), ("Both of you go back; play it after the back glass", 1), ("Your partner stays at the net", 0)],
     "Turn and go back together. Let the ball come off the back glass, then play a lob or a soft ball and rebuild the point. Moving as a pair stops gaps opening."),
    ("Opponents close together",
     "You are at the net. Both opponents are at the net too, standing close to each other.",
     [(3, 12.3), (7, 12.3)], [(4, 7.8), (6, 7.8)], (7, 12), ((7, 12), (5, 6.5)),
     [("Hit it down the middle", 1), ("Aim at the side glass", 0), ("Lob over both of them", 0)],
     "Down the middle creates doubt about who takes it, and both players may go for it or both leave it. The net is lower in the middle too."),
    ("One opponent is weaker",
     "After a few games you notice one opponent misses more, especially on the backhand.",
     [(3, 13), (7, 13)], [(3, 3), (7, 3)], (3, 12.5), ((3, 12.5), (6.5, 4)),
     [("Share the balls equally", 0), ("Play most balls to the weaker player's backhand", 1), ("Only lob", 0)],
     "Focus your play on the weaker opponent and their weaker side. It adds pressure and leaves the stronger player out of rhythm."),
    ("Your serve",
     "You have just served deep into the side glass.",
     [(3.5, 17.2), (7, 11.8)], [(2.5, 3.5), (6, 8)], (2, 6), ((3.5, 17.2), (3, 12.5)),
     [("Stay at the back and wait", 0), ("Follow the serve to the net", 1), ("Run to the middle of the court", 0)],
     "Use the serve to take the net. Move forward to your volley spot, about 2 to 2.5 m from the net, as the ball crosses."),
    ("Hard ball into your back glass",
     "You are at the back. An opponent hits a fast ball that will bounce and hit your back glass.",
     [(3, 17), (7, 17)], [(3, 8), (7, 8)], (3.2, 19.4), ((3, 8), (3.2, 19.4)),
     [("Hit it before it reaches the glass", 0), ("Let it come off the glass and play it as it drops", 1), ("Volley it", 0)],
     "A fast ball loses speed off the glass. Wait about 1 m from the glass, let it come out, and play it as it drops to waist height."),
    ("Your partner is pulled wide",
     "Your partner is pulled out wide to the side glass to play a ball.",
     [(5.5, 13), (9.2, 15)], [(3, 3), (7, 3)], (9.4, 15.4), ((9.4, 15.4), (2, 3)),
     [("Stay on your own half", 0), ("Shift toward the middle to cover the gap", 1), ("Run to the back", 0)],
     "Move with your partner. When they go wide, you slide toward the middle so there is no gap down the centre. Think of a rope joining you, about 3 m apart."),
]
tac_js = [{"t": t, "s": s, "svg": court_svg(u, th, b, a, t + ": you are Y, your partner P, opponents in orange"), "o": [[x, c] for x, c in o], "w": w} for t, s, u, th, b, a, o, w in TAC]
tc = f'''<header class="hero"><div class="wrap"><h1>Padel tactics: what shot should I play?</h1>
<p class="lead">Ten real match situations, each drawn on a court. Pick your shot and see why it works. Then learn the simple rules club players use to win more points.</p>
{quick("The core padel tactics: take the net together, because most points are won there; when both opponents are at the net, lob deep or play a soft ball at their feet; only go for a winner on an easy, high ball; play down the middle when they stand close; pick on the weaker player's backhand; and move as a pair, about 3 m apart. At club level most points end with an error, so keep the ball in play.", "2026-11-26")}
<p class="muted" style="margin-top:8px;font-size:.9rem">Last updated 26 Nov 2026. General coaching advice in our own words. You are Y, your partner P, opponents in orange, the yellow line is the ball.</p></div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="tc">
<div class="card"><h2 style="font-size:1.3rem;margin-bottom:4px">Padel tactics trainer</h2><p class="muted" style="margin-top:0">Read the situation, look at the court, pick a shot.</p><div id="tc-q"></div></div>
<aside class="result" id="tc-out" aria-live="polite"><h2>Your tactics score</h2><p id="tc-s"></p><p id="tc-m"></p><p class="wr-src">Next: <a href="{href("positioning.html")}" style="color:#e8f84a">Where to stand</a> · <a href="{href("bandeja-vs-vibora.html")}" style="color:#e8f84a">Bandeja vs víbora</a> · <a href="{href("fix-my-padel.html")}" style="color:#e8f84a">Fix my padel</a></p>
<div class="btns" style="margin:10px 0 0"><button class="btn ghost sm" type="button" id="tc-reset">Start again</button></div></aside>
</div></section>
<script>window.TACQ={json.dumps(tac_js, ensure_ascii=False)};</script>
{AD.format("tc-mid")}
<section><div class="wrap"><div class="sh"><h2>How do you win a point in padel?</h2><p class="muted">There are only three ways.</p></div><div class="grid">
<div class="card"><h3>1. The opponents make an unforced error</h3><p>The most common way at club level. Keep one more ball in play than them. Count yours with the <a href="{href("padel-match-tracker.html")}">match tracker</a>.</p></div>
<div class="card"><h3>2. You force an error</h3><p>Play at their feet, into the corners, and change speed and direction so they play under pressure.</p></div>
<div class="card"><h3>3. You hit a winner</h3><p>Only on easy balls: high, slow and near the net. On hard balls, be patient and reset.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What shot should I play? The quick tactics table</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">You are</th><th scope="col">Opponents are</th><th scope="col">Usually play</th></tr></thead><tbody>
<tr><td>At the back</td><td>At the net</td><td>Deep lob, or a soft low ball at their feet, then move up</td></tr>
<tr><td>At the back</td><td>At the back</td><td>Steady cross-court rally; move up on the first short ball</td></tr>
<tr><td>At the net</td><td>At the back</td><td>Deep volleys to the corners or at the feet; finish only high balls</td></tr>
<tr><td>At the net</td><td>At the net</td><td>Low, fast down the middle or at the body; lob if you have time</td></tr>
<tr><td>At the net, lobbed</td><td>Moving up</td><td>Bandeja or víbora deep; if you can't reach, go back together</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel tactics for doubles: 8 simple rules</h2></div><div class="grid">
<div class="card"><h3>Take the net</h3><p>The pair at the net wins most points. Serve and move up, and lob to win the net back.</p></div>
<div class="card"><h3>Consistency before power</h3><p>Fewer errors usually beats more winners. Medium pace, good placement.</p></div>
<div class="card"><h3>Don't rush forward</h3><p>Go to the net on a good lob or a short ball, not every time. Rushing tires you and leads to rushed shots.</p></div>
<div class="card"><h3>Find the weak spot</h3><p>Most players have a weaker backhand. Find who is weaker early and play to them.</p></div>
<div class="card"><h3>Use the middle</h3><p>When opponents stand close or both at the net, the middle causes confusion.</p></div>
<div class="card"><h3>Move them around</h3><p>Change direction and depth so they run and play off balance.</p></div>
<div class="card"><h3>Move as a pair</h3><p>Up and back together, about 3 m apart. Call "mine" or "yours". See <a href="{href("which-side-padel.html")}">which side to play</a>.</p></div>
<div class="card"><h3>Keep it simple</h3><p>Agree one or two plans before the match, such as "lob the left player" or "serve to the body".</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Mixed doubles padel tactics: what changes?</h2><p class="muted">Mixed padel (one man and one woman per pair) uses the same rules and the same court. A few tactics matter more.</p></div><div class="grid">
<div class="card"><h3>Pick sides by shots, not by gender</h3><p>Put the player with the stronger overhead and more power on the left, and the steadier player with the best returns on the right. Take the <a href="{href("which-side-padel.html")}">left or right side quiz</a> together.</p></div>
<div class="card"><h3>Don't only play to one player</h3><p>Hitting every ball to the same person is predictable, and a good player soon gets used to it. Play to the weaker shot (often a backhand or a high backhand volley), whoever has it.</p></div>
<div class="card"><h3>Lob more, smash less</h3><p>If one opponent has a big smash, lob deep to the other side, or lob over the player with the weaker overhead. Watch where your lobs win points.</p></div>
<div class="card"><h3>Cover the middle with a clear rule</h3><p>Agree who takes the middle ball before the match, for example "forehand takes it" or "the player who hit last takes it". See <a href="{href("padel-communication.html")}">partner calls</a>.</p></div>
<div class="card"><h3>Use soft balls at the feet</h3><p>Fast balls at a strong player's body come back fast. A slow, low ball at the feet makes any net player volley up.</p></div>
<div class="card"><h3>Be a team, not a coach</h3><p>Talk about the plan between games, not after every point. Short, positive calls keep both players playing freely.</p></div>
</div>
<p class="muted" style="margin-top:12px">Mixed padel is also a competition: in the UK, the LTA Padel County Championships run mixed draws, including 40+, 50+ and 60+ age groups.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Talk as a pair</h3><p>Mine, yours, switch, glass: <a href="{href("padel-communication.html")}">partner calls and the middle-ball decider</a>.</p></div>
<div class="card"><h3>Where to stand</h3><p>Distances from the net and the glass in every situation: <a href="{href("positioning.html")}">padel positioning</a>.</p></div>
<div class="card"><h3>Practise the shots</h3><p>Lobs, chiquitas and bandejas in the <a href="{href("drills.html")}">drills planner</a> and <a href="{href("shots.html")}">shot library</a>.</p></div>
<div class="card"><h3>Start with the serve</h3><p>Take the net from the first ball: <a href="{href("how-to-serve-padel.html")}">how to serve in padel</a>.</p></div>
<div class="card"><h3>Play big points calmly</h3><p>Nerves, mistakes and deciding points: <a href="{href("padel-mental-game.html")}">padel mental game and pressure plan</a>.</p></div>
</div></div></section>
<section><div class="wrap"><p class="muted" style="font-size:.9rem">Sources, checked 26 Nov 2026: The Padel School "How to win a padel point" (three ways to win a point; most recreational points end with unforced errors; feet, corners, change of pace; winners only on easy balls); HEAD "Padel tactics to improve your game" (consistency over power, controlled volleys, don't rush the net, find weaknesses and the weaker backhand, focus on one opponent, the middle, lob to take the net, communication); LTA Padel serve guide (serve to get to the net). Scenarios, court drawings and wording are our own. Distances match our <a href="{href("positioning.html")}">positioning guide</a>. Mixed doubles section added 29 Nov 2026: Wilson "Key tactics of padel" (play to weaknesses, lobs, the middle), The Padel School "How to choose your side in padel" (left side for overheads and power, right side for consistency and returns), LTA Padel "Padel for older people" (29 Apr 2026: County Championships 40+, 50+ and 60+ mixed draws).</p></div></section>'''
tc_faq = [
    ("What is the best tactic in padel?", "Take the net with your partner and keep the ball in play. Most points at club level end with an error, and the pair at the net wins most points. Lob deep to win the net back when the opponents have it."),
    ("What should I do when both opponents are at the net?", "Lob deep over them, or play a soft, low ball at their feet so they have to volley up. Then move forward with your partner."),
    ("When should I go for a winner in padel?", "Only on an easy ball: high, slow and near the net. On difficult balls, be patient and play a safe shot that resets the point."),
    ("Why hit down the middle in padel?", "A ball down the middle can make both opponents go for it or both leave it, and the net is lowest in the middle."),
    ("Should both padel players be at the net?", "Ideally yes, together. Move up and back as a pair about 3 m apart, so no gap opens down the middle."),
    ("What are the best tactics for mixed doubles padel?", "Choose sides by shots, not by gender: the stronger overhead on the left, the steadier returner on the right. Don't hit every ball to one player; play to the weaker shot, lob away from the bigger smash, and agree who takes the middle."),
    ("Should you always hit to the woman in mixed padel?", "No. It is predictable and good players soon get used to it. Play to whichever player has the weaker shot in that situation, and mix it up."),
    ("How do you beat better padel players?", "Cut your errors, lob a lot to keep them off the net, play to the weaker player's backhand, and keep the ball low and in the middle. Make them hit one more ball."),
]
page("padel-tactics.html", "Padel Tactics: What Shot Should I Play? 10-Scenario Trainer",
     "Padel tactics trainer: 10 match situations drawn on a court. Learn when to lob or hit at their feet, what to finish, using the middle and moving as a pair.",
     tc, tc_faq, "Padel tactics")

# ---------- 3. HOW TO GET BETTER AT PADEL: level-by-level guide (hub) ----------
LV = [
    ("new", "Just started (under 6 months)", "Level about 1 to 2.5",
     ["Learn the continental grip and a short, compact swing.", "Let the ball come off the back glass instead of hitting it early.", "Get a reliable underarm serve in, every time."],
     [("padel-grip.html", "Grip guide"), ("beginners.html", "Beginner's guide"), ("how-to-serve-padel.html", "How to serve"), ("rules.html", "Rules")],
     "Play 1 to 2 times a week. One short lesson or a beginners' session every few weeks helps a lot."),
    ("imp", "Improver (6 months to 2 years)", "Level about 2.5 to 3.5",
     ["Play steady cross-court rallies at medium pace.", "Volley from about 2 to 2.5 m off the net with the racket up.", "Start using the lob, and learn the bandeja."],
     [("fix-my-padel.html", "Fix my padel"), ("positioning.html", "Where to stand"), ("bandeja-vs-vibora.html", "Bandeja guide"), ("padel-training-plan.html", "4-week plan")],
     "Two sessions a week: one practice (drills) and one match. Track one match a month."),
    ("club", "Club player", "Level about 3.5 to 4.5",
     ["Win the net with lobs and soft balls at the feet.", "Make your bandeja deep and steady; add the víbora.", "Play patterns with your partner: who takes the middle, who covers the lob."],
     [("padel-tactics.html", "Tactics trainer"), ("padel-match-tracker.html", "Match tracker"), ("which-side-padel.html", "Which side?"), ("drills.html", "Drills planner")],
     "Two to three sessions a week. Track matches to find your biggest leak and drill it."),
    ("adv", "Strong player (4.5 and up)", "Level about 4.5 and up",
     ["Out-of-court play and smashes por 3 or por 4 when they are on.", "Vary serve spin and target on purpose.", "Plan tactics by opponent: who to target and how."],
     [("out-of-court-play.html", "Out-of-court play"), ("how-to-serve-padel.html", "Serve tracker"), ("padel-tactics.html", "Tactics"), ("padel-injuries.html", "Injury prevention")],
     "Three or more sessions a week, with fitness and recovery. Work with a coach on details."),
]
lv_btns = "".join(f'<button type="button" class="opt" data-v="{k}" aria-pressed="{"true" if i == 1 else "false"}">{e(n)}</button>' for i, (k, n, *_ ) in enumerate(LV))
def _lv(k, n, lvl, todo, tools, wk, i):
    tl = "".join(f'<li><a href="{href(f)}">{e(t)}</a></li>' for f, t in tools)
    return (f'<div class="card ig-p" data-lv="{k}"{"" if i == 1 else " hidden"}><h3>{e(n)} <span class="muted" style="font-weight:500;font-size:.9rem">({e(lvl)})</span></h3>'
            f'<p><strong>Work on these three things next:</strong></p><ol>' + "".join(f"<li>{e(t)}</li>" for t in todo) + '</ol>'
            f'<p><strong>Use these:</strong></p><ul class="ig-tools">{tl}</ul><p><strong>How often:</strong> {e(wk)}</p></div>')
ig_panels = "".join(_lv(*x, i) for i, x in enumerate(LV))
ig_rows = "".join(f'<tr><td>{e(n)}</td><td>{e(lvl)}</td><td>{e(todo[0])}</td></tr>' for k, n, lvl, todo, *_ in LV)
ig = f'''<header class="hero"><div class="wrap"><h1>How to get better at padel: a level-by-level guide.</h1>
<p class="lead">Pick your level and see the three things to work on next, which free tools to use, and how often to play.</p>
{quick("To get better at padel: work on one thing at a time, play at least twice a week (one practice session with drills and one match), and track your errors to see what to fix. New players should learn the grip, a short swing and playing off the back glass. Improvers should volley 2 to 2.5 m from the net and learn the lob and bandeja. Club players should win the net with lobs and play patterns with their partner.", "2026-11-26")}
<p class="muted" style="margin-top:8px;font-size:.9rem">Last updated 26 Nov 2026. General coaching advice in our own words.</p></div></header>
<section style="padding-top:10px"><div class="wrap" id="ig" style="max-width:860px">
<div class="card"><h2 style="font-size:1.3rem;margin-bottom:4px">What level are you?</h2><p class="muted" style="margin-top:0">Not sure? Take the 2-minute <a href="{href("level-calculator.html")}">level calculator</a>.</p>
<div class="opts" id="ig-pick" role="group" aria-label="Your padel level">{lv_btns}</div></div>
<div style="margin-top:14px" aria-live="polite">{ig_panels}</div>
</div></section>
{AD.format("ig-mid")}
<section><div class="wrap"><div class="sh"><h2>What should I work on at each padel level?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Stage</th><th scope="col">Level</th><th scope="col">First priority</th></tr></thead><tbody>{ig_rows}</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How can I improve at padel fast?</h2></div><div class="grid">
<div class="card"><h3>Repeat, repeat</h3><p>Short drills with many balls build habits faster than matches alone. Build a session in the <a href="{href("drills.html")}">drills planner</a>.</p></div>
<div class="card"><h3>Measure, don't guess</h3><p>Log one match in the <a href="{href("padel-match-tracker.html")}">match tracker</a>. The shot with the most errors is your next job.</p></div>
<div class="card"><h3>Fix one thing</h3><p>The <a href="{href("fix-my-padel.html")}">problem fixer</a> gives the cause, three fixes and a drill for 12 common problems.</p></div>
<div class="card"><h3>Follow a plan</h3><p>Turn it into four weeks with the <a href="{href("padel-training-plan.html")}">training plan generator</a>.</p></div>
<div class="card"><h3>Think tactics</h3><p>Better choices win points without better shots. Try the <a href="{href("padel-tactics.html")}">tactics trainer</a>.</p></div>
<div class="card"><h3>Play better players</h3><p>Join a <a href="{href("ladder.html")}">ladder</a> or an <a href="{href("americano.html")}">Americano</a>, take the odd <a href="{href("padel-lessons.html")}">lesson</a>, and warm up properly with the <a href="{href("warm-up.html")}">warm-up timer</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How long does it take to get good at padel?</h2></div>
<div class="card"><p>Padel is quick to start: most new players can rally in their first session, because the racket is short and the serve is underarm. Going from beginner to steady club level usually takes a year or two of playing twice a week. These are rough guides, not promises: lessons, fitness and playing other racket sports speed it up.</p></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Know your level</h3><p>Get a number from 1 to 7 with the <a href="{href("level-calculator.html")}">level calculator</a>.</p></div>
<div class="card"><h3>Right racket for your level</h3><p>Answer 6 questions in the <a href="{href("racket-finder.html")}">racket finder</a>.</p></div>
<div class="card"><h3>Pick your side</h3><p>Left or right? The <a href="{href("which-side-padel.html")}">side quiz</a> takes one minute.</p></div>
<div class="card"><h3>Brand new?</h3><p>Start with the <a href="{href("padel-beginner-plan.html")}">30-day padel beginner plan</a>: one task a day.</p></div>
</div></div></section>
<section><div class="wrap"><p class="muted" style="font-size:.9rem">Checked 26 Nov 2026 against: The Padel School "The power of repetition: how to improve padel fast"; LTA "Training tips to improve your padel skills"; Padel Browser "How to get better at padel". Level bands follow our <a href="{href("level-calculator.html")}">level calculator</a>. Priorities, timings and wording are general coaching advice in our own words.</p></div></section>'''
ig_faq = [
    ("How do I get better at padel?", "Work on one thing at a time, play at least twice a week (one practice and one match), track your errors to find what to fix, and take a lesson now and then."),
    ("How long does it take to get good at padel?", "Most people rally in their first session. Reaching steady club level usually takes a year or two of playing about twice a week, faster with lessons or a tennis or squash background."),
    ("What should a beginner padel player practise first?", "The continental grip, a short swing, a reliable underarm serve, and letting the ball come off the back glass before hitting it."),
    ("How often should I play padel to improve?", "Two sessions a week is a good start: one practice with drills and one match. Strong players add a third session plus fitness work."),
    ("Is it better to take padel lessons or just play?", "Both. Matches teach decisions; lessons and drills fix technique faster than matches alone. A lesson every few weeks plus regular games works well for most players."),
]
page("padel-improvement-guide.html", "How to Get Better at Padel: Level-by-Level Guide | Padel Glass Box",
     "How to get better at padel: pick your level and see the 3 things to work on next, which free tools to use and how often to play, from beginner to club level.",
     ig, ig_faq, "Improvement guide")

SKILL_PAGES = ["how-to-serve-padel.html", "padel-tactics.html", "padel-improvement-guide.html"]
