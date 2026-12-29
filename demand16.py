# ---------------- DEMAND RUN 19 (28 Nov 2026): padel forehand guide + fault fixer, padel racket shapes + shape picker, lob defence merge ----------------
# Executed from demand15.py (shares page(), quick(), href(), e(), AD, go(), AFF_ATTR, AFF_NOTE, _bq2, _cards).

# ---------- 1. PADEL FOREHAND ----------
# 26 Dec 2026 striking distance 2nd pass: padel forehand drills (#drills): session builder #fhd + 8-drill table + 4 FAQs
FH_DRILLS = [
 # id, name, players (1 solo, 2 pair, 4 four), focus list, minutes block, how, target, source
 ("shadow", "Shadow swings", 1, ["cons", "glass", "choice", "height"], 2, "No ball. Slow forehand swings in front of a mirror or window: racket back early, turn sideways, contact in front at hip height, short finish towards the target.", "20 calm swings before you hit a ball", "Padel Browser"),
 ("glassrally", "Back-glass rally", 1, ["cons", "glass"], 6, "Stand 3 to 4 m from your own back glass. Hit the ball into the glass, let it come back, bounce once, and hit it into the glass again. Forehand only, or forehand and backhand in turn.", "20 in a row, then 50, then 100", "Padel Browser; Tienda Padel Point"),
 ("chase", "Rebound chase", 1, ["glass"], 5, "Start in a back corner. Hit at an angle into the glass so the ball comes back across the court. Move to it, let it bounce and send it back to the same corner.", "work in 90-second bursts with a short rest", "Padel Browser"),
 ("cross", "Cross-court forehand rally", 2, ["cons", "height"], 6, "Both players at the back, on the diagonal. Only forehands, only cross-court. Aim deep, past the service line, at a calm pace. Count the rally together.", "A team rally of 30, then 50", "Padel Browser"),
 ("tape", "Hip-height tape", 2, ["height"], 5, "Stretch a band of tape across the back of the court at hip height. A partner feeds; you hit forehands without touching the tape with your racket. It keeps the swing short and the contact at hip height.", "No touches in a set of 10 feeds", "HEAD (coach Oriol Moyés)"),
 ("feeds", "Glass feeds", 2, ["glass"], 6, "Your partner stands at the net and feeds firm balls that bounce deep and hit your back glass. Let each one come off the glass, step in, and hit a forehand back deep.", "8 of 10 back over the service line", "Padel Browser"),
 ("call", "Bounce or glass call", 2, ["choice"], 5, "Your partner mixes short and deep feeds. Before you hit, call out loud: \"bounce\" if it lands before the service line, \"glass\" if it lands after it, then play it that way.", "10 right calls in a row", "Our own drill, built on the LTA Padel decision line"),
 ("cards", "Yellow card, red card", 4, ["choice", "cons"], 8, "Play normal points. A ball that bounces past the service line and is hit before the glass is a yellow card. A second one in the same rally is a red card: that player's pair loses the point.", "Play to 7 points, then swap sides", "LTA Padel"),
]
FH_WHO = [("1", "On my own"), ("2", "Two of us"), ("4", "Four players")]
FH_FOC = [("cons", "Keep it in play"), ("glass", "Play off the glass"), ("choice", "Bounce or glass?"), ("height", "Contact at hip height")]
FH_MIN = [("10", "10 min"), ("20", "20 min"), ("30", "30 min")]
_FH_P = {1: "1 (solo)", 2: "2", 4: "4"}
_FH_FN = dict(FH_FOC)
_fhd_rows = "".join(
    f'<tr><th scope="row">{e(n)}</th><td>{_FH_P[p]}</td><td>{e(how)}</td><td>{e(t)}</td><td>{"Any" if len(f) == 4 else e(", ".join(_FH_FN[x] for x in f))}</td></tr>'
    for _i, n, p, f, m, how, t, s in FH_DRILLS)
