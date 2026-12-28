# ---------------- DEMAND RUN 45 (5 Dec 2026): padel court revenue and payback calculator ----------------
# Executed from demand38.py (shares page(), quick(), href(), e(), AD, go(), AFF_ATTR, AFF_NOTE).
# Evidence: search 5 Dec 2026 'how to start a padel club business plan' (bookandgo.app guide in EN/DE/ES, CourtReserve,
# financialmodelslab x4, padel1969 'start with the numbers', qonto + propulsebyca FR, dojobusiness, Padel Australia clubs page,
# ISCTE master thesis) and 'how much does a padel court make per year revenue occupancy profitable' (dojobusiness x12 articles
# incl. revenue tool, break-even, profit margin; financialmodelslab owner income; visu.network court revenue calculator;
# Reform Sports 'is padel court management profitable'). We only had /padel-court-cost (build cost), nothing on income or payback.
# Facts: LTA 'Developing Padel Facilities on Education Sites' guide (June 2022 data), LTA 2025 construction guidance (already on
# /padel-court-cost), Savills 'The UK padel market' (12 Mar 2026), Reform Sports (26 Jun 2026, a court builder: claims flagged).
# 28 Dec 2026 striking distance 1st pass: worked example, price needed, covered vs outdoor, how we check.
# _rv_model mirrors model() in assets/app.js (court revenue calculator); the worked numbers below come from it.
import math
_RV_DEF = dict(n=2, h=14, d=360, occ=50, pp=36, op=24, ps=50, ex=300, b=71000, cv=0, lt=1, ls=40, sf=1500, fe=5, st=2000, rn=0, ot=500, yr=5)
def _rv_model(v, occ=None):
    occ = v["occ"] if occ is None else occ
    n = v["n"]; sold = n * v["h"] * v["d"] * occ / 100; ps = v["ps"] / 100
    avg = v["pp"] * ps + v["op"] * (1 - ps)
    court = sold * avg; extra = v["ex"] * 12 * n; inc = court + extra
    fixed = sold * v["ls"] / 100 * v["lt"] + v["sf"] * n + (v["st"] + v["rn"] + v["ot"]) * 12
    run = fixed + inc * v["fe"] / 100
    build = (v["b"] + v["cv"]) * n; prof = inc - run
    return dict(sold=sold, avg=avg, court=court, extra=extra, inc=inc, run=run, fixed=fixed, build=build, prof=prof,
                pay=build / prof if prof > 0 else None)
def _rv_price(v, occ=None, years=None):
    # average price per court hour needed for profit = build/years (years None -> break-even, profit 0)
    m = _rv_model(v, occ)
    target = m["build"] / years if years else 0
    if m["sold"] <= 0: return None
    return max(0, ((target + m["fixed"]) / (1 - v["fe"] / 100) - m["extra"]) / m["sold"])
def _rv_be(v):
    if _rv_model(v, 100)["prof"] <= 0: return None
    lo, hi = 0.0, 100.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if _rv_model(v, mid)["prof"] > 0: hi = mid
        else: lo = mid
    return hi
def _m(x): return ("-" if x < 0 else "") + "£" + f"{round(abs(x)):,}"
def _py(p): return "never" if p is None else ("under 1 year" if p < 1 else f"{p:.1f} years")
_W = _rv_model(_RV_DEF)
assert round(_W["sold"]) == 5040 and round(_W["avg"]) == 30 and round(_W["inc"]) == 158400, _W
_check = dict(_RV_DEF); _check["pp"] = _check["op"] = _rv_price(_RV_DEF, years=5)
assert abs(_rv_model(_check)["prof"] - _W["build"] / 5) < 1, "price solver"
_check["pp"] = _check["op"] = _rv_price(_RV_DEF)
assert abs(_rv_model(_check)["prof"]) < 1, "break-even price"
_W_BE = _rv_be(_RV_DEF)
_P0, _P5 = _rv_price(_RV_DEF), _rv_price(_RV_DEF, years=5)
_RENT = dict(_RV_DEF, rn=5000)
def _pc(v, o, y=None):
    x = _rv_price(v, o, y); return f"£{x:.0f} <span class=\"muted\">(£{x/4:.2f} each)</span>"
