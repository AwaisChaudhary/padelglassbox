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
{quick("To smash in padel, turn side-on, move back with side steps, point at the ball and hit it high and a little in front of your head with a continental grip, then move forward to the net again. Only smash short lobs you can hit above your head while moving forward; on deeper lobs play a bandeja or víbora. A flat smash stays in the court and comes back off the glass, an x3 (por tres) bounces out over the 3 m side wall, and an x4 bounces out over the 4 m back wall. A hard club smash travels at about 120 to 135 km/h (75 to 84 mph).", "2026-12-09")}
<p class="muted" style="margin-top:12px">Jump to: <a href="#smp">lob picker</a> · <a href="#sam">aim map</a> · <a href="#how">technique</a> · <a href="#types">smash types table</a> · <a href="#rules">smash rules</a> · <a href="#speed">smash speed</a> · <a href="#mistakes">mistakes</a></p></div></header>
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
    ("Bandeja or smash: which is better?", "Neither is better; they do different jobs. The bandeja keeps you at the net safely on a deeper lob. The smash is for short, easy lobs you can finish."),
]
page("padel-smash.html", "Padel Smash: How to Smash in Padel (x3, x4, Kick)",
     "Padel smash guide: how to smash in padel in 6 steps, where to aim flat, kick, x3 and x4 smashes (aim map), the smash rules, speed and a lob picker.",
     sm, sm_faq, "Padel smash")

# ---------- 2. CHIQUITA ----------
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
cq = f'''<header class="hero"><div class="wrap"><h1>The chiquita in padel: what it is, how to hit it, and when to play it.</h1>
<p class="lead">The chiquita is a soft, low ball from the back that drops at the net players' feet, so your pair can take the net. Use the picker to see if this ball is a chiquita or a lob, learn the five steps, and see what to do when someone plays one at you.</p>
{quick("A chiquita (say chee-KEE-ta, Spanish for 'small one') is a slow, low shot played from the middle or back of the court so it lands at the feet of the opponents at the net. It makes them volley up, so you and your partner can move forward and attack the next ball. Play it soft, from a ball you can reach comfortably, when the other pair expects a lob; never from right against the back glass.", "2026-11-27")}</div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="cqp">
<div class="card"><h2 style="font-size:1.3rem;margin-bottom:4px">Chiquita or lob?</h2><p class="muted" style="margin-top:0">Three questions. You are at the back, they are at the net.</p>
{_bq2("cqp", "pos", "Where are you hitting from?", [("mid", "Middle of my half"), ("back", "Near the back glass"), ("glass", "Off a high rebound")], "mid")}
{_bq2("cqp", "opp", "Where are the net players?", [("close", "Very close to the net"), ("normal", "About 2 to 3 m from it"), ("back", "Stepping back for lobs")], "normal")}
{_bq2("cqp", "ball", "What is the ball like?", [("easy", "Easy, I have time"), ("hard", "Fast or awkward")], "easy")}</div>
<aside class="result" id="cqp-out" aria-live="polite"><h2 id="cqp-h"></h2><p id="cqp-p"></p><p id="cqp-t" class="wr-src"></p></aside>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you hit a chiquita?</h2><p class="muted">Five steps. Forehand or backhand; many players find the backhand easier to slice.</p></div>
<div class="grid">{_cards(cq_steps, "Step")}</div></div></section>
{AD.format("cq-mid")}
<section><div class="wrap"><div class="sh"><h2>When should you play a chiquita?</h2></div><div class="grid">
<div class="card"><h3>When they expect a lob</h3><p>If the net pair starts to step back for your lobs, a chiquita at their feet catches them out.</p></div>
<div class="card"><h3>When they volley well from mid-court</h3><p>A pair that is comfortable volleying high balls has to bend and lift a low ball. That slows them down.</p></div>
<div class="card"><h3>When you want the net</h3><p>The chiquita is not a winner. It is a way to swap places: they hit up, you come forward.</p></div>
<div class="card"><h3>Down the middle or cross-court</h3><p>Through the middle is the safest. Cross-court at a player's body works too, but only from a good position, or a fast reply at your body can win them the point.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Common chiquita mistakes</h2></div><div class="grid">{_cards(cq_err)}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you deal with a chiquita?</h2><p class="muted">When you are at the net and a low ball comes at your feet.</p></div><div class="grid">
<div class="card"><h3>Bend, don't attack</h3><p>You are below the net, so you cannot hit down. Bend your knees, keep the racket head up and play a soft, low volley back.</p></div>
<div class="card"><h3>Play it deep or soft</h3><p>Either a slow, deep volley down the middle to keep them back, or a soft drop at the feet of the player coming in. More in the <a href="{href("padel-volley.html")}">volley guide</a> (try the low volley in the picker).</p></div>
<div class="card"><h3>Don't stand too close</h3><p>About two to three metres from the net gives you time to bend for the chiquita and still turn for a lob.</p></div>
</div>
<p class="muted" style="margin-top:14px">Chiquita drill: one pair at the net, one at the back. The back pair must play a chiquita on any ball that bounces in the middle of the court, then move in. Score a point each time the net pair has to volley up. Then switch roles. More drills in the <a href="{href("drills.html")}">drills planner</a>. The chiquita's partner shot: <a href="{href("padel-lob.html")}">how to hit a lob</a>. Every shot: <a href="{href("shots.html")}">shot library</a>. Words like chiquita and globo: <a href="{href("glossary.html")}">glossary</a>.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 27 Nov 2026: The Padel School "Use the chiquita" and "Learn the chiquita" (slow ball at the feet, reachable ball, not against the back glass, soft so you can close in, cross-court only from a good position); Nox "La chiquita en pádel" (29 Jun 2021: counterattack from mid or back court, prepare like a lob, gentle and flat, move in at once); Padel USA "Learn about the chiquita" (12 May 2025: forehand or backhand, timing when they expect a lob, feet or the gap, use with the lob). Advice in our own words; the picker is our own summary.</p></div></section>'''
cq_faq = [
    ("What is a chiquita in padel?", "A slow, low ball played from the back half of the court that drops at the feet of the players at the net. It makes them hit up, so your pair can move forward."),
    ("How do you pronounce chiquita?", "Chee-KEE-ta. It is Spanish and means 'small one'."),
    ("When should you play a chiquita in padel?", "From a ball you can reach comfortably in the middle of your half, when the net pair expects a lob or is standing back a little. Not when you are pinned against the back glass."),
    ("Where should a chiquita land?", "At the net player's feet or in the gap between the two net players, low over the net so they have to volley up."),
    ("Chiquita or lob: which is better?", "Use both. The lob sends them back; the chiquita brings them in or makes them bend. Mixing them is what makes each one work."),
    ("How do you return a chiquita?", "Bend your knees, keep the racket head up and play a soft, low volley, deep down the middle or at the feet of the player coming in. Do not try to hit down on a ball below the net."),
]
page("padel-chiquita.html", "Chiquita in Padel: How and When to Play It + Picker",
     "The chiquita in padel: what it is, five steps to hit it, when to play it, mistakes, how to deal with one, and a free chiquita-or-lob picker for each ball.",
     cq, cq_faq, "Chiquita")

DEMAND_PAGES += ["padel-smash.html", "padel-chiquita.html"]
exec((ROOT / "demand8.py").read_text())