_fhd_json = e(json.dumps([[i, n, p, f, m, how, t] for i, n, p, f, m, how, t, s in FH_DRILLS], ensure_ascii=False))
FH_DRILL_SEC = f'''<section style="padding-top:0" id="drills"><div class="wrap"><div class="sh"><h2>Padel forehand drills: practise alone or with a partner</h2><p class="muted">Quick answer: on your own, rally against your back glass from 3 to 4 m and aim for 20 forehands in a row, then 50. With a partner, rally forehands cross-court and count to 30. With four, play "yellow card, red card" to train the bounce-or-glass choice. Build a session below.</p></div>
<div class="quiz" id="fhd" data-fd='{_fhd_json}'>
<div class="card"><h3 style="font-size:1.2rem;margin-bottom:4px">Forehand drill session builder</h3><p class="muted" style="margin-top:0">Three questions. You get the drills in order, with minutes and a target.</p>
{_bq2("fhd", "who", "Who is practising?", FH_WHO, "1")}
{_bq2("fhd", "foc", "What do you want to fix?", FH_FOC, "cons")}
{_bq2("fhd", "min", "How much time do you have?", FH_MIN, "20")}</div>
<aside class="result" id="fhd-out" aria-live="polite"><span class="pill b" id="fhd-pill">Your session</span><h2 id="fhd-h" style="margin-top:10px"></h2>
<ol id="fhd-list" class="tp-hab"></ol><p id="fhd-t" class="wr-src"></p>
<div class="btns" style="margin-top:10px"><button class="btn lime sm" type="button" id="fhd-copy">Copy session</button></div></aside></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption class="muted" style="text-align:left;padding:10px 0">Eight padel forehand drills: players, how each works, a target and what it trains</caption><thead><tr><th scope="col">Drill</th><th scope="col">Players</th><th scope="col">How it works</th><th scope="col">Target</th><th scope="col">Trains</th></tr></thead><tbody>{_fhd_rows}</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Slow first, then faster</h3><p>Start every drill at a pace you can hold for 20 balls. Speed up only when you reach the target twice in a row. Most forehand errors in matches are pace errors.</p></div>
<div class="card"><h3>Do not crowd the glass</h3><p>In glass drills, step back and away as the ball passes you, then step forward into the rebound. If you stand too close, the ball jams you.</p></div>
<div class="card"><h3>Count, do not guess</h3><p>A number makes practice honest. Write down your best run each week; the <a href="{href("padel-solo-practice.html")}">solo practice timer</a> and the <a href="{href("drills.html")}">drills planner</a> help.</p></div>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Sources, read 26 Dec 2026: Padel Browser "How to hit a forehand in padel" (10 Jun 2026: shadow swings, solo back-glass feeds, cross-court rallies) and "Best padel drills, solo and partner" (8 Jun 2026: back-glass rally from 3 to 4 m with targets of 20, 50 and 100, rebound chase in 90-second bursts, cross-court rally of 30 then 50, feeds into the back glass); HEAD "5 tips for improving your padel game" (coach Oriol Moyés: tape at hip height); LTA Padel "How to play padel forehands and backhands" (service line as the decision line, "yellow card, red card"); Tienda Padel Point "Key exercises to improve your padel technique" (wall training). Descriptions are in our own words. The "bounce or glass call" drill, the targets for the tape, glass-feed and call drills and the session builder are our own.</p></div></section>'''
fh_drill_faq = [
    ("What are the best padel forehand drills?", "Three cover most needs: a back-glass rally on your own, a cross-court forehand rally with a partner, and feeds into your back glass so you learn to play the ball after the wall. With four players, \"yellow card, red card\" trains the choice between playing off the bounce and waiting for the glass."),
    ("How can I practise my padel forehand on my own?", "Stand 3 to 4 m from your back glass, hit the ball into it and play the rebound after one bounce, again and again. Add 20 shadow swings before you start and a rebound chase from a back corner in 90-second bursts."),
    ("How many forehands in a row should I hit in a drill?", "A common target for the solo back-glass rally is 20 in a row, then 50, then 100. With a partner, aim for a cross-court rally of 30 balls, then 50. Only speed up once you reach the target twice."),
    ("How do I practise forehands off the back glass?", "Ask a partner at the net to feed firm, deep balls that hit your back glass. Step back as the ball passes, let it come off the glass, step in and hit a forehand back deep. On your own, use the back-glass rally."),
]
pf = f'''<header class="hero"><div class="wrap"><h1>Padel forehand: how to hit it, which type to play, and how to fix yours</h1>
<p class="lead">The padel forehand is shorter and calmer than a tennis forehand. Learn the four steps, the three forehand types (flat, topspin, slice), when to play off the bounce or wait for the glass, and use three free tools: a forehand picker that shows where to aim, a fault fixer for forehands that go into the net, fly long or come late, and a drill builder for practice alone or with a partner.</p>
{quick("To hit a padel forehand, take the racket back early with a short backswing, turn sideways, and meet the ball out in front of you at about hip height, pushing through the back of the ball towards your target with a short finish. Play it flat most of the time, use a little topspin only on easy balls in front of you, and slice balls at chest height or off the back glass to keep them low; if the ball bounces after the service line, let it come off the glass first.", "26 December 2026")}
<p class="muted" style="margin-top:12px">Jump to: <a href="#fh-picker">which forehand?</a> · <a href="#fixer">fault fixer</a> · <a href="#steps">4 steps</a> · <a href="#types">forehand types</a> · <a href="#glass">bounce or glass</a> · <a href="#fh-rules">rules</a> · <a href="#mistakes">mistakes</a> · <a href="#drills">drills</a></p></div></header>
<section style="padding-top:10px" id="fh-picker"><div class="wrap"><div class="sh"><h2>Which forehand should I hit? Forehand picker</h2><p class="muted">Pick how high the ball is, where you meet it and where your opponents are. You get the forehand type, where to aim on their side and why. These are coaching rules of thumb, not rules.</p></div>
<div class="quiz" id="fhp">
<div class="card">
{_bq2("fhp", "h", "How high is the ball when you hit it?", [("low", "Low, below the knee"), ("hip", "Hip height"), ("chest", "Chest height or higher")], "hip")}
{_bq2("fhp", "w", "Where do you meet it?", [("bounce", "Off the bounce"), ("glass", "After it comes off the back glass")], "bounce")}
{_bq2("fhp", "o", "Where are your opponents?", [("back", "Both at the back"), ("net", "Both at the net"), ("split", "One at the net, one back")], "net")}
</div>
<aside class="result" id="fhp-out" aria-live="polite"><span class="pill b" id="fhp-pill">Forehand</span><h2 id="fhp-h" style="margin-top:10px"></h2>
<svg id="fhp-svg" viewBox="0 0 220 236" width="100%" style="max-width:260px;display:block;margin:10px auto" role="img" aria-label="Opponents' half of the court seen from behind you, with your target marked">
<rect x="10" y="16" width="200" height="200" fill="#16306e" stroke="#9fb7ff" stroke-width="2"/>
<line x1="10" y1="16" x2="210" y2="16" stroke="#fff" stroke-width="4"/><text x="110" y="11" fill="#cfd9ff" font-size="10" text-anchor="middle">Net</text>
<line x1="10" y1="155" x2="210" y2="155" stroke="#cfd9ff" stroke-width="1.5"/><line x1="110" y1="16" x2="110" y2="155" stroke="#cfd9ff" stroke-width="1.5"/>
<text x="110" y="230" fill="#cfd9ff" font-size="10" text-anchor="middle">Their back glass</text><text x="206" y="168" fill="#cfd9ff" font-size="8" text-anchor="end">service line</text>
<g id="fhp-opp" fill="#ff8a65"></g>
<ellipse id="fhp-t" cx="60" cy="190" rx="34" ry="16" fill="rgba(232,248,74,.4)" stroke="#e8f84a" stroke-width="2" stroke-dasharray="4 3"/>
</svg>
<p class="muted" style="text-align:center;margin:0;font-size:.85rem">Their half, seen from behind you, hitting from the right side of your court. Orange: opponents. Yellow: your target.</p>
<dl class="spec" id="fhp-spec"></dl><p id="fhp-why"></p><p id="fhp-link" class="wr-src"></p></aside>
</div></div></section>
<section style="padding-top:10px" id="fixer"><div class="wrap"><div class="quiz">
<div class="card">
<h2 style="font-size:1.3rem;margin-bottom:4px">Forehand fault fixer</h2><p class="muted" style="margin-top:0">Pick what goes wrong and where you are when it happens.</p>
{_bq2("pf", "prob", "What goes wrong most?", [("net", "Into the net"), ("long", "Too long or into the glass"), ("late", "I am late or rushed"), ("ctrl", "No control, sprays wide"), ("weak", "No depth, sits up"), ("arm", "Sore arm or wrist")], "net")}
{_bq2("pf", "where", "Where are you when it happens?", [("bounce", "Off the bounce, back of court"), ("glass", "After the back glass"), ("mid", "Low ball, middle of court")], "bounce")}
{_bq2("pf", "bg", "Your background", [("new", "New to racket sports"), ("ten", "I played tennis"), ("pad", "Played padel a while")], "new")}
</div>
<aside class="result" id="pf-out" aria-live="polite"><span class="pill b">Your fix</span><h2 id="pf-h" style="margin-top:10px">Into the net</h2>
<p id="pf-p"></p><h3 style="margin-top:14px;font-size:1rem">Try this, in order</h3><ol id="pf-fix" class="tp-hab"></ol><dl class="spec" id="pf-spec"></dl><p id="pf-t" class="wr-src"></p>
<div class="btns" style="margin-top:10px"><button class="btn lime sm" type="button" id="pf-copy">Copy result</button></div></aside>
</div>
<p class="muted" style="margin-top:12px">The fixes follow LTA Padel and coaching advice listed at the bottom of the page. The matching of problems to fixes is our own.</p></div></section>
{AD.format("pf-mid")}
<section style="padding-top:0" id="steps"><div class="wrap"><div class="sh"><h2>How do you hit a forehand in padel, step by step?</h2></div><div class="grid">{_cards([
    ("Prepare early, swing short", "Take the racket back as soon as you see the ball coming to your forehand. Padel needs little power, so a short backswing is enough, and it gives you more time to read the ball."),
    ("Turn sideways", "Turn your shoulders and stand side-on, so your weight can move from the back foot to the front foot. An open stance turns the shot into an arm-only hit."),
    ("Contact in front, at hip height", "Let the ball come to the side of your body and meet it out in front, at about hip height. Move your feet so you are not too close to the ball or reaching for it."),
    ("Push through, finish short", "Push through the back of the ball on a flat, front-to-back path, with the face pointing at your target. No big tennis follow-through over the shoulder."),
], pill="Step")}</div>
<p style="margin-top:12px">Grip: a continental grip works for every padel shot; some coaches let improving players turn the hand one bevel towards the forehand for drives from the back only. See <a href="{href("padel-grip.html")}">how to hold a padel racket</a>.</p></div></section>
<section style="padding-top:0" id="types"><div class="wrap"><div class="sh"><h2>What are the types of forehand in padel?</h2><p class="muted">Coaches name three: flat, topspin and slice. The forehand lob is a flat or slightly sliced forehand hit high.</p></div>
<div class="tbl"><table><thead><tr><th scope="col">Forehand</th><th scope="col">How it is hit</th><th scope="col">Use it when</th><th scope="col">Avoid it when</th></tr></thead><tbody>
<tr><td><strong>Flat</strong></td><td>Face square to the target, push straight through the ball</td><td>Most of the time. It is easy to disguise: the same swing can go fast at a player, slow to the feet or up as a lob</td><td>The ball is very high or very low and you need spin to keep it in</td></tr>
<tr><td><strong>Topspin</strong></td><td>Short take-back, then a light brush up and over the ball, much less than in tennis</td><td>An easy ball at about hip height that you can meet in front of you, to make it dip to the feet</td><td>The ball is at chest height or higher, or it is coming off the back glass</td></tr>
<tr><td><strong>Slice</strong></td><td>Slightly open face, swing a little high to low and through the ball</td><td>The ball is at chest height, or you are under pressure near the glass and want it to stay low</td><td>You chop down hard: too much slice floats or dies in the net</td></tr>
<tr><td><strong>Forehand lob</strong></td><td>Open face, lift the ball high and deep with a slow swing</td><td>Both opponents are at the net and you want to push them back and take the net yourself</td><td>It would land short: a short lob gives them an easy smash</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Coming from tennis and hitting only topspin? Coaches suggest learning the flat forehand first, because it surprises opponents more. More on high balls: <a href="{href("padel-lob.html")}">how to hit a lob</a> and <a href="{href("padel-chiquita.html")}">the chiquita</a>.</p></div></section>
<section style="padding-top:0" id="aim"><div class="wrap"><div class="sh"><h2>Where should you aim a padel forehand?</h2></div><div class="grid">{_cards([
    ("Cross-court by default", "The diagonal is longer than the line, so a cross-court forehand gives you more court and more room for error. Go down the line only on an easy ball."),
    ("Low against net players", "When both opponents are at the net, keep the ball low so they have to volley up, or lob over them. Hitting hard at their chest usually comes back faster."),
    ("Deep against back players", "When they are both back, a deep flat or topspin forehand lets you and your partner move up to the net."),
    ("Safe first", "From the back, your forehand's main job is to keep the rally going, not to win it. Attack only an easy ball in front of you."),
], pill="Aim")}</div></div></section>
<section style="padding-top:0" id="glass"><div class="wrap"><div class="sh"><h2>Off the bounce or off the glass?</h2><p class="muted">The service line is your decision line.</p></div>
<div class="tbl"><table><thead><tr><th>The ball bounces</th><th>Play it</th><th>Why</th></tr></thead><tbody>
<tr><td>Before the service line</td><td>Straight off the bounce</td><td>It will not reach the back glass with enough pace to play after it</td></tr>
<tr><td>After the service line</td><td>Let it hit the back glass, then play it</td><td>The glass slows it down and gives you more time and a better contact point</td></tr>
<tr><td>Slow ball, any depth</td><td>Usually off the bounce</td><td>You have time to set up</td></tr>
<tr><td>Fast ball, deep</td><td>Off the glass</td><td>Let the wall take the pace</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Drill, "yellow card, red card" (LTA Padel): play normal points. If a ball bounces past the service line and you hit it before the glass, that is a yellow card. A second one in the same rally is a red card and you lose the point. More on the glass: <a href="{href("padel-back-glass.html")}">playing off the back glass</a>.</p></div></section>
<section style="padding-top:0" id="fh-rules"><div class="wrap"><div class="sh"><h2>Padel forehand rules: what you can and cannot do</h2><p class="muted">From the FIP Rules of Padel (2026 edition). They apply to every groundstroke, forehand or backhand.</p></div>
<div class="tbl"><table><thead><tr><th scope="col">Situation</th><th scope="col">Allowed?</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>Hit the forehand after the ball has bounced and come off your back or side glass</td><td>Yes, as long as it has not bounced twice on the ground</td><td style="white-space:nowrap">12.3, 13.1c</td></tr>
<tr><td>Hit your forehand into your own glass so it goes back over the net</td><td>Yes, if it then bounces on their side</td><td style="white-space:nowrap">14.1b</td></tr>
<tr><td>Hit your forehand into your own metal fence</td><td>No: you lose the point</td><td style="white-space:nowrap">13.1l</td></tr>
<tr><td>Your forehand hits their glass before their ground</td><td>No: it is out and you lose the point</td><td style="white-space:nowrap">13.1g</td></tr>
<tr><td>Your forehand hits an opponent before it bounces</td><td>Yes: you win the point</td><td style="white-space:nowrap">14.1a</td></tr>
<tr><td>Hit the ball twice in one swing by accident</td><td>Only if it was one single swing with no real change in the ball's path</td><td style="white-space:nowrap">13.1i, 14.1h</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">All the walls in one place: <a href="{href("wall-rules.html")}">padel wall rules</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel forehand vs tennis forehand</h2></div>
<div class="tbl"><table><thead><tr><th></th><th>Tennis forehand</th><th>Padel forehand</th></tr></thead><tbody>
<tr><td>Backswing</td><td>Big loop</td><td>Short, racket back early</td></tr>
<tr><td>Contact height</td><td>Often around the waist to chest, with topspin</td><td>About hip height, flatter or with a little slice</td></tr>
<tr><td>Finish</td><td>Over the shoulder</td><td>Short, towards the target</td></tr>
<tr><td>Main aim</td><td>Pace and depth to win the point</td><td>Control and placement: keep it low and away from the net pair</td></tr>
<tr><td>Wrist</td><td>Often brushes up for topspin</td><td>Firmer and quieter</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Coming from tennis? The <a href="{href("padel-racket-for-tennis-players.html")}">racket picker for tennis players</a> lists the habits that cost the most padel points.</p></div></section>
<section style="padding-top:0" id="mistakes"><div class="wrap"><div class="sh"><h2>What are the most common padel forehand mistakes?</h2></div><div class="grid">{_cards([
    ("Hitting too hard", "The forehand feels like your strongest shot, so you swing harder. Most forehand errors are pace errors: aim for control and vary the pace."),
    ("Too much slice", "Chopping down on the ball makes it float or die in the net. Push through the ball so slices stay low off the glass."),
    ("Late preparation", "If the racket goes back only when the ball arrives, you rush the finish. Get it back as soon as you know it is a forehand."),
    ("Standing still", "Not turning and not moving the feet leaves you too close or too far. Take small steps until the ball is at the side of your body."),
], pill="Mistake")}</div></div></section>
{FH_DRILL_SEC}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What about the backhand?</h2></div>
<p>The padel backhand works on the same ideas: racket back early, short backswing, turn sideways, contact in front, push through towards the target. Most players hit it one-handed with the continental grip, which also makes it easier to play off the glass and at the net. If a ball is high on your backhand side, it is often a chance to play a <a href="{href("bandeja-vs-vibora.html")}">bandeja</a> or a <a href="{href("padel-volley.html")}">volley</a> instead.</p>
<p style="margin-top:12px">Next steps: <a href="{href("padel-lob.html")}">the lob</a>, <a href="{href("padel-chiquita.html")}">the chiquita</a>, <a href="{href("padel-return-of-serve.html")}">return of serve</a>, <a href="{href("padel-solo-practice.html")}">solo practice</a> and the full <a href="{href("fix-my-padel.html")}">problem fixer</a>.</p>
<p style="margin-top:12px">Full guide with a one- vs two-handed table and a fault fixer: <a href="{href("padel-backhand.html")}">how to hit a padel backhand</a>.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 28 Nov 2026: LTA Padel "How to play padel forehands and backhands" (early preparation, short backswing, push-through motion, contact in front of the body, face to target, service line as the decision line, "yellow card, red card" drill); The Padel School "The Padel Forehand" (take the racket back early, sideways feet with weight back to front, horizontal swing, hip-height contact, open-stance error) and "The Padel Forehand Biggest Mistakes" (too much slice, distance from the ball, not turning, hitting too hard). Checked 12 Dec 2026: The Padel School "Which padel forehand should you use?" (flat, topspin and slice; flat is easy to disguise; no topspin on high balls or off the back glass; light brush for topspin) and HEAD "Beginner's guide to padel shots" (flat, topspin and slice forehands; slice at chest height to keep it low; light topspin to dip to the feet; cross-court gives more margin; lob when opponents hold the net, short lobs get smashed). Rules: FIP Rules of Padel, 2026 edition. Grip advice from our <a href="{href("padel-grip.html")}">grip guide</a>. Written in our own words.</p></div></section>'''
pf_faq = [
    ("How do you hit a forehand in padel?", "Take the racket back early with a short backswing, turn sideways, meet the ball in front of you at about hip height and push through it towards your target with a short finish."),
    ("What grip do you use for a padel forehand?", "The continental grip works for every padel shot. Some coaches let improving players turn the hand slightly towards an eastern forehand grip for drives from the back, but never at the net."),
    ("Why does my padel forehand go into the net?", "Usually you chop down with too much slice, let the ball drop too low, or stand too close. Push through the back of the ball and meet it in front at about hip height."),
    ("Should I hit the forehand before or after the glass?", "If the ball bounces before the service line, play it off the bounce. If it bounces after the service line, let it hit the back glass first."),
    ("Is a padel forehand like a tennis forehand?", "No. It uses a shorter backswing, a flatter path, a short finish and much less pace. Placement and keeping the ball low matter more than power."),
    ("What are the types of forehand in padel?", "Flat, topspin and slice. Flat is the main one and is easy to disguise; light topspin makes an easy ball dip to the feet; slice keeps a chest-high ball or a ball off the glass low. A forehand lob is a flat or sliced forehand hit high and deep."),
    ("Should I use topspin on my padel forehand?", "Only a little, and only on easy balls about hip height that you meet in front of you. Do not use topspin on balls at chest height or coming off the back glass: play those flat or with slice."),
    ("Where should I aim my forehand in padel?", "Cross-court most of the time, because it gives you more room. Keep it low at the feet when both opponents are at the net, or lob over them; hit deep when they are both at the back."),
    ("Can you hit a forehand off your own glass in padel?", "Yes. After the ball bounces on your side it may hit your glass and you can still play it before the second bounce. You may also hit the ball into your own glass so it goes over the net, but never into your own metal fence."),
    ("How hard should I hit a padel forehand?", "Less hard than you think. Most forehand errors come from overhitting. Control the pace and aim low, cross-court or at the feet of the net player."),
]
page("padel-forehand.html", "Padel Forehand: How to Hit It, Types + Forehand Picker",
     "How to hit a padel forehand in 4 steps: flat, topspin or slice, where to aim, bounce or glass, FIP rules, 8 forehand drills, plus a picker and drill builder.",
     pf, pf_faq + fh_drill_faq, "Padel forehand")