_rv_price_rows = "".join(f"<tr><td>{o}%</td><td>{_pc(_RV_DEF, o)}</td><td>{_pc(_RV_DEF, o, 5)}</td><td>{_pc(_RENT, o)}</td><td>{_pc(_RENT, o, 5)}</td></tr>" for o in (30, 40, 50, 70))
_R50 = _rv_price(_RENT, 50, 5); _RB = _rv_be(_RENT)
def _canopy_hours(avg, years, canopy=75000):
    # extra sold hours per court per year so that the extra profit pays the canopy back in `years`
    per_hour = avg * (1 - _RV_DEF["fe"] / 100) - _RV_DEF["ls"] / 100 * _RV_DEF["lt"]
    return canopy / years / per_hour
_rv_cov_rows = "".join(f"<tr><td>£{a}</td><td>{_canopy_hours(a, 5):,.0f} hours (about {_canopy_hours(a, 5)/360:.1f} a day)</td><td>{_canopy_hours(a, 10):,.0f} hours (about {_canopy_hours(a, 10)/360:.1f} a day)</td></tr>" for a in (25, 30, 40))
_CH30 = _canopy_hours(30, 5)
_rv_cur = '<select class="search" id="rv-cur"><option value="£">£ (UK)</option><option value="€">€</option><option value="$">$ (US)</option><option value="AED ">AED</option></select>'
def _rv_in(i, label, val, step="1", mn="0", mx="", note=""):
    m = f' max="{mx}"' if mx else ""
    n = f'<p class="muted" style="margin:6px 0 0">{note}</p>' if note else ""
    return f'<div class="q"><h3><label for="rv-{i}">{label}</label></h3><input class="search" id="rv-{i}" type="number" min="{mn}"{m} step="{step}" value="{val}" inputmode="decimal">{n}</div>'
