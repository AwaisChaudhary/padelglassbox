# ---------------- DEMAND RUN 10 (27 Nov 2026): smash guide + smash picker, chiquita guide + chiquita-or-lob picker ----------------
# Executed from demand6.py (shares page(), quick(), href(), e(), AD, go(), AFF_ATTR, AFF_NOTE, _bq2, _cards).

# ---------- 1. PADEL SMASH ----------
sm_steps = [
    ("Turn side-on at once", "As soon as you see the lob, turn your shoulders so your non-hitting shoulder points at the net. Turning first is what gives you time."),
    ("Move with crossover steps", "Go back with side or crossover steps, not by running backwards. Get behind the ball so you can hit it while moving forward."),
    ("Point at the ball", "Lift your free hand and point at the ball. Hold the racket up behind your head, ready, with a continental grip."),
    ("Hit high and in front", "Meet the ball at the highest point you can, a little in front of your head. A ball that drops low in front of you should be a bandeja, not a smash."),
    ("Snap and finish across", "Let the wrist and forearm turn over at contact for speed and topspin, and finish the racket across your body."),
    ("Get back to the net", "After the smash, move forward again at once. A good pair will often get the ball back off the glass."),
]
sm_types = [
    ("Flat smash", "A hard, flat hit aimed down the middle or at the feet. It does not leave the court, so it comes back off the back glass if the other pair waits for it. Hit it at an angle or at feet, not straight into the glass at speed."),
    ("Kick smash", "Heavy topspin so the ball bounces deep and kicks up high off the back glass. It keeps the other pair back and buys you time, rather than winning the point at once."),
    ("x3 (por tres)", "A topspin smash that bounces in the other court, hits the back glass and flies out over the side wall, which is 3 m high. That is where the name comes from. It needs a lot of power and a short lob."),
    ("x4 (por cuatro)", "A flat, hard smash hit steeply down from very close to the net, so it bounces high and goes out over the back wall (3 m glass plus 1 m mesh, 4 m in total). It is the hardest version. The names x3 and x4 are informal, and descriptions differ a little between sources."),
]
sm_err = [
    ("Smashing every lob", "Most lobs at club level are too deep to smash. Play a bandeja or a víbora and keep the net instead."),
    ("Hitting too hard", "A very hard flat smash into the back glass comes back fast and gives the other pair an easy ball. Placement beats speed."),
    ("Ball too low", "Waiting until the ball drops to head height, then trying to smash. Hit high, or change to a bandeja."),
    ("Running backwards", "Backpedalling face-on is slow and you lose balance. Turn first, then use side steps."),
    ("Forgetting your partner", "Call the ball ('mine' or 'yours'). On a lob down the middle, the player on the forehand side usually takes it."),
]
sm = f'''<header class="hero"><div class="wrap"><h1>Padel smash: how to smash in padel, and when not to.</h1>
<p class="lead">The smash is the shot everyone wants to hit and the one that loses club players the most points. Use the lob picker to see if this ball is a smash at all, then the aim map to see where each smash (flat, kick, x3, x4) should bounce, plus the technique, the rules and the speed.</p>
{quick("To smash in padel, turn side-on, move back with side steps, point at the ball and hit it high and a little in front of your head with a continental grip, then move forward to the net again. Only smash short lobs you can hit above your head while moving forward; on deeper lobs play a bandeja or víbora. A flat smash stays in the court and comes back off the glass, an x3 (por tres) bounces out over the 3 m side wall, and an x4 bounces out over the 4 m back wall. A hard club smash travels at about 120 to 135 km/h (75 to 84 mph). Coming from tennis? Smash less, closer to the net and at their feet, because a deep smash comes back off the glass.", "2026-12-31")}
<p class="muted" style="margin-top:12px">Jump to: <a href="#smp">lob picker</a> · <a href="#sam">aim map</a> · <a href="#how">technique</a> · <a href="#types">smash types table</a> · <a href="#rules">smash rules</a> · <a href="#speed">smash speed</a> · <a href="#mistakes">mistakes</a> · <a href="#fix">why smashes fail</a> · <a href="#smt">smash tracker</a> · <a href="#drills">smash drills</a> · <a href="#vs-tennis">padel vs tennis smash</a></p></div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="smp">
<div class="card"><h2 style="font-size:1.3rem;margin-bottom:4px">Smash or not? The lob picker</h2><p class="muted" style="margin-top:0">Four questions about the lob coming at you.</p>
{_bq2("smp", "dep", "How deep is the lob?", [("short", "Short, near the net"), ("mid", "Around the service line"), ("deep", "Deep, near the back glass")], "mid")}
{_bq2("smp", "ht", "Where can you meet it?", [("high", "Well above my head"), ("head", "Around head height")], "high")}
{_bq2("smp", "bal", "Your balance", [("fwd", "Moving forward or still"), ("back", "Moving backwards")], "fwd")}
{_bq2("smp", "out", "Can players run outside on this court?", [("y", "Yes, there are door openings"), ("n", "No / not sure")], "n")}</div>
<aside class="result" id="smp-out" aria-live="polite"><h2 id="smp-h"></h2><p id="smp-p"></p><p id="smp-t" class="wr-src"></p></aside>
</div></section>
<section style="padding-top:0" id="sam"><div class="wrap"><div class="sh"><h2>Where should you aim a padel smash? The aim map</h2><p class="muted">Pick a smash. The map shows where you hit it from, where it should bounce on their side and where the ball goes next.</p></div>
<div class="grid" style="align-items:start;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
<div class="card"><div class="seg" id="sam-t" role="group" aria-label="Type of smash" style="background:var(--deep);flex-wrap:wrap"><button type="button" data-v="flat" aria-pressed="true">Flat</button><button type="button" data-v="kick" aria-pressed="false">Kick</button><button type="button" data-v="x3" aria-pressed="false">x3 (por tres)</button><button type="button" data-v="x4" aria-pressed="false">x4 (por cuatro)</button></div>
<svg id="sam-svg" viewBox="0 0 240 330" role="img" aria-labelledby="sam-cap" style="width:100%;max-width:340px;display:block;margin:14px auto 0">
<rect x="20" y="20" width="200" height="290" fill="#1e46c8" rx="2"/>
<rect x="20" y="20" width="200" height="200" fill="none" stroke="#7a8ba8" stroke-width="4"/>
<g stroke="#fff" stroke-width="1.5" fill="none"><line x1="20" y1="81" x2="220" y2="81"/><line x1="120" y1="81" x2="120" y2="310"/><line x1="20" y1="290" x2="220" y2="290"/></g>
<line x1="12" y1="220" x2="228" y2="220" stroke="#e4eef6" stroke-width="3"/>
<text x="20" y="12" font-size="9" fill="#4d5d80">Their back wall (glass + mesh, 4 m)</text>
<text x="120" y="76" text-anchor="middle" font-size="8" fill="#e4eef6">their service line</text>
<text x="120" y="232" text-anchor="middle" font-size="8" fill="#e4eef6">net</text>
<text x="120" y="324" text-anchor="middle" font-size="9" fill="#4d5d80">Your half (you hit from the yellow dot)</text>
<text x="8" y="120" font-size="8" fill="#4d5d80" transform="rotate(-90 8 120)" text-anchor="middle">side wall</text>
<g id="sam-dyn"></g></svg>
<p id="sam-cap" class="muted" style="font-size:.85rem;text-align:center;margin:6px 0 0">Top view, to scale: their 10 x 10 m half and the first 4.5 m of yours. Yellow ring = where to bounce it. Dashed = path after the bounce.</p></div>
<aside class="result" id="sam-out" aria-live="polite" style="margin:0"><h2 id="sam-h"></h2><div class="tbl"><table><tbody id="sam-rows"></tbody></table></div></aside>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Zones are a guide drawn from coaching sources, not fixed rules: right-handed player hitting from the left of the court. Cross-court x3s are the usual choice. How to read the lob first: <a href="#smp">lob picker</a>. Court sizes: <a href="{href("court-dimensions.html")}">padel court dimensions</a>.</p></div></section>
<section style="padding-top:0" id="how"><div class="wrap"><div class="sh"><h2>How do you hit a smash in padel?</h2><p class="muted">Six steps. Same grip as your volley: see the <a href="{href("padel-grip.html")}">grip guide</a>.</p></div>
<div class="grid">{_cards(sm_steps, "Step")}</div></div></section>
{AD.format("sm-mid")}
<section id="types"><div class="wrap"><div class="sh"><h2>Types of padel smash: flat, kick, x3 and x4</h2><p class="muted">From the most common to the hardest.</p></div>
<div class="grid">{_cards(sm_types)}</div>
<div class="tbl" style="margin-top:16px"><table><caption class="muted" style="text-align:left;padding-bottom:6px">Padel smash types compared</caption><thead><tr><th>Smash</th><th>Hit it from</th><th>Bounce it</th><th>Spin</th><th>What happens next</th></tr></thead><tbody>
<tr><td>Flat</td><td>Inside your service box, ball well above your head</td><td>Middle of their service box or at the feet of the nearer player</td><td>Little</td><td>Stays in. Comes back off the back glass if they wait for it, so angle and placement matter more than speed.</td></tr>
<tr><td>Kick</td><td>Around your service line</td><td>Near their service line, deep</td><td>Heavy topspin</td><td>Kicks up high off the back glass. Keeps them back and buys you time; rarely a winner.</td></tr>
<tr><td>x3 (por tres)</td><td>Close to the net, short comfortable lob</td><td>About 1 m before their service line, towards the side, 1 to 2 m from the side fence</td><td>Topspin, face a little open</td><td>Hits the back glass near the corner and flies out over the 3 m side wall. Can be chased outside where out-of-court play is allowed.</td></tr>
<tr><td>x4 (por cuatro)</td><td>Very close to the net</td><td>Close to the net on their side, driven steeply down</td><td>Flat and hard</td><td>Bounces high and leaves over the back wall (3 m glass + 1 m mesh). A point won on every court.</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Which overhead when, in one line: short and high = flat smash, x3 or x4; around the service line = kick smash or víbora; head height or moving back = <a href="{href("bandeja-vs-vibora.html")}">bandeja</a>; deep near the glass = bandeja or let it come off the glass. The rulo (a topspin smash aimed at the side fence) is covered in the <a href="{href("shots.html")}">shot library</a>.</p></div></section>
<section style="padding-top:0" id="rules"><div class="wrap"><div class="sh"><h2>Padel smash rules: what is allowed?</h2><p class="muted">The calls that matter most on a smash, from the FIP Rules of Padel (in force 1 Jan 2026).</p></div>
<div class="tbl"><table><thead><tr><th>What happens on your smash</th><th>Call</th><th>FIP rule</th></tr></thead><tbody>
<tr><td>It bounces on their side, then leaves over the back wall (x4)</td><td>Your point on every court, even where out-of-court play is allowed</td><td>13.1(e)</td></tr>
<tr><td>It bounces, then leaves over the side wall or through a door (x3)</td><td>Your point if out-of-court play is off; if it is on, they may run out and play it before the 2nd bounce outside</td><td>13.1(d), 13.1(e)</td></tr>
<tr><td>It hits their glass or fence before bouncing on the ground</td><td>You lose the point</td><td>13.1</td></tr>
<tr><td>It hits an opponent before bouncing</td><td>You win the point</td><td>13.1</td></tr>
<tr><td>It bounces, kicks off their glass and spins back over the net to your side</td><td>Good shot: they may reach over the net to play it, if they touch nothing</td><td>14.1(g)</td></tr>
<tr><td>Your racket, body or clothes touch the net on the follow-through while the ball is in play</td><td>You lose the point</td><td>13.1(a)</td></tr>
<tr><td>You hit the ball before it has crossed the net to your side</td><td>You lose the point</td><td>13.1(f)</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Aiming at an opponent is legal, but most players aim at the feet or the gap, not the head: see <a href="{href("padel-etiquette.html")}">padel etiquette</a>. More calls: <a href="{href("out-of-court-play.html")}">out-of-court play</a>, <a href="{href("wall-rules.html")}">wall rules</a>, <a href="{href("net-rules.html")}">net rules</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What is an x3 smash in padel, and how do you hit one?</h2></div>
<div class="grid">
<div class="card"><h3>Pick the right ball</h3><p>Only a comfortable, short lob that you can hit at full stretch. The closer you are to the net, the easier it is. From further back you need much more topspin.</p></div>
<div class="card"><h3>Aim for the bounce</h3><p>Aim to bounce the ball about a metre before the other pair's service line, so it hits the back glass high and near the corner and flies out over the side wall. Cross-court is easier than down the line.</p></div>
<div class="card"><h3>Jump and brush up</h3><p>Jump, hit as high as you can with the face a little open, and brush up and over the ball for topspin, finishing across your hip.</p></div>
<div class="card"><h3>It is not always a winner</h3><p>On courts with door openings and space outside, the other pair may run out and play the ball back before it bounces again. Rules: <a href="{href("out-of-court-play.html")}">out-of-court play</a>.</p></div>
</div></div></section>
<section style="padding-top:0" id="speed"><div class="wrap"><div class="sh"><h2>How fast is a padel smash?</h2><p class="muted">Measured with a radar gun on 44 players (Kinesiology, 2019).</p></div>
<p style="max-width:760px">A hard padel smash from a good club player travels at about <strong>120 to 135 km/h</strong> (75 to 84 mph) off the racket. In the one published radar study we found, semi-professional players averaged 133 km/h and amateurs 125 km/h when nobody was on the other side. With opponents at the net, both groups hit slower and aimed more: 121 km/h and 105 km/h.</p>
<div class="tbl"><table><thead><tr><th>Players</th><th>No opponents</th><th>With opponents</th></tr></thead><tbody>
<tr><td>Semi-professional (14 players)</td><td>133 km/h (83 mph)</td><td>121 km/h (75 mph)</td></tr>
<tr><td>Amateur (30 players)</td><td>125 km/h (77 mph)</td><td>105 km/h (65 mph)</td></tr>
</tbody></table></div>
<div class="card" id="smspd" style="margin-top:16px"><h3><label for="smspd-in">Smash speed converter</label></h3><p class="muted" style="margin-top:0">Type a speed from a radar app or a speed-test event. See it in mph and m/s, how long the ball takes to cross 10 m (about net to back glass), and how it compares with the study.</p>
<div class="gen-nums"><div class="q"><input class="search" id="smspd-in" type="number" min="20" max="250" step="1" value="110" inputmode="numeric" aria-label="Smash speed"></div>
<div class="q"><div class="seg" id="smspd-u" role="group" aria-label="Unit" style="background:var(--deep)"><button type="button" data-v="kmh" aria-pressed="true">km/h</button><button type="button" data-v="mph" aria-pressed="false">mph</button></div></div></div>
<p id="smspd-out" aria-live="polite" style="font-weight:600;margin-top:10px"></p></div>
<p class="muted" style="margin-top:12px">Why it matters: at 120 km/h the ball covers 10 m in about 0.3 seconds, which is why a defender stands back and lets the <a href="{href("padel-back-glass.html")}">back glass</a> slow the ball down. Speed is not everything: placement and topspin decide whether a smash goes out for an x3. How to defend one: <a href="{href("padel-defence.html")}">defence picker</a>. Rackets built for power: <a href="{href("control-vs-power-padel-racket.html")}">control vs power test</a>.</p>
<p class="muted" style="margin-top:8px;font-size:.9rem">Source, checked 29 Nov 2026: Rivilla-García J, Muñoz Moreno A, Lorenzo Calvo J, van den Tillaar R, Navandar A. "Influence of the opposition on overhead smash velocity in padel players". Kinesiology 51(2): 206-212, 2019 (radar gun; 14 semi-professional and 30 amateur players; means 133.1, 124.6, 120.7 and 104.5 km/h). One study only: pro tour speeds are not officially published, so treat other numbers you see online with care. mph and timings are our own conversion.</p></div></section>
<section style="padding-top:0" id="mistakes"><div class="wrap"><div class="sh"><h2>Common smash mistakes</h2></div><div class="grid">{_cards(sm_err)}</div>
<p class="muted" style="margin-top:14px">Smash drill, "call it": a partner feeds lobs of different depths. Before contact, call out "smash", "bandeja" or "víbora", then play that shot. After each one, run back to the net and touch it with your racket. Start with 10 short lobs, then mix in deep ones. Build a full session in the <a href="{href("drills.html")}">drills planner</a>. Overhead options compared: <a href="{href("bandeja-vs-vibora.html")}">bandeja vs víbora vs smash</a>. Facing smashes? See <a href="{href("padel-back-glass.html")}">playing off the back glass</a> and <a href="{href("padel-lob.html")}">how to hit a lob</a> they can't smash.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 27 Nov 2026: Padel Browser "How to hit a smash in padel" (27 May 2026: when to smash vs bandeja or víbora, flat, kick, por tres and por cuatro, sideways turn, crossover step, continental grip, mistakes, decision drill); Nox "How to hit a 3-metre smash in padel" (bounce about 1 m before the service line, rebound near the back corner, short comfortable lob, open face, topspin, opponents may play it outside if the court allows); FIP Rules of Padel (out-of-court play). Checked 9 Dec 2026 for the aim map and types table: Bounce "Padel smash" (11 Jul 2026: flat from inside the service box, kick near the service line, por tres hits the side wall 2 to 3 m up and lands 1 to 2 m from the side fence); All For Padel "Variations of the smash" (10 Oct 2023: x3 with extra spin, x4 close to the net hit hard into the ground); Padel.fyi "Por cuatro" (flat smash from very close to the net, out over the 3 m glass plus 1 m mesh); FIP Rules of Padel 2026 (rules table). Advice in our own words; the picker and aim map are our own summaries.</p></div></section>'''
sm += f'''<section style="padding-top:0" id="fix"><div class="wrap"><div class="sh"><h2>Why does my padel smash fail? Five causes and the fix</h2><p class="muted">Find your miss in the left column. Most failing smashes come from the set-up, not from a lack of power.</p></div>
<div class="tbl"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Lots of spin is missing; the ball goes flat into the net or long</td><td>Forehand (eastern) grip, which blocks the forearm turn at contact</td><td>Use the continental grip, the same as your volley. Check it in the <a href="{href("padel-grip.html")}">grip guide</a>.</td></tr>
<tr><td>You swing as hard as you can and still mis-hit</td><td>Tense arm and shoulders: the swing gets short and slow</td><td>Hold the racket loosely and speed up only at contact. Aim for placement, not maximum speed.</td></tr>
<tr><td>Your arm does all the work and you feel it in the shoulder</td><td>Facing the net instead of turning side-on, so hips and shoulders cannot rotate</td><td>Turn side-on as soon as you see the lob. More on shoulder load: <a href="{href("padel-shoulder-pain.html")}">padel shoulder pain</a>.</td></tr>
<tr><td>Ball into the net, or a weak smash that sits up</td><td>Contact too low or too far to the side of your body</td><td>Meet it above and a little in front of your head with the arm long. If the ball has dropped to head height, play a <a href="{href("bandeja-vs-vibora.html")}">bandeja</a>.</td></tr>
<tr><td>Your x3 hits the back glass and drops back into their court</td><td>The bounce is too close to their glass, so the ball has no room to climb</td><td>Bounce it earlier: about 1 m before their service line, towards the side. See the <a href="#sam">aim map</a>.</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Court speed matters too: on a slow court or with old, soft balls an x3 rarely leaves the court, so a placed flat smash or a bandeja is often the better choice.</p></div></section>
<section style="padding-top:0" id="smt"><div class="wrap"><div class="sh"><h2>Padel smash tracker: which smash works for you?</h2><p class="muted">In practice or a friendly match, pick the smash you tried, then tap what happened. The tracker shows your success rate for each smash, your best run and what to fix first. Saved on this device only.</p></div>
<div class="grid" style="align-items:start;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
<div class="card"><h3 style="margin-bottom:6px">Which smash did you hit?</h3>
<div class="seg" id="smt-type" role="group" aria-label="Which smash did you hit?" style="background:var(--deep);flex-wrap:wrap"><button type="button" data-v="flat" aria-pressed="true">Flat</button><button type="button" data-v="kick" aria-pressed="false">Kick</button><button type="button" data-v="x3" aria-pressed="false">x3</button><button type="button" data-v="x4" aria-pressed="false">x4</button></div>
<h3 style="margin:14px 0 6px">What happened?</h3>
<div class="seg" role="group" aria-label="Result of the smash" style="background:var(--deep);flex-wrap:wrap"><button type="button" data-smt="win">Won the point or a weak reply</button><button type="button" data-smt="back">Came back easily off the glass</button><button type="button" data-smt="net">Into the net</button><button type="button" data-smt="wall">Hit their glass or fence first, or out</button><button type="button" data-smt="low">Too low: should have been a bandeja</button></div>
<div class="seg" role="group" aria-label="Tracker controls" style="background:var(--deep);flex-wrap:wrap;margin-top:10px"><button type="button" id="smt-undo">Undo last</button><button type="button" id="smt-reset">Start again</button></div></div>
<aside class="result" aria-live="polite" style="margin:0"><h2 id="smt-h">Log your first smash</h2><div class="tbl"><table><tbody id="smt-rows"></tbody></table></div><p id="smt-tip" class="wr-src" style="margin-top:10px"></p></aside>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">"Good" means you won the point or forced a weak reply that you could finish. Our own practice target, not an official standard: 7 in 10 good flat or kick smashes before you try x3s in matches. Why kick smashes rarely win at once: see <a href="#types">smash types</a>. How often smashes win at pro level: <a href="{href("shots.html")}#shot-win">smash or bandeja in numbers</a>.</p></div></section>
<section style="padding-top:0" id="drills"><div class="wrap"><div class="sh"><h2>Padel smash drills: five ways to practise</h2><p class="muted">All need a partner or coach to feed lobs. Use the tracker above to count each set.</p></div>
<div class="tbl"><table><thead><tr><th scope="col">Drill</th><th scope="col">How it works</th><th scope="col">Sets</th><th scope="col">Trains</th></tr></thead><tbody>
<tr><td>Close to far</td><td>Start a metre or two from the net with easy, high feeds. After every few good smashes, take a step back, until you reach your service line.</td><td>3 x 8 smashes</td><td>Timing, a relaxed swing, reading depth</td></tr>
<tr><td>Target smashes</td><td>Put two markers on their side: one at the feet of the net player, one for the x3 bounce (about 1 m before the service line, near the side). Aim every smash at a marker and count hits.</td><td>10 to 15 per set</td><td>Placement over power</td></tr>
<tr><td>Call it</td><td>The feeder mixes short and deep lobs. Before contact, call "smash", "bandeja" or "víbora", then play that shot.</td><td>15 lobs, then swap</td><td>Choosing the right overhead</td></tr>
<tr><td>Smash and recover</td><td>After each smash, run forward and touch the net with your racket before the next feed.</td><td>3 x 6 smashes</td><td>Getting back to the net</td></tr>
<tr><td>Live finish</td><td>Two against one: the pair at the back lobs, you must finish short lobs and play a bandeja on deep ones. Point ends on a winner or an error.</td><td>First to 7 points</td><td>Smashing under pressure</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Use new balls for x3 practice; old balls bounce lower and hide your progress. Put the drills into a full session with the <a href="{href("drills.html")}">padel drills planner</a>, and warm up the shoulder first: <a href="{href("warm-up.html")}">padel warm-up</a>.</p>
<p class="muted" style="margin-top:12px;font-size:.9rem">Sources, read 25 Dec 2026: TennisTonic "How to fix your failing padel smash" (25 Aug 2026: eastern grip, too much force, facing forward, contact to the side, x3 bounce too close to the glass, slow courts, start close and move back); PadelPoint guides on smash accuracy, the three-metre smash and the controlled smash (markers on court, 10 to 15 smashes per set, start near the net and move back, use new balls, power over technique as a common mistake, contact height); Padel Browser "Best padel drills" (8 Jun 2026: lob and smash or bandeja rotation, 15 lobs then rotate, recovery to the centre). Drill set-ups, the table and the tracker are our own; set sizes are a suggestion.</p></div></section>'''
# 31 Dec 2026 striking distance 3rd pass: padel smash vs tennis smash (#vs-tennis) + tennis habit switcher (#tsm)
TSM = {
 "every": ("Smash only the short lobs", "In tennis almost every short ball in the air is a smash. In padel, smash only lobs you can meet well above your head while standing still or moving forward, usually near the net. On deeper lobs, or when you are moving back, play a bandeja or a víbora and keep the net.", "Call it before you hit: in practice, say 'smash' or 'bandeja' out loud before contact on every lob.", ("bandeja-vs-vibora.html", "bandeja vs víbora")),
 "hard": ("Hit at about 70% and place it", "A flat smash that stays inside the court hits their back glass and comes back, often high enough for them to attack. A placed smash at the feet or into the gap usually does more than full power. Use full power only when you are close to the net and sure it ends the point.", "Smash at three-quarter pace at a marker by the feet of their net player, 10 times in a row.", ("#fix", "why padel smashes fail")),
 "deep": ("Aim at their feet or the middle, not deep", "In tennis a deep smash into the corner is a winner because nothing stops the ball. In padel a deep, flat smash meets the glass and sits up. Aim down at the feet of the nearer player or through the middle, or bounce a kick smash or x3 on purpose.", "Use the aim map above and count how many smashes land in the target zones.", ("#sam", "padel smash aim map")),
 "back": ("From the back, play it safe", "Tennis players often smash from far back and get away with it in friendly games. In padel a smash from deep gives their pair time to let it hit the glass and attack. From behind your service line, hit a controlled overhead deep, or play it low at their feet, and move forward.", "Close-to-far drill: step back after every few smashes and switch to a bandeja once you pass your service line.", ("#drills", "padel smash drills")),
 "grip": ("Keep the continental grip", "Use the same continental grip as your volley and bandeja, so you never change grip between overheads. A forehand (eastern) grip blocks the forearm turn at contact and costs spin and control.", "Hold the racket like a hammer on its edge and hit 10 easy overheads without moving your hand.", ("padel-grip.html", "how to hold a padel racket")),
 "stay": ("Move forward after the smash", "In tennis you can admire a smash that wins. In padel good players often get it back off the glass, so walk forward to the net as soon as you have hit, ready to volley.", "Smash and recover drill: touch the net with your racket after every smash before the next feed.", ("#drills", "padel smash drills")),
}
TSM_OPTS = [("every", "I smash every lob"), ("hard", "I hit flat, as hard as I can"), ("deep", "I aim deep into the corners"), ("back", "I smash from the back of the court"), ("grip", "I change to my forehand grip"), ("stay", "I watch it after I hit it")]
sm += f'''<section style="padding-top:0" id="vs-tennis"><div class="wrap"><div class="sh"><h2>Padel smash vs tennis smash: what changes?</h2><p class="muted">Quick answer: the swing looks the same, but the result does not. In tennis a hard, deep smash is usually a winner because nothing stops the ball. In padel the back glass sends it back, so you smash less often, closer to the net, with more placement than power, and aim at the feet or the middle instead of the corners.</p></div>
<div class="card" style="padding:14px 18px;overflow-x:auto"><svg viewBox="0 0 640 316" role="img" aria-labelledby="vt-t vt-d" style="width:100%;min-width:520px;height:auto;display:block">
<title id="vt-t">Side view of a hard flat smash on a padel court and a tennis court, to scale</title><desc id="vt-d">On the padel court the ball bounces and hits the 3 m back glass 10 m behind the net, then comes back. On the tennis court the ball bounces and keeps going past the baseline, 11.9 m behind the net.</desc>
<g font-family="Onest, sans-serif" font-size="13" fill="currentColor">
<text x="20" y="22" font-weight="700">Padel</text>
<line x1="40" y1="130" x2="340" y2="130" stroke="currentColor" stroke-width="2"/>
<rect x="38" y="104" width="4" height="26" fill="currentColor"/><text x="46" y="100">net 0.88 m</text>
<rect x="338" y="40" width="6" height="90" fill="#7fb3e6"/><rect x="338" y="10" width="6" height="30" fill="none" stroke="currentColor" stroke-dasharray="3 3"/>
<text x="352" y="70">back glass 3 m</text><text x="352" y="30">mesh to 4 m</text>
<path d="M70 46 L235 130 L338 72" fill="none" stroke="#e7d24a" stroke-width="3"/>
<path d="M338 72 Q300 40 250 70" fill="none" stroke="#e7d24a" stroke-width="3" stroke-dasharray="6 5"/>
<circle cx="70" cy="46" r="5" fill="#e7d24a"/>
<text x="130" y="152">10 m from net to glass: the ball comes back</text>
<text x="20" y="182" font-weight="700">Tennis</text>
<line x1="40" y1="285" x2="397" y2="285" stroke="currentColor" stroke-width="2"/><line x1="397" y1="285" x2="620" y2="285" stroke="currentColor" stroke-width="2" stroke-dasharray="4 4"/>
<rect x="38" y="258" width="4" height="27" fill="currentColor"/><text x="46" y="254">net 0.914 m</text>
<rect x="395" y="277" width="4" height="8" fill="currentColor"/><text x="400" y="272">baseline</text>
<path d="M70 201 L270 285 L470 214" fill="none" stroke="#e7d24a" stroke-width="3"/>
<circle cx="70" cy="201" r="5" fill="#e7d24a"/>
<text x="130" y="308">11.9 m to the baseline, then open space: winner</text>
</g></svg>
<p class="muted" style="margin:6px 0 0;font-size:.9rem">Our own drawing, lengths to scale (30 px per metre). Ball paths are a sketch, not measured.</p></div>
<div class="tbl" style="margin-top:18px"><table><thead><tr><th scope="col"></th><th scope="col">Tennis smash</th><th scope="col">Padel smash</th></tr></thead><tbody>
<tr><td>Net height in the middle</td><td>0.914 m (3 ft)</td><td>0.88 m (2 ft 10.6 in)</td></tr>
<tr><td>Net height at the side</td><td>1.07 m at the posts</td><td>0.92 m at the posts</td></tr>
<tr><td>Net to the end of the court</td><td>11.89 m to the baseline, then open run-off</td><td>10 m to the back glass</td></tr>
<tr><td>What a hard, deep smash does</td><td>Usually a winner if it lands in</td><td>Hits the glass and comes back, often high, unless it leaves the court (x3, x4)</td></tr>
<tr><td>When to smash</td><td>Almost any short ball in the air</td><td>Only short lobs you meet high, standing still or moving forward; otherwise a bandeja or víbora</td></tr>
<tr><td>Best target</td><td>Open court, deep corners</td><td>Feet of the nearer player, the middle, or a kick, x3 or x4 bounce</td></tr>
<tr><td>Power</td><td>Pace wins the point</td><td>Placement wins: about 70% pace, full power only close to the net</td></tr>
<tr><td>After the smash</td><td>Point is often over</td><td>Move forward to the net: good pairs get it back off the glass</td></tr>
</tbody></table></div>
<div class="quiz" id="tsm" style="margin-top:18px">
<div class="card">
<h3 style="font-size:1.25rem;margin-bottom:4px">Tennis to padel smash: habit switcher</h3><p class="muted" style="margin-top:0">Pick the tennis habit that costs you points on the padel court. You get the padel version, why it works, and one drill.</p>
{_bq2("tsm", "h", "Your tennis smash habit", TSM_OPTS, "every")}
</div>
<aside class="result" id="tsm-out" aria-live="polite"><span class="pill b">Padel version</span>{"".join(f'<div data-tsm-r="{k}"{"" if k == "every" else " hidden"}><h2 style="margin-top:10px">{e(v[0])}</h2><p>{e(v[1])}</p><p><strong>Drill:</strong> {e(v[2])}</p><p class="wr-src">More: <a href="{v[3][0] if v[3][0].startswith("#") else href(v[3][0])}">{e(v[3][1])}</a></p></div>' for k, v in TSM.items())}</aside>
</div>
<div class="card" style="margin-top:18px"><h3>How we check this section</h3><p class="muted">Last checked 31 Dec 2026 by the Padel Glass Box team. Net heights and court lengths: FIP Rules of Padel (2026) and the ITF Rules of Tennis, as on our <a href="{href("court-dimensions.html")}">padel court dimensions</a> and <a href="{href("tennis-court-dimensions.html")}">tennis court dimensions</a> pages. Coaching points, in our own words, where at least two of these agree: The Padel School "Why the tennis smash doesn't work in padel"; Padel Browser "How to hit a smash in padel" (27 May 2026: 70% pace, smash short lobs, continental grip, aim at the feet or middle); Padel USA "The most common padel mistakes" (Nov 2026: smashing every lob, hitting hard from the back); LTA Padel "Common beginner padel mistakes" (26 Nov 2026: a smash that rebounds high off the glass); TennisTonic on the failing smash (Aug 2026: eastern grip). The habit switcher and drills are our own coaching rules of thumb. Coming from tennis? Racket advice too: <a href="{href("padel-racket-for-tennis-players.html")}">padel racket for tennis players</a>.</p></div>
</div></section>'''
sm_faq = [
    ("How do you smash in padel?", "Turn side-on early, move back with side steps, point at the ball, hit it high and slightly in front of your head with a continental grip, snap the wrist over and finish across your body. Then move back to the net."),
    ("When should you smash in padel?", "Only on short lobs you can hit well above your head while moving forward or standing still. For deep lobs, or when you are moving backwards, play a bandeja or a víbora."),
    ("What is an x3 in padel?", "An x3 (por tres) is a topspin smash that bounces in the other court, hits the back glass and goes out over the 3 m side wall. It is very hard to return unless the court allows players to run outside."),
    ("What is an x4 in padel?", "An x4 (por cuatro) is a smash that bounces and goes out over the back wall, which is glass plus mesh, about 4 m high. It is the hardest smash to hit."),
    ("Why does my smash come back in padel?", "A flat smash stays inside the court, so the ball hits the back glass and comes back for the other pair. Aim at their feet or at an angle, or use topspin, instead of hitting straight and hard into the glass."),
    ("How fast is a padel smash?", "About 120 to 135 km/h (75 to 84 mph) for strong players. A 2019 radar study in Kinesiology measured 133 km/h for semi-professionals and 125 km/h for amateurs with no opponents, and 121 and 105 km/h with opponents at the net."),
    ("What is a fast smash speed in padel for an amateur?", "In the same study, amateurs averaged about 125 km/h when free to hit and 105 km/h in a game-like drill with opponents. Over 120 km/h in a real point is a hard smash for a club player."),
    ("Where should you aim a smash in padel?", "It depends on the smash. Aim a flat smash at the middle of their service box or at the feet of the nearer player. Bounce a kick smash deep near their service line. For an x3, bounce it about 1 m before their service line towards the side, and for an x4 drive it down hard close to the net. Never aim straight into the back glass at speed."),
    ("Is an x4 always a winner in padel?", "Yes, if it bounces correctly on their side first. Under FIP rule 13.1(e) a ball that leaves over the back wall after a correct bounce wins the point for the hitter, even on courts where players may run outside. An x3 over the side wall can be chased where out-of-court play is allowed."),
    ("Can you smash at your opponent in padel?", "Yes. If your smash hits an opponent before it bounces, you win the point (FIP rule 13.1). Most players aim at the feet or the gap between the two players rather than the head, which is also more effective."),
    ("What happens if your smash hits the fence before it bounces?", "You lose the point. Your shot must bounce on the ground on their side before it touches their glass or metal fence (FIP rule 13.1)."),
    ("What is the difference between an x3 and an x4?", "An x3 (por tres) bounces, hits the back glass and leaves over the 3 m side wall, using topspin and an angle. An x4 (por cuatro) is hit flat and steeply down from close to the net, so it bounces high and leaves over the 4 m back wall."),
    ("What are good padel smash drills?", "Start close to the net with easy feeds and move back a step at a time; aim 10 to 15 smashes per set at markers on the other side; mix short and deep lobs and call smash, bandeja or víbora before you hit; and run back to touch the net after every smash. Log each set in a tracker to see which smash works."),
    ("Why does my padel smash go into the net?", "Usually because you meet the ball too low or too far to the side of your body. Move back early with side steps so you can hit it above and a little in front of your head. If the ball has already dropped to head height, play a bandeja instead."),
    ("Why does my x3 not go out of the court?", "The bounce is too close to their back glass, so the ball has no room to climb, or there is too little topspin. Bounce it about 1 m before their service line towards the side. On slow courts or with old balls, even a good x3 may stay in."),
    ("What grip should I use to smash in padel?", "The continental grip, the same one you use for volleys and the bandeja. A forehand (eastern) grip blocks the forearm turn at contact, so you lose spin and control."),
    ("Is a padel smash the same as a tennis smash?", "The swing is much the same, but the tactics are not. In tennis a hard, deep smash usually wins the point. In padel the back glass sends it back, so you smash less often, closer to the net, at about 70% pace, and aim at the feet or the middle instead of the corners."),
    ("Why does my tennis smash come back in padel?", "Because a flat smash that stays in the court hits the back glass, 10 m behind the net, and bounces back towards the other pair, often at a height they can attack. Smash at their feet or into the gap, or use a kick smash or an x3 that leaves the court."),
    ("Is the padel net lower than the tennis net?", "Yes, a little. A padel net is 0.88 m high in the middle and 0.92 m at the posts (FIP). A tennis net is 0.914 m in the middle and 1.07 m at the posts (ITF). The difference in the middle is only about 3 cm; at the sides it is about 15 cm."),
    ("Should tennis players smash every lob in padel?", "No. Smash only short lobs you can hit well above your head while standing still or moving forward. On deeper lobs, or when you are moving back, a bandeja or víbora keeps you at the net. Smashing every lob is one of the most common mistakes of players coming from tennis."),
    ("Bandeja or smash: which is better?", "Neither is better; they do different jobs. The bandeja keeps you at the net safely on a deeper lob. The smash is for short, easy lobs you can finish."),
]
page("padel-smash.html", "Padel Smash: How to Smash in Padel (x3, x4, Kick)",
     "Padel smash guide: how to smash in padel in 6 steps, where to aim flat, kick, x3 and x4 smashes (aim map), the smash rules, speed and a lob picker.",
     sm, sm_faq, "Padel smash")

