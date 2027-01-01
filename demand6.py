# ---------------- DEMAND RUN 9 (27 Nov 2026): volley guide + volley picker + fault finder, return of serve picker, back glass rebound picker ----------------
# Executed from demand5.py (shares page(), quick(), href(), e(), AD, go(), AFF_ATTR, AFF_NOTE, _bq2).

def _cards(rows, pill=None):
    out = []
    for i, (a, b) in enumerate(rows):
        top = f'<span class="pill b">{e(pill)} {i + 1}</span><h3 style="margin-top:10px">' if pill else "<h3>"
        out.append(f'<div class="card">{top}{e(a)}</h3><p>{b}</p></div>')
    return "".join(out)

# ---------- 1. PADEL VOLLEY ----------
vo_steps = [
    ("Racket up and in front", "Wait with the racket head up, in front of your body and above net height. Then you only push it forward, you never have to lift it first."),
    ("Continental grip", "Hold it like a hammer, the same grip for forehand and backhand volleys. A flat, frying-pan grip opens your wrist and the ball flies up."),
    ("Turn the shoulders", "Turn your shoulders towards the side the ball is coming. The turn is your backswing, so the racket hardly goes back."),
    ("Short, firm punch", "A volley is a block or a short push, not a swing. Meet the ball out in front of your body and stop the racket soon after contact."),
    ("Step in", "Step towards the ball with the opposite foot (left foot on a right-hander's forehand, right foot on the backhand). The power comes from the step, not the arm."),
    ("Low ball? Bend the knees", "Get down to the ball with your legs and keep the racket head up. Do not drop the racket head to reach a low ball."),
]
vo_types = [
    ("Block volley", "For fast balls at you. Hold the racket firm and let the ball's own speed send it back. Aim deep and through the middle."),
    ("Push (deep) volley", "For an easier rally ball. Push the ball deep, past the service line, to keep your opponents back."),
    ("Slice (fizz) volley", "For slow balls you can attack. Cut under the ball for backspin so it stays low after the back glass and is hard to play."),
    ("Setup volley", "A softer, sliced volley into the back corner, landing just before the glass. It sets up the next ball rather than trying to win now."),
    ("First volley", "The first ball after you serve and run in. Get the racket up early, play it deep, and only finish if the ball is really easy."),
    ("Low volley", "A ball below the net. Bend your knees, open the face a little and play it slow and deep. You cannot attack from below the net."),
]
import math as _m
def _vhd_cell(h, d, net=0.88):
    n = net + 0.033
    if h <= n:
        return "Cannot hit down"
    ang = _m.degrees(_m.atan((h - n) / d))
    x = n * d / (h - n)
    return f"{ang:.0f}°, lands {x:.1f} m" if x <= 10 else f"{ang:.0f}°, past the glass"
def _vhd_row(h):
    return f"<tr><td>{h:.1f} m</td>" + "".join(f"<td>{_vhd_cell(h, d)}</td>" for d in (1.5, 2.5, 4)) + "</tr>"
def _vrt_cell(d, kmh, hit=9.0, rt=0.25):
    t = (hit + d) / (kmh / 3.6)
    left = t - rt
    return f"{t:.2f} s ({left:.2f} s left)" if left > 0 else f"{t:.2f} s (none left)"
def _vrt_row(d):
    return f"<tr><td>{d:g} m</td>" + "".join(f"<td>{_vrt_cell(d, v)}</td>" for v in (50, 80, 110)) + "</tr>"

# 26 Dec 2026 striking distance 4th pass: "volley it or let it go?" decision helper (shared by the static table and #vlg in app.js)
VLG = {
 "full": {"*": ("Leave it: the point is yours", "If the ball hits your back glass or the fence before it bounces on your side, the other team loses the point (FIP rule 13.1(g)). Step out of its way and keep your racket clear: if it touches you or your clothes first, you lose the point (13.1(k)). Only leave it when you are sure. If it might bounce first, play it.")},
 "short": {
  "net-low": ("Low volley, slow and deep", "The ball will not come back to you off the glass, so it must be played. You are below the net, so do not attack: bend your knees and push it slow and deep."),
  "net-mid": ("Volley it", "This is the ball you came to the net for. Block it if it is fast, push it deep if not, and stay where you are."),
  "net-high": ("Volley it firmly or smash", "A high ball that will die short is your chance to finish. Step in and hit down into the corner or at the feet."),
  "mid-low": ("Half volley or low volley, then keep moving in", "If you wait, it lands at your feet or bounces twice. Bend your knees, play it short-swing, slow and deep, then take another step towards the net."),
  "mid-mid": ("Volley it and move in", "Take it early before it drops. A deep push volley lets you reach a better spot at 2 to 3 m from the net."),
  "mid-high": ("Bandeja", "Control first. A bandeja keeps the ball deep and gives you time to move forward."),
  "back-low": ("Run in and hit after the bounce", "A short ball will not reach your glass. Move forward and hit it after it bounces, before the second bounce, low or as a lob."),
  "back-mid": ("Run in and hit after the bounce", "Get your feet to the ball rather than reaching for a volley from the back. A low drive or a lob, then follow it in if it went deep."),
  "back-high": ("Let it bounce, then attack it", "A high, short ball sits up after the bounce. Let it bounce and hit a firm drive, or step in for a bandeja if it is still above your head."),
 },
 "glass": {
  "net-low": ("Volley it, low and deep", "Leaving it means running back and handing the net to the other pair. Play a slow, deep volley with a little slice instead."),
  "net-mid": ("Volley it", "Stay at the net. A block on a fast ball, a deep push on a slower one. Do not let a ball at this height go past you."),
  "net-high": ("Bandeja or víbora, or turn and run", "If you can reach it above and a little in front of you, play a bandeja and keep the net. If it is clearly over you, it is a good lob: turn, run back, let it bounce and play it off the glass."),
  "mid-low": ("Let it go to the glass", "A ball below the net at the service line is one of the hardest volleys in padel and usually pops up. Step back, let it bounce and come off the glass, then play it."),
  "mid-mid": ("Volley if you are moving forward; otherwise let it go", "Moving in with your racket ready? Push a deep volley and keep going. Standing still or going back? Let it bounce, take it off the glass and come in on the next ball."),
  "mid-high": ("Bandeja, or let it go to the glass", "If you can hit it above and slightly in front of you, play a bandeja. If it is going over you, let it bounce and play it after the glass."),
  "back-low": ("Let it bounce and play it off the glass", "From the back, the glass gives you time. Let it bounce, wait for it to come off the glass, and lift a lob or play a low ball to their feet."),
  "back-mid": ("Let it bounce and play it off the glass", "A volley from the back is a gift for the pair at the net. Let the ball bounce, use the glass, and play your shot with more time."),
  "back-high": ("Let it bounce, use the glass", "Let it bounce and come off the back glass. If it comes off high, you can hit down from there (a bajada); if not, play a lob."),
 },
}
VLG_POS = [("net", "At the net (2 to 3 m)"), ("mid", "Around the service line"), ("back", "At the back, near my glass")]
VLG_HT = [("low", "Below net height"), ("mid", "Waist to shoulder"), ("high", "Above my head")]
VLG_DEST = [("glass", "Bounce on my side, then reach the glass"), ("short", "Bounce on my side and die before the glass"), ("full", "Hit my glass or fence without bouncing")]
def _vlg_row(dest, lab):
    if dest == "full":
        return f"<tr><td>{e(lab)}</td>" + "".join(f"<td>{e(VLG['full']['*'][0])}</td>" for _ in VLG_POS) + "</tr>"
    return "".join(f"<tr><td>{e(lab)}, ball {e(hl.lower())}</td>" + "".join(f"<td>{e(VLG[dest][p + '-' + h][0])}</td>" for p, _ in VLG_POS) + "</tr>" for h, hl in VLG_HT)
import json as _json
VLG_JSON = e(_json.dumps({d: {k: list(v) for k, v in m.items()} for d, m in VLG.items()}))
# 31 Dec 2026 striking distance 5th pass: do volleys win points? pro winners/errors data + volley scorecard (#vws-s)
VWS = {"men": {"fh": [6.0, 9.2], "bh": [3.4, 11.3], "oh": [24.4, 7.0], "end": "29.8"}, "women": {"fh": [6.4, 9.9], "bh": [3.8, 12.4], "oh": [17.3, 11.0], "end": "34.4"}}
def _vws_row(lab, k):
    m, w = VWS["men"][k], VWS["women"][k]
    return f"<tr><th scope=\"row\">{lab}</th><td>{m[0]:.1f}%</td><td>{m[1]:.1f}%</td><td>{m[0]/m[1]:.2f}</td><td>{w[0]:.1f}%</td><td>{w[1]:.1f}%</td><td>{w[0]/w[1]:.2f}</td></tr>"
def _vws_in(id_, lab, v):
    return f'<div class="q"><h3><label for="{id_}">{lab}</label></h3><input class="search" id="{id_}" type="number" min="0" max="200" value="{v}" inputmode="numeric"></div>'
