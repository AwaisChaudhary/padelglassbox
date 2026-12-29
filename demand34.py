# ---------------- DEMAND RUN 40 (3 Dec 2026): padel racket database (spec filter + similar-racket finder) ----------------
# Executed from demand33.py (shares page(), quick(), href(), e(), AD, go(), AFF, _awin, AFF_ATTR, AFF_NOTE, _cards).
# Demand: COMPETITOR WATCH gap 1 open since 27 Nov (racketguide: 2,512 searchable rackets; we had 0 models) and gap 2
# ('change racket' / similar racket, racketguide + PadelReference). Searches: 'padel racket specs', 'padel racket comparison',
# 'racket similar to <model>', '<model> weight balance'.
# Data: each row confirmed on the maker's product page and/or 2-3 independent retailers (Tennis Warehouse Europe, Padel Reference,
# Padel Market, Tennis Nuts, Padel Nuestro, PDH Sports, Padelful, Bandeja Shop, Padel Kiwi, Galaxus), read 3 Dec 2026.
# A racket is only listed when shape AND weight agree on 2 sources. Where sources differ we show the range or say so.
import json as _json
from urllib.parse import quote as _uq

# Padel Market product links (Awin tracked; AFF_TOP shows automatically on this page)
for _k, _u in {
    "rdb-nox-at10-genius-18k": "https://padelmarket.com/en/products/nox-at10-genius-18k-alum-2026-by-agustin-tapia-racket",
    "rdb-nox-x-one": "https://padelmarket.com/en/products/nox-x-one-2026-racket",
    "rdb-adidas-metalbone-ctrl": "https://padelmarket.com/en/products/adidas-metalbone-ctrl-2026-pala",
    "rdb-head-extreme-pro": "https://padelmarket.com/en/products/head-extreme-pro-2026-padel-racket",
    "rdb-siux-diablo-pro": "https://padelmarket.com/en/products/siux-diablo-pro-2026-royal-blue-pala",
    "rdb-starvie-triton-power": "https://padelmarket.com/en/products/starvie-triton-power-2026-pala",
}.items():
    AFF[_k] = f"https://www.awin1.com/cread.php?awinmid=24562&awinaffid=3161628&clickref=padelglassbox&ued={_uq(_u, safe='')}"