# ---------- 2. CHIQUITA ----------
# 26 Dec 2026 striking distance 2nd pass: answering a chiquita at the net (#answer): helper #cqa + 12-case table + drills + 4 FAQs
CQ_H = [("high", "Above the net (it sat up)"), ("level", "About net height"), ("low", "Below the net, knee height"), ("feet", "At my feet (half-volley)")]
CQ_O = [("both", "Both coming in"), ("one", "One coming in, one back"), ("back", "Both staying back")]
CQ_A = {
 "high|both": ("attack", "Volley down at the feet of the nearer player", "The chiquita did not work: it is above the net, so you can hit down. Aim low at the feet of the player running in. A ball at the feet of a moving player is the hardest one to play."),
 "high|one": ("attack", "Volley down into the middle", "You can hit down. Aim between them, low, or at the feet of the one coming in. The gap between a player who moved up and one who stayed back is wide open."),
 "high|back": ("attack", "Volley down, short and angled", "Both are back, so a firm volley down and away from them, short and towards a side wall, is hard to reach. Keep it controlled: a winner needs placement more than power."),
 "level|both": ("steady", "Firm volley at the feet of the player coming in", "At net height you can play flat but not down. A firm, low volley at the incoming player's feet makes them hit up again. If you are not sure, go down the middle."),
 "level|one": ("steady", "Firm volley down the middle", "Play between the two of them, low and firm. It causes doubt about whose ball it is and keeps the player who stayed back stuck there."),
 "level|back": ("steady", "Push volley deep, past their service line", "They stayed back, so keep them there: a firm volley that bounces past the service line, down the middle. Then stay at the net."),
 "low|both": ("soft", "Soft, low volley back at the feet of the incoming player", "You are below the net, so do not hit hard: the ball will fly up or into the net. Bend your knees, keep the racket head up and a slightly open face, and play it soft and low so they also have to volley up."),
 "low|one": ("soft", "Soft volley, deep down the middle", "Bend, block it, and send it slow and deep between them. Do not try for a winner from below the net."),
 "low|back": ("soft", "Slow, deep volley down the middle", "A slow, deep block keeps them at the back. If you are close to the net and both of them are deep, a soft drop volley just over the net is the other option."),
 "feet|both": ("save", "Short block, low and down the middle", "A half-volley at your feet is the chiquita doing its job. Keep the racket still, block it low over the net, down the middle, and get ready for the next ball. If they are both right on top of the net, a soft lob over them is the way out."),
 "feet|one": ("save", "Block it deep down the middle", "Do not swing. A short block with a slightly open face, aimed deep and central, gives you time to step forward again."),
 "feet|back": ("save", "Block it deep, then step in", "They stayed back, so you have time: block it deep down the middle, then take a step forward so the next one does not land at your feet."),
}
CQ_PILL = {"attack": "Attack", "steady": "Keep the pressure", "soft": "Play it soft", "save": "Just get it back"}
_cqa_rows = "".join(
    f'<tr><th scope="row">{e(hl)}</th>' + "".join(f'<td>{e(CQ_A[h + "|" + o][1])}</td>' for o, _ in CQ_O) + '</tr>'
    for h, hl in CQ_H)