VWS_SEC = f'''<section style="padding-top:0" id="vws-s"><div class="wrap"><div class="sh"><h2>Do volleys win points in padel? What pro match data says</h2><p class="muted">Short answer: volleys end about 3 in 10 pro points, but they end more of them with an error than with a winner. In both men's and women's pro padel, a forehand volley gives about 2 winners for every 3 errors, and a backhand volley only about 1 winner for every 3 errors. The smash and bandeja are the shots that finish points. So the volley's job is to keep the net and wait for the easy ball.</p></div>
<div class="gen" id="vws" data-b="{e(_json.dumps(VWS))}">
<div class="gen-main"><div class="card">
<p class="muted" style="margin-top:0"><b>Your volley scorecard.</b> After a match, count the points that ended on one of your volleys (a partner or friend can tally them, or use the <a href="{href("padel-match-tracker.html")}">match tracker</a>). Then compare your winners and errors with the pros.</p>
<div class="grid" style="gap:12px">
{_vws_in("vws-fw", "Forehand volley winners", 3)}
{_vws_in("vws-fe", "Forehand volley errors", 5)}
{_vws_in("vws-bw", "Backhand volley winners", 1)}
{_vws_in("vws-be", "Backhand volley errors", 6)}
</div>
{_bq2("vws", "t", "Compare with", [("men", "Men's pro tour"), ("women", "Women's pro tour")], "men")}
</div></div>
<aside class="gen-side"><div class="result" id="vws-out" aria-live="polite"><h2 id="vws-h">Your volleys vs the pros</h2><p id="vws-p"></p><p id="vws-x" class="wr-src"></p></div></aside>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt" style="min-width:640px"><caption style="text-align:left;padding:10px 0;font-weight:700">How pro points end, by the last shot (share of all points; winners per error)</caption><thead><tr><th scope="col">Last shot</th><th scope="col">Men: winner</th><th scope="col">Men: error</th><th scope="col">Men: winners per error</th><th scope="col">Women: winner</th><th scope="col">Women: error</th><th scope="col">Women: winners per error</th></tr></thead><tbody>
{_vws_row("Forehand volley", "fh")}{_vws_row("Backhand volley", "bh")}{_vws_row("Bandeja or smash", "oh")}
</tbody></table><p class="muted" style="font-size:.85rem">Our calculation from Escudero-Tena and others (2022), Table 2, points that were not key points, World Padel Tour 2021 quarter-finals to finals. Shares are of all points in that group, rounded.</p></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>The backhand volley is the weak spot</h3><p>In the 2022 study the men's backhand volley was the least effective shot of all, and for women only the shot off the back glass was worse. If you lose a lot of points here, you are in good company. Play it deep and through the middle, not for the corner.</p></div>
<div class="card"><h3>Volleys keep you at the net</h3><p>Pro data shows that most winners are hit from the net zone, but the finishing blow is usually an overhead. The volley sets it up: a deep volley forces a weak lob, and the lob becomes your smash or bandeja.</p></div>
<div class="card"><h3>How to read your score</h3><p>Fewer than 1 winner for every 3 backhand volley errors, or 2 for every 3 on the forehand? You are going for too much. Aim for fewer errors first: a volley that comes back deep is a good volley, even if it does not win the point.</p></div>
</div>
<div class="card" style="margin-top:18px"><h3>How we check these numbers</h3><p>Last checked 31 Dec 2026. Main source: Escudero-Tena, Muñoz, Sánchez-Alcaraz, García-Rubio and Ibáñez, "Analysis of Errors and Winners in Men's and Women's Professional Padel", Applied Sciences 12(16) 8125 (2022): 2,759 points (1,432 men's, 1,327 women's) from games that reached a golden point in six World Padel Tour 2021 events, quarter-finals to finals. It reports that 41.3% of men's and 36.8% of women's points ended with a winner and the rest with an error, and that the last shot was a volley in 29.8% of men's and 34.4% of women's points (forehand 15.1% and 14.7% backhand for men, 18.8% and 15.6% for women). The authors advise training the backhand volley and treating volleys as continuity shots, not finishing shots. Second source: the "Performance Analysis in Padel: A Systematic Review" (Journal of Human Kinetics, 2023), which summarises other match studies: in one (1,927 points, 14 World Padel Tour matches) the smash gave 43% of winners and volleys 28.4%, volleys also gave 30.2% of errors, and 56% of winners came from the net; in another, 82.7% of winning shots were hit at the net against 46.5% of errors. Winners-per-error figures and the scorecard verdicts are our own calculation and advice. Pro data is from the pro tour; your club matches will look different, so compare your own numbers over time.</p></div>
</div></section>
'''
vo = f'''<header class="hero"><div class="wrap"><h1>Padel volley: how to volley in padel, which volley to play, and how to fix it.</h1>
<p class="lead">Most points in padel are won at the net, and the volley is how you stay there. Learn the six basics, pick the right volley for the ball coming at you, fix the volley that keeps going wrong, then count your deep volleys in practice.</p>
<p class="muted" style="margin:10px 0 0"><a href="#vop">Volley picker</a> · <a href="#vo-drop">Drop volley and half volley</a> · <a href="#vlg-s">Volley or let it bounce?</a> · <a href="#vhd">Can I hit down?</a> · <a href="#vrt-s">How much time do I have?</a> · <a href="#vws-s">Do volleys win points?</a> · <a href="#vo-fb">Forehand vs backhand</a> · <a href="#vo-map">Where to stand and aim</a> · <a href="#vo-tn">Padel vs tennis volley</a> · <a href="#vo-rules">Volley rules</a> · <a href="#vot">Practice counter</a></p>
{quick("A padel volley is a shot you hit before the ball bounces, usually at the net. Keep the racket up and in front with a continental grip, turn your shoulders and play a short, firm punch in front of your body while stepping in with the opposite foot; do not swing. Send most volleys deep, past the service line and through the middle: a block on fast balls, a deep push on easy balls, a slice on slow balls you can attack. You can only hit down on a volley you meet above net height, so move in and take the ball early. From 2 to 3 m, a firm drive reaches you in about half a second, so hold the racket up before they hit. Not sure whether to volley or let it bounce? At the net, volley; at the back, let it bounce and use the glass; and never touch a ball that will hit your glass without bouncing, because that point is yours. In pro padel about 3 in 10 points end on a volley, but volleys give more errors than winners, so use them to keep the net and let the smash finish.", "2026-12-31")}</div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="vop">
<div class="card"><h2 style="font-size:1.3rem;margin-bottom:4px">Which volley should I play?</h2><p class="muted" style="margin-top:0">Three questions about the ball coming at you.</p>
{_bq2("vop", "spd", "How fast is the ball?", [("fast", "Fast"), ("med", "Medium"), ("slow", "Slow, floating")], "med")}
{_bq2("vop", "ht", "Where do you meet it?", [("low", "Below the net"), ("chest", "Net to chest height"), ("high", "Above the shoulder")], "chest")}
{_bq2("vop", "opp", "Where are your opponents?", [("back", "Both at the back"), ("mid", "One coming in"), ("net", "Both at the net")], "back")}</div>
<aside class="result" id="vop-out" aria-live="polite"><h2 id="vop-h"></h2><p id="vop-p"></p><p id="vop-t" class="wr-src"></p></aside>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you hit a volley in padel?</h2><p class="muted">Six basics. They are the same for forehand and backhand. Grip details in our <a href="{href("padel-grip.html")}">grip guide</a>, including <a href="{href("padel-grip.html")}#ready">how to hold the racket at the net</a>.</p></div>
<div class="grid">{_cards(vo_steps, "Step")}</div></div></section>
{AD.format("vo-mid")}
<section><div class="wrap"><div class="sh"><h2>Types of padel volley</h2><p class="muted">Pick by the ball, not by what you would like to play.</p></div>
<div class="grid">{_cards(vo_types)}</div></div></section>
<section style="padding-top:0" id="vo-drop"><div class="wrap"><div class="sh"><h2>Drop volley and half volley in padel</h2><p class="muted">Two net shots people ask about most. One is a touch shot you choose; the other is a ball you are forced to play.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col"></th><th scope="col">Drop volley (dejada)</th><th scope="col">Half volley</th></tr></thead><tbody>
<tr><td>What it is</td><td>A soft volley with backspin that lands just over the net and stays low, so the other pair cannot reach it before it bounces twice</td><td>Not a true volley: you hit the ball just after it bounces, right in front of your feet</td></tr>
<tr><td>When it happens</td><td>You choose it: you are at the net and both opponents are far back, near their glass</td><td>You are forced into it: the other pair hit at your feet while you were moving in</td></tr>
<tr><td>How to hit it</td><td>Bend the knees, stay still at contact, open the face a little and cut under the ball. Meet it between knee and chest height. Hide it: prepare as for a normal deep volley</td><td>Split step, very short backswing, bend knees and hips on a wide base, keep the chest low and meet the ball in line with your front hip. Push it softly and deep</td></tr>
<tr><td>Main risk</td><td>The court is small, so a drop that sits up is reached easily and punished. Never try it from the back or the middle of the court</td><td>The ball comes up off your racket. Do not try to attack it: just get it back low and deep</td></tr>
<tr><td>Try it with</td><td>The volley picker above: choose a slow ball and both opponents at the back</td><td>Better <a href="{href("padel-footwork.html")}">footwork</a>: stop with a split step before they hit, then move</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">The best way to avoid half volleys is to come in behind a ball that makes them hit up, like a deep lob or a slow, low ball. Low balls at your own feet from a chiquita: <a href="{href("padel-chiquita.html")}">chiquita guide</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap gen" id="vof">
<div class="gen-main"><div class="card"><h2 style="font-size:1.4rem">Volley fault finder</h2><p class="muted" style="margin-top:0">What keeps happening to your volleys?</p>
<div class="q"><h3><label for="vof-s">My volley...</label></h3><select class="search" id="vof-s">
<option value="up">flies up and comes back off their back glass</option>
<option value="net">goes into the net</option>
<option value="long">goes out long or over the glass</option>
<option value="late">is late, the ball is past me</option>
<option value="lob">is fine, but I keep getting lobbed</option>
<option value="weak">has no power</option>
<option value="bh">breaks down on the backhand</option>
</select></div></div></div>
<aside class="gen-side"><div class="lb" aria-live="polite"><h2>Likely cause</h2><p id="vof-c" style="font-weight:700;color:var(--ball);margin:0 0 8px"></p><h2 style="margin-top:12px">Fix</h2><p id="vof-f" style="margin:0 0 10px"></p><p id="vof-d" class="wr-src" style="margin:0"></p></div></aside>
</div></section>
<section style="padding-top:0" id="vhd-s"><div class="wrap"><div class="sh"><h2>Can you hit down on this volley? The volley height checker</h2><p class="muted">Whether you can attack a volley depends on two things: how high you meet the ball and how far you are from the net. Move the sliders to see the steepest line you can hit down and still clear the net.</p></div>
<div class="gen" id="vhd">
<div class="gen-main"><div class="card">
<div class="q"><h3><label for="vhd-h">Contact height: <b id="vhd-hv">1.20 m</b></label></h3><input id="vhd-h" type="range" min="0.4" max="2.2" step="0.05" value="1.2" style="width:100%;accent-color:#1d55e6"><p class="muted" style="margin:6px 0 0">Knee is about 0.5 m, waist about 1 m, chest about 1.3 m, head about 1.7 m for an adult.</p></div>
<div class="q"><h3><label for="vhd-d">Distance from the net: <b id="vhd-dv">2.5 m</b></label></h3><input id="vhd-d" type="range" min="0.5" max="7" step="0.5" value="2.5" style="width:100%;accent-color:#1d55e6"></div>
<div class="q"><h3>Where over the net?</h3><div class="opts" id="vhd-n" role="group" aria-label="Where the ball crosses the net"><button class="opt" type="button" data-v="0.88" aria-pressed="true">Middle (88 cm)</button><button class="opt" type="button" data-v="0.92" aria-pressed="false">Near the side (92 cm)</button></div></div>
<svg id="vhd-svg" viewBox="0 0 380 150" role="img" aria-label="Side view: your contact point, the net and the straight line down to where a hard, flat ball would land" style="width:100%;height:auto;display:block;margin-top:8px;background:var(--deep);border-radius:12px"></svg>
</div></div>
<aside class="gen-side"><div class="result" id="vhd-out" aria-live="polite"><h2 id="vhd-r"></h2><p id="vhd-p"></p><p id="vhd-x" class="wr-src"></p></div></aside>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption style="text-align:left;padding:10px 0;font-weight:700">Steepest angle down over the middle of the net, and how far past the net a hard, flat ball on that line lands (service line 6.95 m, back glass 10 m)</caption><thead><tr><th scope="col">Contact height</th><th scope="col">From 1.5 m</th><th scope="col">From 2.5 m</th><th scope="col">From 4 m</th></tr></thead><tbody>
{"".join(_vhd_row(h) for h in (0.8, 1.0, 1.2, 1.5, 1.8))}
</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Below the net: you cannot hit down</h3><p>If you meet the ball lower than the top of the net, every ball must go up first. Play it slow, deep and with a little slice, and wait for the next ball.</p></div>
<div class="card"><h3>One step in changes a lot</h3><p>The same 1.2 m ball gives you a line twice as steep from 1.5 m as from 3 m. This is why good players move in and take the volley early.</p></div>
<div class="card"><h3>Hard and flat is risky from far back</h3><p>From the service line, even a chest-high ball only allows a flat line that lands near or past the back glass. Use a controlled push, not a hit.</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">How we work this out: a straight line from the ball at contact to the top of the net (plus half a ball, about 3 cm), using the FIP 2026 net heights and the 20 x 10 m court. This is the line of a very hard, flat ball. A slower ball curves down and lands shorter, and topspin or slice change it again, so treat the numbers as a guide, not a rule. Our own maths.</p>
</div></section>
<section style="padding-top:0" id="vlg-s"><div class="wrap"><div class="sh"><h2>Volley it or let it go? Should you volley or let the ball bounce?</h2><p class="muted">The most common doubt for new players: take the ball in the air, or let it bounce and play it off the glass? It depends on three things: where you are, how high the ball is, and where it will go if you leave it. Answer three questions.</p></div>
<div class="wrap quiz" id="vlg" data-m="{VLG_JSON}" style="padding:0">
<div class="card">
{_bq2("vlg", "pos", "Where am I?", VLG_POS, "mid")}
{_bq2("vlg", "ht", "How high is the ball when it reaches me?", VLG_HT, "mid")}
{_bq2("vlg", "dest", "If I leave it, will it...", VLG_DEST, "glass")}</div>
<aside class="result" id="vlg-out" aria-live="polite"><h2 id="vlg-h"></h2><p id="vlg-p"></p><p id="vlg-t" class="wr-src"></p></aside>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption style="text-align:left;padding:10px 0;font-weight:700">Volley or let it bounce: the quick answer for every case</caption><thead><tr><th scope="col">If you leave it, the ball will...</th><th scope="col">At the net</th><th scope="col">Service line</th><th scope="col">At the back</th></tr></thead><tbody>
{"".join(_vlg_row(d, l) for d, l in VLG_DEST)}
</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>At the net, volley</h3><p>You went to the net to take the ball early. Letting a waist-high ball pass means running back and giving the net away. The one exception is a lob that is truly over you.</p></div>
<div class="card"><h3>At the back, use the glass</h3><p>A volley from the back is slow to set up and lands where the net players want it. If the ball will bounce and reach your glass, let it: the glass gives you time and a better ball.</p></div>
<div class="card"><h3>In the middle, look at your feet</h3><p>Around the service line, the answer depends on whether you are moving in. Going forward with the racket up: volley. Standing still or going back, with a low ball: let it go to the glass.</p></div>
<div class="card"><h3>Straight into your glass? Do nothing</h3><p>A ball that will hit your back glass or fence on the full is the other team's mistake. Many beginners swing at it out of habit and lose a free point. Get out of the way.</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">How we built this: the rules come from the FIP Rules of Padel (in force from 1 January 2026): you must let the return of serve bounce (rule 8.1), any other ball may be volleyed (14.1(a)), a ball that hits your walls or fence before bouncing on your side loses the point for the team that hit it (13.1(g)), and a ball that touches you loses you the point (13.1(k)). The tactical advice is our own, in line with LTA Padel's coaching notes (use the back glass a lot while you learn; your ready position gives you time to decide whether to take the ball or leave it for the glass) and Padel Addict (some balls must be hit before the bounce so they do not die). Practise the glass side in our <a href="{href("padel-back-glass.html")}">back glass guide</a>.</p>
</div></section>
<section style="padding-top:0" id="vrt-s"><div class="wrap"><div class="sh"><h2>How much time do you have to volley? The net reaction timer</h2><p class="muted">Standing closer to the net lets you hit down more steeply (see the checker above), but it also gives you less time. Set where you stand, where they hit from and how fast the ball is. The timer shows how long the ball takes to reach you, and how much of that is left after you react.</p></div>
<div class="gen" id="vrt">
<div class="gen-main"><div class="card">
<div class="q"><h3><label for="vrt-d">I stand this far from the net: <b id="vrt-dv">2.5 m</b></label></h3><input id="vrt-d" type="range" min="1" max="7" step="0.5" value="2.5" style="width:100%;accent-color:#1d55e6"><p class="muted" style="margin:6px 0 0">The service line is 6.95 m from the net.</p></div>
<div class="q"><h3>They hit the ball from</h3><div class="opts" id="vrt-h" role="group" aria-label="Where the other player hits from"><button class="opt" type="button" data-v="9" aria-pressed="true">Near their back glass (9 m from the net)</button><button class="opt" type="button" data-v="6" aria-pressed="false">Around their service line (6 m)</button><button class="opt" type="button" data-v="3" aria-pressed="false">The net, volley to volley (3 m)</button></div></div>
<div class="q"><h3><label for="vrt-v">Ball speed: <b id="vrt-vv">70 km/h</b></label></h3><input id="vrt-v" type="range" min="30" max="130" step="5" value="70" style="width:100%;accent-color:#1d55e6">
<div class="opts" id="vrt-p" role="group" aria-label="Example speeds" style="margin-top:8px"><button class="opt" type="button" data-v="40" aria-pressed="false">Soft ball (40)</button><button class="opt" type="button" data-v="70" aria-pressed="true">Firm drive (70)</button><button class="opt" type="button" data-v="100" aria-pressed="false">Hard hit (100)</button><button class="opt" type="button" data-v="120" aria-pressed="false">Smash (120)</button></div></div>
<div class="q"><h3>My reaction time</h3><div class="opts" id="vrt-r" role="group" aria-label="Reaction time"><button class="opt" type="button" data-v="0.2" aria-pressed="false">Quick (0.20 s)</button><button class="opt" type="button" data-v="0.25" aria-pressed="true">Typical (0.25 s)</button><button class="opt" type="button" data-v="0.3" aria-pressed="false">Tired or slow (0.30 s)</button></div></div>
</div></div>
<aside class="gen-side"><div class="result" id="vrt-out" aria-live="polite"><h2 id="vrt-t"></h2><p id="vrt-a"></p><p id="vrt-x" class="wr-src"></p></div></aside>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption style="text-align:left;padding:10px 0;font-weight:700">Time for a ball hit from 9 m behind the net to reach you, and the time left after a 0.25 s reaction</caption><thead><tr><th scope="col">You stand</th><th scope="col">50 km/h</th><th scope="col">80 km/h</th><th scope="col">110 km/h</th></tr></thead><tbody>
{"".join(_vrt_row(d) for d in (1.5, 2.5, 4, 6.95))}
</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Racket up before they hit</h3><p>At 2.5 m from the net, a firm 80 km/h drive reaches you in about half a second, and half of that is gone before you even start to move. There is no time to lift the racket from your knees. Hold it up and in front, then only push.</p></div>
<div class="card"><h3>2 to 3 m is the balance</h3><p>Every metre further back gives you more time, but a flatter line over the net. Two to three metres is close enough to hit down on a chest-high ball and far enough to react. Move in for a slow ball, step back when they are about to hit hard.</p></div>
<div class="card"><h3>Volley to volley is the fastest exchange</h3><p>With all four players at the net, even a 70 km/h ball reaches you in about 0.3 s. Play a block, aim at the feet or the middle, and do not try to swing.</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">How we calculate: straight-line distance divided by speed, before the ball bounces. A real ball slows a little in the air, so your real time is slightly longer. The speeds on the buttons are examples, not measurements, except the smash: one study measured padel smashes with a radar gun at about 105 km/h (amateurs) to 121 km/h (semi-professionals) when an opponent was on court (Rivilla-García et al., <i>Kinesiology</i>, 2019). The reaction times are rounded from a 2019 study of young elite table tennis players, who pressed a button about 0.23 to 0.26 s after seeing a moving target (Hülsdünker et al., <i>Frontiers in Behavioral Neuroscience</i>). Your split step, covered in our <a href="{href("padel-footwork.html")}">footwork guide</a>, is what gets you ready inside that time.</p>
</div></section>
<section style="padding-top:0" id="vo-fb"><div class="wrap"><div class="sh"><h2>Forehand vs backhand volley in padel</h2><p class="muted">Same grip, same short punch. What changes is the turn and the step (for a right-hander; left-handers swap the feet).</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col"></th><th scope="col">Forehand volley</th><th scope="col">Backhand volley</th></tr></thead><tbody>
<tr><td>Grip</td><td>Continental</td><td>Continental: do not change grip at the net</td></tr>
<tr><td>Ready</td><td>Split step, racket head up, in front at about chest height</td><td>The same</td></tr>
<tr><td>Turn</td><td>Turn the shoulders to the right; the racket hardly goes back</td><td>Turn the shoulders to the left and bring the racket back towards your left shoulder</td></tr>
<tr><td>Step</td><td>Left foot forward, towards the ball</td><td>Right foot forward, a little across (diagonal)</td></tr>
<tr><td>Contact</td><td>In front of the body, face a little open, short move from high to low</td><td>In front, in the middle of the racket, face a little open for a small slice</td></tr>
<tr><td>Hands</td><td>One hand</td><td>Most players use one hand for reach and speed; ex-tennis players can use two</td></tr>
<tr><td>Usual fault</td><td>Swinging or flicking the wrist</td><td>Racket head drops below the wrist, or the grip turns to a forehand grip</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">More on each side: <a href="{href("padel-forehand.html")}">padel forehand</a> and <a href="{href("padel-backhand.html")}">padel backhand</a>. A sore wrist after volleys usually means too much flick: see the <a href="{href("padel-wrist-pain.html")}">wrist pain checker</a>.</p></div></section>
<section style="padding-top:0" id="vo-map"><div class="wrap"><div class="sh"><h2>Where to stand and where to aim: the volley map</h2><p class="muted">Top view of a 20 x 10 m court. You are at the bottom; your opponents are at the top.</p></div>
<div class="card" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:22px;align-items:center" id="vo-map-card">
<svg viewBox="0 0 220 420" role="img" aria-label="Padel court from above: the volley position is two to three metres from the net, and the main target is deep, past the opponents' service line, through the middle" style="width:100%;max-width:300px;height:auto;display:block;margin:0 auto">
<rect x="20" y="20" width="180" height="380" rx="6" fill="#1f4fd1"/>
<rect x="20" y="20" width="180" height="52" fill="#d4f53c" fill-opacity=".35"/>
<rect x="95" y="20" width="30" height="190" fill="#ffffff" fill-opacity=".14"/>
<g stroke="#fff" stroke-width="2" fill="none"><rect x="20" y="20" width="180" height="380" rx="6"/><line x1="20" y1="85" x2="200" y2="85"/><line x1="20" y1="335" x2="200" y2="335"/><line x1="110" y1="85" x2="110" y2="335"/></g>
<line x1="12" y1="210" x2="208" y2="210" stroke="#d4f53c" stroke-width="4"/>
<rect x="20" y="246" width="180" height="18" fill="#d4f53c" fill-opacity=".55"/>
<circle cx="70" cy="255" r="8" fill="#0b1530" stroke="#fff" stroke-width="2"/><circle cx="150" cy="255" r="8" fill="#0b1530" stroke="#fff" stroke-width="2"/>
<circle cx="32" cy="32" r="7" fill="none" stroke="#d4f53c" stroke-width="2" stroke-dasharray="3 2"/><circle cx="188" cy="32" r="7" fill="none" stroke="#d4f53c" stroke-width="2" stroke-dasharray="3 2"/>
<g font-family="Onest, sans-serif" font-size="11" font-weight="700" fill="#fff" text-anchor="middle"><text x="110" y="50">1. Deep: past the service line</text><text x="110" y="150">2. Middle</text><text x="110" y="205">Net</text><text x="110" y="284">Your volley spot: 2 to 3 m</text><text x="110" y="378">Service line 6.95 m from net</text></g>
</svg>
<div><ol style="margin:0;padding-left:20px;line-height:1.6">
<li><strong>Stand 2 to 3 metres from the net</strong>, racket up. Close enough to volley, far enough to go back for a lob.</li>
<li><strong>Default target: deep.</strong> Past their service line (6.95 m from the net), so the ball reaches the back glass slowly and they cannot attack.</li>
<li><strong>Down the middle</strong> when in doubt: the net is lowest there (88 cm, against 92 cm at the sides) and both players may go for it.</li>
<li><strong>At the feet</strong> of a player who runs in, so they must hit up to you.</li>
<li><strong>Corners (dashed)</strong> only to finish a slow, high ball.</li>
</ol>
<p class="muted" style="margin:12px 0 0">Avoid aiming at the lines: you gain little and miss more. Where your partner stands: <a href="{href("positioning.html")}">positioning court</a>.</p></div>
</div></div></section>
<section style="padding-top:0" id="vo-tn"><div class="wrap"><div class="sh"><h2>Is a padel volley different from a tennis volley?</h2><p class="muted">The basic shape is the same. The walls, the smaller court and the slower ball change what a good volley is.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col"></th><th scope="col">Padel volley</th><th scope="col">Tennis volley</th></tr></thead><tbody>
<tr><td>Main goal</td><td>Control and placement: keep the other pair back and wait for an easy ball</td><td>Often to win the point outright with pace or angle</td></tr>
<tr><td>Power</td><td>Low. A hard volley comes back to them off the back glass</td><td>Higher. A ball that passes the opponent is usually a winner</td></tr>
<tr><td>Swing</td><td>Very short punch or block, little follow-through</td><td>Short punch, a little longer on high balls</td></tr>
<tr><td>Best target</td><td>Deep and through the middle, or at the feet</td><td>Open court and angles</td></tr>
<tr><td>Court</td><td>20 x 10 m, closed by glass and fence</td><td>23.77 x 10.97 m for doubles, open</td></tr>
<tr><td>Net height</td><td>88 cm in the centre, 92 cm at the sides</td><td>0.914 m in the centre, 1.07 m at the posts</td></tr>
<tr><td>Ball</td><td>Less pressure: lower, slower bounce</td><td>More pressure: higher, faster bounce</td></tr>
<tr><td>Let it go?</td><td>A fast, dropping ball can be left to come off the back glass</td><td>No walls: volley it or it is gone</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Coming from tennis? Your volley is a big strength, but take the power out. See <a href="{href("padel-racket-for-tennis-players.html")}">a padel racket for tennis players</a> and <a href="{href("padel-vs-tennis-vs-pickleball.html")}">padel vs tennis vs pickleball</a>.</p></div></section>
<section style="padding-top:0" id="vo-rules"><div class="wrap"><div class="sh"><h2>Volley rules in padel</h2><p class="muted">The calls that come up most at the net, under the FIP rules in force from January 2026.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Situation</th><th scope="col">The call</th></tr></thead><tbody>
<tr><td>Can you volley the serve?</td><td>No. The serve must bounce in your box first, or you lose the point</td></tr>
<tr><td>Can you volley the ball before it crosses the net?</td><td>No. You lose the point</td></tr>
<tr><td>Your racket goes over the net after you hit</td><td>Allowed, if you hit the ball on your side and touch nothing</td></tr>
<tr><td>You or your racket touch the net during the rally</td><td>You lose the point</td></tr>
<tr><td>Your volley hits their glass or fence before bouncing</td><td>You lose the point. It must bounce on their ground first</td></tr>
<tr><td>Their volley hits you before it bounces</td><td>You lose the point, even if it was going out</td></tr>
<tr><td>Their volley clips the net and drops over</td><td>In play (only a serve that clips the net is a let)</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Every net call with a checker: <a href="{href("net-rules.html")}">padel net rules</a>. Walls and fences: <a href="{href("wall-rules.html")}">wall rules checker</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap gen" id="vot">
<div class="gen-main"><div class="card"><h2 style="font-size:1.4rem">Volley practice counter</h2><p class="muted" style="margin-top:0">Have a partner feed you, or play volley-to-volley. Tap where each volley went. Aim for most of them to be deep.</p>
<div class="seg" id="vot-side" role="group" aria-label="Which volley" style="background:var(--deep)"><button type="button" data-v="fh" aria-pressed="true">Forehand</button><button type="button" data-v="bh" aria-pressed="false">Backhand</button></div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:16px">
<button class="btn lime" type="button" data-vot="deep">Deep (past service line)</button>
<button class="btn" type="button" data-vot="short">In, but short</button>
<button class="btn ghost" type="button" data-vot="net">Into the net</button>
<button class="btn ghost" type="button" data-vot="out">Out or onto the glass</button>
</div>
<p style="margin:14px 0 0"><button class="btn sm ghost" type="button" id="vot-undo">Undo last</button> <button class="btn sm ghost" type="button" id="vot-reset">Start a new session</button></p></div></div>
<aside class="gen-side"><div class="lb" aria-live="polite"><h2>Your session</h2>
<table><thead><tr><th scope="col" style="text-align:left"></th><th scope="col">Forehand</th><th scope="col">Backhand</th></tr></thead><tbody>
<tr><td style="white-space:nowrap;padding-right:10px">Volleys</td><td id="vot-fh-n">0</td><td id="vot-bh-n">0</td></tr>
<tr><td style="white-space:nowrap;padding-right:10px">Deep</td><td id="vot-fh-d">-</td><td id="vot-bh-d">-</td></tr>
<tr><td style="white-space:nowrap;padding-right:10px">In court</td><td id="vot-fh-i">-</td><td id="vot-bh-i">-</td></tr>
</tbody></table>
<p style="margin:12px 0 0">In-court streak: <strong id="vot-st">0</strong> (best <strong id="vot-best">0</strong>)</p>
<p id="vot-v" style="margin:10px 0 0;font-weight:700;color:var(--ball)"></p><p id="vot-tip" class="wr-src" style="margin:6px 0 0"></p></div></aside>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Four volley drills to use with the counter</h2><p class="muted">The target scores are our own suggestion for club players.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Drill</th><th scope="col">How</th><th scope="col">Good score</th></tr></thead><tbody>
<tr><td>Wall volleys (alone)</td><td>Stand 2 to 3 m from a wall and volley without a bounce, forehand then backhand. Count your best streak.</td><td>20 in a row</td></tr>
<tr><td>Deep feed</td><td>Partner feeds from the back. Every volley must land past the service line. 20 forehands, then 20 backhands.</td><td>12 of 20 deep</td></tr>
<tr><td>Volley to volley</td><td>Both players at the net, soft and low, down the middle. Keep the ball off the ground.</td><td>15-ball rally</td></tr>
<tr><td>Run in</td><td>Start at the service line, split step as your partner hits, then move in for the first volley and play it deep.</td><td>7 of 10 in court</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Build a full session with the <a href="{href("drills.html")}">drills planner</a>, or train alone with the <a href="{href("padel-solo-practice.html")}">solo practice timer</a>.</p></div></section>
{VWS_SEC}
<section><div class="wrap"><div class="sh"><h2>Where should you aim your volleys?</h2></div><div class="grid">
<div class="card"><h3>Deep, past the service line</h3><p>A deep volley keeps the other pair back, where they cannot attack you. This is the default for most volleys.</p></div>
<div class="card"><h3>Down the middle</h3><p>The middle makes both opponents think about who takes it, and the net is lowest there. A slower ball down the middle dies near the back glass.</p></div>
<div class="card"><h3>At the feet of a player coming in</h3><p>If one opponent runs to the net, a low volley at their feet forces them to hit up to you.</p></div>
<div class="card"><h3>Into the corner, only to finish</h3><p>A firm volley into the back corner and the side glass (the double glass) can win the point, but only on an easy, high ball.</p></div>
</div>
<p class="muted" style="margin-top:14px">Volley drill, "push them back": one pair at the net, one at the back. The back pair starts each point. The net pair must land their volleys past the service line; after three good volleys, play the point out. Only the net pair can win the point; if the back pair wins it, they swap to the net. More drills in the <a href="{href("drills.html")}">drills planner</a>. Where to stand at the net: <a href="{href("positioning.html")}">positioning</a>. Hard balls at you at the net: <a href="{href("padel-defence.html")}">block volley and defence picker</a>. Answering lobs over your head: <a href="{href("padel-lob.html")}">padel lob guide</a> and <a href="{href("bandeja-vs-vibora.html")}">bandeja vs víbora</a>.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 27 Nov and 6 Dec 2026: Padel Browser "How to Hit a Volley in Padel" (2 Jun 2026: ready position, forehand and backhand volley, one or two hands, targets, mistakes, wall, deep-feed, volley-to-volley and run-in drills); The Padel School "Backhand Volley" (split step, racket to the back shoulder, diagonal step, slight slice); LTA "Padel vs tennis" and LTA Padel "Padel vs tennis" (control over power, short movements, court sizes, lower-pressure ball); FIP Rules of Padel 2026 and ITF Rules of Tennis (net heights, net and wall calls, as on our <a href="{href("net-rules.html")}">net rules</a> and <a href="{href("court-sizes-compared.html")}">court sizes</a> pages); LTA Padel "Volley tips and techniques" (racket at contact height, short push, contact in front, step with the opposite foot, block / push / fizz volleys, slice, aim past the service line, the push-them-back drill); The Padel School "The Padel Volley" (continental grip, shoulder turn, block not swing, step-in foot, bend knees, not too close to the net), "Padel volleys: biggest mistakes" (open face, late preparation, low racket, over-aggression), "How to hit a great first volley" and "How to win at net using the setup volley". Added 13 Dec 2026: HEAD "Beginner's guide to padel shots" (drop shot: lands just over the net, best when the other pair is deep, disguise, backspin); Padel Lesson "Padel shots" (drop shot only from the net with both opponents far back, bend the knees, backspin, contact between knee and chest height, hard on a small court); Padel.fyi "Half volley" (defensive shot to a ball bouncing at your feet, common in padel); The Padel School "Backhand half-volley" (split step, short backswing, bend knees and hips, wide base, contact in line with the front hip); Padel Browser (offensive volley can be a short drop; balls at the feet force an awkward half volley). Advice in our own words; the pickers and the height checker are our own work.</p></div></section>'''
vo_faq = [
    ("How do you volley in padel?", "Racket up and in front, continental grip, turn your shoulders and play a short, firm punch out in front of your body while stepping in with the opposite foot. Do not swing."),
    ("What grip is best for padel volleys?", "The continental grip, the same one you serve with. It works for forehand and backhand volleys without changing grip at the net."),
    ("Where should I aim my volleys in padel?", "Mostly deep, past the service line, and often down the middle. Aim at the feet of a player who is coming in, and go for the corners only to finish an easy ball."),
    ("Why does my volley go up in padel?", "Usually the racket face is too open or you were late, so you met the ball behind you. Get the racket ready earlier, meet it in front and keep the face a little more closed."),
    ("How far from the net should I stand to volley?", "About two to three metres, not touching distance. Too close and any lob goes over you; a small step back gives you time, and you step forward into each volley."),
    ("Should I swing on a padel volley?", "No. A volley is a block or a short push. The power comes from your step and the ball's speed. A bigger swing only for a slow, high ball you can attack."),
    ("What is a volley in padel?", "A volley is any shot you hit before the ball bounces on your side. Most volleys are played at the net, two to three metres from it, with a short punch rather than a swing."),
    ("Can you volley the serve in padel?", "No. The serve must bounce in your service box before you hit it. If you volley the serve, you lose the point."),
    ("Is a padel volley different from a tennis volley?", "The technique is similar, but a padel volley uses less power. A hard volley comes back to your opponents off the back glass, so padel players volley deep, through the middle or at the feet, and wait for an easy ball to finish."),
    ("Should I volley one-handed or two-handed in padel?", "Most players volley one-handed on both sides because it gives more reach and is quicker. Players coming from tennis can use two hands on the backhand if it feels safer, but keep the continental grip."),
    ("What is a drop volley in padel?", "A drop volley (dejada in Spanish) is a soft volley with backspin that lands just over the net and stays low. Play it only from the net when both opponents are far back, and disguise it as a normal volley."),
    ("What is a half volley in padel?", "A half volley is a ball you hit just after it bounces, right at your feet. It usually happens when the other pair hit low at your feet as you move in. Use a short swing, bend your knees and push it back low and deep."),
    ("Can you hit down on a low volley in padel?", "No. If you meet the ball below the top of the net (88 cm in the middle), the ball has to go up to clear the net. Play a slow, deep volley with slice instead, and attack the next higher ball."),
    ("Why should I volley closer to the net?", "The closer you are, the steeper you can hit down over the net from the same contact height. A chest-high ball from 1.5 m allows a much steeper line than from the service line. Stay about 2 to 3 m away so you can still cover the lob, and step in to volley."),
    ("How much time do you have to volley in padel?", "Not much. If you stand 2.5 m from the net and the other player hits an 80 km/h drive from near their back glass, the ball reaches you in about half a second. After a typical reaction of about a quarter of a second, you have roughly 0.25 s left to move the racket. That is why the racket must already be up and in front."),
    ("How fast is a padel smash?", "One study measured padel smashes with a radar gun. With an opponent on court, amateurs averaged about 105 km/h and semi-professional players about 121 km/h; without an opponent they hit harder (about 125 and 133 km/h). Pro smashes are likely faster, but we have no official measurement."),
    ("How can I react faster at the net in padel?", "Hold the racket up and in front so you only need to push, make a small split step just as the other player hits, and watch their racket, not only the ball. Standing half a metre further back also buys time against a hard hitter, at the cost of a flatter volley."),
    ("Should I stand closer to the net against a hard hitter?", "Usually a little further back. Each extra metre gives you more time to react; against an 80 km/h ball it is about 0.05 s per metre. Move closer again when the ball is slow and high, because then the steeper line over the net matters more than time."),
    ("Should I volley or let the ball bounce in padel?", "It depends on where you are. At the net (2 to 3 m away), volley almost every ball, except a lob that is clearly over your head. At the back, let the ball bounce and play it off the glass, because that gives you more time. Around the service line, volley if you are moving forward with your racket up; if the ball is low or you are going backwards, let it go to the glass."),
    ("Do you have to let the ball bounce in padel?", "Only on the return of serve. The serve must bounce in the receiver's box before it is returned (FIP rule 8.1). In the rest of the rally you can volley any ball or let it bounce once, and you can let it come off your glass or fence after that bounce."),
    ("What happens if the ball hits my back glass without bouncing?", "Then the other team loses the point: a ball that hits your walls or fence before bouncing on your side is their mistake (FIP rule 13.1(g)). Get out of the way, because if the ball touches you or your clothes first, you lose the point instead (13.1(k))."),
    ("When should I let the ball go to the back glass in padel?", "When you are at the back of the court, when a ball near the service line is below net height, and when you are moving backwards. In all three cases, a volley is hard to control and lands where the net players want it. Let the ball bounce and come off the glass, then play your shot."),
    ("Do volleys win points in padel?", "Some, but they lose more. In a 2022 study of World Padel Tour matches, about 3 in 10 points ended on a volley, and a forehand volley gave about 2 winners for every 3 errors, a backhand volley about 1 for every 3. Most winners came from the smash and bandeja. Use the volley to keep the net and force a weak lob."),
    ("What is the hardest volley in padel?", "The backhand volley. In the 2022 pro study it was the men's least effective shot and caused about one in five of all errors in both the men's and women's game. Keep it simple: a short block, deep and through the middle."),
    ("What percentage of padel points are won at the net?", "Most of them. Match studies summarised in a 2023 systematic review found that 56% of winners in one study and 82.7% of winning shots in another were hit from the net zone. That is why padel teams fight to take the net and lob to win it back."),
    ("How do I know if my volleys are good enough?", "Count the points that end on your volleys for a few matches. If you make far more errors than winners, especially on the backhand, you are trying to finish too early. Pros get about 2 forehand volley winners per 3 errors; a good club target is simply fewer errors, with most volleys landing deep."),
    ("How can I practise volleys alone?", "Stand two to three metres from a wall and volley without letting the ball bounce, switching between forehand and backhand. Count your best streak and try to beat it each session."),
]
page("padel-volley.html", "Padel Volley: How to Volley in Padel (Types, Drills, Tools)",
     "How to volley in padel: technique, drop and half volley, where to stand and aim, volley rules, a net reaction timer, a height checker and a practice counter.",
     vo, vo_faq, "Padel volley")