# id, brand, model, year, shape, weight (text), w_lo, w_hi, balance (text), bal 0-2, core, face, thickness, surface,
# level text, lvl 0-2, style, price text, eur mid (or None), aff slug, sources, note
_R = [
    ("vertex05", "Bullpadel", "Vertex 05", 2026, "diamond", "365-375 g", 365, 375, "High (about 254 mm)", 2, "MultiEva", "Carbon 12K", 38, "Rough", "Advanced", 2, "all-round", "not listed", None, None, ["Bullpadel", "Tennis Warehouse Europe"], ""),
    ("hack04", "Bullpadel", "Hack 04", 2026, "diamond", "365-375 g", 365, 375, "High (about 264 mm)", 2, "MultiEva, dual density", "TriCarbon 18K", 38, "Rough", "Advanced", 2, "power", "not listed", None, None, ["Bullpadel", "Tennis Warehouse Europe", "Padel Reference"], ""),
    ("neuron02", "Bullpadel", "Neuron 02", 2026, "hybrid", "365-375 g", 365, 375, "About 255 mm", 1, "MultiEva", "Carbon 3K", 38, "Rough", "Advanced", 2, "control", "€240-320", 280, None, ["Bullpadel", "Tennis Warehouse Europe"], "Bullpadel calls the shape hybrid; Tennis Warehouse Europe says teardrop."),
    ("ionicpower", "Bullpadel", "Ionic Power", 2026, "diamond", "365-375 g", 365, 375, "High", 2, "MultiEva, dual density", "Glaphite (fibreglass-graphite)", 38, "Rough", "Intermediate", 1, "power", "not listed", None, None, ["Bullpadel", "Tennis Warehouse Europe", "Padel Reference"], ""),
    ("ioniccontrol", "Bullpadel", "Ionic Control", 2026, "round", "365-375 g", 365, 375, "Low (Bullpadel sheet: high)", 0.5, "MultiEva, dual density", "Glaphite (fibreglass-graphite)", 38, "Rough", "Intermediate", 1, "control", "£195 RRP", None, None, ["Bullpadel", "Tennis Warehouse Europe", "Tennis Nuts"], "Balance differs: two retailers say low, Bullpadel's data sheet says high."),
    ("flowlegend", "Bullpadel", "Flow Legend", 2026, "diamond", "350-360 g", 350, 360, "High (about 260 mm)", 2, "MultiEva", "Fibrix (fibreglass)", 38, "Rough", "Intermediate to advanced", 1.5, "power", "not listed", None, None, ["Bullpadel", "Tennis Warehouse Europe"], "Women's line, lighter than most Bullpadel rackets."),
    ("at10", "Nox", "AT10 Genius 18K Alum (Tapia)", 2026, "teardrop", "360-375 g", 360, 375, "Medium (2 g / 4 g weights to adjust)", 1, "MLD Black EVA", "Carbon 18K, aluminised", 38, "Rough", "Advanced", 2, "all-round", "€230-390", 310, "rdb-nox-at10-genius-18k", ["Nox", "Padel Market"], ""),
    ("ml10", "Nox", "ML10 Pro Cup Coorp (Lamperti)", 2025, "round", "360-375 g", 360, 375, "Medium", 1, "HR3 EVA", "Aluminised fibreglass", None, "Smooth", "Beginner to intermediate", 0.5, "control", "€100-150", 125, None, ["Padel Nuestro", "PDH Sports"], "A 2027 re-issue has the same shape and weight."),
    ("xone", "Nox", "X-One", 2026, "round", "355-375 g", 355, 375, "Low to medium", 0.5, "HR3 EVA", "Fibreglass", 38, "Rough", "Beginner", 0, "control", "about $103", None, "rdb-nox-x-one", ["Padel Reference", "Padel Market"], ""),
    ("metalbone", "Adidas", "Metalbone", 2026, "diamond", "345-360 g (+ up to 11 g weights)", 345, 360, "High", 2, "Soft Performance EVA", "Carbon 16K, aluminised", 38, "Rough", "Advanced", 2, "power", "£340 RRP", None, None, ["Tennis Warehouse", "Tennis Nuts"], ""),
    ("metalbonectrl", "Adidas", "Metalbone CTRL", 2026, "round", "345-360 g (+ up to 11 g weights)", 345, 360, "Low to medium", 0.5, "Soft Performance EVA", "Carbon 16K, aluminised", 38, "", "Intermediate to advanced", 1.5, "control", "€215-450", 330, "rdb-adidas-metalbone-ctrl", ["Adidas", "Tennis Warehouse", "Padel Market"], ""),
    ("crossitcarbon", "Adidas", "Cross It Carbon", 2026, "diamond", "360-375 g", 360, 375, "High", 2, "Soft Performance EVA", "Carbon 6K", None, "Rough", "Advanced", 2, "power", "€139-300", 220, None, ["Adidas", "Padel Pro Shop", "Padelshop"], ""),
    ("crossitlight", "Adidas", "Cross It Light", 2026, "round", "345-360 g", 345, 360, "Low to medium", 0.5, "Soft Energy EVA", "Carbon 24K, aluminised", 38, "", "Intermediate to advanced", 1.5, "", "€165-300", 230, None, ["Tennis Warehouse Europe", "All For Padel"], ""),
    ("coellopro", "Head", "Coello Pro", 2026, "diamond", "370 g (±10)", 360, 380, "High (272 mm)", 2, "Power Foam", "Carbon hybrid (carbon + fibreglass)", 38, "Rough", "Advanced", 2, "power", "£290 RRP", None, None, ["Head", "Tennis Warehouse Europe", "Tennis Nuts"], "Head's own page does not state the shape; both retailers say diamond."),
    ("extremepro", "Head", "Extreme Pro", 2026, "diamond", "370 g (±10)", 360, 380, "High (270 mm)", 2, "Power Foam", "UD carbon", None, "Rough", "Advanced", 2, "power", "about $300 list", None, "rdb-head-extreme-pro", ["Head", "Tennis Warehouse Europe", "Padel Market"], ""),
    ("radicalpro", "Head", "Radical Pro", 2026, "teardrop", "370 g (±10)", 360, 380, "Medium (260 mm)", 1, "Control Foam", "Double carbon", 38, "Smooth", "Advanced", 2, "control", "about $250", None, None, ["Head", "Tennis Warehouse"], ""),
    ("radicalteam", "Head", "Radical Team", 2026, "teardrop", "360 g (±10)", 350, 370, "Low (255 mm)", 0, "Control Foam", "Fibreglass", 38, "Smooth", "Intermediate to advanced", 1.5, "control", "about $140", None, None, ["Head", "Tennis Warehouse Europe"], ""),
    ("technicalviper", "Babolat", "Technical Viper 3.0", 2026, "diamond", "365-370 g (±10)", 355, 380, "High (270 mm)", 2, "Hard EVA", "Carbon 3K", 38, "Rough", "Advanced", 2, "power", "£320 RRP", None, None, ["Babolat", "Tennis Warehouse Europe", "Tennis Nuts"], ""),
    ("airviper", "Babolat", "Air Viper 2.6", 2026, "teardrop", "355 g (±10)", 345, 365, "Medium", 1, "X-EVA", "Carbon 16K", 38, "Rough", "Advanced", 2, "all-round", "£280 RRP", None, None, ["Babolat", "Tennis Nuts"], ""),
    ("counterviper", "Babolat", "Counter Viper 2.6", 2026, "round", "365 g (±10)", 355, 375, "Medium to high", 1.5, "X-EVA", "Carbon 3K", 38, "", "Advanced", 2, "", "about £280", None, None, ["Babolat", "Tennis Warehouse Europe"], "Babolat says head-heavy; Tennis Warehouse Europe says medium."),
    ("counterorigin", "Babolat", "Counter Origin", 2025, "round", "355 g (±10)", 345, 365, "Low", 0, "EVA", "Fibreglass", 38, "", "Beginner", 0, "", "about £90", None, None, ["Babolat", "Tennis Warehouse Europe"], ""),
    ("belaprov3", "Wilson", "Bela Pro V3", None, "teardrop", "370 g (±10)", 360, 380, "265 mm", 1.5, "Power Foam, high density", "Carbon 24K", 38, "Rough", "Advanced", 2, "power", "about €320", 320, None, ["Wilson", "Tennis Warehouse Europe", "JustPaddles"], "Wilson's page gives no weight; the weight comes from two retailers."),
    ("diablopro", "Siux", "Diablo Pro", 2026, "teardrop", "355-375 g", 355, 375, "Medium", 1, "Soft EVA", "Carbon 24K", None, "Rough", "Advanced", 2, "all-round", "€191-290", 240, "rdb-siux-diablo-pro", ["Padel Reference", "Padel Market"], ""),
    ("pegasuspro", "Siux", "Pegasus Pro", 2026, "teardrop", "355-375 g", 355, 375, "High", 2, "Hard EVA", "Carbon 12K", None, "", "Advanced", 2, "all-round", "€139-349", 245, None, ["Padel Reference", "Padelful"], "Surface differs between sources (smooth vs rough)."),
    ("electrapro", "Siux", "Electra Pro", 2026, "teardrop", "355-375 g", 355, 375, "Medium", 1, "Hard EVA", "Carbon 12K", None, "Rough", "Intermediate to advanced", 1.5, "all-round", "not listed", None, None, ["Tennis Warehouse Europe", "Padel Reference"], ""),
    ("tritonpower", "StarVie", "Triton Power+", 2026, "diamond", "350-370 g", 350, 370, "High", 2, "Hard EVA (H-EVA Power)", "Carbon 18K hybrid", 38, "Rough", "Advanced", 2, "power", "€134-296", 215, "rdb-starvie-triton-power", ["Padel Market", "Padel Kiwi"], ""),
    ("conqueror", "Drop Shot", "Conqueror Attack 2.0", 2026, "diamond", "350-375 g", 350, 375, "High", 2, "High-density EVA", "Carbon fibre", None, "Rough", "Advanced", 2, "power", "not listed", None, None, ["Padel Reference", "Padelful"], ""),
    ("ultimatepro", "Oxdog", "Ultimate Pro", 2026, "diamond", "360-375 g", 360, 375, "High (adjustable)", 2, "Medium high-density EVA", "HES carbon", None, "Rough", "Intermediate to advanced", 1.5, "power", "about €330", 330, None, ["Padel Reference", "Bandeja Shop"], ""),
    ("pr190", "Kuikma (Decathlon)", "PR 190", None, "round", "320 g (±7)", 313, 327, "Disputed (low or head-heavy)", 0.5, "Full EVA foam", "Composite fibre", None, "", "Beginner", 0, "", "budget (under €50)", 40, None, ["Decathlon", "Galaxus"], "Decathlon says low balance; Galaxus says head-heavy."),
]
_SH = {"round": 0, "teardrop": 1, "hybrid": 1, "diamond": 2}
_ST = {"control": 0, "all-round": 1, "power": 2}
def _lvl_tags(t):
    t = t.lower(); return " ".join(x for x in ("beginner", "intermediate", "advanced") if x in t)
