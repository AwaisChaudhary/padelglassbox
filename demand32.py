# ---------------- DEMAND RUN 36 (30 Nov 2026): best pickleball shoes 2026 (PB1) ----------------
# Executed from demand31.py (shares page(), quick(), href(), e(), AD, _bq2, _cards).
# Demand: Google autocomplete 'pickleball ' #5/#7 = shoes (radar 30 Nov); 'best pickleball shoes 2026' returns
# 15+ 2026 roundups (Pickleball Central, Pickleheads, The Kitchen, Dink, My Pickleball Connect, Spinwave, Playo ...).
# Models listed = named by 2+ of 5 roundups read 30 Nov 2026:
#   Pickleball Central 'Best pickleball shoes of 2026' (18 Oct 2026), Pickleheads 'Best pickleball shoes (2026)' (16 Oct 2026),
#   The Kitchen 'The best shoes for pickleball players' (updated 26 Nov 2026), My Pickleball Connect 'Best pickleball shoes (2026)'
#   (27 Apr 2026), Spinwave 'Best pickleball shoes 2026' (6 Jun 2026).
_ps_agree = [
    ("K-Swiss Express Light", "All-round, best overall on 2 lists", "about $115", "Pickleball Central (best overall; 2E wide version = best for wide feet), Pickleheads (best overall)", "all", "w"),
    ("Skechers Viper Court Pro (2.0)", "Cushioning, all-round", "about $115", "Pickleball Central (best cushioning, roomy toe), My Pickleball Connect (seniors, wide feet), Spinwave (best all-around)", "cush", "w"),
    ("Diadem Court Burst", "Comfort", "about $150", "Pickleheads (most comfortable), The Kitchen", "cush", ""),
    ("Selkirk CourtStrike Pro 3.0", "Stability, new for 2026", "about $128", "Pickleball Central (best new release), The Kitchen (lighter and cooler than before); Pickleheads names the 2.0 its best stability shoe", "stab", ""),
    ("JOOLA R4LLy", "Lightweight, premium", "about $180", "Pickleball Central (best premium), Pickleheads (best lightweight, but least support on its list), The Kitchen", "light", ""),
]
_ps_rows = "".join(f'<tr data-pss="{k}" data-psw="{w}"><th scope="row">{e(n)}</th><td>{e(t)}</td><td>{e(p)}</td><td>{e(s)}</td></tr>' for n, t, p, s, k, w in _ps_agree)

