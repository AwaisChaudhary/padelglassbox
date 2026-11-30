# ---------------- GROWTH RUN (30 Nov 2026): /pickleball category hub ----------------
# Executed from demand30.py. Facts reused from our own pickleball pages (rules, court, score, serve, paddles),
# each already sourced there (USA Pickleball 2026 rulebook, 2026 paddle roundups).
# Demand: Google autocomplete 'pickleball ' (30 Nov, US): courts near me, paddles, court, rules, near me, shoes, court dimensions.
_pb_links = [
    ("pickleball-rules.html", "Pickleball rules", "Serve, two-bounce rule, the kitchen and scoring in plain English, with a quick quiz."),
    ("pickleball-serve-rules.html", "Serve rules 2026", "Volley serve vs drop serve and a checker for &ldquo;was that serve legal?&rdquo;"),
    ("pickleball-score.html", "Score keeper", "Tap who won the rally; it calls 0-0-2, server number and side-outs for you."),
    ("pickleball-court-dimensions.html", "Court dimensions", "20 x 44 ft, the 7 ft kitchen, net height and the space to leave around it."),
    ("best-pickleball-paddles.html", "Best paddles 2026", "Only the models 2+ big roundups agree on, plus a paddle spec finder."),
    ("best-pickleball-shoes.html", "Best shoes 2026", "Court shoes, not runners: the 5 pairs reviews agree on, plus a shoe finder."),
    ("dupr-rating.html", "DUPR rating", "How to get a DUPR rating and what the numbers mean."),
    ("padel-vs-tennis-vs-pickleball.html", "Padel vs tennis vs pickleball", "Court, ball, scoring and which is easiest to start."),
    ("court-sizes-compared.html", "Court sizes compared", "Pickleball next to padel, tennis and badminton courts."),
]
_pb_cards = "".join(f'<a class="card" href="{href(f)}"><h3>{e(n)}</h3><p>{d}</p></a>' for f, n, d in _pb_links)
pb = f'''<header class="hero"><div class="wrap"><h1>Pickleball: rules, court size, scoring and paddles in one place.</h1>
<p class="lead">Everything you need for your first games and your first paddle: the rules, a free score keeper, the court measurements and the paddles 2026 reviews agree on.</p>
{quick("Pickleball is played on a 20 x 44 ft court with a 7 ft non-volley zone (the kitchen) on each side of a 34 in net. Serve underhand and diagonally, let the serve and the return bounce once each (the two-bounce rule), and never volley from inside the kitchen. Games usually go to 11, win by 2. To start you need a paddle, a few outdoor or indoor balls and court shoes.", "2026-11-30")}
</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="sh"><h2>Pickleball guides and tools</h2><p class="muted">Pick what you need today.</p></div>
<div class="grid">{_pb_cards}</div></div></section>
<section><div class="wrap narrow prose">
<h2>Your first game in five steps</h2>
<ol>
<li><strong>Find a court.</strong> Many tennis courts have pickleball lines painted in; a full court is 20 x 44 ft (<a href="{href("pickleball-court-dimensions.html")}">all measurements</a>).</li>
<li><strong>Get a paddle and balls.</strong> A mid-weight paddle is the safe first pick; you don't need a $250 model to start (<a href="{href("best-pickleball-paddles.html")}">which specs suit you</a>).</li>
<li><strong>Learn the serve.</strong> Underhand, diagonal, both feet behind the baseline, and it must clear the kitchen (<a href="{href("pickleball-serve-rules.html")}">serve rules</a>).</li>
<li><strong>Remember the two bounces.</strong> The serve bounces, the return bounces, then anyone can volley, just not from inside the kitchen (<a href="{href("pickleball-rules.html")}">rules</a>).</li>
<li><strong>Call the score.</strong> In doubles you call three numbers and start at 0-0-2; let the <a href="{href("pickleball-score.html")}">score keeper</a> do it for you.</li>
</ol>
<h2>Coming from padel or tennis?</h2>
<p>The court is much smaller than tennis and has no walls like padel, the serve is underhand, and the kitchen rule changes how you play the net. Our <a href="{href("padel-vs-tennis-vs-pickleball.html")}">padel vs tennis vs pickleball</a> guide puts the three side by side.</p>
</div></section>
{AD.format("pb-mid")}
'''
pb_faq = [
    ("What do you need to play pickleball?", "A paddle, a ball (outdoor balls have smaller holes and are harder than indoor balls), court shoes with good lateral support, and a court: a 20 x 44 ft pickleball court or a tennis court with pickleball lines."),
    ("How big is a pickleball court?", "20 ft wide and 44 ft long (6.10 x 13.41 m) for singles and doubles, with a 7 ft non-volley zone on each side of the net. The net is 36 in high at the sidelines and 34 in in the middle."),
    ("What is the kitchen in pickleball?", "The non-volley zone: the 7 ft area on each side of the net. You can stand in it, but you can't hit the ball out of the air (volley) while touching it."),
    ("How do you score in pickleball?", "In traditional doubles scoring only the serving side scores, you call three numbers (your score, their score, server 1 or 2), the game starts at 0-0-2 and goes to 11, win by 2."),
]
page("pickleball.html", "Pickleball Guide: Rules, Court Size, Scoring and Paddles",
     "Pickleball in one place: the rules in plain English, court dimensions, a free score keeper, serve rules and the best pickleball paddles of 2026.",
     pb, pb_faq, "Pickleball")
DEMAND_PAGES += ["pickleball.html"]
exec((ROOT / "demand32.py").read_text())