_rdb_json = []
_rows = []
for (rid, br, mo, yr, sh, wt, wlo, whi, bal, b, core, face, th, surf, lvl, lv, sty, price, eur, aff, src, note) in _R:
    st = _ST.get(sty, _SH[sh])  # style not stated: use the shape as a guide (round = control, diamond = power)
    p = _SH[sh] + b + st
    _rdb_json.append({"id": rid, "n": f"{br} {mo}", "sh": sh, "w": (wlo + whi) / 2, "b": b, "s": st, "l": lv, "p": p, "eur": eur,
                      "sty": sty or "not stated", "wt": wt, "bal": bal, "core": core, "face": face, "lvl": lvl, "price": price, "aff": go(aff) if aff else ""})
    buy = f'<br><a href="{go(aff)}" {AFF_ATTR}>Check price</a>' if aff else ""
    yrs = f' <span class="muted">({yr})</span>' if yr else ""
    nt = f'<br><span class="muted" style="font-size:.85rem">{e(note)}</span>' if note else ""
    _rows.append(
        f'<tr id="r-{rid}" data-sh="{sh}" data-st="{sty or "none"}" data-lv="{_lvl_tags(lvl)}" data-br="{e(br)}" data-w="{wlo}">'
        f'<th scope="row">{e(br)} {e(mo)}{yrs}{nt}{buy}</th>'
        f'<td>{sh.capitalize()}</td><td>{e(wt)}</td><td>{e(bal)}</td><td>{e(core)}</td><td>{e(face)}</td><td>{e(surf or "not stated")}</td>'
        f'<td>{e(lvl)}</td><td>{e(sty.capitalize() if sty else "not stated")}</td><td>{e(price)}</td><td class="muted" style="font-size:.85rem">{e(", ".join(src))}</td></tr>')
