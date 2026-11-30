# ---------------- DEMAND RUN 35 (30 Nov 2026): best pickleball paddles 2026 (P15) ----------------
# Executed from demand29.py (shares page(), quick(), href(), e(), AD, _bq2, _cards).

# Models named by 2+ independent 2026 roundups (DUPR Apr 2026, Pickleball Central Oct 2026,
# pickleball.com May 2026, Pickleheads Nov 2026). Price = list price one roundup showed.
_pp_agree = [
    ("Friday Aura Pro", "Light all-court / control", "about $170 to $190", "DUPR, pickleball.com (best lightweight control), Pickleheads (best all-court)", "ctl"),
    ("Six Zero Ruby (16 mm, or Ruby Pro 14 mm)", "Control and touch", "about $200 to $225", "Pickleball Central (best touch and feel), pickleball.com (best modern control)", "ctl"),
    ("JOOLA Ben Johns Perseus Pro IV 16 mm", "All-court, advanced", "about $250", "DUPR, Pickleball Central (best overall)", "all"),
    ("Six Zero Black Opal", "All-court, advanced", "about $250", "DUPR, pickleball.com (best overall)", "all"),
    ("Gearbox GX2 Hybrid 16 mm", "Power hybrid", "about $280", "DUPR, pickleball.com", "pow"),
    ("CRBN TruFoam Barrage", "Power (foam core)", "about $230 to $280", "pickleball.com (best foam-core power), Pickleheads (best advanced)", "pow"),
    ("Luzz Pro 4 Inferno", "Power (foam core)", "about $230", "DUPR, pickleball.com (fastest rising)", "pow"),
    ("Selkirk Labs Project Boomstik Elongated 16 mm", "Power, elongated", "about $333", "Pickleball Central (best for power), pickleball.com", "pow"),
]
_pp_one = [
    ("Onix Z5 Graphite", "Beginner", "about $90", "Pickleball Central (best for beginners, Oct 2026)"),
    ("Warping Point Neon", "Beginner", "about $90 to $100", "Pickleheads (best beginner, Nov 2026)"),
    ("Vatic Pro Saga Long Handle", "Budget power", "about $100", "pickleball.com (best budget power, May 2026)"),
    ("Vatic Pro V-SOL Tour Evergrit", "Budget", "about $100", "Pickleheads (best budget, Nov 2026)"),
]
_pp_rows = "".join(f'<tr data-pps="{k}"><th scope="row">{e(n)}</th><td>{e(t)}</td><td>{e(p)}</td><td>{e(s)}</td></tr>' for n, t, p, s, k in _pp_agree)
_pp_rows1 = "".join(f'<tr><th scope="row">{e(n)}</th><td>{e(t)}</td><td>{e(p)}</td><td>{e(s)}</td></tr>' for n, t, p, s in _pp_one)

