# ---------------- DEMAND RUN 26 (29 Nov 2026): best padel rackets 2026 shortlist, padel vs pickleball which is easier, is padel hard to learn ----------------
# Executed from demand24.py (shares page(), quick(), href(), e(), AD, go(), AFF_ATTR, AFF_NOTE, _bq2, _cards).

# ---------- 1. BEST PADEL RACKETS 2026 (shortlist builder) ----------
# Evidence: Google autocomplete 'best padel' #3 'best padel rackets 2026', #6 'beginner to intermediate', #8 'intermediate' (DEMAND.md P10, 29 Nov 2026).
# Search 29 Nov 2026 'best padel rackets 2026 tested review' returned 10+ roundups (Padel Market, padel.how, padelracketreviews, padelradar,
# Guardian via inkl, Central Sports, Tienda Padel Point, Stockpadel). Only models picked by 2 or more of these are listed.
BR = [
    # id, name, level(s), style, shape, weight, price_low_eur, price_text, why, sources
    ("kuikma", "Kuikma PR range (Decathlon)", ["beg"], "ctrl", "Round", "about 320 to 350 g", 50, "about £50 / €50 to €90",
     "Cheap, soft and forgiving. The entry models are round with a low balance, so they are easy to control while you learn.", "Guardian (Tim Danton); padel.how 2026 awards"),
    ("origin", "Babolat Counter Origin", ["beg"], "ctrl", "Round", "355 g", 70, "about £68 to £75",
     "A round, head-light all-rounder. Picked as best overall value by the Guardian and as a beginner value pick by padelracketreviews.", "Guardian; padelracketreviews"),
    ("raptor", "StarVie Raptor+ 2026", ["imp", "adv"], "all", "Teardrop", "350 to 370 g", 159, "about €159",
     "Called the most forgiving of the pro-level rackets: a medium balance teardrop for players moving up from a first racket.", "padelradar (Nov 2026); padel.how lists StarVie for control and beginners"),
    ("ctrl", "Adidas Metalbone CTRL (2026)", ["imp", "adv"], "ctrl", "Round", "345 to 360 g (extra weights optional)", 160, "about €160 and up",
     "The control version of the Metalbone: round and easy to place. padel.how named the CTRL 3.5 its best overall racket of 2026.", "padel.how; padelracketreviews"),
    ("siux", "Siux Electra Pro 2026", ["imp", "adv"], "all", "Teardrop", "355 to 375 g", 128, "about €130 to €160",
     "A teardrop all-court racket that mixes power and control at a lower price than most top models.", "padelradar; padelracketreviews (also padel.how for the Electra Stupa Pro)"),
    ("coello", "Head Coello Motion / Coello Pro", ["imp", "adv"], "power", "Diamond", "not stated by the reviews", 152, "about €150 and up",
     "A diamond shape for attacking players. The Motion is the easier, cheaper version; the Pro is for advanced hitters.", "padelracketreviews; Padel Market (shop)"),
    ("nox", "Nox AT10 Luxury Genius 18K Alum 2026", ["adv", "imp"], "all", "Teardrop", "360 to 375 g", 180, "about €180 to €230",
     "The most-picked racket in our check: best overall on padelradar and best attack for most players on padel.how. A teardrop that suits all-court players.", "padelradar; padel.how; padelracketreviews; Padel Market (shop) lists the AT10 range"),
    ("bela", "Wilson Bela V3 / Bela Pro V3", ["adv"], "power", "Teardrop", "about 365 to 370 g", 170, "about £170 to £200 / €215",
     "A power teardrop with a fairly high balance. Picked for power by the Guardian and listed for intermediate power by padelracketreviews.", "Guardian; padelracketreviews"),
    ("vertex", "Bullpadel Vertex 05 2026", ["adv"], "power", "Diamond", "365 to 375 g", 174, "about €175 to €200",
     "A diamond with a high balance for players who finish points at the net. padelradar called it the best mix of power and control.", "padelradar; padelracketreviews; padel.how (women's version)"),
    ("hrd", "Adidas Metalbone HRD+ 2026", ["adv"], "power", "Diamond", "345 to 360 g", 257, "about €250 and up",
     "Very stiff and head-heavy: the most powerful racket in padelradar's list. Only for strong, regular players.", "padelradar; padel.how; Padel Market (shop)"),
    ("oxdog", "Oxdog Hyper Pro+ 2.0", ["adv"], "power", "Teardrop", "not stated by the reviews", 258, "about €258",
     "A high-scoring advanced teardrop for power. Scored 98/100 on padelracketreviews and listed as a control alternative on padel.how.", "padelracketreviews; padel.how"),
]
br_lvl = [("beg", "Beginner (first racket)"), ("imp", "Beginner to intermediate"), ("adv", "Intermediate to advanced")]
br_sty = [("ctrl", "Control"), ("all", "All-round"), ("power", "Power")]
br_bud = [("100", "Under €100 / £90"), ("200", "Up to €200 / £175"), ("any", "Any budget")]
_lvn = {"beg": "Beginner", "imp": "Beginner to intermediate", "adv": "Intermediate to advanced"}
_stn = {"ctrl": "Control", "all": "All-round", "power": "Power"}
br_rows = "".join(f"<tr><td>{e(n)}</td><td>{', '.join(_lvn[x] for x in lv)}</td><td>{_stn[st]}</td><td>{sh}</td><td>{e(w)}</td><td>{e(pt)}</td></tr>" for _, n, lv, st, sh, w, _p, pt, _y, _s in BR)
br_js = json.dumps([{"id": i, "n": n, "lv": lv, "st": st, "sh": sh, "w": w, "p": p, "pt": pt, "why": y, "src": s} for i, n, lv, st, sh, w, p, pt, y, s in BR])
br = f'''<header class="hero"><div class="wrap"><h1>Best padel rackets 2026: shortlist builder by level and budget</h1>
<p class="lead">We checked the big 2026 racket roundups and kept only the rackets that at least two of them recommend. Pick your level, how you like to play and your budget, and the shortlist builder gives you three to try, with the shape, weight and a price guide.</p>
{quick("The rackets picked most often in 2026 roundups are the <strong>Nox AT10 Luxury Genius 18K Alum 2026</strong> (teardrop, all-court), the <strong>Bullpadel Vertex 05 2026</strong> (diamond, power), the <strong>Adidas Metalbone</strong> range (CTRL round for control, HRD+ diamond for power) and the <strong>Siux Electra Pro 2026</strong> (teardrop, good value). For beginners, reviewers agree on cheap round rackets such as the <strong>Babolat Counter Origin</strong> (about £70) and the <strong>Kuikma PR</strong> range (about £50). Beginner to intermediate players do best with a forgiving teardrop or round racket of about 350 to 370 g, such as the StarVie Raptor+ or Metalbone CTRL.", "2026-11-29")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="br">
<div>
{_bq2("br", "lv", "What is your level?", br_lvl, "imp")}
{_bq2("br", "st", "How do you like to play?", br_sty, "all")}
{_bq2("br", "bud", "What is your budget?", br_bud, "200")}
</div>
<aside class="result" id="br-out" aria-live="polite"><h2>Your shortlist</h2><p>Pick your level, style and budget.</p></aside>
</div>
<p class="muted" style="margin-top:12px">Prices are rough guides seen in the reviews and shops in 2026. They change often, so check before you buy. Your answers stay on this device.</p>
</div></section>
<script>window.BR={br_js};</script>
{AD.format("br-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which padel rackets do the 2026 reviews agree on?</h2><p class="muted">Each racket below is recommended by two or more of the roundups we checked.</p></div>
<div class="tbl"><table><thead><tr><th>Racket</th><th>Level</th><th>Style</th><th>Shape</th><th>Weight</th><th>Price guide</th></tr></thead><tbody>{br_rows}</tbody></table></div>
<p class="muted" style="margin-top:12px">We have not tested these rackets ourselves. We list a racket only when at least two independent roundups pick it, and we say which ones in the sources below. Not sure about shapes? See <a href="{href("padel-racket-shapes.html")}">round vs teardrop vs diamond</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What is the best padel racket for beginner to intermediate players?</h2></div><div class="grid">{_cards([
    ("Keep it forgiving", "Moving up from a first racket, most players do best with a round or teardrop shape, a medium or low balance and a weight of about 350 to 370 g. A big sweet spot matters more than power."),
    ("Good 2026 picks", "StarVie Raptor+ 2026 (called the most forgiving pro-level racket), Adidas Metalbone CTRL (round, control) and Siux Electra Pro 2026 (teardrop, good value)."),
    ("Not yet: a hard diamond", "Stiff, head-heavy diamond rackets like the Metalbone HRD+ give the most power but punish off-centre hits and load the elbow. Wait until you hit cleanly and play often."),
    ("Check before you buy", "Run your choice through the <a href='" + href("intermediate-padel-racket.html") + "'>intermediate upgrade check</a> and the <a href='" + href("racket-balance.html") + "'>weight and balance guide</a>."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What is the best padel racket for beginners in 2026?</h2></div>
<div class="card"><p>Reviewers agree that a first racket should be cheap, round, light to medium weight and soft. Two names come up on more than one list: the <strong>Babolat Counter Origin</strong> (round, 355 g, about £70) and Decathlon's <strong>Kuikma PR</strong> range (round, about 320 to 350 g, about £50). Many clubs rent rackets, so you can try a few before you buy. Check any racket with the <a href="{href("best-padel-racket-for-beginners.html")}">beginner racket checker</a>, or see more <a href="{href("cheap-padel-rackets.html")}">cheap padel rackets</a>.</p></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you choose between control, all-round and power?</h2></div>
<div class="tbl"><table><thead><tr><th>Style</th><th>Usual shape</th><th>Balance</th><th>Suits</th></tr></thead><tbody>
<tr><td>Control</td><td>Round</td><td>Low (head-light)</td><td>Beginners, defenders, right-side (drive) players, sore elbows</td></tr>
<tr><td>All-round</td><td>Teardrop</td><td>Medium</td><td>Most improving players, either side</td></tr>
<tr><td>Power</td><td>Diamond</td><td>High (head-heavy)</td><td>Strong, regular players who finish at the net, often on the left</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Not sure which you are? Take the <a href="{href("control-vs-power-padel-racket.html")}">control vs power test</a> or the full <a href="{href("racket-finder.html")}">racket finder</a>. Already have two in mind? <a href="{href("compare-padel-rackets.html")}">Compare two rackets</a>.</p></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Shop 2026 rackets by shape</h3><p>Use your shortlist, then filter the shop by shape and compare the weight and balance in the product details.</p><ul class="aff-links"><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-teardrop-rackets")}" {AFF_ATTR}>Teardrop rackets</a></li><li><a href="{go("padel-diamond-rackets")}" {AFF_ATTR}>Diamond rackets</a></li><li><a href="{go("padel-rackets")}" {AFF_ATTR}>All rackets</a></li><li><a href="{go("padel-black-friday-rackets")}" {AFF_ATTR}>Racket deals</a></li></ul>{AFF_NOTE}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Women's rackets</h3><p>Lighter weights and the women's 2026 ranges: <a href="{href("padel-racket-for-women.html")}">padel racket for women</a>.</p></div>
<div class="card"><h3>From tennis?</h3><p>Shape and weight for tennis players: <a href="{href("padel-racket-for-tennis-players.html")}">padel racket for tennis players</a>.</p></div>
<div class="card"><h3>Make it last</h3><p>How long a racket lasts and when to replace it: <a href="{href("how-long-does-a-padel-racket-last.html")}">racket lifespan checker</a>.</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 29 Nov 2026: padelradar "The 9 best padel rackets of 2026 compared" (updated Nov 2026: Nox AT10 Luxury Genius 18K Alum, Bullpadel Vertex 05, Adidas Metalbone HRD+, Siux Electra Pro, StarVie Raptor+, weights and street prices); padel.how "Best padel rackets of 2026: end-of-season awards" (2 Sep 2026: Metalbone CTRL 3.5, Nox AT10 18K, Kuikma beginner range, StarVie, Siux, Oxdog); padelracketreviews.com "Best padel rackets 2026" (scores by level and price: Counter Origin, Metalbone Ctrl, Head Coello Motion, Wilson Bela Pro V3, Vertex 05, Siux Electra Pro, Oxdog Hyper Pro+ 2.0); The Guardian, Tim Danton "The best padel rackets in the UK" (Babolat Counter Origin, Kuikma PR, Wilson Bela V3, weights and UK prices); Padel Market "Best padel rackets 2026" (14 Apr 2026, a shop and our affiliate partner). We list a model only if two or more of these pick it. Written in our own words.</p></div></section>'''
br_faq = [
    ("What is the best padel racket in 2026?", "There is no single best racket: it depends on your level and style. The racket picked most often in the 2026 roundups we checked is the Nox AT10 Luxury Genius 18K Alum 2026, a teardrop for all-court players. For power, reviewers pick the Bullpadel Vertex 05 and Adidas Metalbone HRD+; for control, the Adidas Metalbone CTRL."),
    ("What is the best padel racket for beginner to intermediate players?", "A forgiving round or teardrop racket of about 350 to 370 g with a medium or low balance. 2026 picks include the StarVie Raptor+, the Adidas Metalbone CTRL and the Siux Electra Pro."),
    ("What is the best padel racket for beginners?", "A cheap, round, soft racket. The Babolat Counter Origin (about £70) and Decathlon's Kuikma PR range (about £50) are both recommended by more than one review."),
    ("What is the best padel racket for intermediate players?", "Most intermediate players do well with a teardrop of about 355 to 370 g. The Nox AT10 Luxury Genius 18K Alum 2026 and the Siux Electra Pro 2026 are picked by several 2026 reviews."),
    ("What is the most powerful padel racket in 2026?", "In the reviews we checked, the Adidas Metalbone HRD+ 2026 is called the most powerful: a stiff, head-heavy diamond. It suits strong, regular players, not beginners."),
    ("How much should I spend on a padel racket?", "Beginners can start at about £50 to £80. A good upgrade costs about €130 to €200. Top 2026 models cost about €200 to €260 on sale and more at full price."),
    ("Are these rackets tested by Padel Glass Box?", "No. We have not tested them. We list only rackets that two or more independent 2026 roundups recommend, and we name those sources on the page."),
]
page("best-padel-rackets-2026.html", "Best Padel Rackets 2026: Shortlist by Level and Budget",
     "Best padel rackets 2026: free shortlist builder by level, style and budget, using only rackets two or more 2026 reviews agree on, with shape, weight and price.",
     br, br_faq, "Best padel rackets 2026")
DEMAND_PAGES += ["best-padel-rackets-2026.html"]
exec((ROOT / "demand26.py").read_text())