_rdb_rows = "".join(_rows)
_brands = sorted({r[1] for r in _R})
_rdb_opts = "".join(f'<option value="{r[0]}">{e(r[1])} {e(r[2])}</option>' for r in sorted(_R, key=lambda r: (r[1], r[2])))
_n = len(_R)

def _seg(name, label, opts):
    return f'<div class="opts" role="group" aria-label="{label}" data-rdb="{name}">' + "".join(
        f'<button type="button" class="opt" data-v="{v}" aria-pressed="{"true" if i == 0 else "false"}">{t}</button>' for i, (v, t) in enumerate(opts)) + "</div>"

rdb = f'''<header class="hero"><div class="wrap"><h1>Padel racket database: specs for {_n} rackets, side by side.</h1>
<p class="lead">Filter current rackets by shape, level, play style and weight, then find the nearest match to a racket you already know. Every spec is checked on two sources.</p>
{quick(f"This database lists {_n} current padel rackets (mostly 2026 models) from Bullpadel, Nox, Adidas, Head, Babolat, Wilson, Siux, StarVie, Drop Shot, Oxdog and Kuikma with shape, weight, balance, core, face, surface, level, style and price. Most weigh 355 to 375 g; beginner models are round with a fibreglass face, power models are diamond with a carbon face and high balance.", "2026-12-03")}</div></header>
<section style="padding-top:10px" id="filter"><div class="wrap"><div class="sh"><h2>Which padel rackets match what I want?</h2><p class="muted">Tap the filters. The table updates as you go and keeps every spec the sources agree on.</p></div>
<div id="rdb" class="card" style="padding:16px 18px;margin-bottom:12px">
<div style="display:grid;gap:12px">
<div><strong style="display:block;margin-bottom:6px">Shape</strong>{_seg("sh", "Shape", [("all", "Any"), ("round", "Round"), ("teardrop", "Teardrop"), ("hybrid", "Hybrid"), ("diamond", "Diamond")])}</div>
<div><strong style="display:block;margin-bottom:6px">Level</strong>{_seg("lv", "Level", [("all", "Any"), ("beginner", "Beginner"), ("intermediate", "Intermediate"), ("advanced", "Advanced")])}</div>
<div><strong style="display:block;margin-bottom:6px">Play style</strong>{_seg("st", "Play style", [("all", "Any"), ("control", "Control"), ("all-round", "All-round"), ("power", "Power")])}</div>
<div><strong style="display:block;margin-bottom:6px">Lightest weight in the range</strong>{_seg("w", "Weight", [("all", "Any"), ("350", "350 g or less"), ("355", "355 g or less"), ("360", "360 g or less")])}</div>
<div><label for="rdb-br"><strong style="display:block;margin-bottom:6px">Brand</strong></label><select class="search" id="rdb-br" style="margin:0;max-width:320px"><option value="all">All brands</option>{"".join(f'<option value="{e(b)}">{e(b)}</option>' for b in _brands)}</select></div>
</div>
<p class="muted" id="rdb-n" style="margin:12px 0 0" aria-live="polite">Showing {_n} rackets.</p></div>
<div class="tbl"><table id="rdb-t"><thead><tr><th>Racket</th><th>Shape</th><th>Weight</th><th>Balance</th><th>Core</th><th>Face</th><th>Surface</th><th>Level</th><th>Style</th><th>Price seen</th><th>Checked on</th></tr></thead><tbody>{_rdb_rows}</tbody></table></div>
<p class="muted" style="margin-top:12px">Specs read 3 December 2026 on the maker's page and/or independent shops. Weights are the maker's range; a single figure with ±10 g means each racket can be up to 10 g lighter or heavier. Prices are what shops showed that day, in the shop's own currency, and change often.</p></div></section>
{AD.format("rdb-mid")}
<section style="padding-top:0" id="similar"><div class="wrap"><div class="sh"><h2>Which racket is similar to mine?</h2><p class="muted">Pick a racket you own or have tried, then say what you want to change. We rank the others by shape, balance, style, level and weight.</p></div>
<div class="quiz"><div>
<div class="q"><h3><label for="rdb-me">Your racket (or one you liked)</label></h3><select class="search" id="rdb-me" style="margin:0">{_rdb_opts}</select></div>
<div class="q"><h3>What do you want?</h3>{_seg("want", "What to change", [("same", "Same feel"), ("control", "More control"), ("power", "More power"), ("light", "Lighter"), ("cheap", "Cheaper")])}</div>
<p class="muted" style="font-size:.9rem">Not in the list? Use the <a href="{href("racket-finder.html")}">racket finder</a> or put two specs side by side in <a href="{href("compare-padel-rackets.html")}">compare two rackets</a>.</p>
</div><aside class="result" id="rdb-out" aria-live="polite"><h2>Nearest rackets</h2><p>Pick your racket.</p></aside></div></div></section>
<section style="padding-top:0" id="read-specs"><div class="wrap"><div class="sh"><h2>How do I read padel racket specs?</h2><p class="muted">Six numbers and words decide how a racket feels. Here is what each one means in plain English.</p></div>
<div class="grid">{_cards([
    ("Shape", f'Round = big sweet spot, low balance, easy control. Diamond = sweet spot high on the face, more power, less forgiving. Teardrop and hybrid sit in between. More on <a href="{href("padel-racket-shapes.html")}">racket shapes</a>.'),
    ("Weight", f'Most adult rackets are 355 to 375 g. Heavier hits through the ball; lighter is quicker at the net and kinder to the arm. Work out yours with the <a href="{href("padel-racket-weight.html")}">weight calculator</a>.'),
    ("Balance", f'Measured from the bottom of the handle. Around 255 mm or less feels low (easy to move), about 260 mm medium, 265 mm and up head-heavy (more power on smashes). How to measure it: <a href="{href("racket-balance.html")}">racket balance</a>.'),
    ("Core", "Soft EVA or foam gives a softer feel and easier power on slow balls. Hard EVA gives more control and more power only when you swing fast."),
    ("Face", f'Fibreglass is softer and more forgiving. Carbon (3K, 12K, 18K, 24K) is stiffer: more precise and more power at speed. The K number is the weave, not a quality grade. More on <a href="{href("padel-racket-materials.html")}">racket materials</a>.'),
    ("Surface", f'A rough (sandy or 3D) face grips the ball a little more for spin. A smooth face is fine for most club players. Spin tips: <a href="{href("padel-racket-for-spin.html")}">racket for spin</a>.'),
])}</div></div></section>
<section style="padding-top:0" id="patterns"><div class="wrap"><div class="sh"><h2>What do the {_n} rackets have in common?</h2></div>
<div class="tbl"><table><thead><tr><th>Group</th><th>Typical shape</th><th>Typical weight</th><th>Typical face</th><th>Examples here</th></tr></thead><tbody>
<tr><td>Beginner</td><td>Round</td><td>320-375 g</td><td>Fibreglass</td><td>Kuikma PR 190, Babolat Counter Origin, Nox X-One</td></tr>
<tr><td>Intermediate control</td><td>Round or teardrop</td><td>345-375 g</td><td>Fibreglass or carbon</td><td>Bullpadel Ionic Control, Head Radical Team, Nox ML10 Pro Cup</td></tr>
<tr><td>All-round</td><td>Teardrop</td><td>355-375 g</td><td>Carbon 12K-24K</td><td>Nox AT10 Genius 18K, Siux Diablo Pro, Babolat Air Viper</td></tr>
<tr><td>Power</td><td>Diamond</td><td>345-380 g</td><td>Carbon, often hard core</td><td>Bullpadel Hack 04, Head Coello Pro, Babolat Technical Viper, Adidas Metalbone</td></tr>
</tbody></table></div>
<p style="margin-top:12px">Three things stand out. First, almost every adult racket here sits between 355 and 375 g, so weight differences are small; balance and shape change the feel far more. Second, every power racket in the list is a diamond with high balance, and every beginner racket is round. Third, price follows the face material: fibreglass models cost well under €150, while 12K-24K carbon models are mostly €200 to €400 at full price, often much less in sales.</p>
<p>If you are new to padel, you do not need a pro model. A round, fibreglass racket around 355 g is easier to control and kinder to your elbow. See the <a href="{href("best-padel-racket-for-beginners.html")}">best racket for beginners</a> and <a href="{href("cheap-padel-rackets.html")}">cheap padel rackets</a>.</p></div></section>
<section style="padding-top:0" id="why-different"><div class="wrap"><div class="sh"><h2>Why do shops list different specs for the same racket?</h2></div>
<div class="grid">{_cards([
    ("Weight tolerance", "Makers give a range (for example 360-375 g) or a figure with ±10 g. Two rackets of the same model can weigh 15 g apart, so weigh yours if it matters."),
    ("Balance words", "Some shops write balance in mm, some as low, medium or high, and they don't use the same cut-offs. We show what the sources say and flag the cases where they disagree."),
    ("Shape labels", "Hybrid rackets get called teardrop by some shops. We dropped rackets where two sources gave different shapes (for example round vs teardrop)."),
], pill="Why")}</div>
<p class="muted" style="margin-top:12px">How we built this: we read the maker's product page where it was reachable, plus one or two independent shops or review sites, on 3 December 2026. A racket only made the list when shape and weight agreed on two sources. Rackets left out for now because the sources disagreed or gave no weight: StarVie Raptor, Drop Shot Explorer 9.0, Wilson Optix V2, Head Coello Motion, Oxdog Hyper Pro 2.0, Varlion LW, Head Speed and Head Gravity 2026. We add more rackets each month.</p></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Browse rackets by shape</h3><p>Padel Market sells most of the brands above. Rackets with a "Check price" link in the table go straight to that model.</p><ul class="aff-links"><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-teardrop-rackets")}" {AFF_ATTR}>Teardrop rackets</a></li><li><a href="{go("padel-diamond-rackets")}" {AFF_ATTR}>Diamond rackets</a></li><li><a href="{go("padel-rackets")}" {AFF_ATTR}>All rackets</a></li></ul>{AFF_NOTE}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">{_cards([
    ("Not sure what you need?", f'Answer 3 questions in the <a href="{href("racket-finder.html")}">racket finder</a> and get the shape, weight and balance for your game.'),
    ("Our picks for 2026", f'The models two or more reviews agree on, by level: <a href="{href("best-padel-rackets-2026.html")}">best padel rackets 2026</a>.'),
    ("Is your old racket done?", f'Check its age and wear in the <a href="{href("how-long-does-a-padel-racket-last.html")}">racket lifespan checker</a>.'),
], pill="Next")}</div></div></section>
<script type="application/json" id="rdb-data">{_json.dumps(_rdb_json, ensure_ascii=False)}</script>'''
rdb_faq = [
    ("How much does a padel racket weigh?", "Most adult padel rackets weigh 355 to 375 g. Lighter models for women, juniors and beginners start around 320 to 350 g. Makers give a range or a figure with ±10 g, so two rackets of the same model can differ."),
    ("What is the difference between a round and a diamond padel racket?", "A round racket has a low balance and a big sweet spot in the middle, so it is easier to control. A diamond racket has a high balance and its sweet spot higher on the face, which gives more power on smashes but is less forgiving."),
    ("What does 12K or 18K carbon mean on a padel racket?", "It is the number of carbon threads (in thousands) in each bundle of the weave. It changes the feel and stiffness a little; it is not a simple quality scale, and a higher number is not always better."),
    ("What padel racket is similar to the Nox AT10?", "In our database the closest rackets to the Nox AT10 Genius 18K are other teardrop all-round models with medium balance, such as the Siux Diablo Pro and Babolat Air Viper 2.6. Use the similar-racket finder above to rank them."),
    ("What is the best balance for a padel racket?", "There is no best balance, only a best fit. Low balance (about 255 mm or less) suits control players, beginners and anyone with elbow pain. High balance (265 mm and up) suits strong players who smash a lot."),
    ("Why do different shops show different specs for the same racket?", "Makers give weight as a range, shops use different cut-offs for low, medium and high balance, and some call a hybrid shape teardrop. We only list a racket when its shape and weight agree on two sources."),
]
page("padel-racket-database.html", "Padel Racket Database 2026: Specs for 29 Rackets",
     "Padel racket database: weight, balance, shape, core, face and price for 29 current rackets, checked on two sources. Filter by level and find a similar racket.",
     rdb, rdb_faq, "Padel racket database")