# ---------- 2. PADEL RACKET SHAPES ----------
_RS_PATH = {
    "round": '<ellipse cx="60" cy="74" rx="47" ry="57"/>',
    "teardrop": '<path d="M60 16C104 16 110 62 101 92C93 118 77 132 60 134C43 132 27 118 19 92C10 62 16 16 60 16Z"/>',
    "diamond": '<path d="M60 16C88 16 104 30 107 52L96 104C88 124 73 133 60 134C47 133 32 124 24 104L13 52C16 30 32 16 60 16Z"/>',
}
_RS_SS = {"round": (60, 78, 26, 30), "teardrop": (60, 66, 22, 24), "diamond": (60, 50, 16, 17)}
def _rs_svg(k, name):
    cx, cy, rx, ry = _RS_SS[k]
    holes = "".join(f'<circle cx="{x}" cy="{y}" r="2.2"/>' for x in range(36, 90, 12) for y in range(36, 116, 12) if (x - 60) ** 2 / 40 ** 2 + (y - 75) ** 2 / 50 ** 2 < 1)
    return f'''<svg viewBox="0 0 120 196" width="120" height="196" role="img" aria-label="{name} padel racket with its sweet spot marked" style="display:block;margin:0 auto 8px">
<g fill="#16306e" stroke="#9fb7ff" stroke-width="3">{_RS_PATH[k]}</g>
<rect x="53" y="132" width="14" height="56" rx="5" fill="#0b1530" stroke="#9fb7ff" stroke-width="2"/>
<g fill="#0b1530">{holes}</g>
<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="rgba(232,248,74,.35)" stroke="#e8f84a" stroke-width="2" stroke-dasharray="4 3"/>
</svg>'''
rs_shapes = "".join(f'<div class="card" style="text-align:center">{_rs_svg(k, n)}<h3>{n}</h3><p>{t}</p></div>' for k, n, t in (
    ("round", "Round", "Big sweet spot in the middle, low balance. The most control and the most forgiving."),
    ("teardrop", "Teardrop", "Medium sweet spot a little higher, medium balance. A mix of control and power."),
    ("diamond", "Diamond", "Small sweet spot near the top, high balance. The most power, the least forgiving."),
))
rs = f'''<header class="hero"><div class="wrap"><h1>Padel racket shapes: round, teardrop or diamond?</h1>
<p class="lead">The shape of a padel racket decides where the sweet spot sits and where the weight is, and that changes control, power and how kind it is to your arm. See the three shapes to scale, compare them side by side, and answer five questions to find the shape that suits you.</p>
{quick("Round padel rackets have a large sweet spot in the middle and a low balance, so they give the most control and suit beginners and defensive players. Diamond rackets have a small sweet spot near the top and a high balance, so they give the most power and suit experienced attacking players. Teardrop rackets sit in between and suit most improving and all-round players. If your elbow or shoulder gets sore, stay with round or a low-balance teardrop. A hybrid is a maker's label for a blend of two shapes, not a fourth standard shape.", "2026-12-29")}
<p class="muted" style="margin-top:10px">Jump to: <a href="#rsh-out">shape picker</a> · <a href="#real">shapes in 29 real rackets</a> · <a href="#hybrid">hybrid rackets</a> · <a href="#spot">how to tell the shape</a></p></div></header>
<section style="padding-top:10px"><div class="wrap"><div class="grid">{rs_shapes}</div>
<p class="muted" style="margin-top:10px">Our own drawings. The yellow dashed area shows roughly where the sweet spot is on each shape.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="quiz">
<div class="card">
<h2 style="font-size:1.3rem;margin-bottom:4px">Which racket shape suits me?</h2><p class="muted" style="margin-top:0">Five quick questions.</p>
{_bq2("rsh", "lvl", "How long have you played padel?", [("0", "Under 6 months"), ("1", "6 months to 2 years"), ("2", "Over 2 years, or I compete")], "0")}
{_bq2("rsh", "sty", "How do you like to win points?", [("0", "Steady: few errors, long rallies"), ("1", "A bit of both"), ("2", "Attack: smashes and winners")], "1")}
{_bq2("rsh", "fq", "How often do you play?", [("0", "Once a week or less"), ("1", "2 to 3 times a week"), ("2", "4 times or more")], "0")}
{_bq2("rsh", "side", "Which side do you play? (right-hander)", [("0", "Right (drive) side"), ("1", "Not sure or both"), ("2", "Left (revés) side")], "1")}
{_bq2("rsh", "arm", "Any elbow, wrist or shoulder pain?", [("0", "No"), ("1", "Sometimes"), ("2", "Yes, often")], "0")}
</div>
<aside class="result" id="rsh-out" aria-live="polite"><span class="pill b">Your shape</span><h2 id="rsh-h" style="margin-top:10px">Round</h2>
<div class="cp-scale" aria-hidden="true"><i id="rsh-dot"></i></div><div class="cp-lab"><span>Round</span><span>Teardrop</span><span>Diamond</span></div>
<p id="rsh-p"></p><dl class="spec" id="rsh-spec"></dl><p id="rsh-t" class="wr-src"></p>
<div class="btns" style="margin-top:10px"><button class="btn lime sm" type="button" id="rsh-copy">Copy result</button></div></aside>
</div>
<p class="muted" style="margin-top:12px">Level and style count most. Arm pain caps the result at a low-balance teardrop. The scoring is our own; the balance and weight ranges come from the sources below.</p></div></section>
{AD.format("rsh-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Round vs teardrop vs diamond at a glance</h2></div>
<div class="tbl"><table><thead><tr><th></th><th>Round</th><th>Teardrop</th><th>Diamond</th></tr></thead><tbody>
<tr><td>Sweet spot</td><td>Large, in the centre</td><td>Medium, a little above centre</td><td>Small, near the top</td></tr>
<tr><td>Balance</td><td>Low (head-light), about 250 to 260 mm</td><td>Medium, about 265 to 270 mm</td><td>High (head-heavy), about 270 to 280 mm or more</td></tr>
<tr><td>Control</td><td>Most</td><td>Good</td><td>Least</td></tr>
<tr><td>Power</td><td>Least</td><td>Medium to high</td><td>Most</td></tr>
<tr><td>Forgiveness on mis-hits</td><td>High</td><td>Medium</td><td>Low</td></tr>
<tr><td>Easy on the arm</td><td>Yes</td><td>Mostly, if the balance is not high</td><td>Least: more strain for untrained arms</td></tr>
<tr><td>Usually suits</td><td>Beginners, defensive and steady players</td><td>Improving and all-round players</td><td>Experienced attackers, often on the left side</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Balance is measured from the bottom of the handle. Ranges are from the Tennis Warehouse racket guide; brands measure slightly differently, so treat them as a guide. Check any racket's numbers with the <a href="{href("racket-balance.html")}">balance decoder</a>.</p></div></section>
<!--RS_REAL-->
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Does shape matter more than weight?</h2></div>
<p>Shape, balance and weight work together. Most rackets weigh about 350 to 380 g; HEAD says beginners and intermediates usually prefer about 340 to 360 g and tournament players about 360 to 375 g. A light diamond can feel easier than a heavy round racket, and a teardrop with a low balance plays closer to a round one. Pick the shape for your game, then the weight for your body: the <a href="{href("padel-racket-weight.html")}">racket weight calculator</a> gives a number in grams.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>When should you change racket shape?</h2></div><div class="grid">{_cards([
    ("Round to teardrop", "When you hit cleanly in the middle of the face most of the time, play a few times a week and want more depth on overheads."),
    ("Teardrop to diamond", "When you finish most points at the net with smashes and bandejas, hit the sweet spot reliably and have no arm pain."),
    ("Back to round", "If your elbow or shoulder starts to hurt, or you miss more than you win with a head-heavy racket, go back to a lower balance."),
    ("Try before you buy", "Many clubs rent or demo rackets. Play a full session with a new shape before you spend; the first few games always feel strange."),
], pill="Change")}</div>
<p style="margin-top:12px">Not sure about your level? Try the <a href="{href("level-calculator.html")}">level calculator</a>. Two rackets in mind? <a href="{href("compare-padel-rackets.html")}">Compare them side by side</a>. Want the full spec? Use the <a href="{href("racket-finder.html")}">racket finder</a> or the <a href="{href("control-vs-power-padel-racket.html")}">control vs power test</a>.</p></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Shop padel rackets by shape</h3><p>Filter by shape first, then check the weight and balance in the product details.</p><ul class="aff-links"><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-teardrop-rackets")}" {AFF_ATTR}>Teardrop rackets</a></li><li><a href="{go("padel-diamond-rackets")}" {AFF_ATTR}>Diamond rackets</a></li><li><a href="{go("padel-black-friday-rackets")}" {AFF_ATTR}>Black Friday racket deals</a></li><li><a href="{go("padel-rackets")}" {AFF_ATTR}>All rackets</a></li></ul>{AFF_NOTE}</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 28 Nov 2026: Playtomic "Different padel racket shapes" (8 Apr 2025, edited 8 May 2025: sweet spot position and who each shape suits); HEAD "How to choose a padel racquet" (shape and sweet spot, low/medium/high balance by shape, 340 to 360 g and 360 to 375 g weight bands); Tennis Warehouse "How to choose a padel racket" (balance ranges in mm by shape, forgiveness, arm strain with head-heavy and diamond rackets, adult weights 350 to 380 g); Wilson "How to choose a padel racquet" (updated 12 Sep 2026: round control, teardrop balance of both, diamond power with higher balance). All four agree on the round-control, diamond-power pattern. Written in our own words; we name no models.</p></div></section>'''
rs_faq = [
    ("Which padel racket shape is best for beginners?", "Round. It has the biggest sweet spot in the middle of the face and a low balance, so mis-hits still go over and it is easy on the arm."),
    ("What is the difference between round, teardrop and diamond padel rackets?", "Round gives the most control with a big central sweet spot. Diamond gives the most power with a small sweet spot near the top. Teardrop is in between."),
    ("Is a teardrop padel racket good for intermediate players?", "Yes, it is the usual next step for improving and all-round players who want a little more power without losing much control."),
    ("Is a diamond padel racket bad for tennis elbow?", "It carries more risk. Diamond rackets are usually head-heavy, and racket guides warn that a high balance can strain the elbow in untrained arms. Stay round or low-balance teardrop if you have pain, and see a doctor or physio if it lasts."),
    ("What balance does a round padel racket have?", "Usually low, about 250 to 260 mm from the bottom of the handle. Teardrops are about 265 to 270 mm and diamonds about 270 to 280 mm or more."),
    ("Do professionals use diamond rackets?", "Many attacking pros do, but plenty use teardrop or even round rackets. Shape is a personal choice, not a sign of level."),
]
# 29 Dec 2026: page() call moved to the end of demand34.py so the shapes page can use the racket database rows (_R).

DEMAND_PAGES += ["padel-forehand.html", "padel-racket-shapes.html"]
exec((ROOT / "demand17.py").read_text())