# ---------- 2. RETURN OF SERVE ----------
# 26 Dec 2026 striking distance 2nd pass: after the return - go to the net or stay back? (#after)
RT_AF_RET = [("lob", "Deep lob over the net player"), ("feet", "Low, at the feet of the server coming in"), ("deep", "Deep drive, the server stayed back"), ("short", "Short, or it floated up")]
RT_AF_Q = [("good", "Good: it did what I wanted"), ("ok", "Not sure yet"), ("bad", "Weak: they can attack it")]
RT_AF = {
 "lob|good": ("go", "Go up together", "The lob passed the net player and landed deep, so the other pair has to turn and run back. Walk in with your partner side by side and stop around your volley spot, a couple of metres from the net, with a split step as they hit."),
 "lob|ok": ("wait", "Take two steps and read them", "Move in a little while the ball is in the air and watch the net player. If they turn and chase it, keep going to the net. If they set up for an overhead, stop, split step and get ready to defend from the back."),
 "lob|bad": ("stay", "Stay back and defend", "A short lob is an easy overhead for the net player. Get back near the glass with your partner, in line, and be ready for a smash or a bandeja."),
 "feet|good": ("go", "Move up now", "The server has to lift a low ball from their feet. Go forward as soon as you hit it, without stopping to watch, so you can volley the ball they lift. Your partner moves up with you."),
 "feet|ok": ("wait", "Move up to the service line, then read it", "Go forward a few steps and split step as the server plays. If they have to volley up, keep going and attack. If they volley it low and deep, stop and play the next ball from where you are."),
 "feet|bad": ("stay", "Stay back", "A low ball that sat up lets the server volley down at you. Stay back, keep low and get ready to defend."),
 "deep|good": ("go", "Come in: take the net first", "Nobody is at the net on their side, or only one player is. A deep ball pushes them back, so walk in with your partner and take the net before they do."),
 "deep|ok": ("wait", "Come in only if they hit from the back glass", "If they have to play the ball off their back glass, move in. If they take it early, stay where you are and play the next ball deep again."),
 "deep|bad": ("stay", "Stay back and rally", "A short drive lets them attack or come to the net themselves. Stay back and keep the ball deep or lob."),
 "short|good": ("stay", "Stay back", "A short or floating return is rarely a good one at club level: the net player can step in and volley. Stay back with your partner and defend."),
 "short|ok": ("stay", "Stay back", "Wait at the back with your partner, in line. Move in only after you hit a deep lob or a ball at their feet."),
 "short|bad": ("stay", "Stay back and get low", "Expect a hard volley or an overhead. Both players back, knees bent, racket up in front of you."),
}
RT_AF_PILL = {"go": "Go to the net", "wait": "Read, then decide", "stay": "Stay back"}
_rt_af_rows = "".join(f'<tr><td>{e(rl)}</td><td>{e(ql.split(":")[0])}</td><td><b>{e(RT_AF_PILL[RT_AF[r+"|"+q][0]])}</b>: {e(RT_AF[r+"|"+q][1])}</td></tr>' for r, rl in RT_AF_RET for q, ql in RT_AF_Q)
RT_AFTER = f'''<section style="padding-top:0" id="after"><div class="wrap"><div class="sh"><h2>After the return: should you go to the net or stay back?</h2><p class="muted">Quick answer: go to the net after a deep lob that passes the net player or a low return that makes the server lift the ball, and move up together with your partner. After a short or floating return, stay back with your partner and defend.</p></div>
<div class="quiz" id="atn" data-af='{e(json.dumps({k: list(v) for k, v in RT_AF.items()}, ensure_ascii=False))}'>
<div class="card"><h3 style="font-size:1.2rem;margin-bottom:4px">Go up or stay back?</h3><p class="muted" style="margin-top:0">Pick the return you just played and how it came off.</p>
{_bq2("atn", "ret", "What return did you play?", RT_AF_RET, "lob")}
{_bq2("atn", "q", "How good was it?", RT_AF_Q, "good")}
{_bq2("atn", "pt", "Where is your partner?", [("back", "Back, in line with me"), ("up", "Already near the service line or net")], "back")}</div>
<aside class="result" id="atn-out" aria-live="polite"><span class="pill b" id="atn-pill">Go to the net</span><h2 id="atn-h" style="margin-top:10px"></h2><p id="atn-p"></p><p id="atn-t" class="wr-src"></p></aside></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption class="muted" style="text-align:left;padding:10px 0">All 12 cases from the helper above</caption><thead><tr><th scope="col">Your return</th><th scope="col">How it went</th><th scope="col">What to do next</th></tr></thead><tbody>{_rt_af_rows}</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Move as a pair</h3><p>Go up and drop back together, side by side. One player at the net and one at the back leaves a big gap between you. If your partner is already up and your return was weak, your partner steps back in line with you.</p></div>
<div class="card"><h3>Stop and split step</h3><p>Do not run all the way to the net. Stop around your volley position, about 2 m from the net, and split step just as the other pair hits, so you can move either way.</p></div>
<div class="card"><h3>Why it matters</h3><p>In padel the pair at the net wins most points. Taking the net after the return is the receiving pair's best chance to turn the point around. More on court position: <a href="{href("positioning.html")}">where to stand in padel</a>.</p></div>
</div>
<p class="muted" style="margin-top:14px">The two returns that let you take the net: <a href="{href("padel-lob.html")}">the lob</a> and <a href="{href("padel-chiquita.html")}">the chiquita</a>. What to do once you are up there: <a href="{href("padel-volley.html")}">how to volley</a>. If the lob comes back over you: <a href="{href("padel-defence.html")}">how to defend</a>.</p>
<p class="muted" style="margin-top:10px;font-size:.9rem">Sources, read 26 Dec 2026: Nox "Ganar la red en pádel" (move up as soon as you feel your return was good, especially off a weaker second serve; play the chiquita to the server's feet, then go up with your partner); Padel Browser "How to return serve in padel" (low cross-court or lob, then move to the net); The Padel School "Essential padel return rules" (partner stands back in line with the returner; standing inside the service line makes a good serve hard to defend) and "How to return serve in padel" (the return starts the point, it does not finish it). The 12 cases are our own summary of this advice, not an official rule.</p></div></section>
'''
rt_faq_after = [
    ("Should you go to the net after the return in padel?", "Yes, when the return is good: a deep lob that passes the net player, or a low ball the server has to lift. Move up with your partner and stop about 2 m from the net. After a short or floating return, stay back and defend."),
    ("Should I go to the net after a lob return?", "If the lob passes over the net player and lands deep, yes: the other pair has to turn and chase it, so you and your partner walk in together. If the lob is short and they can smash it, stay back."),
    ("When should the returner's partner move to the net?", "At the same time as the returner. If the partner starts at the service line or net and the return is good, they stay up and the returner joins them. If the return is weak, the partner drops back in line with the returner."),
    ("Where should I stop when I come to the net after the return?", "Around your volley position, about 2 m from the net, not right on it. Split step as the other pair hits so you can cover a lob or a low ball."),
]
rt_prob = [
    ("Going for winners", "The return's job is to get the ball back and make the server's team play another shot. Aim deep or at the feet of the server coming in."),
    ("Taking it too early", "Against a good serve, let the ball come off the side glass. That gives you room to swing and better timing."),
    ("Moving towards the glass", "After the bounce, step away from the glass, not into it, so the ball can come to you."),
    ("Racket back too late", "See which side the serve goes, then take the racket back at once, before the bounce. Then only your feet need to adjust."),
    ("Not reading the server", "Most servers repeat their spin and target. After a few points, start a step towards where their serve usually goes."),
]
# 1 Jan 2027 striking distance 3rd pass: return of serve drills + session builder (#ros-drills / #rsb) + match benchmarks
import json as _rsj
RS_DR = {
 "split": {"n": "Split-step warm-up", "set": "Receiver in the ready spot. Server shadows the serve (or serves softly).", "do": "Split step as the server hits, then two quick side steps towards the ball and a shadow swing.", "score": "No score: 10 good split steps each side.", "pass": "Landing as the ball is struck, every time"},
 "cross": {"n": "Cross-court target 20", "set": "Towel or cone about 1 m square in the back corner across the diagonal from you.", "do": "Partner serves 20. Return low and cross-court towards the target.", "score": "1 point for each return that lands within about 1 m of the target.", "pass": "16 of 20 in play, 6+ near the target"},
 "lob": {"n": "Deep lob return", "set": "Mark the last 3 m in front of their back glass as the target zone.", "do": "Partner serves and stays at the service line as a 'net player'. Lob the return over them.", "score": "1 point for each lob that bounces in the zone; 0 if they can touch it.", "pass": "12 of 20 deep"},
 "feet": {"n": "Low to the server's feet", "set": "Server serves and runs to the net, as in a match.", "do": "Play a low, soft return that dips at the server's feet as they arrive.", "score": "1 point when the server's first volley has to go up (partner calls it honestly).", "pass": "10 of 20"},
 "glass": {"n": "Off the side glass", "set": "Server aims every serve into the side glass of your box.", "do": "Turn early, let the ball come off the glass and give it room. Return cross-court or lob.", "score": "1 point for each clean return in play.", "pass": "15 of 20"},
 "second": {"n": "Second-serve step-in", "set": "Server plays only soft, safe 'second serves'.", "do": "Start half a step further in, take the ball early and return deep to the corner.", "score": "1 point for each return that lands past their service line.", "pass": "14 of 20 deep"},
 "advance": {"n": "Return and move up", "set": "Server serves, then feeds one more ball at the receiver.", "do": "Return, move up to the volley spot (2 to 3 m from the net), split step, volley the feed.", "score": "1 point if you were stopped and the volley went in.", "pass": "12 of 20"},
 "game": {"n": "Return-only game (2 v 2)", "set": "Normal points, but only the receiving pair scores.", "do": "Serve and play the point out. Swap serving pair every 5 points.", "score": "Receivers: 2 for winning the point, 1 for keeping it going past 4 shots. First to 21.", "pass": "Win 4 in 10 points: about the level of good national players"},
 "test": {"n": "20-ball return test", "set": "Server mixes first and second serves, both boxes.", "do": "Return every ball as in a match and log each one in the return tracker above.", "score": "Count returns in play.", "pass": "16 of 20 (8 in 10) in play"},
}
RS_FOCUS = {"steady": ["glass", "cross", "second", "lob"], "place": ["cross", "lob", "feet", "second"], "moveup": ["advance", "feet", "lob", "cross"], "tough": ["glass", "second", "feet", "advance"]}
_rs_rows = "".join(f'<tr><th scope="row">{e(d["n"])}</th><td>{e(d["set"])}</td><td>{e(d["do"])}</td><td>{e(d["score"])}</td><td>{e(d["pass"])}</td></tr>' for k, d in RS_DR.items())
RT_DRILLS = f'''<section style="padding-top:0" id="ros-drills"><div class="wrap"><div class="sh"><h2>Return of serve drills: build a practice session</h2><p class="muted">Quick answer: the best return drill is simple. A partner serves sets of 20 balls and you return each one to a target: cross-court low, or a deep lob. Score every set. Aim for 8 in 10 returns in play first, then for placement, then add moving up to the net after the return. Good national-level players win about 4 in 10 points when they receive, so that is a fair long-term goal for a return game.</p></div>
<div class="gen" id="rsb" data-d="{e(_rsj.dumps(RS_DR))}" data-f="{e(_rsj.dumps(RS_FOCUS))}">
<div class="gen-main"><div class="card">
<p class="muted" style="margin-top:0"><b>Return session builder.</b> Pick who is there, how long you have and what to work on. You get a plan in order, with minutes, about how many serves each receiver gets and the score to beat.</p>
{_bq2("rsb", "pl", "How many players?", [("2", "2 players"), ("3", "3 players"), ("4", "4 players")], "2")}
{_bq2("rsb", "min", "How long?", [("20", "20 minutes"), ("40", "40 minutes"), ("60", "60 minutes")], "40")}
{_bq2("rsb", "foc", "What should get better?", [("steady", "Fewer return errors"), ("place", "Better placement"), ("moveup", "Taking the net after the return"), ("tough", "Hard serves (glass, second serve)")], "steady")}
</div></div>
<aside class="gen-side"><div class="result" id="rsb-out" aria-live="polite"><h2 id="rsb-h">Your return session</h2><p id="rsb-p"></p><div class="tbl" style="overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Min</th><th scope="col">Drill</th><th scope="col">Score to beat</th></tr></thead><tbody id="rsb-rows"></tbody></table></div><p id="rsb-x" class="wr-src"></p></div></aside>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt" style="min-width:760px"><caption style="text-align:left;padding:10px 0;font-weight:700">9 return of serve drills, with how to score them</caption><thead><tr><th scope="col">Drill</th><th scope="col">Set-up</th><th scope="col">What the receiver does</th><th scope="col">Scoring</th><th scope="col">Score to beat (our suggestion)</th></tr></thead><tbody>
{_rs_rows}
</tbody></table><p class="muted" style="font-size:.85rem">All drills work with 2 players: one serves, one returns, swap every set of 20. With 3, the third player stands at the net as the server's partner. With 4, play from both boxes at once in turn, or use the return-only game. The pass marks are our own targets for club players, not official numbers.</p></div>
<div class="sh" style="margin-top:28px"><h2>How good is a good return? Numbers from match studies</h2><p class="muted">Use these to set fair goals. Receiving is hard at every level: the serving pair wins most points.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt" style="min-width:640px"><thead><tr><th scope="col">What was measured</th><th scope="col">Result</th><th scope="col">Players and study</th></tr></thead><tbody>
<tr><th scope="row">Points won by the receiving pair</th><td>37.9% (the server's pair won 62.1%)</td><td>Premier Padel men, 2023: 3,537 points, 41 matches (Mauro and others, Perceptual and Motor Skills, 2026)</td></tr>
<tr><th scope="row">Points won by the receiving pair</th><td>39.9% in competition, 39.6% in pressure training</td><td>Finnish men ranked in the national top 60, 2022-2023: 4,417 points, 38 matches (Conde-Ripoll and others, Frontiers in Sports and Active Living, 2025)</td></tr>
<tr><th scope="row">Second serve</th><td>The serving pair was 21.6% more likely to lose the point, and rallies were longer</td><td>Premier Padel men, 2023 (Mauro and others, 2026)</td></tr>
<tr><th scope="row">Serves that reached the back glass</th><td>Only 11.1% (88.9% did not)</td><td>Premier Padel men, 2023 (Mauro and others, 2026)</td></tr>
<tr><th scope="row">Return direction</th><td>About 60% of returns went straight (down the line)</td><td>World Padel Tour, 7 men's and 7 women's matches: 600 returns (Sánchez-Alcaraz and others, 2020, as summarised in a 2023 review)</td></tr>
<tr><th scope="row">Left-side receivers</th><td>More than 75% of their returns were backhands</td><td>Same World Padel Tour study</td></tr>
<tr><th scope="row">Return type</th><td>70.6% flat, 29.4% lobs</td><td>Spanish national and regional men, 18 matches (Ramón-Llin and others, Frontiers in Psychology, 2019)</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Winning 4 in 10 is good</h3><p>Even very good players win only about 38 to 40% of points when they receive. If your pair wins a third of its return points, you are not far off. Breaks come from stringing a few of those together, so a steady return matters more than a great one.</p></div>
<div class="card"><h3>Attack the second serve</h3><p>Pros lose more points on their second serve. The same is true at club level: second serves are slower and land shorter. Step in half a step and return deep. The second-serve step-in drill trains exactly this.</p></div>
<div class="card"><h3>Pros go down the line. Should you?</h3><p>Pros often return down the line, because the server comes in on the diagonal and the line is open. For club players, cross-court still has more room over the lowest part of the net. Make cross-court your default and use the line when the server is slow to move in.</p></div>
</div>
<div class="card" style="margin-top:18px" id="rsb-sources"><h3>How we check this section</h3><p>Last checked 1 Jan 2027. Match numbers: Mauro, Muñoz, Martín-Miguel, Toselli, García and Sánchez-Alcaraz, "How Serve Tactics Shape Game Dynamics in Professional Men's Padel", Perceptual and Motor Skills 133(3) (2026); Conde-Ripoll, Escudero-Tena, Clemente-Suárez, Navarro Jimenez and Bustamante-Sánchez, "Training under pressure mirrors competition", Frontiers in Sports and Active Living 7 (2025), table 2; Sánchez-Alcaraz and others (2020), World Padel Tour serve and return study, as summarised in a 2023 review of padel performance studies on PubMed Central; Ramón-Llin and others (2019), Frontiers in Psychology 10:1194. Each study is small, so read the numbers as a guide. Drill ideas follow coaching advice from Padel Browser ("How to return serve in padel", 5 May 2026: cross-court target in sets of 20, return and advance, glass-bounce timing) and Tienda Padel Point (return consistency drills: repeated cross-court targets, mixed serves, footwork, practise at least twice a week). The set-ups, scoring, pass marks and session builder are our own.</p></div>
</div></section>
'''
rt_faq_drills = [
    ("What are the best padel return of serve drills?", "A cross-court target drill (a partner serves 20, you aim low at a towel in the opposite back corner), a deep lob drill over a partner at the service line, a side-glass drill where every serve goes into the glass, and a return-and-move-up drill. Score every set of 20 and finish with a 20-ball test. The session builder on this page puts them in order for 20, 40 or 60 minutes."),
    ("How many return points should you win in padel?", "About 4 in 10 is good. In match studies, Premier Padel men won 37.9% of points when receiving (2023) and Finnish men ranked in the national top 60 won about 40%. The serving pair wins most points at every level."),
    ("Should you attack the second serve in padel?", "Yes, carefully. In Premier Padel men's matches the serving pair was 21.6% more likely to lose the point on a second serve. Step in half a step and play a deep return to the corner rather than going for a winner."),
    ("Do pros return serve cross-court or down the line?", "In a World Padel Tour study about 60% of returns went straight, down the line. For club players cross-court is the safer default because it gives more room; use the line when the server is slow to come in."),
]
rt = f'''<header class="hero"><div class="wrap"><h1>Padel return of serve: how to return serve, where to stand and which return to play</h1>
{quick("To return serve in padel, stand between the back glass and the service line on the diagonal from the server, let the serve bounce in your box (and off the side glass if it is a good one), and play a safe return: low and cross-court towards the server's feet, or a deep lob over the net player. The return's job is not to win the point but to stop the serving pair winning it quickly; pro data shows the server's pair wins almost every point that ends in the first two shots. Good players win only about 4 in 10 points when receiving, so practise the return in scored sets of 20 (drills below).", "2027-01-01")}
<p class="lead" style="margin-top:12px">Half your points start with a return. Below: a return picker for the serve you face, a return tracker for practice, which return beats which serve, what the research says, the five most common return problems and the return rules with FIP rule numbers.</p>
<p class="muted" style="margin-top:12px">Jump to: <a href="#rtp">return picker</a> · <a href="#rtt">return tracker</a> · <a href="#stand">where to stand</a> · <a href="#which">which return</a> · <a href="#data">what the data says</a> · <a href="#after">after the return: net or back?</a> · <a href="#ros-drills">return drills</a> · <a href="#rules">return rules</a></p></div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="rtp">
<div class="card"><h2 style="font-size:1.3rem;margin-bottom:4px">Return picker</h2><p class="muted" style="margin-top:0">Tell it about the serve. It tells you where to stand and what to hit.</p>
{_bq2("rtp", "tgt", "Where does the serve go?", [("glass", "Into the side glass"), ("t", "Down the middle (T)"), ("body", "At my body"), ("easy", "Slow, to the middle of the box")], "glass")}
{_bq2("rtp", "spin", "What does it do after the bounce?", [("flat", "Nothing special"), ("side", "Moves away from the glass (side spin)"), ("slice", "Stays low (slice)"), ("fast", "Comes fast")], "flat")}
{_bq2("rtp", "srv", "What does the server do next?", [("net", "Runs to the net"), ("stay", "Stays back")], "net")}</div>
<aside class="result" id="rtp-out" aria-live="polite"><h2 id="rtp-h"></h2><p id="rtp-p"></p><p id="rtp-t" class="wr-src"></p></aside>
</div></section>
<section style="padding-top:0" id="rtt"><div class="wrap"><div class="sh"><h2>Return tracker: how many returns do you get in?</h2><p class="muted">In practice or a friendly match, tap one button after every return. It counts returns in play, splits them by side and by first or second serve, and tells you what to work on. Saved on this device only.</p></div>
<div class="grid" style="align-items:start;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
<div class="card">
<p style="margin:0 0 6px;font-weight:700">I am returning on the</p>
<div class="seg" id="rtt-side" role="group" aria-label="Which side are you returning on?" style="background:var(--deep);flex-wrap:wrap"><button type="button" data-v="R" aria-pressed="true">Right side</button><button type="button" data-v="L" aria-pressed="false">Left side</button></div>
<p style="margin:12px 0 6px;font-weight:700">This serve was a</p>
<div class="seg" id="rtt-serve" role="group" aria-label="First or second serve?" style="background:var(--deep);flex-wrap:wrap"><button type="button" data-v="1" aria-pressed="true">First serve</button><button type="button" data-v="2" aria-pressed="false">Second serve</button></div>
<p style="margin:12px 0 6px;font-weight:700">What happened to my return?</p>
<div class="seg" role="group" aria-label="Returns in play" style="background:var(--deep);flex-wrap:wrap"><button type="button" data-rtt="lob">In: lob</button><button type="button" data-rtt="low">In: low or flat</button></div>
<div class="seg" role="group" aria-label="Return errors" style="background:var(--deep);flex-wrap:wrap;margin-top:8px"><button type="button" data-rtt="net">Into the net</button><button type="button" data-rtt="out">Out: long or wide</button><button type="button" data-rtt="miss">Missed it</button></div>
<div class="seg" role="group" aria-label="Tracker controls" style="background:var(--deep);flex-wrap:wrap;margin-top:8px"><button type="button" id="rtt-undo">Undo last</button><button type="button" id="rtt-reset">Start again</button></div></div>
<aside class="result" id="rtt-out" aria-live="polite" style="margin:0"><h2 id="rtt-h">Log your first return</h2><div class="tbl"><table><tbody id="rtt-rows"></tbody></table></div><p id="rtt-tip" class="wr-src" style="margin-top:10px"></p></aside>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">The target of 8 returns in play out of 10 is our own suggestion for club players, not an official number. "Missed it" includes aces and serves that jam you. A volleyed serve is not a return: it loses the point (FIP 8.1, 8.5).</p></div></section>
<section style="padding-top:0" id="stand"><div class="wrap"><div class="sh"><h2>Where should you stand to return serve in padel?</h2><p class="muted">Coaches give slightly different distances. Most put you between the back glass and the service line, which is 3.05 m from the glass.</p></div><div class="grid">
<div class="card"><h3>Between the glass and the service line</h3><p>Against a strong server, start about 1 m in front of the back glass so a deep serve has room to come off the wall. Against a soft server, move up to about one step behind the service line. Facing the server, not turned sideways.</p></div>
<div class="card"><h3>Near the side glass, not on it</h3><p>Stand close enough to the side glass to cover a serve into it, with room to swing. Against a left-hander, or on the backhand side, the ball hugs the wall more: move a little closer.</p></div>
<div class="card"><h3>On your toes</h3><p>Split step as the server hits, read the side, and turn. The racket goes back before the ball bounces.</p></div>
<div class="card"><h3>Your partner</h3><p>The FIP rules let you and your partner stand anywhere on your side (rule 3.2). Club players usually keep the partner back near the receiver; stronger pairs put the partner up near the service line or the net. Formations: <a href="{href("positioning.html")}">where to stand on court</a>.</p></div>
</div></div></section>
{AD.format("rt-mid")}
<section style="padding-top:0" id="which"><div class="wrap"><div class="sh"><h2>Which return for which serve?</h2><p class="muted">The safe choice first. Go for more only when the serve is easy.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">The serve</th><th scope="col">Best return</th><th scope="col">Aim for</th><th scope="col">Avoid</th></tr></thead><tbody>
<tr><td>Good serve into the side glass</td><td>Let it come off the glass, then a short, controlled block</td><td>Back to the server, deep or low at their feet</td><td>A big swing: you have little room</td></tr>
<tr><td>Serve down the middle (T)</td><td>High lob</td><td>Over the net player, deep, ideally towards the backhand corner</td><td>A low drive at the net player: little angle and they are waiting</td></tr>
<tr><td>Serve at your body</td><td>Step aside, then block</td><td>Deep, down the middle</td><td>Swinging with the ball jammed into you</td></tr>
<tr><td>Slow, central serve</td><td>Attack: a low ball (chiquita) or a lob, then take the net</td><td>The feet of the server coming in, or over the net player</td><td>Wasting it with a soft ball to the net player</td></tr>
<tr><td>Slice that stays low</td><td>Slow and deep, or a lob</td><td>Cross-court, past the service line</td><td>Hitting a low ball hard: it goes into the net</td></tr>
<tr><td>Weak second serve</td><td>Step in and take it early</td><td>Low cross-court, or down the line as a surprise</td><td>Going for a winner off a ball you are not set for</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Down the line straight at the net player is usually a gift: they are already in position. Cross-court gives you the longest line and the most room. More on the low return: <a href="{href("padel-chiquita.html")}">the chiquita</a>. More on the lob return: <a href="{href("padel-lob.html")}">padel lob guide</a>.</p></div></section>
<section style="padding-top:0" id="data"><div class="wrap"><div class="sh"><h2>What the research says about the return</h2><p class="muted">One study filmed 18 matches between national and regional level Spanish players (Ramón-Llin and others, Frontiers in Psychology, 2019).</p></div>
<div class="grid">
<div class="card"><span class="pill b">Return types</span><h3 style="margin-top:10px">About 7 in 10 returns were flat</h3><p>70.6% of returns were flat (low) and 29.4% were lobs. Most flat returns went at the server (71.9%); lobs were split almost evenly between the server and the net player.</p></div>
<div class="card"><span class="pill b">Why it matters</span><h3 style="margin-top:10px">Long rallies help the receivers</h3><p>The serving pair won almost every rally that ended within two shots, but less than half of rallies that lasted 9 shots or more. The return's main job is to keep the point going.</p></div>
<div class="card"><span class="pill b">Lobs</span><h3 style="margin-top:10px">Depth beats direction</h3><p>The authors found that how deep the lob landed mattered more than which player it went to. A short lob gives the net pair an easy overhead.</p></div>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:14px"><table class="mt"><thead><tr><th scope="col">Rally length</th><th scope="col">Serving pair won (national level)</th><th scope="col">Serving pair won (regional level)</th></tr></thead><tbody>
<tr><td>1 to 2 shots</td><td>97.9%</td><td>94.9%</td></tr>
<tr><td>3 to 4 shots</td><td>64.5%</td><td>65.8%</td></tr>
<tr><td>5 to 6 shots</td><td>63.7%</td><td>56.8%</td></tr>
<tr><td>7 to 8 shots</td><td>56.7%</td><td>51.6%</td></tr>
<tr><td>9 shots or more</td><td>41.6%</td><td>46.8%</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px;font-size:.9rem">A small study (2012 tournaments in Valencia, 18 matches), so treat the numbers as a guide. It did not measure where serves went.</p></div></section>
<section><div class="wrap"><div class="sh"><h2>Five common return problems and the fix</h2></div><div class="grid">{_cards(rt_prob)}</div>
<p class="muted" style="margin-top:14px">Return drills with scoring and a session builder: <a href="#ros-drills">return of serve drills</a>. More drills for every shot: <a href="{href("drills.html")}">drills planner</a>.</p></div></section>
{RT_AFTER}{RT_DRILLS}<section style="padding-top:0" id="rules"><div class="wrap"><div class="sh"><h2>Return of serve rules in padel</h2><p class="muted">From the FIP Rules of Padel (in force from 1 January 2026). Full detail and a checker: <a href="{href("serve-rules.html")}">serve rules</a>.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Question</th><th scope="col">The rule</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>Must the serve bounce?</td><td>Yes. Let it bounce in your service box, then hit it before it bounces a second time.</td><td style="white-space:nowrap">8.1</td></tr>
<tr><td>The serve hit me (or my racket) before it bounced</td><td>Point to the serving pair. So you cannot volley the serve.</td><td style="white-space:nowrap">8.5</td></tr>
<tr><td>Who receives on which side?</td><td>In the first game of each set, your pair decides who receives first. That player receives the first point of every game for the whole set; you alternate during each game.</td><td style="white-space:nowrap">8.2, 8.3</td></tr>
<tr><td>Can we swap receiving sides mid-set?</td><td>No. You can only change the order at the start of a new set. If you swap by mistake, finish that game as you are, then go back to the first order.</td><td style="white-space:nowrap">8.3, 8.4</td></tr>
<tr><td>Where can my partner stand?</td><td>Anywhere on your side of the court.</td><td style="white-space:nowrap">3.2</td></tr>
<tr><td>I was not ready</td><td>The server must wait until you are ready, and a serve hit before you were ready is replayed. But if you try to return it, you were ready, and you must keep to the server's rhythm.</td><td style="white-space:nowrap">6.10, 6.11, 9.2(a)</td></tr>
<tr><td>Serve bounced in, then hit the metal fence</td><td>Fault. Hitting the glass after the bounce is fine: play it.</td><td style="white-space:nowrap">7.1(e)</td></tr>
<tr><td>Serve clipped the net and landed in</td><td>A net serve: replayed (on a second serve, only the second serve is replayed). Fault if it then touches the fence before its second bounce.</td><td style="white-space:nowrap">9.1, 9.2</td></tr>
<tr><td>Golden point or Star Point</td><td>On the deciding point, the receiving pair chooses whether the player on the right or the left receives.</td><td style="white-space:nowrap">1 (options 2 and 3)</td></tr>
<tr><td>Time between points</td><td>Up to 20 seconds. Repeated delays by a receiver can cost a point.</td><td style="white-space:nowrap">2.4, etiquette</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Practise both ends: <a href="{href("how-to-serve-padel.html")}">how to serve + serve picker</a>. Can't decide which side to play? <a href="{href("which-side-padel.html")}">Left or right side quiz</a>. Deciding points explained: <a href="{href("golden-point-star-point.html")}">golden point vs Star Point</a>.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources: FIP Rules of Padel (review of application 1 Jan 2026), rules 1, 2, 3.2, 6.10-6.11, 7.1, 8.1-8.5 and 9, read 10 Dec 2026. Ramón-Llin J., Guzmán J.F., Llana S., Martínez-Gallego R., James N., Vučković G. "The effect of the return of serve on the server pair's movement parameters and rally outcome in padel using cluster analysis", Frontiers in Psychology 10:1194 (2019), read 10 Dec 2026. Padel Browser "How to return serve in padel" (5 May 2026: stand near the back glass on the diagonal, step in against soft servers, low cross-court or lob, avoid down the line at the server, move to the net after, target drill). The Padel School "How to return serve in padel: fix these common problems first", "The Padel Return", "Where to hit the return" (block a serve into the glass, lob a serve down the T, attack an easy serve) and "Essential padel return rules", checked 27 Nov and 10 Dec 2026. Sources differ on the exact distance from the glass; we give the range. Advice in our own words; the picker and tracker are our own summary.</p></div></section>'''
rt_faq = [
    ("Where do you stand to return serve in padel?", "Between the back glass and the service line, on the diagonal from the server and near but not against the side glass. Against a strong server start about 1 m from the back glass; against a soft one move up to just behind the service line."),
    ("Can you volley a serve in padel?", "No. The serve must bounce in your service box first (FIP rule 8.1). If it touches you or your racket before it bounces, the serving pair wins the point (rule 8.5)."),
    ("What is the best return of serve in padel?", "The safe one. A low return cross-court at the feet of the server coming in, or a deep lob over the net player when the serve is hard. Save winners for slow, easy serves."),
    ("Should I hit the return before or after the glass?", "Against a good serve into the side glass, let it come off the glass first: you get more room and better timing. Take an easy, central serve early and be more aggressive."),
    ("How do I return a serve with side spin?", "Give it more space. A side-spin serve moves away from the glass towards you after the bounce, so stand a little further from the glass and let it come in."),
    ("How do I return a low, sliced serve?", "Stand a little closer to the glass and bend your knees early, because the ball stays low after the glass. Play it slow and deep or lob; do not try to hit it hard."),
    ("Should I lob or drive the return in padel?", "Both work. In one study of Spanish national and regional players, about 7 in 10 returns were flat and 3 in 10 were lobs. Lob when the serve is good or down the middle, or when the net player stands close; play low when the serve is easy or the server is slow to come in."),
    ("Can the receiving pair change sides during a set?", "No. The receiving order is chosen in the first game of each set and kept until the set ends (FIP rules 8.2 and 8.3). You can change it at the start of the next set."),
    ("Where should my partner stand when I return serve?", "Anywhere on your side: the rules do not limit it (FIP 3.2). Beginners usually keep the partner back near the receiver; stronger pairs put the partner near the service line or at the net, ready to move in after the return."),
    ("What happens if the serve hits the fence after the bounce?", "It is a fault. A serve that bounces in your box and then touches the metal fence before its second bounce is not good (FIP 7.1(e)). If it hits the glass instead, it is in play and you must return it."),
    ("What is a good return percentage in padel?", "There is no official number. As a practice goal we suggest getting at least 8 of 10 returns in play. Track it with the return tracker on this page and look at first and second serves separately."),
]
page("padel-return-of-serve.html", "Padel Return of Serve: Where to Stand, Best Returns, Rules",
     "Padel return of serve: where to stand, which return beats each serve, return drills with a session builder, when to go to the net, pro data and the FIP 2026 rules.",
     rt, rt_faq + rt_faq_after + rt_faq_drills, "Return of serve")