DEMAND_PAGES += ["padel-racket-database.html"]
# ---------- 29 Dec 2026 striking distance: /padel-racket-shapes 1st pass (shapes in real rackets, hybrid, how to tell the shape) ----------
# Built here (not in demand16.py) because it reads the database rows _R above. Same checked data as /padel-racket-database.
_rs_lab = {"round": "Round", "teardrop": "Teardrop", "hybrid": "Hybrid", "diamond": "Diamond"}
_rs_cnt = {k: sum(1 for r in _R if r[4] == k) for k in _rs_lab}
_rs_rows = "".join(
    f'<tr data-rs="{r[4]}"><td>{e(r[1])} {e(r[2])}</td><td>{_rs_lab[r[4]]}</td><td>{e(r[5])}</td><td>{e(r[8])}</td><td>{e(r[14])}</td><td>{e(r[16] or "not stated")}</td></tr>'
    for r in sorted(_R, key=lambda r: ({"round": 0, "teardrop": 1, "hybrid": 2, "diamond": 3}[r[4]], r[9], r[1], r[2])))
_rs_beg = [r for r in _R if "beginner" in r[14].lower()]
assert all(r[4] == "round" for r in _rs_beg), "shapes page text says every beginner racket is round"
_rs_dia = [r for r in _R if r[4] == "diamond"]
assert all(r[9] == 2 for r in _rs_dia) and not any(r[14].lower().startswith("beginner") for r in _rs_dia)
rs_real = f'''<section id="real" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Shapes in real rackets: what 29 current models show</h2></div>
<p>The table above is the textbook pattern. To check it, we sorted the {len(_R)} rackets in our <a href="{href("padel-racket-database.html")}">padel racket database</a> by shape. Each one has its shape and weight confirmed on two sources (the maker and/or independent shops).</p>
<div class="grid">{_cards([
    (f"{_rs_cnt['diamond']} diamond", f"The most common shape in the list. Every diamond is listed with a high balance, and none is rated for beginners."),
    (f"{_rs_cnt['teardrop'] + _rs_cnt['hybrid']} teardrop or hybrid", "Mostly rated advanced, usually with a medium balance. The widest mix of styles: control, all-round and power."),
    (f"{_rs_cnt['round']} round", f"All {len(_rs_beg)} rackets rated for beginners are round. Round is not only for beginners, though: some are rated intermediate to advanced or advanced."),
])}</div>
<div class="card" style="margin-top:14px;padding:16px 18px">
<div class="seg" id="rsr" role="group" aria-label="Show rackets by shape"><button type="button" data-v="all" aria-pressed="true">All ({len(_R)})</button><button type="button" data-v="round" aria-pressed="false">Round ({_rs_cnt['round']})</button><button type="button" data-v="teardrop" aria-pressed="false">Teardrop ({_rs_cnt['teardrop']})</button><button type="button" data-v="hybrid" aria-pressed="false">Hybrid ({_rs_cnt['hybrid']})</button><button type="button" data-v="diamond" aria-pressed="false">Diamond ({_rs_cnt['diamond']})</button></div>
<p class="muted" id="rsr-n" aria-live="polite" style="margin:10px 0">Showing all {len(_R)} rackets, round first, low balance first.</p>
<div class="tbl"><table id="rsr-t"><thead><tr><th>Racket</th><th>Shape</th><th>Weight</th><th>Balance</th><th>Level</th><th>Style</th></tr></thead><tbody>{_rs_rows}</tbody></table></div></div>
<div class="sh" style="margin-top:22px"><h3>What the real rackets tell you</h3></div>
<div class="grid">{_cards([
    ("Balance numbers are not comparable across brands", "The high-balance Bullpadel diamonds in the list are quoted at about 254 to 264 mm, while the Head and Babolat diamonds are quoted at 270 to 272 mm, and Head's teardrop Radical Pro is 260 mm. Brands measure in different ways, so compare millimetres only within one brand, and trust the low / medium / high label more than the number."),
    ("Shape is a strong hint, not a rule", "The Siux Pegasus Pro is a teardrop with a high balance. The Babolat Counter Viper is round but medium to high. Two sources disagree on the balance of the Bullpadel Ionic Control. Always read the balance as well as the shape."),
    ("Weight barely follows shape", "Round, teardrop and diamond rackets in the list all sit mostly between about 345 and 380 g. The lightest racket is a round budget model (about 320 g). Choose the weight for your body, not your shape."),
    ("Makers and shops use different names", "Bullpadel calls the Neuron 02 a hybrid; Tennis Warehouse Europe calls it a teardrop. If a shop filter hides a racket you like, check the other shape too."),
], pill="Finding")}</div>
<p class="muted" style="margin-top:12px">Our own count from the database rows, checked 29 Dec 2026. Levels and styles are the makers' or shops' labels. We have not play-tested these rackets.</p></div></section>
<section id="hybrid" style="padding-top:0"><div class="wrap"><div class="sh"><h2>What is a hybrid padel racket?</h2></div>
<p>"Hybrid" is a name some makers and shops use for a racket that mixes two shapes, usually a teardrop with a rounder head (more control) or a teardrop with a higher, wider top (more power). It is not a fourth official shape: LTA Padel and most guides still describe three shapes. Padel USA describes hybrid moulds as giving a bit more power than a soft control racket while staying quick at the net. Treat a hybrid like a teardrop, then check the balance to see which way it leans.</p></div></section>
<section id="spot" style="padding-top:0"><div class="wrap"><div class="sh"><h2>How to tell a racket's shape by looking at it</h2></div>
<div class="grid">{_cards([
    ("Find the widest point", "Lay the racket face up. Round: the widest point is near the middle of the head and the edge is one even curve. Teardrop: the widest point is a little above the middle and the head narrows towards the handle. Diamond: the widest point is high, near the top."),
    ("Look at the top corners", "A diamond has clear, rounded corners at the top of the head and straighter sides below them. Round and teardrop heads have no corners."),
    ("Check the balance", "Shape only hints at the balance. Find the point where the racket balances level on one finger and measure from the bottom of the handle in millimetres, then compare it with the maker\'s figure. The balance decoder shows how."),
], pill="Step")}</div>
<p style="margin-top:12px">Does shape change spin? Not much. Spin comes mainly from a rough face and your swing; LTA Padel links spin to surface texture and hole size, not shape. More on <a href="{href("padel-racket-for-spin.html")}">rackets for spin</a> and the <a href="{href("racket-balance.html")}">balance decoder</a>, which also shows how to measure balance at home.</p>
<p class="muted" style="margin-top:12px;font-size:.9rem">Added sources, checked 29 Dec 2026: LTA Padel "Padel rackets" equipment guide (three shapes: round for control, teardrop the all-rounder, diamond for power; round or teardrop for beginners; rough surface and larger holes for spin); All For Padel "The different shapes of padel rackets" (23 Nov 2022: diamond widest at the top with marked upper corners, round a near-circular frame, balance near the handle on round and furthest from it on diamond); Padel USA "Why are hybrid padel rackets so popular" (19 Aug 2024: hybrid usually describes a blended shape). Database rows: maker pages and shops listed on the <a href="{href("padel-racket-database.html")}">database</a>.</p></div></section>'''
rs = rs.replace("<!--RS_REAL-->", rs_real)
assert "<!--RS_REAL-->" not in rs and 'id="real"' in rs
rs_faq += [
    ("What is a hybrid padel racket?", "A racket whose head mixes two shapes, usually a teardrop leaning towards round or towards diamond. It is a maker's label, not a fourth official shape, so check its balance to see whether it plays more for control or power."),
    ("How can I tell what shape my padel racket is?", "Look at where the head is widest. Round rackets are widest near the middle with one even curve, teardrops a little above the middle, and diamonds near the top with clear upper corners."),
    ("Does every diamond padel racket have a high balance?", "In our database of 29 current rackets, yes: all 12 diamonds are listed as high balance. But some teardrop and round rackets are also medium to high, so always check the balance, not just the shape."),
    ("Does racket shape affect spin in padel?", "Only a little. Spin comes mainly from a rough face and your swing; LTA Padel links spin to surface texture and hole size rather than shape."),
    ("Why do two rackets with 'high balance' show different millimetres?", "Brands measure balance in different ways. In our list, Bullpadel quotes its high-balance diamonds at about 254 to 264 mm and Head and Babolat quote theirs at 270 to 272 mm. Compare millimetres only within one brand."),
]
page("padel-racket-shapes.html", "Padel Racket Shapes: Round vs Teardrop vs Diamond + Picker",
     "Padel racket shapes compared: round vs teardrop vs diamond sweet spot, balance in mm, control, power and arm comfort, drawn to scale, with a free shape picker.",
     rs, rs_faq, "Racket shapes")

exec((ROOT / "demand35.py").read_text())