CQ_DRILLS = [
 ("Feet zone", "2", "Put a towel on the floor 1 to 2 m from the net, in front of the net player. A feeder gives the back player easy balls; they play chiquitas at the towel. A point for each ball that lands there and makes the net player lift it.", "Hitting the chiquita"),
 ("Low volley ladder", "2", "The back player plays only chiquitas. The net player must send 10 low balls in a row back past the service line, down the middle, without hitting up into the air. Start again after any mistake.", "Answering it"),
 ("Chiquita or lob?", "3", "The net player steps in close or drops back before each feed. The back player plays a chiquita when the net player is back and a lob when they are close. The feeder checks the choice.", "Choosing the shot"),
 ("Push them back", "4", "One pair at the net, one at the back. The net pair must hit three volleys that bounce past the service line before the point is played out; the back pair answers with chiquitas and lobs.", "Holding the net"),
 ("Chiquita and move up", "4", "The back pair starts every point with a chiquita and moves forward only once the net pair has had to volley up. First to 7 points, then swap ends.", "Winning back the net"),
]
_cqd_rows = "".join(f'<tr><th scope="row">{e(n)}</th><td>{p}</td><td>{e(d)}</td><td>{e(t)}</td></tr>' for n, p, d, t in CQ_DRILLS)
_cqa_head = "".join(f'<th scope="col">{e(ol)}</th>' for _, ol in CQ_O)
CQ_ANSWER = f'''<section style="padding-top:0" id="answer"><div class="wrap"><div class="sh"><h2>How do you answer a chiquita when you are at the net?</h2><p class="muted">Quick answer: it depends on where you meet the ball. Above the net, the chiquita failed: volley down at their feet. Below the net, play it soft and low, deep down the middle or back at the feet of the player coming in. Never try to hit hard from below the net.</p></div>
<div class="quiz" id="cqa" data-cq='{e(json.dumps({k: list(v) for k, v in CQ_A.items()}, ensure_ascii=False))}'>
<div class="card"><h3 style="font-size:1.2rem;margin-bottom:4px">Chiquita answer helper</h3><p class="muted" style="margin-top:0">You are at the net. A low ball is coming. Two questions.</p>
{_bq2("cqa", "h", "Where do you meet the ball?", CQ_H, "low")}
{_bq2("cqa", "o", "What is the other pair doing?", CQ_O, "both")}</div>
<aside class="result" id="cqa-out" aria-live="polite"><span class="pill b" id="cqa-pill">Play it soft</span><h2 id="cqa-h" style="margin-top:10px"></h2><p id="cqa-p"></p><p id="cqa-t" class="wr-src"></p></aside></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption class="muted" style="text-align:left;padding:10px 0">What to play off a chiquita: where you meet it (rows) and what the other pair does (columns)</caption><thead><tr><th scope="col">You meet it</th>{_cqa_head}</tr></thead><tbody>{_cqa_rows}</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Bend with your legs</h3><p>Go down to a low ball with your knees, not by dropping the racket head. Keep the continental grip, the face slightly open and the racket in front of you.</p></div>
<div class="card"><h3>A block, not a swing</h3><p>Low volleys are short and firm. A big swing from below the net sends the ball up, which is exactly what the chiquita wanted.</p></div>
<div class="card"><h3>Take it earlier</h3><p>Every step forward meets the ball higher. If you keep getting half-volleys, you are standing too far back or waiting for it: start a step back from your spot and step in as they hit.</p></div>
<div class="card"><h3>Let it hit you? It counts</h3><p>If the chiquita touches your foot or body before it bounces, the point goes to them (FIP rule 13.1). Volley it or move your feet away.</p></div>
</div></div></section>
<section style="padding-top:0" id="drills"><div class="wrap"><div class="sh"><h2>Chiquita drills: how to practise it from both sides</h2><p class="muted">Five drills, from two to four players. Each one trains a different part: hitting the chiquita, answering it at the net, choosing it over the lob and taking back the net.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Drill</th><th scope="col">Players</th><th scope="col">How it works</th><th scope="col">Trains</th></tr></thead><tbody>{_cqd_rows}</tbody></table></div>
<p class="muted" style="margin-top:12px">Log your chiquitas with the <a href="#cqt">practice tracker</a> above. Build a full session in the <a href="{href("drills.html")}">drills planner</a>. Low volley technique: <a href="{href("padel-volley.html")}">how to volley</a>. Where to stand at the net: <a href="{href("positioning.html")}">positioning</a>.</p>
<p class="muted" style="margin-top:10px;font-size:.9rem">Sources, read 26 Dec 2026: Padel Rules "The chiquita in padel" (updated 1 Nov 2026: if it sits up the net pair can volley down; aim at the feet or through the middle; move up together; feet-target, chiquita-or-lob and chiquita-and-move-up drill ideas); Padel Reference "Comment faire une chiquita au padel ?" (forces a low volley or half-volley; move up a step or two to see if it worked); LTA Padel "Volley tips and techniques" (block, push and fizz volleys; push volley past the service line drill); The Padel School "The padel volley" (go low with your legs on a low ball, a block not a swing, do not stand too close to the net); Padel USA "How to improve your volleys" (20 Nov 2025: knees bent, slightly open face, placement over power); Babolat "Padel shots" (3 Nov 2025: chiquita makes a difficult low volley; aim volleys at the feet). Rule: FIP Rules of Padel 2026, rule 13.1. The helper, table and drill set are our own summary of this advice.</p></div></section>'''
cq_faq_answer = [
    ("Where should you aim when you volley a chiquita?", "If you meet it above the net, volley down at the feet of the player coming in or into the middle. If you meet it below the net, play soft and low: deep down the middle, or back at the incoming player's feet. Do not aim for winners from below the net."),
    ("What happens if a chiquita hits my feet before it bounces?", "You lose the point. A ball that touches a player before it bounces is a point to the pair that hit it (FIP rule 13.1), even if you are standing inside your own court."),
    ("Why do I keep getting chiquitas at my feet at the net?", "Usually because you stand too far back or wait for the ball. Take a step forward as they hit, so you meet the ball higher, and keep your knees bent and racket up so you are ready to go down to it."),
    ("What is a good drill for the chiquita?", "Put a towel 1 to 2 m from the net and score a point for each chiquita that lands there and makes the net player lift the ball. For the net player, try to send 10 chiquitas in a row back past the service line without hitting up."),
]
cq_steps = [
    ("Pick the right ball", "A ball you can reach comfortably, usually one that bounces in the middle of your half. Not one that pins you against the back glass."),
    ("Prepare like a lob", "Get under the ball with small side steps, knees bent, the racket face a little open. The other pair should think a lob is coming."),
    ("Play it soft and slow", "Use a gentle, controlled swing. Placement, not power. A fast chiquita gives them a ball to volley back hard."),
    ("Aim at the feet", "The target is the net player's feet, or the gap between the two of them, so the ball dips below the net on their side."),
    ("Move in at once", "Follow the ball forward straight away with your partner. Do not stop to watch: the chiquita's whole point is to win back the net."),
]
cq_err = [
    ("Too fast", "A hard ball at net players is a gift. Slow it down so it drops at their feet."),
    ("Too high", "If it floats above the net they can attack it. Keep it low; aim to clear the net by a little."),
    ("From too deep", "Played with your back at the glass, you cannot get forward in time. Lob from there instead."),
    ("Standing to watch", "If you wait, a good volley leaves you stuck in the middle. Go forward as you hit."),
    ("Only chiquitas", "Use it with the lob. Once they step in to cover the chiquita, the lob goes over them."),
]
# 1 Jan 2027 striking distance 3rd pass: does the chiquita work? match data (Munoz et al. 2017) + chiquita scorecard (#cq-data / #cqsc)
# Munoz, Sanchez-Alcaraz, Courel-Ibanez, Diaz, Julian, Munoz (2017) J Sport Health Res 9(2):223-232, tables 1 and 6
CQ_T1 = [("Lob (globo)", "padel-lob.html", 122, 130), ("Chiquita", "padel-chiquita.html#how", 35, 45), ("Passing shot (fast, low past them)", "padel-defence.html", 49, 35)]
_cqW, _cqC = sum(r[2] for r in CQ_T1), sum(r[3] for r in CQ_T1)
assert (_cqW, _cqC) == (206, 210)
_cq_t1 = "".join(f'<tr><th scope="row"><a href="{href(f)}">{e(n)}</a></th><td>{a}</td><td>{100*a/_cqW:.1f}%</td><td>{b}</td><td>{100*b/_cqC:.1f}%</td></tr>' for n, f, a, b in CQ_T1)
_cq_t1 += f'<tr><th scope="row"><b>All net approaches</b></th><td><b>{_cqW}</b></td><td><b>100%</b></td><td><b>{_cqC}</b></td><td><b>100%</b></td></tr>'
# table 6 (regional first-category finals): first action of the approaching pair at the net: won, missed, rally went on, no action
CQ_T6 = [("Lob (globo)", 130, 7, 7, 106, 10), ("Chiquita", 45, 9, 8, 24, 4), ("Passing shot", 35, 3, 1, 25, 6)]
for _n, _t, *_r in CQ_T6:
    assert sum(_r) == _t