# ---------- 3. BACK GLASS ----------
# 26 Dec 2026 striking distance 2nd pass: side glass and double walls (#side): wall path viewer (#swv) + table + 4 FAQs
# Path coordinates: top view of your half, left-side player. SVG 400x400, net y=20, back glass y=380, side walls x=20/380 (36 px per m).
# wing: "side" = the wing on the side-wall side (backhand for a right-hander on the left), "mid" = the other wing.
BG_SW = {
 "side": {"name": "Side glass only", "es": "pared lateral",
   "pts": [[330, 30], [130, 235], [20, 300], [135, 362]], "hits": [2], "c": [112, 340], "w": [150, 318], "wing": "side",
   "h": "It comes off the side glass and drifts back and away from the wall",
   "p": "The ball bounced, hit your side glass and is now moving towards the back of the court and slowly away from the wall. It loses speed fast. Wait side-on with your feet parallel to the side wall, let it pass in front of you and meet it about waist height before it bounces again.",
   "shot": "Low ball cross-court or a safe lob. Swing from low to high and keep the ball going forwards."},
 "open": {"name": "Side glass, then back glass (opening double wall)", "es": "doble pared abierta",
   "pts": [[330, 30], [118, 258], [20, 330], [74, 380], [196, 300]], "hits": [2, 3], "c": [178, 312], "w": [210, 288], "wing": "mid",
   "h": "It opens out towards the middle of the court",
   "p": "After the side glass and then the back glass, the ball comes back out towards the centre, not along your wall. Do not wait in the corner: turn and follow the ball with your body as it goes round, and meet it in front of you near the middle. It needs height to reach both walls, so it usually comes out slow.",
   "shot": "Lob or a soft ball down the middle. It is often on your other wing after you turn, so prepare early."},
 "close": {"name": "Back glass, then side glass (closing double wall)", "es": "doble pared cerrada",
   "pts": [[250, 30], [92, 298], [46, 380], [20, 352], [64, 228]], "hits": [2, 3], "c": [56, 252], "w": [92, 232], "wing": "side",
   "h": "It runs back along your side wall, towards the net",
   "p": "When the back glass comes first, the side glass sends the ball back up the court close to the same side wall. The most common mistake is drifting to the middle as if it would open out: stay near the side wall, let the ball come past the leg nearest the wall and hit it there.",
   "shot": "Straight down the line or a lob. There is little room, so a short, compact swing."},
 "corner": {"name": "Right into the corner", "es": "esquina",
   "pts": [[300, 30], [84, 322], [20, 380], [104, 306]], "hits": [2], "c": [90, 316], "w": [126, 290], "wing": "side",
   "h": "Hard to read: go to the corner with it",
   "p": "When the ball lands close to where the side and back glass meet, nobody can tell which wall it will hit first, or whether it hits the corner itself and pops straight back. Go towards the corner with the ball, racket in front of you, and be ready to play it from either wing.",
   "shot": "Whatever you can control: usually a high lob. Do not try to win the point from here."},
}
BG_SW_ORDER = ["side", "open", "close", "corner"]
def _sw_shot(k, side, hand):
    wing = BG_SW[k]["wing"]
    # left-side right-hander: side wall is on the backhand side
    wall_bh = (side == "left") == (hand == "right")
    bh = wall_bh if wing == "side" else not wall_bh
    return "backhand" if bh else "forehand"