ps = f'''<header class="hero"><div class="wrap"><h1>Best pickleball shoes 2026: the pairs reviews agree on, plus a shoe finder.</h1>
<p class="lead">Five 2026 shoe roundups name more than 25 different "best" shoes. We list only the five models at least two of them agree on, and a quick finder tells you which sole, support and fit to look for, and when your pair will need replacing.</p>
{quick("The pickleball shoes most 2026 roundups agree on are the K-Swiss Express Light (best overall on two lists, also sold in a 2E wide fit), the Skechers Viper Court Pro for cushioning, the Diadem Court Burst for comfort, the Selkirk CourtStrike Pro 3.0 for stability and the JOOLA R4LLy as a light premium pick, at about $115 to $180. Wear court shoes, not running shoes: you need side-to-side support and a flat, grippy outsole.", "2026-11-30")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="sh"><h2>Which pickleball shoes suit you?</h2><p class="muted">Six questions. You get the shoe type to look for, how long a pair should last you, and the agreed 2026 models that match.</p></div>
<div class="quiz"><div class="card">
{_bq2("ps", "surf", "Where do you play most?", [("out", "Outdoor hard courts"), ("in", "Indoor gym or wood floor"), ("both", "Both")], "out")}
{_bq2("ps", "freq", "How often do you play?", [("lo", "Once a week or less"), ("mid", "2 to 3 times a week"), ("hi", "4+ times a week")], "mid")}
{_bq2("ps", "pri", "What matters most to you?", [("all", "A safe all-rounder"), ("cush", "Comfort and cushioning"), ("stab", "Stability, ankle support"), ("light", "Light and quick")], "all")}
{_bq2("ps", "wid", "Your feet", [("n", "Narrow"), ("m", "Normal width"), ("w", "Wide")], "m")}
{_bq2("ps", "jt", "Any knee, ankle, hip or foot pain?", [("no", "No"), ("yes", "Yes, sometimes")], "no")}
{_bq2("ps", "bud", "Budget", [("lo", "Under $100"), ("md", "$100 to $150"), ("hi", "$150+")], "md")}
</div>
<aside class="result" id="ps-out" aria-live="polite"><span class="pill b">Your shoe match</span><h2 id="ps-h" style="margin-top:10px">All-round outdoor court shoe</h2><p id="ps-p"></p><dl class="spec" id="ps-spec"></dl><p id="ps-m" class="wr-src"></p><p id="ps-t" class="wr-src"></p>
<div class="btns" style="margin-top:10px"><button class="btn lime sm" type="button" id="ps-copy">Copy result</button></div></aside>
</div>
<p class="muted" style="margin-top:12px">Advice from the five roundups listed under the table below; where they disagree, we say so. We have not tested these shoes ourselves. Pain that keeps coming back is a reason to see a doctor or physio, not just to buy new shoes.</p></div></section>
{AD.format("ps-mid")}
<section style="padding-top:0" id="agreed"><div class="wrap"><div class="sh"><h2>What are the best pickleball shoes of 2026?</h2><p class="muted">Only models named by at least two of the five roundups we read. Rows that match your finder answers are marked.</p></div>
<div class="tbl"><table><thead><tr><th>Shoe</th><th>Best for</th><th>Price seen</th><th>Named by</th></tr></thead><tbody>{_ps_rows}</tbody></table></div>
<p class="muted" style="margin-top:12px">Roundups read on 30 Nov 2026: Pickleball Central "Best pickleball shoes of 2026" (18 Oct 2026), Pickleheads "Best pickleball shoes (2026)" (16 Oct 2026), The Kitchen "The best shoes for pickleball players" (updated 26 Nov 2026), My Pickleball Connect "Best pickleball shoes (2026)" (27 Apr 2026) and Spinwave "Best pickleball shoes 2026" (6 Jun 2026). Prices are list prices one of them showed; check today's price. Two shoes split the lists: the HEAD Motion Pro is Pickleball Central's stability pick and the Babolat Jet Mach 3 is recommended by My Pickleball Connect, but Pickleheads dropped both from its 2026 list, so we leave them out. Several of these sites sell shoes, which is why we only list models two or more agree on.</p></div></section>
<section style="padding-top:0" id="running-shoes"><div class="wrap"><div class="sh"><h2>Can you wear running shoes for pickleball?</h2></div>
<p>For a first try, yes. For regular play, every roundup we read says no. Running shoes are built to move forward: they have a soft, tall heel and a narrow base, so they can tip over when you stop and push sideways, which is a common way to roll an ankle. Court shoes have a firmer, wider base, side support and a lower heel.</p>
<div class="tbl" style="margin-top:12px"><table><thead><tr><th></th><th>Court shoes (pickleball or tennis)</th><th>Running shoes</th></tr></thead><tbody>
<tr><td>Made for</td><td>Stops, side steps and quick changes of direction</td><td>Running forward</td></tr>
<tr><td>Heel-to-toe drop</td><td>Lower, about 4 to 8 mm</td><td>Higher, about 8 to 12 mm</td></tr>
<tr><td>Side support</td><td>Firm upper and wider base</td><td>Little; soft foam can roll under you</td></tr>
<tr><td>Outsole</td><td>Flat, grippy, often herringbone or multi-direction</td><td>Shaped for straight-line grip, wears fast on hard courts</td></tr>
<tr><td>Good for pickleball?</td><td>Yes</td><td>Only now and then</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Drop figures from My Pickleball Connect (Apr 2026); running-shoe warnings from Pickleball Central, Pickleheads, My Pickleball Connect and Spinwave.</p></div></section>
<section style="padding-top:0" id="vs-tennis-padel"><div class="wrap"><div class="sh"><h2>Pickleball shoes vs tennis shoes vs padel shoes</h2></div>
<div class="tbl"><table><thead><tr><th></th><th>Pickleball shoes</th><th>Tennis shoes</th><th>Padel shoes</th></tr></thead><tbody>
<tr><td>Court</td><td>Hard courts outdoors, gym floors indoors</td><td>Hard, clay or grass courts</td><td>Artificial grass with sand</td></tr>
<tr><td>Sole</td><td>Outdoor: tough rubber, herringbone or multi-direction. Indoor: soft non-marking gum</td><td>Hard-court or clay (herringbone) models</td><td>Herringbone, omni (small studs) or hybrid</td></tr>
<tr><td>Feel</td><td>Often lighter, roomier, more toe protection</td><td>Stiffer, built for long slides and big rallies</td><td>Light and flexible, grip on turf</td></tr>
<tr><td>Swap OK?</td><td>-</td><td>Yes for outdoor pickleball: most outdoor picks are tennis-style court shoes</td><td>Not ideal: padel soles are made for turf, not hard courts</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Pickleball Central and Pickleheads both call pickleball and tennis shoes close cousins; My Pickleball Connect says tennis shoes are fine for outdoor pickleball. Padel soles: Padel Warehouse and Wilson. Play padel too? See <a href="{href("padel-shoes.html")}">which padel shoe sole you need</a>.</p></div></section>
<section style="padding-top:0" id="indoor-outdoor"><div class="wrap"><div class="sh"><h2>Indoor vs outdoor pickleball shoes: do you need two pairs?</h2></div>
<div class="grid">{_cards([
    ("Outdoor", "Acrylic and concrete courts grind soft rubber away. Look for a harder, deeper-tread outsole; some models come with a 6-month outsole warranty."),
    ("Indoor", "Gym and wood floors need a non-marking, tacky gum sole. Keep those shoes for indoors: gum rubber wears fast outside."),
    ("Both", "An all-court shoe works for most rec players. If you play a lot on both, two pairs last longer and keep the indoor pair grippy."),
], pill="Court")}</div>
<p class="muted" style="margin-top:12px">Pickleball Central (Oct 2026) and My Pickleball Connect (Apr 2026). Warranty mentions: Pickleheads (Selkirk CourtStrike Pro 2.0) and My Pickleball Connect (K-Swiss Hypercourt).</p></div></section>
<section style="padding-top:0" id="fit"><div class="wrap"><div class="sh"><h2>How should pickleball shoes fit? Tips for wide feet</h2></div>
<div class="grid">{_cards([
    ("Heel and midfoot", "Snug, so your heel doesn't lift and your foot doesn't slide on stops."),
    ("Toes", "About a thumbnail of room. Your toes should not hit the front when you stop hard."),
    ("Wide feet", "Buy the wide (2E) version instead of a bigger size. The K-Swiss Express Light comes in 2E; the Skechers Viper Court Pro runs roomy in the toe."),
    ("When to try on", "In the afternoon, with the socks you play in. Feet are a little bigger later in the day."),
], pill="Fit")}</div>
<p class="muted" style="margin-top:12px">Fit tips from Pickleball Central and My Pickleball Connect. Brands size differently, so try before a big match.</p></div></section>
<section style="padding-top:0" id="replace"><div class="wrap"><div class="sh"><h2>How long do pickleball shoes last?</h2></div>
<p>Guides give different numbers: Pickleball Central says four to six months of regular play, and My Pickleball Connect says 300 to 500 hours (about 6 to 10 months at three 2-hour sessions a week). Check the shoes, not the calendar. Replace them when:</p>
<ul>
<li>the tread under the ball of your foot is worn smooth,</li>
<li>the midsole looks squashed on the outside edge and the shoe feels less stable,</li>
<li>you start slipping on stops that used to feel safe, or</li>
<li>knees, ankles or hips ache after games when nothing else has changed.</li>
</ul>
<p class="muted">The finder above gives a rough lifespan for how often you play.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">{_cards([
    ("Pick a paddle", f'Weight, core and grip size for your level: the <a href="{href("best-pickleball-paddles.html")}">pickleball paddle finder</a>.'),
    ("Learn the rules", f'Two-bounce rule, the kitchen and scoring: <a href="{href("pickleball-rules.html")}">pickleball rules</a>.'),
    ("Everything pickleball", f'Court size, score keeper and serve rules in the <a href="{href("pickleball.html")}">pickleball guide</a>.'),
], pill="Next")}</div></div></section>'''
ps_faq = [
    ("What are the best pickleball shoes in 2026?", "No shoe wins every list. The models at least two 2026 roundups agree on are the K-Swiss Express Light (best overall on two lists), Skechers Viper Court Pro (cushioning), Diadem Court Burst (comfort), Selkirk CourtStrike Pro 3.0 (stability) and JOOLA R4LLy (light, premium), at about $115 to $180."),
    ("Can I wear running shoes for pickleball?", "For a one-off game, yes. For regular play, no: running shoes have a soft, tall heel and little side support, so they can roll when you stop or move sideways. Court shoes are firmer, flatter and built for side steps."),
    ("Can I wear tennis shoes for pickleball?", "Yes. Tennis court shoes have the side support and flat, grippy sole pickleball needs, and most outdoor pickleball shoes are close cousins of tennis shoes. Pickleball-specific shoes are often a little lighter and roomier."),
    ("What pickleball shoes are best for wide feet?", "Buy a wide (2E) model rather than a bigger size. Roundups point to the K-Swiss Express Light 2E Wide and the roomy-toed Skechers Viper Court Pro."),
    ("Do I need different shoes for indoor and outdoor pickleball?", "Not if you play casually: an all-court shoe works on both. Regular indoor players do better with a non-marking gum sole, which wears out fast outdoors, so heavy players on both surfaces often keep two pairs."),
    ("How often should you replace pickleball shoes?", "Roughly every 4 to 10 months if you play a few times a week; guides give different numbers. Replace them when the tread is worn smooth, the midsole feels flat or you start slipping."),
    ("Can I use pickleball shoes for padel?", "To try padel, yes. For regular padel, a padel shoe with a herringbone or omni sole grips the sandy artificial grass better than a hard-court or gym sole."),
]
page("best-pickleball-shoes.html", "Best Pickleball Shoes 2026: Picks Reviews Agree On",
     "Best pickleball shoes 2026: the 5 models 2+ big roundups agree on, a free shoe finder (indoor vs outdoor, wide feet, cushioning) and when to replace them.",
     ps, ps_faq, "Best pickleball shoes 2026")
DEMAND_PAGES += ["best-pickleball-shoes.html"]
exec((ROOT / "demand33.py").read_text())