_rv_bnote = f'LTA 2025: about £71,000 for one lit outdoor court. See <a href="{href("padel-court-cost.html")}">padel court cost</a>.'
rv = f'''<header class="hero"><div class="wrap"><h1>Padel court revenue calculator: will a court pay for itself?</h1>
<p class="lead">Thinking of opening a padel club or adding courts to a tennis or leisure club? Enter your courts, opening hours, prices and costs. The calculator shows yearly income, running costs, profit before tax and loans, how long the build takes to pay back, and how busy the courts must be just to break even.</p>
{quick("A padel court earns <strong>hours sold × price per hour</strong>. The LTA's venue guide uses about <strong>12 playing hours a day</strong> per court and tells new venues to aim for <strong>70% use in year one</strong>. Its own cautious example, 6 bookings a day at £30, comes to about <strong>£63,000 a year for a covered court</strong> and <strong>£36,800 for an outdoor one</strong> (2022 data). Take away lighting, a resurfacing fund, staff, booking fees and rent, then divide the build cost by what is left to get your payback time. In our worked example (2 outdoor courts on land you own, £30 an hour on average, 50% busy) that is about <strong>{_m(_W['prof'])} profit a year</strong> and a payback of <strong>{_W['pay']:.1f} years</strong>; add £5,000 a month rent and payback stretches to <strong>{_rv_model(_RENT)['pay']:.1f} years</strong>.", "28 Dec 2026")}
<p class="muted" style="margin-top:10px"><a href="#rv-how">How to use it (worked example)</a> · <a href="#rv-price">What price do I need?</a> · <a href="#rv-covered">Is a canopy worth it?</a> · <a href="#rv-runcost">Running costs</a> · <a href="#rv-sources">How we check</a></p></div></header>
<section style="padding-top:10px"><div class="wrap gen">
<div class="gen-main">
<div class="card" id="rv">
<p class="muted" style="margin-top:0">The starting numbers are examples for a 2-court UK club. Replace every one with your own prices and quotes.</p>
<h2 style="font-size:1.5rem">1. Courts and hours</h2>
<div class="rv-grid">
<div class="q"><h3><label for="rv-cur">Currency</label></h3>{_rv_cur}</div>
{_rv_in("n", "Number of courts", 2, "1", "1", "30")}
{_rv_in("h", "Bookable hours a day, per court", 14, "0.5", "1", "24", "LTA example: 14 a day covered, 12 outdoor.")}
{_rv_in("d", "Days open a year", 360, "1", "1", "366")}
</div>
<div class="q"><h3>How busy will the courts be? <span id="rv-occ-v" class="pill b">50%</span></h3><input id="rv-occ" type="range" min="10" max="100" step="1" value="50" aria-label="Occupancy percent">
<div class="opts" role="group" aria-label="Occupancy presets" style="margin-top:10px"><button class="opt" type="button" data-rvocc="40" aria-pressed="false">Cautious 40%</button><button class="opt" type="button" data-rvocc="70" aria-pressed="false">LTA year-1 target 70%</button><button class="opt" type="button" data-rvocc="85" aria-pressed="false">Busy city club 85%</button></div>
<p class="muted" style="margin:8px 0 0">Share of bookable hours that are actually sold. The LTA's cautious example of 6 bookings a day on a 14-hour court is about 43%. Outdoor courts lose more in winter, so use a lower figure for them.</p></div>
<h2 style="font-size:1.5rem;margin-top:18px">2. Prices and extra income</h2>
<div class="rv-grid">
{_rv_in("pp", "Peak price per court hour", 36, "0.5", "0", "", "Evenings and weekends.")}
{_rv_in("op", "Off-peak price per court hour", 24, "0.5")}
{_rv_in("ps", "Share of sold hours at peak price (%)", 50, "1", "0", "100")}
{_rv_in("ex", "Other income per court, per month", 300, "10", "0", "", "Coaching cut, socials, racket hire, café. 0 if none.")}
</div>
<h2 style="font-size:1.5rem;margin-top:18px">3. Build and running costs</h2>
<div class="rv-grid">
{_rv_in("b", "Build cost per court", 71000, "500", "0", "", _rv_bnote)}
{_rv_in("cv", "Canopy or building per court", 0, "500", "0", "", "0 for outdoor courts.")}
{_rv_in("lt", "Lighting cost per lit hour, per court", 1, "0.1", "0", "", "LTA: LED about £1 an hour.")}
{_rv_in("ls", "Share of sold hours under lights (%)", 40, "1", "0", "100")}
{_rv_in("sf", "Resurfacing fund per court, per year", 1500, "100", "0", "", "LTA suggests about £1,500.")}
{_rv_in("fe", "Booking and card fees (% of income)", 5, "0.5", "0", "50")}
{_rv_in("st", "Staff, per month (whole site)", 2000, "50", "0", "", "0 if you run on a booking app alone.")}
{_rv_in("rn", "Rent or lease, per month", 0, "50")}
{_rv_in("ot", "Insurance, cleaning, power, other, per month", 500, "50")}
</div>
<h2 style="font-size:1.5rem;margin-top:18px">4. Your goal</h2>
<div class="rv-grid">
{_rv_in("yr", "Pay back the build in (years)", 5, "1", "1", "30", "Used for the price you need. Many owners aim for 3 to 7 years.")}
</div>
<p class="msg" id="rv-err" role="alert" style="color:#a43c13;min-height:0"></p>
<div class="btns" style="margin-top:4px"><button class="btn ghost sm" type="button" id="rv-copy">Copy my numbers</button><button class="btn ghost sm" type="button" id="rv-reset">Reset</button></div>
</div>
</div>
<aside class="gen-side"><div class="result" id="rv-out" aria-live="polite"><h2>Your court numbers</h2><p>Change any number to see the result.</p></div></aside>
</div>
<div class="wrap"><div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:14px"><h3>Profit at different occupancy levels</h3><table class="mt mt-plain" id="rv-tbl"><thead><tr><th scope="col">Courts busy</th><th scope="col">Income a year</th><th scope="col">Profit a year</th><th scope="col">Payback</th></tr></thead><tbody></tbody></table>
<p class="muted">Profit here means before tax, loan repayments and depreciation. Prices in the UK usually include VAT: if you are VAT-registered, enter prices without it. Your numbers stay on this device.</p></div></div>
</section>
<section style="padding-top:0" id="rv-how"><div class="wrap" style="max-width:900px"><div class="sh"><h2>How do I use the padel court revenue calculator?</h2><p class="muted">Three steps, then the worked example the starting numbers give.</p></div>
<div class="grid">
<div class="card"><h3>1. Put in your courts</h3><p>Number of courts, bookable hours a day and days open. Then move the slider to how busy you expect the courts to be. Start low: 40% to 50% is a fair first guess for a new site.</p></div>
<div class="card"><h3>2. Put in prices and costs</h3><p>Copy peak and off-peak prices from clubs near you, then add your build quote and monthly costs. Leave a cost at 0 only if you really will not pay it.</p></div>
<div class="card"><h3>3. Read the result</h3><p>The panel shows profit, payback, the occupancy you need to break even and the price per hour you need for your payback goal. The table below it shows the same plan at 30% to 85% busy.</p></div>
</div>
<div class="card" style="margin-top:14px;padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><caption style="text-align:left;padding:12px 0 6px;font-weight:600">Worked example: the starting numbers (2 outdoor courts, own land, no rent)</caption><thead><tr><th scope="col">Step</th><th scope="col">Sum</th><th scope="col">Result</th></tr></thead><tbody>
<tr><td>Hours sold</td><td>2 courts × 14 hours × 360 days × 50%</td><td>{_W['sold']:,.0f} hours</td></tr>
<tr><td>Average price</td><td>Half at £36 peak, half at £24 off-peak</td><td>£{_W['avg']:.0f} an hour</td></tr>
<tr><td>Income</td><td>{_W['sold']:,.0f} × £30, plus £300 a month extra per court</td><td>{_m(_W['inc'])}</td></tr>
<tr><td>Running costs</td><td>Lights, £1,500 resurfacing fund per court, 5% fees, £2,500 a month staff and other</td><td>{_m(_W['run'])}</td></tr>
<tr><td>Profit before tax and loans</td><td>Income minus running costs</td><td>{_m(_W['prof'])} a year</td></tr>
<tr><td>Payback</td><td>£142,000 build ÷ profit</td><td>{_W['pay']:.1f} years</td></tr>
<tr><td>Break-even</td><td>Lowest occupancy that covers running costs</td><td>{math.ceil(_W_BE)}%</td></tr>
</tbody></table>
<p class="muted">This is the cheapest kind of club: no rent, no canopy, low staff costs. It also assumes outdoor courts stay 50% busy all year, which is hard in a UK winter. Add your rent and real wages and the picture changes fast, as the next table shows.</p></div></div></section>
<section style="padding-top:0" id="rv-price"><div class="wrap" style="max-width:900px"><div class="sh"><h2>What price per hour do I need to break even?</h2><p class="muted">The price you need depends on how busy you are and on fixed costs such as rent. Our sums with the calculator, for the same 2-court example.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Courts busy</th><th scope="col">No rent: break even</th><th scope="col">No rent: pay back in 5 years</th><th scope="col">£5,000 a month rent: break even</th><th scope="col">£5,000 rent: pay back in 5 years</th></tr></thead><tbody>
{_rv_price_rows}
</tbody></table>
<p class="muted">Average price per court hour across peak and off-peak, with each player's share of 4 in brackets. Running costs only: no loan interest or tax.</p></div>
<p style="margin-top:14px">Two lessons come out of this. First, on land you already own the court hire price is rarely the problem: fixed costs are low, so even modest prices cover them. Second, rent changes everything. With £5,000 a month rent and courts 50% busy, you need about <strong>£{_R50:.0f} an hour</strong> on average to pay the build back in 5 years, and below about <strong>{math.ceil(_RB)}% busy</strong> the club loses money at £30 an hour. Compare that with what players pay near you (UK, US, Spain and Dubai prices are on <a href="{href("padel-cost.html")}#by-country">how much padel costs</a>). The calculator does the same sum for your own numbers in the "Price you need" line.</p></div></section>
<section style="padding-top:0" id="rv-covered"><div class="wrap" style="max-width:900px"><div class="sh"><h2>Is a covered padel court worth the extra cost?</h2><p class="muted">The LTA's 2022 figure for a canopy is about £75,000 per court. A canopy only pays if it sells extra hours: in winter, in rain and in summer heat.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Average price per hour</th><th scope="col">Extra hours a year per court to repay a £75,000 canopy in 5 years</th><th scope="col">In 10 years</th></tr></thead><tbody>
{_rv_cov_rows}
</tbody></table>
<p class="muted">Our sums: canopy cost ÷ years ÷ profit per extra hour (price minus 5% fees and lighting). Over 360 days a year.</p></div>
<p style="margin-top:14px">So at £30 an hour, a canopy must sell about <strong>{_CH30:,.0f} extra hours a year</strong> per court to pay for itself in 5 years. If your outdoor courts are often empty in winter or rain, that is realistic; if you are in a dry, mild place, it may not be. The LTA also notes covered courts stay busy all year, while outdoor courts drop in winter. To test your own site, run the calculator twice: once with your outdoor hours and occupancy and no canopy cost, then with the canopy and the occupancy you expect under a roof. Check the clear height you need on the <a href="{href("court-dimensions.html")}">court dimensions</a> page.</p></div></section>
{AD.format("rv-mid")}
<section><div class="wrap" style="max-width:900px"><div class="sh"><h2>What do players pay per hour for a padel court?</h2><p class="muted">Prices are per court hour, shared by four players.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Where</th><th scope="col">Indoor or covered</th><th scope="col">Outdoor</th></tr></thead><tbody>
<tr><td>London</td><td>£37</td><td>£37</td></tr>
<tr><td>South of England</td><td>£28</td><td>£23</td></tr>
<tr><td>Midlands</td><td>£27</td><td>£20</td></tr>
<tr><td>North of England</td><td>£20</td><td>£17</td></tr>
<tr><td>Scotland</td><td>£27</td><td>£25</td></tr>
</tbody></table>
<p class="muted">Pay-and-play prices from the LTA's padel venue guide for education sites, based on June 2022 data. Prices have gone up since: Savills' March 2026 UK market report found off-peak rates from <strong>£18.50 to £48.80</strong> an hour and peak rates up to <strong>£72.50</strong>.</p></div>
<p style="margin-top:14px">Two things follow. First, a court in a busy city can charge two or three times what a rural court can, so copy prices from clubs near you, not national averages. Second, most clubs charge more for evenings and weekends. The LTA recommends peak and off-peak prices to get the most income and use from each court. Players see this from the other side on our <a href="{href("padel-cost.html")}">how much padel costs</a> page.</p></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:900px"><div class="sh"><h2>How busy do padel courts get?</h2></div>
<div class="grid">
<div class="card"><h3>12 hours a day</h3><p>The LTA guide uses about 12 playing hours a day per court as an average, and 14 bookable hours for a covered court in its example.</p></div>
<div class="card"><h3>70% in year one</h3><p>The LTA tells new venues to aim for 70% use in their first year. That is a target, not a promise: you still have to fill the courts.</p></div>
<div class="card"><h3>85% at the busiest clubs</h3><p>Savills reports UK courts running above 85% full, with some open until 1am, and nearly half of players say it is hard to get court time.</p></div>
<div class="card"><h3>Winter hits outdoor courts</h3><p>About 55% of UK courts have no roof (Savills). The LTA notes a bigger drop in winter for outdoor courts, while covered courts stay busy all year.</p></div>
</div>
<p style="margin-top:14px">The quiet hours decide whether a club makes money. Evenings and weekends fill themselves in most towns; weekday mornings and early afternoons do not. Court builder Reform Sports suggests academies and lessons to fill these "dead hours". Other ideas: cheaper daytime prices, groups for parents and older players (see <a href="{href("padel-for-seniors.html")}">padel for seniors</a>), school and company bookings, and social formats such as an <a href="{href("americano.html")}">Americano</a>, a <a href="{href("padel-league.html")}">league</a> or a <a href="{href("ladder.html")}">ladder</a>.</p></div></section>
<section style="padding-top:0" id="rv-runcost"><div class="wrap" style="max-width:900px"><div class="sh"><h2>What does it cost to run a padel court?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Cost</th><th scope="col">Planning figure</th><th scope="col">Notes</th></tr></thead><tbody>
<tr><td>Building the court</td><td>About £71,000 for 1 lit outdoor court; £268,000 for 4</td><td>LTA 2025 indicative costs, before VAT and fees. More on <a href="{href("padel-court-cost.html")}">padel court cost</a></td></tr>
<tr><td>Canopy</td><td>About £75,000 per court (2022)</td><td>LTA education guide; needs about 6 m clear height at the back and 8 m over the net</td></tr>
<tr><td>LED lighting</td><td>About £1 an hour per court</td><td>LTA education guide</td></tr>
<tr><td>Resurfacing fund</td><td>About £1,500 per court a year</td><td>LTA; turf is replaced about every 5 years on a busy court</td></tr>
<tr><td>Staff</td><td>Your local wages</td><td>Reform Sports says a small site can run with a receptionist and a cleaner, or on booking software</td></tr>
<tr><td>Booking and card fees</td><td>A share of income</td><td>Check your booking app's fees: see <a href="{href("padel-booking-apps.html")}">padel booking apps</a></td></tr>
<tr><td>Rent, insurance, power, cleaning</td><td>Your quotes</td><td>Rent is the biggest unknown for indoor clubs in rented buildings</td></tr>
</tbody></table></div>
<p style="margin-top:14px">Outdoor courts on land you already own (for example, an old tennis court) have the lowest running costs, which is why many tennis clubs add padel first. An indoor club in a rented warehouse earns more per court in winter, but rent, heating and business rates can take a large share of it, so run the calculator with your real quotes before you sign anything.</p></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:900px"><div class="sh"><h2>How long does a padel court take to pay back?</h2></div>
<p>Payback time is the build cost divided by the yearly profit. A court builder, Reform Sports, says padel courts typically pay back in <strong>1.5 to 3 years</strong> depending on occupancy. Treat that with care: it comes from a company that sells courts, and it gives no workings. The LTA's education guide speaks of an "excellent return on investment" but gives no payback time either.</p>
<p>Use the table under the calculator to test it yourself. If a small drop in occupancy turns your profit negative, the plan is fragile. A safer plan still makes a profit at 40% to 50% occupancy, with the extra hours at busy times as a bonus. Remember that this calculator ignores loan interest, tax, depreciation, and the months before opening when you pay costs but sell no hours.</p></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:900px"><div class="sh"><h2>Before you open a padel club: a short checklist</h2></div>
<div class="grid">
<div class="card"><h3>Demand nearby</h3><p>Count the courts within 20 minutes and check how hard they are to book at peak times. Our <a href="{href("padel-statistics.html")}">padel statistics</a> page shows how fast players and courts are growing.</p></div>
<div class="card"><h3>How many courts</h3><p>The LTA guide says operators usually want at least 2 courts with toilets and changing rooms, and most prefer 4 to 6 on one site.</p></div>
<div class="card"><h3>Space and planning</h3><p>In the UK, outdoor courts need planning consent; homes nearby usually mean noise and light surveys. Check the footprint with the <a href="{href("court-dimensions.html")}">court dimensions</a> diagram.</p></div>
<div class="card"><h3>Booking from day one</h3><p>Players expect to book and pay on a phone. Compare systems on <a href="{href("padel-booking-apps.html")}">padel booking apps</a> before you open.</p></div>
<div class="card"><h3>Coaching</h3><p>Most new members have never played. A coach fills quiet hours and keeps players coming back: see <a href="{href("padel-coach.html")}">becoming a padel coach</a> and <a href="{href("padel-lessons.html")}">padel lessons</a>.</p></div>
<div class="card"><h3>Launch events</h3><p>Fill the first weeks with free taster sessions and social nights. The <a href="{href("americano.html")}">Americano generator</a> and the <a href="{href("round-robin.html")}">round robin generator</a> do the draws for you.</p></div>
</div>
</div></section>
<section style="padding-top:0" id="rv-sources"><div class="wrap" style="max-width:900px"><div class="card"><h3>How we check this page</h3><p>Last checked 28 Dec 2026 by the Padel Glass Box team. Facts were checked on 5 Dec 2026 against: LTA "Developing Padel Facilities on Education Sites" venue guide (figures from June 2022 data, court count January 2025: 12 playing hours a day average, 70% year-1 target, regional pay-and-play prices, LED about £1 an hour, £1,500 sinking fund, year-1 income examples £63,000 covered and £36,800 uncovered, 2-court minimum and 4-6 court preference, peak and off-peak pricing advice); LTA Padel court construction guidance 2025 (1 to 4 court costs); Savills "The UK padel market" (12 Mar 2026: £18.50-£48.80 off-peak, up to £72.50 peak, occupancy above 85%, 55% uncovered courts); Reform Sports "Is padel court management profitable?" (26 Jun 2026, court builder: 1.5-3 year payback claim, staffing, dead-hours programming). Player prices by country come from our <a href="{href("padel-cost.html")}#by-country">padel cost</a> page (checked 28 Dec 2026).</p>
<p>The worked example, the price table and the canopy table are our own sums. They use the same formula as the calculator, and a script checks that the price we show really gives the stated profit before each publish. We only use figures from the LTA, Savills or two independent sources; a claim from a company that sells courts is named as such. This page is a planning aid, not financial advice: speak to an accountant before you invest.</p></div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Stocking the club shop</h3><p>Racket hire, balls and grips are small but steady extra income for a new club, and every new player needs them. Browse what players buy most.</p><ul class="aff-links"><li><a href="{go("padel-balls")}" {AFF_ATTR}>Padel balls</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Beginner round rackets</a></li></ul>{AFF_NOTE}</div></div></section>'''
rv_faq = [
    ("How much does a padel court make a year?", "It depends on hours sold and price. The LTA's venue guide gives a cautious example of 6 bookings a day at £30, about £63,000 a year for a covered court and £36,800 for an outdoor one (2022 data). Busy city courts that sell more hours at higher prices earn more; quiet rural courts earn less."),
    ("Is a padel club profitable?", "It can be, if the courts are busy enough to cover the build cost, rent, staff and upkeep. Run your own numbers: a plan that still makes a profit at 40% to 50% occupancy is much safer than one that needs 85%."),
    ("How long does it take for a padel court to pay for itself?", "Divide the build cost by the yearly profit. A court builder claims 1.5 to 3 years, but that is a sales figure with no workings. With rent, staff and a canopy it can take much longer, so use the calculator with your own quotes."),
    ("How busy are padel courts?", "The LTA uses about 12 playing hours a day per court and a 70% target for a venue's first year. Savills reports some UK courts above 85% full and open until 1am, while outdoor courts drop in winter."),
    ("How much should I charge for a padel court?", "Check clubs within 20 minutes of you. The LTA's 2022 data ranged from about £17 to £37 an hour by region; Savills found £18.50 to £48.80 off-peak and up to £72.50 at peak in 2026. Charging more at peak times and less in the day helps fill the court."),
    ("What are the running costs of a padel court?", "The LTA suggests about £1 an hour for LED lighting and about £1,500 per court a year for resurfacing. On top come booking and card fees, insurance, cleaning, staff and, for indoor clubs, rent, heating and rates."),
    ("How do I use the padel court revenue calculator?", "Enter your courts, bookable hours and days open, set how busy you expect them to be, then add your prices and costs. The result shows yearly profit, payback time, the occupancy you need to break even and the price per hour you need for your payback goal."),
    ("What price per hour do I need to break even on a padel court?", f"It depends on fixed costs and how busy you are. In our 2-court example with no rent, about £{_P0:.0f} an hour covers running costs at 50% busy; with £5,000 a month rent you need about £{_rv_price(_RENT, 50):.0f} to break even and about £{_R50:.0f} to pay the build back in 5 years. Use the calculator's price line for your own numbers."),
    ("Is a covered padel court worth it?", f"Only if the roof sells extra hours. With the LTA's 2022 canopy figure of about £75,000 per court, a canopy must add about {_CH30:,.0f} sold hours a year per court at £30 an hour to pay back in 5 years. Wet or very hot places reach that more easily."),
    ("Does the calculator include VAT, tax and loans?", "No. Profit is before tax, loan repayments and depreciation, and it ignores the months before opening. In the UK, court prices usually include VAT, so if you are VAT-registered enter prices without it."),
    ("How many courts should a padel club have?", "The LTA's venue guide says operators usually want at least 2 courts with toilets and changing rooms, and most prefer 4 to 6 on one site. More courts make leagues, coaching and social events easier to run."),
]
page("padel-court-revenue-calculator.html", "Padel Court Revenue Calculator: Income, Costs and Payback",
     "Free padel court revenue calculator: yearly income, running costs, profit, payback and break-even, plus the price per hour you need and whether a canopy pays.",
     rv, rv_faq, "Padel court revenue calculator")
DEMAND_PAGES += ["padel-court-revenue-calculator.html"]
exec((ROOT / "demand40.py").read_text())