_cq_t6 = "".join(f'<tr><th scope="row">{e(n)}</th><td>{t}</td><td>{g} ({100*g/t:.0f}%)</td><td>{f} ({100*f/t:.0f}%)</td><td>{s} ({100*s/t:.0f}%)</td><td>{na}</td><td><b>{100*(g+f)/t:.0f}%</b></td></tr>' for n, t, g, f, s, na in CQ_T6)
CQSC = {"won": round(100*9/45, 1), "lost": round(100*8/45, 1), "ended": round(100*17/45, 1), "lob": round(100*14/130, 1), "use_pro": round(100*35/206, 1), "use_club": round(100*45/210, 1)}
def _cqsc_in(id_, lab, v):
    return f'<div class="q"><h3><label for="{id_}">{lab}</label></h3><input class="search" id="{id_}" type="number" min="0" max="500" value="{v}" inputmode="numeric"></div>'
CQ_DATA = f'''<section style="padding-top:0" id="cq-data"><div class="wrap"><div class="sh"><h2>Does the chiquita work? What match data says</h2><p class="muted">Short answer: yes, but it is a high-risk, high-reward shot. In a study of 416 net approaches in men's finals, the chiquita was used for about 1 in 6 approaches at World Padel Tour level and 1 in 5 at regional level; the lob was used about 6 times in 10. At regional level, after a chiquita the point was decided on the very next net shot about 38% of the time (won 20%, lost 18%), against about 11% after a lob. So the chiquita forces the point to end fast: great when you hit it low, costly when it floats.</p></div>
<div class="gen" id="cqsc" data-c="{e(json.dumps(CQSC))}">
<div class="gen-main"><div class="card">
<p class="muted" style="margin-top:0"><b>Your chiquita scorecard.</b> In one match or practice set, count every chiquita you play and what happened next. A friend can tally, or use the <a href="{href("padel-match-tracker.html")}">match tracker</a>.</p>
<div class="grid" style="gap:12px">
{_cqsc_in("cqsc-e", "Your chiquita went in the net or long (your error)", 2)}
{_cqsc_in("cqsc-l", "The net pair won the point off it (volley winner)", 2)}
{_cqsc_in("cqsc-w", "Your pair won the point on your next shot", 3)}
{_cqsc_in("cqsc-s", "The rally went on (you got to the net or stayed back)", 7)}
</div></div></div>
<aside class="gen-side"><div class="result" id="cqsc-out" aria-live="polite"><h2 id="cqsc-h">Your chiquita</h2><p id="cqsc-p"></p><p id="cqsc-x" class="wr-src"></p></div></aside>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt" style="min-width:560px"><caption style="text-align:left;padding:10px 0;font-weight:700">Which shot do players use to win back the net? (416 approaches, 14 men's finals)</caption><thead><tr><th scope="col">Shot used to go to the net</th><th scope="col">World Padel Tour</th><th scope="col">% of approaches</th><th scope="col">Regional top category</th><th scope="col">% of approaches</th></tr></thead><tbody>
{_cq_t1}
</tbody></table><p class="muted" style="font-size:.85rem">Source: Muñoz, Sánchez-Alcaraz, Courel-Ibáñez, Díaz, Julián and Muñoz (2017), <i>Journal of Sport and Health Research</i> 9(2) 223-232, table 1: 8 World Padel Tour finals and 6 regional (Extremadura first category) finals. The difference between the two levels was not significant.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt" style="min-width:640px"><caption style="text-align:left;padding:10px 0;font-weight:700">What happened on the first shot at the net after each approach? (regional finals, 210 approaches)</caption><thead><tr><th scope="col">Approach shot</th><th scope="col">Times</th><th scope="col">Won the point</th><th scope="col">Missed (lost it)</th><th scope="col">Rally went on</th><th scope="col">No net shot</th><th scope="col">Point decided at once</th></tr></thead><tbody>
{_cq_t6}
</tbody></table><p class="muted" style="font-size:.85rem">Source: same study, table 6 (counts). Percentages and the last column are our own sums. The link between the chiquita and a quick finish was significant at regional level; at World Padel Tour level the study found no clear link, so the pros keep more chiquita points going.</p></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>It speeds the point up</h3><p>A good chiquita gives your pair an easy high ball to finish at the net; a poor one gives the net pair an easy volley down. That is why the point ends on the next shot far more often than after a lob.</p></div>
<div class="card"><h3>The lob is still the main route</h3><p>About 6 in 10 approaches at both levels came behind a lob. Use the chiquita as the change-up, about 1 ball in 5 or 6, so the net pair cannot wait for the lob.</p></div>
<div class="card"><h3>Judge it by your losses</h3><p>If the net pair wins more points off your chiquitas than you do, it is floating too high or you play it with the net pair too close. Go back to the middle target and the drills above.</p></div>
</div>
<div class="card" style="margin-top:18px"><h3>How we check these numbers</h3><p>Last checked 1 Jan 2027. Source: Muñoz, Sánchez-Alcaraz, Courel-Ibáñez, Díaz, Julián and Muñoz, "Diferencias en las acciones de subida a la red en pádel entre jugadores profesionales y avanzados" (Differences in winning the net zone in padel between professional and advanced players), <i>Journal of Sport and Health Research</i> 9(2) 223-232 (2017): 416 net approaches picked at random from 14 men's finals. The study defines the chiquita as a soft ball dropped between the net and the attacking pair so they must hit below net height. It is one study of men's matches from the mid-2010s, it does not say how often each shot reached the net, and the regional sample is small (45 chiquitas), so read it as a guide. We found no study of women's matches or of the 2026 Premier Padel tour that counts chiquitas. The scorecard's levels are our own guide.</p></div>
</div></section>
'''
cq_faq_data = [
    ("Does the chiquita work in padel?", "Yes, as a change-up. In a study of men's finals, about 38% of regional-level chiquitas led to the point being decided on the next shot at the net: 20% won by the pair that played it, 18% lost. After a lob only about 11% ended that fast. It works when it is low and the net pair is not right on the net."),
    ("How often do pros play a chiquita?", "In a study of 8 World Padel Tour finals, 17% of net approaches came behind a chiquita, 59% behind a lob and 24% behind a fast passing shot. At regional top level it was 21% chiquitas and 62% lobs."),
    ("Is the lob or the chiquita better for winning the net?", "The lob is the safer, more used option (about 6 in 10 approaches). The chiquita ends points faster, for better or worse. Mix them: a pair that only lobs is easy to read, and a pair that only plays chiquitas gets volleyed."),
    ("Why do I lose points after my chiquita?", "Usually because it floats too high, so the net player volleys down, or because the net pair was already close to the net. Keep it just over the 0.88 m net, aim for the middle, and play it when they are 2 to 3 m back or expecting a lob."),
]