_sw_rows = "".join(f'<tr><th scope="row">{e(BG_SW[k]["name"])}</th><td><i lang="es">{e(BG_SW[k]["es"])}</i></td><td>{e(BG_SW[k]["h"])}</td><td>{e(BG_SW[k]["shot"])}</td><td style="white-space:nowrap">{_sw_shot(k, "right", "right").capitalize()} / {_sw_shot(k, "left", "right")}</td></tr>' for k in BG_SW_ORDER)
BG_SIDE = f'''<section style="padding-top:0" id="side"><div class="wrap"><div class="sh"><h2>How to play off the side glass and the corner (double walls)</h2><p class="muted">Quick answer: a ball that hits the side glass first and then the back glass opens out towards the middle, so turn and follow it. A ball that hits the back glass first and then the side glass runs back along your side wall towards the net, so stay near the wall and let it come to you. If it lands right in the corner, go to the corner with it, racket in front.</p></div>
<div class="quiz" id="swv" data-sw='{e(json.dumps(BG_SW, ensure_ascii=False))}'>
<div class="card"><h3 style="font-size:1.2rem;margin-bottom:4px">Two-wall path viewer</h3><p class="muted" style="margin-top:0">Pick the walls in the order the ball hits them. The court is seen from above, with the net at the top.</p>
{_bq2("swv", "k", "Which walls, in which order?", [(k, BG_SW[k]["name"]) for k in BG_SW_ORDER], "open")}
{_bq2("swv", "side", "Your side", [("left", "Left (backhand side)"), ("right", "Right (forehand side)")], "left")}
{_bq2("swv", "hand", "You play", [("right", "Right-handed"), ("left", "Left-handed")], "right")}
<div style="margin-top:14px;max-width:420px"><svg id="swv-svg" viewBox="0 0 400 400" role="img" aria-label="Top view of your half of a padel court. The ball path is drawn in yellow from the other side, to the bounce, into the walls and back out. The green ring is where to meet the ball and the white dot is where to wait." style="width:100%;display:block">
<rect x="0" y="0" width="400" height="400" rx="12" fill="#0b1530"/>
<rect x="20" y="20" width="360" height="360" fill="#1d4f8f" opacity=".55"/>
<path d="M20 20H380" stroke="#e4eef6" stroke-width="3" opacity=".8"/><text x="200" y="14" font-family="Onest, sans-serif" font-size="11" fill="#e4eef6" text-anchor="middle" opacity=".8">net</text>
<path d="M20 270H380M200 20V270" stroke="#e4eef6" stroke-width="1.5" opacity=".55"/>
<text x="200" y="284" font-family="Onest, sans-serif" font-size="10" fill="#e4eef6" text-anchor="middle" opacity=".6">service line</text>
<path d="M20 380H380" stroke="#9fd8ff" stroke-width="7" opacity=".55"/><text x="200" y="396" font-family="Onest, sans-serif" font-size="11" fill="#e4eef6" text-anchor="middle" opacity=".8">back glass</text>
<path d="M20 20V380M380 20V380" stroke="#9fd8ff" stroke-width="7" opacity=".4"/>
<text x="10" y="200" font-family="Onest, sans-serif" font-size="11" fill="#e4eef6" text-anchor="middle" opacity=".8" transform="rotate(-90 10 200)">left side glass</text>
<text x="390" y="200" font-family="Onest, sans-serif" font-size="11" fill="#e4eef6" text-anchor="middle" opacity=".8" transform="rotate(90 390 200)">right side glass</text>
<path id="swv-in" d="" fill="none" stroke="#e8f84a" stroke-width="2.5" stroke-dasharray="6 5"/>
<path id="swv-out" d="" fill="none" stroke="#e8f84a" stroke-width="3"/>
<g id="swv-hits"></g>
<circle id="swv-b" r="5" fill="#e8f84a"/><circle id="swv-c" r="16" fill="#4be08a" fill-opacity=".22" stroke="#4be08a" stroke-width="2"/><circle id="swv-w" r="7" fill="#fff"/>
</svg></div>
<p class="muted" style="margin:10px 0 0;font-size:.9rem">Dashed: the ball coming in to its bounce. Solid: after the bounce, with a ring where it touches each wall. White dot: where to wait. Green ring: where to meet it. A simple drawing to show the direction, not a measurement.</p></div>
<aside class="result" id="swv-out-box" aria-live="polite"><span class="pill b" id="swv-pill">Forehand</span><h2 id="swv-h" style="margin-top:10px"></h2><p id="swv-p"></p><p id="swv-s"></p><p id="swv-t" class="wr-src"></p></aside></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption class="muted" style="text-align:left;padding:10px 0">Side glass and double walls at a glance (last column: right-handed player on the right / on the left)</caption><thead><tr><th scope="col">The ball hits</th><th scope="col">Spanish name</th><th scope="col">Where it comes out</th><th scope="col">Best shot</th><th scope="col">Usually played with</th></tr></thead><tbody>{_sw_rows}</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Read the first wall</h3><p>Watch which wall the ball touches first. Side first: it will open to the middle. Back first: it will close along the side wall. That one look tells you where to go.</p></div>
<div class="card"><h3>Side-on, feet along the wall</h3><p>For side glass balls stand sideways with your feet roughly parallel to the side wall, so the ball passes in front of you and you can hit it forwards.</p></div>
<div class="card"><h3>Call it</h3><p>An opening double wall ends near the middle, where your partner may also go for it. The player whose corner it came into usually follows it all the way, and says "mine" early.</p></div>
<div class="card"><h3>Is it in?</h3><p>Yes. After one bounce on your side the ball may touch the side glass, back glass and the corner as often as it likes; it is only over when it bounces a second time (FIP rule 12.3). Every wall call: <a href="{href("wall-rules.html")}">wall rules</a>.</p></div>
</div>
<p class="muted" style="margin-top:14px">Getting there in time: <a href="{href("padel-footwork.html")}">padel footwork</a>. Who takes the middle ball: <a href="{href("padel-communication.html")}">partner calls</a>. Which side suits you: <a href="{href("which-side-padel.html")}">left or right side quiz</a>.</p>
<p class="muted" style="margin-top:10px;font-size:.9rem">Sources, read 26 Dec 2026: Padel Addict "When to play with walls in a padel match" (13 Apr 2025: side wall stance, opening double wall after a very cross-court ball or side-wall-first ball, closing double wall comes out by the leg nearest the side wall); Tennis Warehouse / Padel Warehouse "Using the walls in padel" (side then back kicks into the middle; back then side kicks further up the court along the side wall; communicate who takes which ball); Padel Magazine "How to play with double walls in padel" (coach Kristina Clément: follow the ball to the corner with the racket in front, forehand/backhand by side, drifting to the middle is the classic mistake); Tienda Padelpoint "How to play balls on the side wall" (April 2026: sideways, feet parallel to the wall, waist height, soft and controlled). Rule: FIP Rules of Padel 2026, rule 12.3. The drawing and the forehand/backhand column are our own summary for right-handed players; left-handers swap.</p></div></section>
'''
bg_faq_side = [
    ("How do you play a ball off the side wall in padel?", "Turn sideways with your feet roughly parallel to the side wall, let the ball bounce, hit the glass and pass in front of you, then hit it about waist height with a smooth, low-to-high swing before it bounces again. Keep the ball going forwards: a low cross-court ball or a lob."),
    ("What is a double wall in padel?", "A ball that touches two walls after its bounce. If it hits the side glass first and then the back glass it is an opening double wall (doble pared abierta) and comes out towards the middle. If it hits the back glass first and then the side glass it is a closing double wall (doble pared cerrada) and runs back along the side wall towards the net."),
    ("Which way does the ball come out off the side and back glass?", "It depends on which wall it hits first. Side glass first, then back glass: out towards the middle of the court. Back glass first, then side glass: back up the court along the same side wall. Read the first wall and move before the second touch."),
    ("What happens if the ball hits the corner where the two glass walls meet?", "It is still in play, like any wall after a good bounce (FIP rule 12.3); only a second bounce ends the rally. It can come out in any direction, or straight back at you, so move to the corner with the ball, racket in front, and play a safe lob."),
]
bg_steps = [
    ("Turn side-on early", "As soon as the ball passes you, turn sideways to the side wall and take the racket back. Do not face the glass square on."),
    ("Give it room", "Move away from the glass with small, quick steps. Most mistakes come from standing too close to the wall."),
    ("Watch the ball into the glass", "Keep your eyes on the ball as it hits the glass. The first contact tells you where it will come out."),
    ("Let it come back to you", "Wait for the ball to finish its rebound. It is now moving towards the net, so it needs little power from you."),
    ("Low and step in", "Bend your knees, step forward into the shot and swing up through the ball, before it bounces again."),
]
bg_err = [
    ("Crowding the glass", "The ball comes out further than you think. Start further from the wall than feels right."),
    ("Hitting too early", "Taking the ball before it has finished its rebound gives a rushed, weak shot. Wait."),
    ("Too much power", "The ball is already coming towards the net. A smooth swing is enough; hard hits fly out or into the net."),
    ("Back to the court", "Turning your back on the court means you lose track of the other pair. Stay side-on."),
    ("Flat feet", "Backing up flat-footed leaves you stuck. Stay on the balls of your feet and keep moving."),
]
# 1 Jan 2027 striking distance 3rd pass: do you win points off the back glass? pro data + back glass scorecard (#glass-data / #bgsc)
# Ramon-Llin et al. 2020 IJERPH 17(21):7838, table 1 (winning pair N, losing pair N; totals 4,225 / 4,216 shots)
import json as _bgj
BG_T1 = [("Back glass only", "padel-back-glass.html#steps", 528, 540), ("Side glass only", "padel-back-glass.html#side", 209, 272),
         ("Side glass, then back glass", "padel-back-glass.html#side", 86, 112), ("Back glass, then side glass", "padel-back-glass.html#side", 79, 106),
         ("Into your own wall (contrapared)", "padel-back-glass.html#contrapared", 53, 121)]