pp = f'''<header class="hero"><div class="wrap"><h1>Best pickleball paddles 2026: the picks reviews agree on, plus a paddle spec finder.</h1>
<p class="lead">Four big 2026 roundups name more than 30 different "best" paddles. We list only the models at least two of them agree on, and a quick finder tells you the weight, core thickness, shape and grip size to look for at your level.</p>
{quick("The pickleball paddles most 2026 roundups agree on are the Friday Aura Pro (named by 3), the JOOLA Ben Johns Perseus Pro IV 16 mm, the Six Zero Black Opal and Ruby, the CRBN TruFoam Barrage, the Luzz Pro 4 Inferno, the Gearbox GX2 Hybrid and the Selkirk Labs Boomstik, at about $170 to $333. Beginners do not need these: a mid-weight (7.3 to 8.0 oz), 16 mm, standard-shape paddle for about $60 to $100 is enough.", "2026-11-30")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="sh"><h2>Which pickleball paddle specs suit you?</h2><p class="muted">Five questions. You get the specs to look for and the agreed 2026 models that match.</p></div>
<div class="quiz"><div class="card">
{_bq2("pp", "lvl", "How long have you played?", [("new", "New or under 3 months"), ("mid", "Regular, a few months+"), ("adv", "Competitive, 4.0+ DUPR")], "new")}
{_bq2("pp", "sty", "How do you like to win points?", [("ctl", "Soft game, dinks, resets"), ("all", "A bit of everything"), ("pow", "Drives and put-aways")], "all")}
{_bq2("pp", "arm", "Any elbow, wrist or shoulder pain?", [("no", "No"), ("yes", "Yes, sometimes")], "no")}
{_bq2("pp", "hand", "Hand measure: palm crease to ring-finger tip", [("s", "Under 4.25 in (10.8 cm)"), ("m", "About 4.25 in"), ("l", "4.5 in (11.4 cm) or more")], "m")}
{_bq2("pp", "bud", "Budget", [("lo", "Under $100"), ("md", "$100 to $200"), ("hi", "$200+")], "md")}
</div>
<aside class="result" id="pp-out" aria-live="polite"><span class="pill b">Your paddle specs</span><h2 id="pp-h" style="margin-top:10px">Mid-weight all-court paddle</h2><p id="pp-p"></p><dl class="spec" id="pp-spec"></dl><p id="pp-m" class="wr-src"></p><p id="pp-t" class="wr-src"></p>
<div class="btns" style="margin-top:10px"><button class="btn lime sm" type="button" id="pp-copy">Copy result</button></div></aside>
</div>
<p class="muted" style="margin-top:12px">Spec bands come from the pickleball.com paddle buying guide (updated 19 Nov 2026). Shops draw the weight lines a little differently, so treat them as rough ranges. We have not tested these paddles ourselves.</p></div></section>
{AD.format("pp-mid")}
<section style="padding-top:0" id="agreed"><div class="wrap"><div class="sh"><h2>What are the best pickleball paddles of 2026?</h2><p class="muted">Only models named by at least two of the four roundups we read. Rows that match your finder answers are marked.</p></div>
<div class="tbl"><table><thead><tr><th>Paddle</th><th>Type</th><th>Price seen</th><th>Named by</th></tr></thead><tbody>{_pp_rows}</tbody></table></div>
<p class="muted" style="margin-top:12px">Roundups read on 30 Nov 2026: DUPR "Top 10 pickleball paddles in 2026" (26 Apr 2026), Pickleball Central "Best pickleball paddles of 2026" (Oct 2026), pickleball.com "Best pickleball paddles 2026" (19 May 2026) and Pickleheads "Best pickleball paddles" (updated 9 Nov 2026). Prices are list prices one of them showed, so check today's price. Several of these sites sell paddles or earn from links, which is why we only list models two or more agree on.</p></div></section>
<section style="padding-top:0" id="beginner"><div class="wrap"><div class="sh"><h2>What is the best pickleball paddle for beginners?</h2></div>
<p>The roundups do not agree on one beginner paddle: each names a different one. What they do agree on is the type. A beginner paddle is mid-weight, has a thick (16 mm) polymer honeycomb core for control, a fibreglass or graphite face, a standard (wide) shape for a big sweet spot, and costs about $60 to $100.</p>
<div class="tbl" style="margin-top:12px"><table><thead><tr><th>Paddle</th><th>Pick</th><th>Price seen</th><th>Named by (one roundup only)</th></tr></thead><tbody>{_pp_rows1}</tbody></table></div>
<p class="muted" style="margin-top:12px">Single-roundup picks, listed so you can compare. Any USA Pickleball approved paddle with the specs above will do the job while you learn.</p></div></section>
<section style="padding-top:0" id="specs"><div class="wrap"><div class="sh"><h2>How do you choose a pickleball paddle? Weight, core, face and shape</h2></div>
<div class="tbl"><table><thead><tr><th>Spec</th><th>Options</th><th>What it changes</th></tr></thead><tbody>
<tr><td>Weight</td><td>Light: under 7.3 oz (207 g)<br>Mid: 7.3 to 8.0 oz (207 to 227 g)<br>Heavy: over 8.0 oz (227 g)</td><td>Light is quick at the kitchen line; heavy hits harder with less effort but tires the arm. Mid-weight suits most players.</td></tr>
<tr><td>Core thickness</td><td>Most paddles 13 to 16 mm</td><td>16 mm and thicker: softer, more control. 14 mm and thinner: crisper, more power.</td></tr>
<tr><td>Core type</td><td>Polymer honeycomb, Nomex, aluminium, foam</td><td>Polymer is the common all-round core. Foam cores are newer and many 2026 power paddles use them.</td></tr>
<tr><td>Face</td><td>Fibreglass, graphite, carbon fibre (raw carbon)</td><td>Fibreglass: more power from flex, cheaper. Graphite: light, good touch. Carbon: control and spin, usually pricier.</td></tr>
<tr><td>Shape</td><td>Standard (wide): about 8 in wide, 15.5 to 16 in long<br>Hybrid: in between<br>Elongated: about 7.5 to 7.75 in wide, 16.5 to 17 in long</td><td>Standard: biggest sweet spot. Elongated: more reach and power, smaller sweet spot. Hybrid: a mix.</td></tr>
<tr><td>Grip size</td><td>Small 4 to 4.125 in, medium 4.25 in, large 4.5 in (circumference)</td><td>Between sizes, take the smaller grip and build it up with an overgrip.</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Source: pickleball.com "Pickleball paddle buying guide" (updated 19 Nov 2026). Grams are our conversion. Measure your hand from the middle crease of your palm to the tip of your ring finger, with fingers straight.</p></div></section>
<section style="padding-top:0" id="rules"><div class="wrap"><div class="sh"><h2>What are the pickleball paddle rules? Does it need to be USA Pickleball approved?</h2></div>
<div class="grid">{_cards([
    ("Size limit", "Length plus width must be 24 in or less, and length 17 in or less. There is no limit on thickness or weight."),
    ("Approved list", "For sanctioned USA Pickleball events, your exact paddle model must be on the USA Pickleball approved list. Most paddles show an approval mark."),
    ("Rec play", "In social games there is no approval rule, but buying an approved paddle keeps your options open if you start playing events."),
    ("Spin test", "pickleball.com reports that since 1 Oct 2026 approval also includes a spin-rate test of the face. Very rough faces can fail."),
], pill="Rule")}</div>
<p class="muted" style="margin-top:12px">Size and approval rules as summarised by the pickleball.com buying guide (Nov 2026). Learn the rest of the game with our <a href="{href("pickleball-rules.html")}">pickleball rules</a>, <a href="{href("pickleball-serve-rules.html")}">serve rules</a> and <a href="{href("pickleball-court-dimensions.html")}">court dimensions</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How much should you spend on a pickleball paddle?</h2></div>
<div class="tbl"><table><thead><tr><th>Budget</th><th>What you get</th><th>Who it suits</th></tr></thead><tbody>
<tr><td>Under $50</td><td>Wood or basic composite paddles</td><td>Trying the game, spare paddles for guests</td></tr>
<tr><td>$60 to $100</td><td>Fibreglass or graphite face, 16 mm polymer core, approved models</td><td>Beginners and casual weekly players</td></tr>
<tr><td>$100 to $200</td><td>Carbon faces, more shapes and weights</td><td>Regular players who know their style</td></tr>
<tr><td>$200 to $333</td><td>Latest carbon and foam-core paddles</td><td>Competitive players chasing extra spin or power</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Price bands from the prices the four 2026 roundups listed. A new player gains more from a lesson and court time than from a $250 paddle.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">{_cards([
    ("Keep score", f'Track a game with the <a href="{href("pickleball-score.html")}">pickleball score keeper</a>: it calls the three-number score for you.'),
    ("Get a rating", f'Ready to play events? See <a href="{href("dupr-rating.html")}">how to get a DUPR rating</a>.'),
    ("Try padel too", f'Same friends, glass walls: <a href="{href("padel-vs-tennis-vs-pickleball.html")}">padel vs tennis vs pickleball</a>, and the padel <a href="{href("racket-finder.html")}">racket finder</a>.'),
], pill="Next")}</div></div></section>'''
pp_faq = [
    ("What is the best pickleball paddle in 2026?", "No single paddle wins every list. The models at least two 2026 roundups agree on are the Friday Aura Pro, JOOLA Ben Johns Perseus Pro IV 16 mm, Six Zero Black Opal and Ruby, CRBN TruFoam Barrage, Luzz Pro 4 Inferno, Gearbox GX2 Hybrid and Selkirk Labs Boomstik. Pick by style: Ruby or Aura Pro for control, Perseus or Black Opal for all-court, the foam-core ones for power."),
    ("What is the best pickleball paddle for beginners?", "A mid-weight (7.3 to 8.0 oz), 16 mm polymer core, fibreglass or graphite face, standard-shape paddle for about $60 to $100. Roundups name different beginner models, such as the Onix Z5 Graphite or Warping Point Neon."),
    ("Is a 14 mm or 16 mm pickleball paddle better?", "16 mm gives a softer feel and more control, which suits beginners and soft-game players. 14 mm and thinner feels crisper and adds power, which suits players who drive the ball."),
    ("What weight pickleball paddle should I get?", "Most players do best with a mid-weight paddle of 7.3 to 8.0 oz (about 207 to 227 g). Go lighter for quick hands at the kitchen, heavier for more power if your arm is strong and pain-free."),
    ("What size grip do I need for a pickleball paddle?", "Measure from the middle crease of your palm to the tip of your ring finger. About 4 to 4.125 in is a small grip, 4.25 in medium and 4.5 in large. Between sizes, take the smaller one and add an overgrip."),
    ("Does a pickleball paddle have to be USA Pickleball approved?", "Only for sanctioned events, where the model must be on the USA Pickleball approved list. Length plus width must be 24 in or less and length 17 in or less. Social games have no approval rule."),
    ("Can you use a padel racket for pickleball?", "No. A padel racket is a perforated foam racket of about 340 to 375 g, far heavier than a 7 to 8 oz pickleball paddle, and it is not an approved paddle. The balls differ too: see our padel vs pickleball ball comparison."),
]
page("best-pickleball-paddles.html", "Best Pickleball Paddles 2026: Picks Reviews Agree On",
     "Best pickleball paddles 2026: only the models 2+ big roundups agree on, a free spec finder (weight, 14 vs 16 mm core, shape, grip size) and beginner picks.",
     pp, pp_faq, "Best pickleball paddles 2026")
DEMAND_PAGES += ["best-pickleball-paddles.html"]
exec((ROOT / "demand31.py").read_text())