cq = f'''<header class="hero"><div class="wrap"><h1>Chiquita in padel: what it is, how to hit it and when to play it</h1>
{quick("A chiquita (chee-KEE-ta, Spanish for 'small one') is a soft, slow, low shot from the back of the court that just clears the net and drops at the feet of the opponents at the net, so they have to volley up. Play it from a ball you can reach comfortably when the net pair is a little back or expects a lob, then move forward with your partner at once; never play it with your back against the glass. If you face one at the net, bend and play it soft and low; only volley down if it sits above the net. In men's finals about 1 net approach in 6 comes behind a chiquita (6 in 10 behind a lob), and it ends the point much faster than a lob, for better or worse.", "2027-01-01")}
<p class="lead" style="margin-top:12px">The chiquita is the low partner of the lob: the lob sends the net pair back, the chiquita makes them bend. Below: a side-view drawing of a good and a bad chiquita, a chiquita-or-lob picker, a practice tracker, the five steps, where to aim, chiquita vs lob vs drive, the rules that matter, how to deal with one, an answer helper for the net player, five drills and what match data says about whether the chiquita works.</p>
<p class="muted" style="margin-top:12px">Jump to: <a href="#path">ball path</a> · <a href="#cqp">chiquita or lob?</a> · <a href="#cqt">practice tracker</a> · <a href="#how">how to hit it</a> · <a href="#aim">where to aim</a> · <a href="#vs">chiquita vs lob</a> · <a href="#rules">rules</a> · <a href="#facing">facing a chiquita</a> · <a href="#answer">answer helper</a> · <a href="#drills">drills</a> · <a href="#cq-data">does it work?</a></p></div></header>
<section style="padding-top:10px" id="path"><div class="wrap"><div class="sh"><h2>What does a good chiquita look like?</h2><p class="muted">Side view (simplified, not to scale). You hit from the back of your half (left); the net player stands about 2 to 3 m from the net on their side (right).</p></div>
<div class="card"><svg viewBox="0 0 640 230" role="img" aria-label="Side view of a padel court. A good chiquita (yellow) is hit slowly from the back, just clears the 0.88 m net and dips to land at the net player's feet. A bad chiquita (red) floats about a metre above the net into the player's volley zone." style="width:100%;display:block">
<rect x="0" y="0" width="640" height="230" rx="12" fill="#0b1530"/>
<path d="M20 190H620" stroke="#9cc4ea" stroke-width="2" opacity=".7"/>
<rect x="318" y="150" width="4" height="40" fill="#e4eef6"/>
<text x="320" y="208" font-family="Onest, sans-serif" font-size="11" fill="#e4eef6" text-anchor="middle">net 0.88 m</text>
<rect x="405" y="190" width="70" height="6" fill="#4be08a" opacity=".55"/>
<text x="440" y="222" font-family="Onest, sans-serif" font-size="11" fill="#4be08a" text-anchor="middle">target: their feet</text>
<g fill="none" stroke="#e4eef6" stroke-width="3" stroke-linecap="round" opacity=".75"><circle cx="500" cy="98" r="9"/><path d="M500 107v40M500 147l-10 43M500 147l10 43M500 118l-16 14M500 118l14 16"/></g>
<text x="520" y="82" font-family="Onest, sans-serif" font-size="11" fill="#e4eef6" opacity=".8">net player, 2-3 m back</text>
<g fill="none" stroke="#e4eef6" stroke-width="3" stroke-linecap="round" opacity=".75"><circle cx="70" cy="110" r="9"/><path d="M70 119v34M70 153l-12 37M70 153l10 37M70 130l22 8"/></g>
<text x="40" y="214" font-family="Onest, sans-serif" font-size="11" fill="#e4eef6" opacity=".8">you, back of your half</text>
<path d="M95 160Q250 105 325 140Q380 165 440 190" fill="none" stroke="#e8f84a" stroke-width="3"/>
<path d="M95 160Q260 60 340 90Q420 110 500 120" fill="none" stroke="#ff8a8a" stroke-width="2.5" stroke-dasharray="6 5"/>
<text x="210" y="70" font-family="Onest, sans-serif" font-size="11" fill="#ff8a8a">too high: easy volley down</text>
<text x="140" y="180" font-family="Onest, sans-serif" font-size="11" fill="#e8f84a">good: slow, just over, dips</text>
</svg>
<p class="muted" style="margin:10px 0 0;font-size:.9rem">Net height 0.88 m in the middle and 0.92 m at the posts (FIP). The drawing is a guide, not a measurement: the aim is to clear the net by a little and make the ball drop below net height on their side, so they must hit up.</p></div></div></section>
<section style="padding-top:0"><div class="wrap quiz" id="cqp">
<div class="card"><h2 style="font-size:1.3rem;margin-bottom:4px">Chiquita or lob?</h2><p class="muted" style="margin-top:0">Three questions. You are at the back, they are at the net.</p>
{_bq2("cqp", "pos", "Where are you hitting from?", [("mid", "Middle of my half"), ("back", "Near the back glass"), ("glass", "Off a high rebound")], "mid")}
{_bq2("cqp", "opp", "Where are the net players?", [("close", "Very close to the net"), ("normal", "About 2 to 3 m from it"), ("back", "Stepping back for lobs")], "normal")}
{_bq2("cqp", "ball", "What is the ball like?", [("easy", "Easy, I have time"), ("hard", "Fast or awkward")], "easy")}</div>
<aside class="result" id="cqp-out" aria-live="polite"><h2 id="cqp-h"></h2><p id="cqp-p"></p><p id="cqp-t" class="wr-src"></p></aside>
</div></section>
<section style="padding-top:0" id="cqt"><div class="wrap"><div class="sh"><h2>Chiquita practice tracker</h2><p class="muted">In practice, pick where you aimed, then tap what happened to each chiquita. The tracker shows your success rate by target, your best run in a row and what to fix. Saved on this device only.</p></div>
<div class="grid" style="align-items:start;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
<div class="card"><h3 style="margin-bottom:6px">Where did you aim?</h3>
<div class="seg" id="cqt-aim" role="group" aria-label="Where did you aim?" style="background:var(--deep);flex-wrap:wrap"><button type="button" data-v="mid" aria-pressed="true">Middle</button><button type="button" data-v="cross" aria-pressed="false">Cross-court feet</button><button type="button" data-v="line" aria-pressed="false">Down the line</button></div>
<h3 style="margin:14px 0 6px">What happened?</h3>
<div class="seg" role="group" aria-label="Result of the chiquita" style="background:var(--deep);flex-wrap:wrap"><button type="button" data-cqt="good">At their feet: they hit up</button><button type="button" data-cqt="high">Too high: they attacked it</button><button type="button" data-cqt="net">Into the net</button><button type="button" data-cqt="long">Too long or too fast</button></div>
<div class="seg" role="group" aria-label="Tracker controls" style="background:var(--deep);flex-wrap:wrap;margin-top:10px"><button type="button" id="cqt-undo">Undo last</button><button type="button" id="cqt-reset">Start again</button></div></div>
<aside class="result" aria-live="polite" style="margin:0"><h2 id="cqt-h">Log your first chiquita</h2><div class="tbl"><table><tbody id="cqt-rows"></tbody></table></div><p id="cqt-tip" class="wr-src" style="margin-top:10px"></p></aside>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">How to use it: a partner stands at the net about 2 to 3 m back and feeds you balls in the middle of your half. Aim for 10 good chiquitas in a row, then switch target. "Good" means the ball dropped low enough that they had to lift it. Our own practice target, not an official standard: 6 in 10 good before you use it in matches.</p></div></section>
<section style="padding-top:0" id="how"><div class="wrap"><div class="sh"><h2>How do you hit a chiquita in padel?</h2><p class="muted">Five steps. Forehand or backhand; many players find a sliced backhand the easiest way to take pace off.</p></div>
<div class="grid">{_cards(cq_steps, "Step")}</div>
<p class="muted" style="margin-top:14px">Technique keys: knees bent and racket low before you hit; a short, smooth swing with the racket face slightly open; a little slice (backspin) helps the ball drop. Touch matters more than power, so it takes practice: most coaches call it a hard shot to get right.</p></div></section>
{AD.format("cq-mid")}
<section id="aim"><div class="wrap"><div class="sh"><h2>Where should you aim a chiquita?</h2><p class="muted">Three targets. The middle is the safest; the angles need a better position.</p></div>
<div class="tbl"><table><thead><tr><th scope="col">Target</th><th scope="col">When it works</th><th scope="col">Risk</th></tr></thead><tbody>
<tr><td>Middle, between the two net players</td><td>Almost always. It causes doubt about who takes it, and the net is lowest in the middle (0.88 m).</td><td>Low</td></tr>
<tr><td>Feet of the cross-court net player</td><td>From a good, balanced position, with time to move in after.</td><td>Medium: a fast reply can come straight back at your body</td></tr>
<tr><td>Down the line, at the nearer net player</td><td>As a surprise, when that player is slow to bend or standing back.</td><td>Higher: shorter distance and a higher net near the post (0.92 m)</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>When should you play a chiquita?</h2></div><div class="grid">
<div class="card"><h3>When they expect a lob</h3><p>If the net pair starts to step back for your lobs, a chiquita at their feet catches them out.</p></div>
<div class="card"><h3>When they are a bit far from the net</h3><p>A net player 2 to 3 m back has to bend for a low ball. If they stand very close to the net, lob over them instead.</p></div>
<div class="card"><h3>When they smash every lob</h3><p>Against a pair with strong overheads, or in wind that makes lobs risky, the chiquita is your other way to win back the net.</p></div>
<div class="card"><h3>When you want the net</h3><p>The chiquita is not a winner. It is a way to swap places: they hit up, you and your partner come forward together.</p></div>
</div></div></section>
<section style="padding-top:0" id="vs"><div class="wrap"><div class="sh"><h2>Chiquita vs lob vs low drive</h2><p class="muted">Three ways to answer a pair at the net from the back.</p></div>
<div class="tbl"><table><thead><tr><th scope="col"></th><th scope="col">Chiquita</th><th scope="col">Lob</th><th scope="col">Low drive / bajada</th></tr></thead><tbody>
<tr><th scope="row">Ball path</th><td>Slow, just over the net, drops at their feet</td><td>High, over their heads, lands past the service line</td><td>Fast and low, at their body or feet</td></tr>
<tr><th scope="row">What it does to them</th><td>Makes them bend and volley up</td><td>Sends them back to the glass</td><td>Rushes them; a quick volley</td></tr>
<tr><th scope="row">Best when</th><td>They are a bit back or expect a lob</td><td>They are close to the net</td><td>The ball comes up high (waist or above), e.g. off the glass</td></tr>
<tr><th scope="row">Main risk</th><td>Too high = easy volley down</td><td>Too short = smash</td><td>Fast ball back at you</td></tr>
<tr><th scope="row">After the shot</th><td>Move forward at once</td><td>Move forward as they turn</td><td>Move forward if it is low</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Mix them. A pair that only sees lobs steps back; a pair that only sees chiquitas steps in. More: <a href="{href("padel-lob.html")}">how to hit a lob</a>, <a href="{href("padel-back-glass.html")}">the bajada off the back glass</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Common chiquita mistakes</h2></div><div class="grid">{_cards(cq_err)}</div></div></section>
<section style="padding-top:0" id="rules"><div class="wrap"><div class="sh"><h2>Chiquita rules: what is allowed?</h2><p class="muted">The calls that come up on low balls at the net, from the FIP Rules of Padel (in force 1 Jan 2026).</p></div>
<div class="tbl"><table><thead><tr><th scope="col">What happens</th><th scope="col">Call</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>Your chiquita clips the net in the rally and drops over</td><td>In play</td><td>14.1(e)</td></tr>
<tr><td>It clips the net and goes straight into their glass or fence</td><td>You lose the point</td><td>13.1(h)</td></tr>
<tr><td>It hits a net player before it bounces</td><td>Your point</td><td>13.1</td></tr>
<tr><td>The net player touches the net with racket or body while playing it</td><td>They lose the point</td><td>13.1(a)</td></tr>
<tr><td>The net player hits it before it has crossed the net</td><td>They lose the point</td><td>13.1(f)</td></tr>
<tr><td>It bounces twice on their side before they hit it</td><td>Your point</td><td>12.3, 13.1</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Every net call: <a href="{href("net-rules.html")}">padel net rules</a>. All the rules: <a href="{href("rules.html")}">padel rules</a>.</p></div></section>
<section style="padding-top:0" id="facing"><div class="wrap"><div class="sh"><h2>How do you deal with a chiquita?</h2><p class="muted">When you are at the net and a low ball comes at your feet.</p></div><div class="grid">
<div class="card"><h3>Bend, don't attack</h3><p>You are below the net, so you cannot hit down. Bend your knees, keep the racket head up and play a soft, low volley back.</p></div>
<div class="card"><h3>Play it deep or soft</h3><p>Either a slow, deep volley down the middle to keep them back, or a soft drop at the feet of the player coming in. More in the <a href="{href("padel-volley.html")}">volley guide</a> (try the low volley in the picker).</p></div>
<div class="card"><h3>Don't stand too close or too far</h3><p>About 2 to 3 metres from the net gives you time to bend for the chiquita and still turn for a lob. Further back, every chiquita lands at your feet.</p></div>
<div class="card"><h3>Take it early if you can</h3><p>Step in and meet the ball before it drops below the net. The higher you take it, the more options you have.</p></div>
</div>
<p class="muted" style="margin-top:14px">Chiquita drill: one pair at the net, one at the back. The back pair must play a chiquita on any ball that bounces in the middle of the court, then move in. Score a point each time the net pair has to volley up. Then switch roles. More drills in the <a href="{href("drills.html")}">drills planner</a>. Every shot: <a href="{href("shots.html")}">padel shots</a>. Words like chiquita and globo: <a href="{href("glossary.html")}">glossary</a>. Using it on the return: <a href="{href("padel-return-of-serve.html")}">return of serve</a>.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 27 Nov 2026: The Padel School "Use the chiquita" and "Learn the chiquita" (slow ball at the feet, reachable ball, not against the back glass, soft so you can close in, cross-court only from a good position); Nox "La chiquita en pádel" (counterattack from mid or back court, prepare like a lob, gentle and flat, move in at once); Padel USA "Learn about the chiquita" (12 May 2025: forehand or backhand, timing when they expect a lob, feet or the gap, use with the lob). Read 11 Dec 2026: HEAD "Beginner's guide to padel shots" (soft, slow, just clears the net, at the feet; not when pushed to the back; needs touch); Padel Addict "Cómo y cuándo hacer la chiquita" (26 Jan 2024: falls just below net level, an alternative to the lob, when opponents are a bit back or volley slow balls badly, when lobs are smashed or it is windy; too high leaves you at their mercy); The Padel School "What is the chiquita?" (not too hard; only when they are not too close to the net); Esprit Padel "When and how to play the chiquita" (28 Nov 2025: transition shot, knees bent and racket low, backspin, middle or slightly cross-court, ten-in-a-row drill). Net heights and rule numbers: FIP Rules of Padel 2026, as checked for our net rules page on 8 Dec 2026. Advice in our own words; the picker, drawing and tracker are our own.</p></div></section>
{CQ_ANSWER}
{CQ_DATA}'''
cq_faq = [
    ("What is a chiquita in padel?", "A soft, slow, low ball played from the back half of the court that just clears the net and drops at the feet of the players at the net. It makes them hit up, so your pair can move forward and take the net."),
    ("How do you pronounce chiquita?", "Chee-KEE-ta. It is Spanish and means 'small one'."),
    ("When should you play a chiquita in padel?", "From a ball you can reach comfortably in the middle of your half, when the net pair expects a lob or is standing 2 to 3 m back. Not when you are pinned against the back glass, and not when they stand very close to the net."),
    ("Where should a chiquita land?", "At the net player's feet or in the gap between the two net players, low over the net so the ball drops below net height and they have to volley up. The middle is the safest target."),
    ("Chiquita or lob: which is better?", "Use both. The lob sends them back; the chiquita brings them in or makes them bend. Mixing them is what makes each one work."),
    ("How do you return a chiquita?", "Bend your knees, keep the racket head up and play a soft, low volley, deep down the middle or at the feet of the player coming in. Do not try to hit down on a ball below the net. If you can, step in and take it before it drops."),
    ("How high over the net should a chiquita go?", "Only just over. The net is 0.88 m in the middle and 0.92 m at the posts, and a good chiquita clears it by a little and then drops below net height on their side. A ball that floats a metre over the net is easy to volley down."),
    ("Do you use spin on a chiquita?", "A little slice (backspin) helps: it slows the ball and makes it drop. Keep the racket face slightly open and the swing short and smooth. A flat, soft ball works too; topspin is rarely used because it adds pace."),
    ("Can you hit a chiquita on the return of serve?", "Yes. The server usually follows the serve to the net, so a soft, low return at their feet as they arrive is a good option and a change from the lob. On a fast or deep serve that pushes you back, lob instead."),
    ("What is the difference between a chiquita and a drop shot in padel?", "A chiquita is played from the back at net players' feet, to win back the net. A drop shot (dejada) is usually played from near the net to land just over it and die, when the opponents are at the back."),
    ("Is the chiquita a beginner shot?", "It is useful at every level, but it needs touch, so most players add it once they can rally and lob. Start with the middle target and a partner feeding easy balls."),
]
page("padel-chiquita.html", "Chiquita in Padel: What It Is, How to Hit It and When",
     "What is a chiquita in padel? A soft, low shot at the net players' feet. How to hit it, where to aim, chiquita vs lob, rules, and a picker and practice tracker.",
     cq, cq_faq + cq_faq_answer + cq_faq_data, "Chiquita")

DEMAND_PAGES += ["padel-smash.html", "padel-chiquita.html"]
exec((ROOT / "demand8.py").read_text())