_bgW, _bgL = 4225, 4216
_bgw, _bgl = sum(r[2] for r in BG_T1), sum(r[3] for r in BG_T1)
assert (_bgw, _bgl) == (955, 1151)
_bg_t1 = "".join(f'<tr><th scope="row"><a href="{href(f)}">{e(n)}</a></th><td>{a}</td><td>{100*a/_bgW:.1f}%</td><td>{b}</td><td>{100*b/_bgL:.1f}%</td><td>{100*a/_bgw:.1f}% / {100*b/_bgl:.1f}%</td></tr>' for n, f, a, b in BG_T1)
_bg_t1 += f'<tr><th scope="row"><b>All shots off a wall</b></th><td><b>{_bgw}</b></td><td><b>{100*_bgw/_bgW:.1f}%</b></td><td><b>{_bgl}</b></td><td><b>{100*_bgl/_bgL:.1f}%</b></td><td>100%</td></tr>'
# RICCAFD 11(3) 2022, table 2: shot that ended the point (winners, errors), WPT Master Final 2021
BG_T2 = [("Smash", "padel-smash.html", 281, 30), ("Overhead off the back glass (bajada)", None, 23, 25), ("Bandeja", "bandeja-vs-vibora.html", 83, 134),
         ("Volley", "padel-volley.html", 186, 385), ("Groundstrokes (incl. off the glass)", "padel-forehand.html", 39, 384), ("Lob", "padel-lob.html", 2, 189)]
def _bg_nm(n, f):
    return f'<a href="{href(f)}">{e(n)}</a>' if f else e(n)
_bg_t2 = "".join(f'<tr><th scope="row">{_bg_nm(n, f)}</th><td>{w}</td><td>{er}</td><td>{w/er:.2f}</td></tr>' for n, f, w, er in BG_T2)
BGSC = {"err": {"win": 7.5, "lose": 8.1}, "boast": {"win": round(100*53/955, 1), "lose": round(100*121/1151, 1)}}
def _bgsc_in(id_, lab, v):
    return f'<div class="q"><h3><label for="{id_}">{lab}</label></h3><input class="search" id="{id_}" type="number" min="0" max="500" value="{v}" inputmode="numeric"></div>'
BG_DATA = f'''<section style="padding-top:0" id="glass-data"><div class="wrap"><div class="sh"><h2>Do you win or lose points off the back glass? What pro match data says</h2><p class="muted">Short answer: in top-level matches about 1 shot in 8 is played after the back glass, and about 1 in 4 comes off some wall. Winning and losing pairs play the same share off the back glass alone, but losing pairs play more balls off the side glass, off two walls and into their own wall (contrapared). Shots from the back glass rarely win the point: their job is to get the ball back safely, usually with a lob or a low ball, so you can win the net later.</p></div>
<div class="gen" id="bgsc" data-b="{e(_bgj.dumps(BGSC))}">
<div class="gen-main"><div class="card">
<p class="muted" style="margin-top:0"><b>Your back glass scorecard.</b> In one match or practice game, count the balls you play after they hit a wall on your side. A friend can tally them, or note them in the <a href="{href("padel-match-tracker.html")}">match tracker</a>.</p>
<div class="grid" style="gap:12px">
{_bgsc_in("bgsc-bi", "Back glass only: played back in play (or a winner)", 18)}
{_bgsc_in("bgsc-be", "Back glass only: errors", 4)}
{_bgsc_in("bgsc-si", "Side glass or two walls: played back in play", 7)}
{_bgsc_in("bgsc-se", "Side glass or two walls: errors", 3)}
{_bgsc_in("bgsc-c", "Contrapareds you had to play (into your own wall)", 2)}
</div></div></div>
<aside class="gen-side"><div class="result" id="bgsc-out" aria-live="polite"><h2 id="bgsc-h">Your glass game</h2><p id="bgsc-p"></p><p id="bgsc-x" class="wr-src"></p></div></aside>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt" style="min-width:640px"><caption style="text-align:left;padding:10px 0;font-weight:700">Shots off a wall: pairs that won vs pairs that lost (8,441 shots, 9 top national finals and semi-finals)</caption><thead><tr><th scope="col">Shot played after</th><th scope="col">Winning pairs</th><th scope="col">% of their shots</th><th scope="col">Losing pairs</th><th scope="col">% of their shots</th><th scope="col">Share of wall balls (won / lost)</th></tr></thead><tbody>
{_bg_t1}
</tbody></table><p class="muted" style="font-size:.85rem">Source: Ramón-Llin and others (2020), <i>IJERPH</i> 17(21) 7838, table 1: 4,225 shots by the pairs that won and 4,216 by the pairs that lost. The two right-hand columns are our own sums from that table. The study found the side-glass, double-wall and contrapared differences were significant; the back-glass-only difference was not.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt" style="min-width:520px"><caption style="text-align:left;padding:10px 0;font-weight:700">Which shot ended the point? (1,927 points, World Padel Tour Master Final 2021)</caption><thead><tr><th scope="col">Last shot of the point</th><th scope="col">Winners</th><th scope="col">Errors</th><th scope="col">Winners per error</th></tr></thead><tbody>
{_bg_t2}
</tbody></table><p class="muted" style="font-size:.85rem">Source: Sánchez-Alcaraz and others (2022), <i>RICCAFD</i> 11(3) 85-97, table 2. The study counts shots after the back glass inside "groundstrokes" and does not split them out. Its rows add up to 614 winners and 1,147 errors, less than the 654 and 1,273 it gives as totals, so treat the figures as a guide. The last column is our own.</p></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>The glass is for staying in the point</h3><p>A ball off the back glass is already moving towards the net, and the other pair is usually waiting there. That is why groundstrokes, which include shots off the glass, gave about 1 winner for every 10 errors in the 2021 finals. Aim for a safe lob or a low ball, not a winner.</p></div>
<div class="card"><h3>Two walls and the contrapared cost points</h3><p>Pairs that lost played about 1 in 10 of their wall balls as a contrapared, against about 1 in 18 for pairs that won. A review of another study of 4,665 pro shots came to the same point: errors go up when the ball comes off the side glass or two walls. Move early so you rarely need the rescue shot.</p></div>
<div class="card"><h3>The bajada is the one attacking option</h3><p>An overhead off the back glass ended 23 points as a winner and 25 as an error in the 2021 finals: about one for one. That beats any other shot from the back, but it is far behind the smash at the net. Play it only when the ball comes out high and you are balanced.</p></div>
</div>
<div class="card" style="margin-top:18px"><h3>How we check these numbers</h3><p>Last checked 1 Jan 2027. Main source: Ramón-Llin, Guzmán, Martínez-Gallego, Muñoz, Sánchez-Pay and Sánchez-Alcaraz, "Stroke Analysis in Padel According to Match Outcome and Game Side on Court", <i>International Journal of Environmental Research and Public Health</i> 17(21) 7838 (2020): 8,441 shots from 1,055 points in nine matches (three finals, six semi-finals) of three top national men's tournaments. By court side, the right-side players hit 13.3% of their shots off the back glass and the left-side players 12.1%. Second: Sánchez-Alcaraz, Muñoz, Sánchez-Pay, Martín-Miguel, Piedra and Barriocanal, "Análisis de los golpes ganadores y errores en pádel profesional", <i>RICCAFD</i> 11(3) 85-97 (2022): the last shot of 1,927 points from 14 matches of the World Padel Tour Master Final, Madrid 2021. Third: Conde-Ripoll and others (2021), 4,665 shots from 12 World Padel Tour matches, as summarised in the 2023 <i>Journal of Human Kinetics</i> review of padel studies (PMC10694705, table 4d): more errors after the side glass and double walls. The scorecard's levels are our own guide, not from a study. Pro figures cover all shots, not only shots off the glass, because no study we found gives error rates for glass shots on their own. Some of these are small samples from men's tournaments, so read them as a guide, not a law.</p></div>
</div></section>
'''
bg_faq_data = [
    ("How often do pro padel players play off the back glass?", "About 1 shot in 8. In a study of 8,441 shots from top national finals and semi-finals, 12.7% were hit after the back glass alone. Add the side glass, two-wall balls and contrapareds and it is about 1 shot in 4."),
    ("Do you win or lose points playing off the back glass?", "Shots off the back glass rarely win the point; they keep you in it. Pairs that won and pairs that lost played the same share off the back glass alone (about 12.5%), but losing pairs played more balls off the side glass, two walls and into their own wall (27% of their shots came off a wall, against 23% for winners)."),
    ("Is the bajada a good shot in padel?", "It is the best attacking shot from the back of the court, but not a big point winner. In the 2021 World Padel Tour Master Final the overhead off the back glass ended 23 points as a winner and 25 as an error. The smash at the net ended 281 as winners and 30 as errors. Play the bajada only on high balls when you are balanced."),
    ("How many contrapareds is too many?", "As a rough guide, if more than 1 in 10 of the balls you play off a wall end up as a contrapared, you are reaching the ball too late. In the study, pairs that won played about 1 in 18 wall balls as a contrapared and pairs that lost about 1 in 10. Move away from the glass earlier and turn side-on."),
]

bg = f'''<header class="hero"><div class="wrap"><h1>How to play off the back glass (back wall) in padel</h1>
{quick("To play off the back glass in padel, turn side-on as the ball passes you, move back and a little to the side so you have about 1 to 1.5 m of space, let the ball hit the glass and finish its rebound, then step forward and hit it in front of you before it bounces again. Read the speed first: a fast, flat ball comes out a long way, so stay further from the glass; a slow, high lob drops close to the wall, so move in. Off two walls, side glass first opens to the middle; back glass first runs along the side wall. In top-level matches about 1 shot in 8 is played off the back glass, and those shots rarely win the point: play them back safely and win the net later.", "2027-01-01")}
<p class="lead" style="margin-top:12px">Letting the ball come off the back glass is the skill tennis players find hardest when they start padel. Below: a rebound viewer that shows where the ball comes out, a shot picker, which shot to play at each height, a two-wall path viewer for side glass and corner balls, the contrapared (hitting into your own glass), common mistakes, drills, what pro match data says about points off the glass, and the back glass rules with FIP rule numbers.</p>
<p class="muted" style="margin-top:12px">Jump to: <a href="#rbv">rebound viewer</a> · <a href="#bgp">shot picker</a> · <a href="#steps">5 basics</a> · <a href="#height">which shot at which height</a> · <a href="#side">side glass and double walls</a> · <a href="#contrapared">contrapared</a> · <a href="#mistakes">mistakes and drills</a> · <a href="#glass-data">does it win points?</a> · <a href="#rules">back glass rules</a></p></div></header>
<section style="padding-top:10px" id="rbv"><div class="wrap"><div class="sh"><h2>Back glass rebound viewer: where will the ball come out?</h2><p class="muted">Pick the ball you face. The drawing shows the court from the side: the ball bounces, hits your back glass and comes back out. Green is the best place to meet it.</p></div>
<div class="quiz"><div class="card">
<h3 style="margin-bottom:6px">How does the ball arrive?</h3>
<div class="opts" data-rbv="spd" role="group" aria-label="Ball speed"><button type="button" class="opt" data-v="lob" aria-pressed="false">Slow, high lob</button><button type="button" class="opt" data-v="med" aria-pressed="true">Medium drive</button><button type="button" class="opt" data-v="fast" aria-pressed="false">Fast and flat</button></div>
<h3 style="margin:14px 0 6px">Spin</h3>
<div class="opts" data-rbv="spin" role="group" aria-label="Spin"><button type="button" class="opt" data-v="none" aria-pressed="true">Little spin</button><button type="button" class="opt" data-v="top" aria-pressed="false">Topspin</button><button type="button" class="opt" data-v="slice" aria-pressed="false">Slice (backspin)</button></div>
<div style="margin-top:14px"><svg id="rbv-svg" viewBox="0 0 600 230" role="img" aria-label="Side view of the back of a padel court. The ball path is drawn in yellow: in to the bounce, into the back glass and back out. The green band marks the best contact zone." style="width:100%;display:block">
<rect x="0" y="0" width="600" height="230" rx="12" fill="#0b1530"/>
<rect x="28" y="35" width="12" height="165" fill="#9fd8ff" opacity=".35"/><rect x="28" y="0" width="12" height="35" fill="#9cc4ea" opacity=".15"/>
<text x="46" y="48" font-family="Onest, sans-serif" font-size="11" fill="#e4eef6" opacity=".8">back glass (3 m)</text>
<path d="M40 200H600" stroke="#9cc4ea" stroke-width="2" opacity=".7"/>
<path d="M269 200v-12" stroke="#e4eef6" stroke-width="2" opacity=".7"/><text x="269" y="216" font-family="Onest, sans-serif" font-size="11" fill="#e4eef6" text-anchor="middle" opacity=".8">service line (3.05 m)</text>
<g font-family="Onest, sans-serif" font-size="10" fill="#e4eef6" opacity=".55" text-anchor="middle"><text x="115" y="216">1 m</text><text x="190" y="216">2 m</text><text x="340" y="216">4 m</text><text x="415" y="216">5 m</text><text x="490" y="216">6 m</text></g>
<path d="M40 172.5H600M40 117.5H600" stroke="#e4eef6" stroke-width="1" stroke-dasharray="3 6" opacity=".25"/>
<text x="596" y="168" font-family="Onest, sans-serif" font-size="10" fill="#e4eef6" text-anchor="end" opacity=".6">knee</text><text x="596" y="113" font-family="Onest, sans-serif" font-size="10" fill="#e4eef6" text-anchor="end" opacity=".6">shoulder</text>
<rect id="rbv-zone" x="0" y="35" width="0" height="165" fill="#4be08a" opacity=".18"/>
<path id="rbv-in" d="" fill="none" stroke="#e8f84a" stroke-width="2.5" stroke-dasharray="6 5"/>
<path id="rbv-out" d="" fill="none" stroke="#e8f84a" stroke-width="3"/>
<circle id="rbv-b1" r="5" fill="#e8f84a"/><circle id="rbv-g" r="6" fill="none" stroke="#e8f84a" stroke-width="2"/><circle id="rbv-b2" r="5" fill="none" stroke="#ff8a8a" stroke-width="2"/>
</svg></div>
<p class="muted" style="margin:10px 0 0;font-size:.9rem">Net to the right, back glass on the left. Dashed: the ball coming in. Solid: after the glass. Red ring: where it bounces a second time (too late). A simple drawing from basic physics, not a measurement: real rebounds also depend on the ball, the glass, the air and the angle.</p></div>
<aside class="result" id="rbv-out-box" aria-live="polite"><span class="pill b">Where to stand</span><h2 id="rbv-h" style="margin-top:10px"></h2><p id="rbv-p"></p><p id="rbv-t" class="wr-src"></p></aside></div></div></section>
<section style="padding-top:0"><div class="wrap quiz" id="bgp">
<div class="card"><h2 style="font-size:1.3rem;margin-bottom:4px">Back glass shot picker</h2><p class="muted" style="margin-top:0">What is the ball doing? It tells you where to stand and which shot to play.</p>
{_bq2("bgp", "spd", "How does it hit the glass?", [("fast", "Fast and flat"), ("med", "Medium"), ("slow", "Slow, a high lob")], "med")}
{_bq2("bgp", "ht", "How high does it come off?", [("low", "Below the knee"), ("mid", "Waist height"), ("high", "Shoulder height or higher")], "mid")}
{_bq2("bgp", "wall", "Which walls?", [("back", "Back glass only"), ("sb", "Side glass, then back glass"), ("bs", "Back glass, then side glass")], "back")}
{_bq2("bgp", "opp", "Where are your opponents?", [("net", "Both at the net"), ("back", "At the back")], "net")}</div>
<aside class="result" id="bgp-out" aria-live="polite"><h2 id="bgp-h"></h2><p id="bgp-p"></p><p id="bgp-t" class="wr-src"></p></aside>
</div></section>
<section style="padding-top:0" id="steps"><div class="wrap"><div class="sh"><h2>How do you play the ball off the back glass?</h2><p class="muted">Five basics for forehand and backhand.</p></div>
<div class="grid">{_cards(bg_steps, "Step")}</div>
<p class="muted" style="margin-top:14px">Move to where the ball will be after the rebound, not to the spot where it hits the glass. A ball that comes in straight goes out straight; a cross-court ball comes out at an angle, so move back and a little to the side.</p></div></section>
{AD.format("bg-mid")}
<section id="height"><div class="wrap"><div class="sh"><h2>Which shot should you play off the back glass?</h2><p class="muted">The height of the ball when you meet it decides most of it. Prepare your racket at the same height as the ball.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Ball height after the glass</th><th scope="col">What to do</th><th scope="col">Best shots</th></tr></thead><tbody>
<tr><td>Ankle to knee</td><td>Defend. Get low, lift it, no power.</td><td>High <a href="{href("padel-lob.html")}">lob</a>, or a soft <a href="{href("padel-chiquita.html")}">chiquita</a> to the feet if they are not close to the net</td></tr>
<tr><td>Waist to chest</td><td>Control, with a little more pace if you are well placed.</td><td>Low drive at the net player's feet or down the middle, or a lob</td></tr>
<tr><td>Shoulder or higher</td><td>Attack, if you have space and time.</td><td>Bajada: a flat or sliced drive taken as the ball comes down, then move to the net</td></tr>
<tr><td>Comes out too far, or you are stuck in the corner</td><td>Do not be a hero.</td><td>A safe lob back, or let it go to your own back glass and play a contrapared (below)</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Fast and flat</h3><p>Comes off the glass fast and low and travels a long way back towards the net. Stand further from the wall.</p></div>
<div class="card"><h3>Slow and high</h3><p>A lob loses speed in the glass and drops close to the wall. Move in closer, or it bounces twice before you get there.</p></div>
<div class="card"><h3>Topspin</h3><p>Kicks up and forward. Expect it higher and further out.</p></div>
<div class="card"><h3>Slice (backspin)</h3><p>Sits down and stays low after the glass. Get down early and lift it.</p></div>
<div class="card"><h3>Side glass, then back glass</h3><p>Usually comes out towards the middle of the court, nearer your partner. Agree who takes these.</p></div>
<div class="card"><h3>Back glass, then side glass</h3><p>Runs further along the side wall and comes out nearer the net, on the same side. Read the first wall it hits to guess the second.</p></div>
</div></div></section>
{BG_SIDE}
<section style="padding-top:0" id="contrapared"><div class="wrap"><div class="sh"><h2>Contrapared: hitting into your own back glass</h2><p class="muted">A contrapared is a shot you hit backwards into your own back glass so it bounces off and flies over the net. It is legal (FIP rule 14.1(b)) but a last resort.</p></div>
<div class="grid">
<div class="card"><h3>When to use it</h3><p>Only when you cannot play the ball any other way: a lob has gone over you and the ball is in the last metre before your back glass, or a corner rebound will not come out far enough.</p></div>
<div class="card"><h3>Lob contrapared (most common)</h3><p>Continental grip, open racket face, hit up into the top part of the glass. The ball comes back as a high lob. The best choice for beginners and intermediate players.</p></div>
<div class="card"><h3>Flat contrapared (advanced)</h3><p>A more closed face, hitting the middle of the glass, so the ball crosses low and the other pair must volley it. Use it when they smash every lob well.</p></div>
<div class="card"><h3>Make it high and deep</h3><p>A short contrapared is an easy smash for the net pair. Hit up and hard enough to clear the net, but not so hard it goes over their back wall.</p></div>
<div class="card"><h3>Watch your head</h3><p>A ball that hits the glass low can bounce back at your body. Keep space between you and the glass and aim high.</p></div>
<div class="card"><h3>Weather changes it</h3><p>Wet glass sends the ball higher; a cold or damp ball travels less. Test it in the warm-up.</p></div>
</div></div></section>
<section style="padding-top:0" id="mistakes"><div class="wrap"><div class="sh"><h2>Common back glass mistakes</h2></div><div class="grid">{_cards(bg_err)}</div>
<div class="sh" style="margin-top:26px"><h2>Back glass drills</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Drill</th><th scope="col">How</th><th scope="col">Level</th></tr></thead><tbody>
<tr><td>Throw and catch</td><td>Throw the ball over your head into the glass and catch it after the rebound, at waist height. Learn how it comes out with no racket.</td><td>First weeks</td></tr>
<tr><td>Extra bounce</td><td>A partner feeds slow, deep balls past the service line. Let each one bounce twice (court, glass, court) before you hit, then take away the extra bounce. Mix forehand and backhand.</td><td>Beginner</td></tr>
<tr><td>Lob and recover</td><td>The feeder lobs deep. You only move back, let it come off the glass and lift it high and deep.</td><td>Beginner to intermediate</td></tr>
<tr><td>Bajada</td><td>The feeder sends waist-to-shoulder rebounds. Drive them low, then run to the net.</td><td>Intermediate+</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Build a full session in the <a href="{href("drills.html")}">drills planner</a>. Defending smashes and hard volleys: <a href="{href("padel-defence.html")}">defence picker</a>. Where to stand at the back: <a href="{href("positioning.html")}">positioning</a>.</p></div></section>
{BG_DATA}
<section style="padding-top:0" id="rules"><div class="wrap"><div class="sh"><h2>Back glass rules in padel</h2><p class="muted">From the FIP Rules of Padel (in force from 1 January 2026). Every wall call: <a href="{href("wall-rules.html")}">wall and fence rules checker</a>.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">What happened?</th><th scope="col">The call</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>Their shot bounces on your side, then hits your back glass</td><td>In play. Return it before it bounces a second time.</td><td style="white-space:nowrap">12.3, 14.1(c)</td></tr>
<tr><td>It hits your back glass, then the side glass or fence</td><td>Still in play. There is no limit on wall touches; only the second bounce ends the rally.</td><td style="white-space:nowrap">12.3</td></tr>
<tr><td>Their shot hits your back glass before bouncing on your ground</td><td>Out: your point.</td><td style="white-space:nowrap">13.1(g)</td></tr>
<tr><td>You hit it into your own back glass and it goes over the net (contrapared)</td><td>Good shot, as long as it lands on their side before their walls.</td><td style="white-space:nowrap">14.1(b)</td></tr>
<tr><td>Your shot touches your own metal fence on the way</td><td>You lose the point.</td><td style="white-space:nowrap">13.1(l)</td></tr>
<tr><td>The ball bounces twice before you hit it</td><td>You lose the point.</td><td style="white-space:nowrap">12.3, 13.1</td></tr>
<tr><td>Your shot bounces on their side and goes out over their back wall</td><td>Your point on every court, even with out-of-court play.</td><td style="white-space:nowrap">13.1(e)</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Playing balls that leave the court: <a href="{href("out-of-court-play.html")}">out-of-court play</a>. Lobbing from the back: <a href="{href("padel-lob.html")}">how to hit a lob</a>. Every padel shot named: <a href="{href("shots.html")}">padel shots</a>.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, read 10 Dec 2026: LTA Padel "How to play off the back glass in padel" (side-on, early racket, small steps, get low, slow balls need you closer, control over power, the feed drill); Padel Browser "How to play off the back wall in padel" (18 Jun 2026: about 1 to 1.5 m of space, reading speed, height and spin, bajada, double walls, mistakes, self-feed, lob-and-recover and bajada drills); The Padel School "Back glass common errors" (prepare early, contact in front, racket at the ball's height; height zones) and "Struggling with the back glass? Fix your position first" (move to where the ball will be, back and to the side); HEAD "Beginner's guide to padel shots" (contrapared: high and deep, move back then forward); Padel Addict "Cómo hacer la contrapared" (9 Jan 2025: last resort, lob and flat types, open face high on the glass, danger of low contact, weather); Tennis Warehouse "Using the walls in padel" (double-wall paths, back-wall lob height and power). Rules: FIP Rules of Padel (review of application 1 Jan 2026), rules 12.3, 13.1 and 14.1, as checked for our wall rules page on 9 Dec 2026. Only one source gives a distance from the glass (1 to 1.5 m); the rebound viewer is our own simple model. Advice in our own words.</p></div></section>'''

bg_faq = [
    ("How do you play off the back wall in padel?", "Turn side-on, move away from the glass, watch the ball into the wall and let it finish its rebound, then bend your knees and step into the shot. It is already coming towards the net, so use a smooth swing."),
    ("How far from the back glass should I stand?", "Leave about 1 to 1.5 m of space for a medium ball, more for fast, flat balls, which come out a long way, and less for slow, high lobs, which drop near the wall. Reading the speed is the key; too much space is better than too little."),
    ("What shot should I play off the back glass?", "Most of the time a high lob over the net pair, or a low ball at their feet. If the ball comes off high, at waist to shoulder height, you can attack with a bajada."),
    ("What is a bajada in padel?", "An attacking shot played on a ball that comes off the back glass high. You take it on the way down, at waist to shoulder height, and drive it low, flat or with a little slice, then move to the net."),
    ("Why do I keep missing balls off the back glass?", "Usually you stand too close to the glass, face the wall square on or hit too early. Turn side-on, give the ball more room and wait for it."),
    ("Should I let the ball hit the back glass or take it before?", "Let balls that land past the service line come off the glass. The exception is a soft ball that will die right at the wall: take that one before it reaches the glass."),
    ("What is a contrapared in padel?", "A shot you hit backwards into your own back glass so it rebounds over the net. It is legal (FIP rule 14.1(b)) but a last resort, used when the ball is too close to your glass to play any other way. Hit it high on the glass with an open face so it comes back as a high, deep lob."),
    ("Can the ball hit the back glass and the side glass in padel?", "Yes. After one bounce on your side the ball may touch the back glass, side glass and fence as many times as it likes; you just have to hit it before it bounces a second time (FIP rule 12.3)."),
    ("Is it out if the ball hits the back glass without bouncing?", "Yes. If the other pair's shot hits your back glass before it bounces on your ground, it is out and you win the point (FIP rule 13.1(g)). Let it go."),
    ("Why does the ball come out so far off the back glass?", "Because it was hit fast and flat, often with topspin. A fast ball keeps a lot of its speed after the glass and comes a long way back towards the net, so stand further back and let it come to you."),
    *bg_faq_side,
    *bg_faq_data,
    ("Is playing off the back glass hard for tennis players?", "It is the skill most tennis players find hardest at first, because in tennis you never wait for a ball to come back to you. Start with the throw-and-catch and extra-bounce drills, and use the glass as often as you can."),
]
page("padel-back-glass.html", "Padel Back Glass: How to Play Off the Back Wall (Drills)",
     "How to play off the back glass (back wall) in padel: where to stand, a rebound viewer, which shot at which height, the contrapared, drills and the FIP rules.",
     bg, bg_faq, "Back glass")

DEMAND_PAGES += ["padel-volley.html", "padel-return-of-serve.html", "padel-back-glass.html"]

exec((ROOT / "demand7.py").read_text())
