# ---------------- DEMAND RUN 32 (30 Nov 2026): padel statistics 2026 (players, courts, growth; world, GB, US) ----------------
# Executed from demand28.py (shares page(), quick(), href(), e(), AD, _cards, json).
# Evidence: search 30 Nov 2026 'how many padel courts in the UK 2026' returned 5 LTA Padel figure releases (400k, 860k, 1m, 1.5m players; 1,000 courts)
# + Padel Paper + golfpost + pdhsports; 'how many padel players in the world 2026' returned FIP World Padel Report 2026, Padel Paper, Actu Padel,
# plus 4 competitor 'padel statistics 2026' pages (padelformat, padeli, brandedpickleball, elpadel) = clear demand. 0 statistics pages on our site.
# Also goal item 4 (one linkable data asset per week for outreach): the page has a 'cite this data' box.

PS_SERIES = {
    "gbp": {"name": "Players in Great Britain", "unit": "players", "note": "Adults and juniors who played at least once in the year (LTA). The May and October 2026 figures are 'now playing', period not stated.",
            "pts": [["2019", 2019.99, 15000], ["2021", 2021.99, 89000], ["2023", 2023.99, 129000], ["End 2024", 2024.99, 400000], ["End 2025", 2025.99, 860000], ["May 2026", 2026.37, 1000000], ["Oct 2026", 2026.8, 1500000]]},
    "gbc": {"name": "Padel courts in Great Britain", "unit": "courts", "note": "LTA court counts. For end 2024 the LTA gives 870 (March 2026 release) and 763 (July 2025 release); we show the newer figure.",
            "pts": [["2019", 2019.99, 68], ["2020", 2020.99, 87], ["2021", 2021.99, 150], ["2022", 2022.99, 220], ["2023", 2023.99, 350], ["End 2024", 2024.99, 870], ["Jul 2025", 2025.54, 1000], ["End 2025", 2025.99, 1553], ["May 2026", 2026.37, 1825], ["Oct 2026", 2026.8, 2445]]},
    "wc": {"name": "Padel courts in the world", "unit": "courts", "note": "FIP World Padel Report 2025 and 2026, as reported by The Padel Paper and Actu Padel (14-15 Oct 2026).",
           "pts": [["2025 report", 2025.8, 77300], ["2026 report", 2026.8, 91234]]},
    "wp": {"name": "Padel players in the world", "unit": "players", "note": "FIP World Padel Report: 'over 35 million' (2025) and 'more than 40 million' (2026). Lower bounds, so real growth may differ.",
           "pts": [["2025 report", 2025.8, 35000000], ["2026 report", 2026.8, 40000000]]},
}
ps_js = json.dumps(PS_SERIES)

def _stat(n, label, src):
    return f'<div class="card"><p style="font-family:var(--display);font-weight:800;font-size:clamp(1.7rem,3.4vw,2.4rem);line-height:1;margin:0 0 8px;color:var(--turf)">{n}</p><p style="font-weight:700;margin:0 0 4px">{label}</p><p class="muted" style="margin:0;font-size:.88rem">{src}</p></div>'

PS_CITE = "Padel Glass Box, \"Padel statistics 2026: players, courts and growth\", https://padelglassbox.com/padel-statistics (figures from the FIP World Padel Report 2026, LTA Padel and USA Padel, checked 30 Nov 2026)."

ps = f'''<header class="hero"><div class="wrap"><h1>Padel statistics 2026: players, courts and growth</h1>
<p class="lead">How many people play padel, how many courts there are and how fast it is growing, in the world, Great Britain and the United States. Every number links back to the body that published it, and the growth calculator lets you work out the change between any two dates.</p>
{quick("The FIP World Padel Report 2026 counts <strong>more than 40 million padel players</strong> and <strong>91,234 courts</strong> in <strong>191 countries and territories</strong>, about 14,000 more courts than a year before. In Great Britain the LTA says <strong>1.5 million people</strong> now play, on <strong>2,445 courts at 682 venues</strong> (October 2026). In the US, <strong>1,073,000 people</strong> played padel in 2025 (SFIA survey, reported by USA Padel), on just over 1,000 courts.", "2026-11-30")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="sh"><h2>Padel in numbers: the headline figures</h2><p class="muted">Latest published figure for each, with who published it.</p></div>
<div class="grid">
{_stat("40M+", "Players worldwide", "FIP World Padel Report 2026 (Oct 2026)")}
{_stat("91,234", "Courts worldwide", "FIP report 2026: about 14,000 more than the year before")}
{_stat("28,497", "Clubs worldwide", "FIP report 2026: 3,890 more than the last report")}
{_stat("191", "Countries and territories", "FIP report 2026: up from 170")}
{_stat("53 / 47", "Men / women split (%)", "FIP report 2026")}
{_stat("1.5M", "People playing in Great Britain", "LTA, 20 Oct 2026 (World Padel Day)")}
{_stat("2,445", "Courts in Great Britain", "LTA, Oct 2026, at 682 venues")}
{_stat("1.07M", "Americans who played in 2025", "SFIA 2026 report, via USA Padel (Apr 2026)")}
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel growth chart and calculator</h2><p class="muted">Pick a data set, then two dates. You get how many times bigger it got, the total change and the average yearly growth.</p></div>
<div class="card" id="pst">
<div class="seg" id="pst-set" role="group" aria-label="Data set" style="flex-wrap:wrap;background:var(--deep)"><button type="button" data-v="gbp" aria-pressed="true">GB players</button><button type="button" data-v="gbc" aria-pressed="false">GB courts</button><button type="button" data-v="wc" aria-pressed="false">World courts</button><button type="button" data-v="wp" aria-pressed="false">World players</button></div>
<h3 id="pst-title" style="margin:18px 0 6px">Players in Great Britain</h3>
<div id="pst-chart" style="width:100%;overflow:hidden" aria-hidden="true"></div>
<p class="muted" id="pst-note" style="font-size:.9rem;margin:8px 0 14px"></p>
<div class="gen-nums"><div class="q"><label for="pst-a" style="font-weight:700;display:block">From</label><select id="pst-a" class="search"></select></div>
<div class="q"><label for="pst-b" style="font-weight:700;display:block">To</label><select id="pst-b" class="search"></select></div></div>
<p id="pst-out" aria-live="polite" style="font-weight:700;margin:14px 0 0"></p>
<div class="tbl" style="margin-top:14px"><table><thead><tr><th>Date</th><th>Figure</th></tr></thead><tbody id="pst-rows"></tbody></table></div>
</div></div></section>
<script>window.PST={ps_js};</script>
{AD.format("pst-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How many people play padel in the world?</h2><p class="muted">FIP World Padel Report, 2025 vs 2026 editions.</p></div>
<div class="tbl"><table><thead><tr><th>Measure</th><th>2025 report</th><th>2026 report</th><th>Change</th></tr></thead><tbody>
<tr><td>Players</td><td>Over 35 million</td><td>More than 40 million</td><td>+5 million or more</td></tr>
<tr><td>Courts</td><td>About 77,300</td><td>91,234</td><td>About +14,000 (about +18%)</td></tr>
<tr><td>Countries and territories</td><td>170</td><td>191</td><td>+21</td></tr>
<tr><td>Clubs</td><td>About 24,600</td><td>28,497</td><td>+3,890</td></tr>
<tr><td>FIP tournaments</td><td>290 in 50 countries</td><td>434 in 62 countries</td><td>+144</td></tr>
</tbody></table></div>
<p style="margin-top:14px">The same FIP report puts the yearly spending on padel worldwide at about <strong>€6.8 billion</strong>, with about <strong>€13.1 billion</strong> of total economic output and more than <strong>235,000 jobs</strong>. It also says about <strong>40 new courts</strong> are built every day.</p>
<p class="muted" style="font-size:.9rem">Why do some sites say 20 million? The Playtomic Global Padel Report counted about <strong>19.4 million players</strong> and about 58,300 courts at the end of 2025. It uses a different method from the FIP, so the two totals should not be compared directly. Court growth is our own sum from the two FIP court totals; one outlet printed 20.4%, which does not match its own numbers.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel in Great Britain: players and courts</h2><p class="muted">From the LTA, the governing body for padel in Britain.</p></div>
<div class="tbl"><table><thead><tr><th>Date</th><th>Players</th><th>Courts</th><th>Venues</th></tr></thead><tbody>
<tr><td>2019</td><td>15,000</td><td>68</td><td>-</td></tr>
<tr><td>2021</td><td>89,000</td><td>150</td><td>-</td></tr>
<tr><td>2023</td><td>129,000</td><td>350</td><td>-</td></tr>
<tr><td>End 2024</td><td>Just over 400,000</td><td>870</td><td>293</td></tr>
<tr><td>July 2025</td><td>-</td><td>1,000 (milestone)</td><td>325</td></tr>
<tr><td>End 2025</td><td>860,000</td><td>1,553</td><td>559</td></tr>
<tr><td>May 2026</td><td>1,000,000</td><td>1,825</td><td>551</td></tr>
<tr><td>October 2026</td><td>1,500,000</td><td>2,445</td><td>682</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:16px">{_cards([
    ("Awareness", "57% of people in Britain (about 31 million) knew about padel at the end of 2025, up from 38% a year before. More than 10 million said they wanted to try it."),
    ("Who plays", "The LTA estimates about two-thirds of padel players also play tennis."),
    ("What it costs", "The LTA puts the average off-peak court price at about £7 per person per hour (£27 an hour for a court of four). More on our <a href=\"%s\">padel cost guide</a>." % href("padel-cost.html")),
    ("Competitions", "643 graded (Grade 3 to 5) competitions were sanctioned in 2025, up from 409 in 2024."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel in the United States</h2></div>
<div class="tbl"><table><thead><tr><th>Measure</th><th>Figure</th><th>Source</th></tr></thead><tbody>
<tr><td>People who played in 2025</td><td>1,073,000</td><td>SFIA 2026 Topline Participation Report, via USA Padel</td></tr>
<tr><td>Of those, played 8+ times</td><td>238,000</td><td>Same</td></tr>
<tr><td>Courts</td><td>Just over 1,000 in 31 states (Apr 2026)</td><td>USA Padel</td></tr>
<tr><td>New clubs / courts in 2025</td><td>250 clubs, 330 courts</td><td>Playtomic Global Padel Report 2026</td></tr>
<tr><td>USA Padel club membership growth</td><td>+51.5% in 2025</td><td>USA Padel</td></tr>
<tr><td>Sanctioned open tournaments</td><td>104 in 2025, 255 scheduled in 2026</td><td>USA Padel</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px;font-size:.9rem">USA Padel projects 10,000 courts and more than 10 million players by 2030. That is a forecast, not a count. Most new US clubs are in Florida, Texas and California (Playtomic).</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Is padel the fastest-growing sport?</h2></div>
<div class="card"><p>Padel is often called the fastest-growing sport, but no official body measures every sport the same way, so treat that as a claim. What the numbers do show: in Great Britain the number of players grew about <strong>100 times</strong> from 2019 (15,000) to October 2026 (1.5 million), and courts grew about <strong>36 times</strong> (68 to 2,445). Worldwide, the FIP counted about 18% more courts in one year. Try any pair of dates in the calculator above.</p>
<p style="margin:0">New to the sport? Start with <a href="{href("beginners.html")}">padel for beginners</a>, see <a href="{href("history-of-padel.html")}">where padel came from</a>, or what a <a href="{href("padel-court-cost.html")}">padel court costs to build</a>.</p></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Use these padel statistics</h2><p class="muted">Writing an article, a club plan or a school project? You are welcome to use these figures. Please cite the original body and link this page.</p></div>
<div class="card"><p id="pst-cite" style="font-size:.95rem;margin:0 0 12px">{e(PS_CITE)}</p><button type="button" class="btn" id="pst-copy">Copy citation</button> <span id="pst-copied" class="muted" aria-live="polite"></span></div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 30 Nov 2026: FIP World Padel Report 2026 as reported by The Padel Paper (14 Oct 2026) and Actu Padel (15 Oct 2026) (players, courts, clubs, countries, tournaments, men/women split, economic figures, 2025 comparison); LTA Padel news releases of 12 May 2025 (400,000 players, 2019 to 2023 players), 17 July 2025 (1,000 courts; courts 2019 to 2023), 25 March 2026 (860,000 players; end 2024 and end 2025 courts and venues; awareness; prices; competitions), 15 May 2026 (1,000,000 players; 1,825 courts) and 20 October 2026 (1.5 million players; 2,445 courts at 682 venues); USA Padel 'Padel surpasses one million players in the United States' (13 Apr 2026, SFIA 2026 Topline Participation Report); Club + Resort Business on the Playtomic Global Padel Report 2026 (29 May 2026). The 2025 club total (about 24,600) is our own sum: 28,497 minus 3,890. The FIP primary page did not load for us, so world figures rely on two outlets that agree.</p></div></section>'''
ps_faq = [
    ("How many people play padel in the world?", "More than 40 million, according to the FIP World Padel Report 2026, up from over 35 million in the 2025 report. Playtomic's own report counted about 19.4 million at the end of 2025 with a different method."),
    ("How many padel courts are there in the world?", "The FIP World Padel Report 2026 counts 91,234 courts in 191 countries and territories, about 14,000 more than a year earlier, and 28,497 clubs."),
    ("How many people play padel in the UK?", "The LTA said on 20 October 2026 that 1.5 million people now play padel in Britain, up from 860,000 at the end of 2025 and about 400,000 at the end of 2024."),
    ("How many padel courts are in the UK?", "2,445 courts at 682 venues in October 2026, according to the LTA. Britain passed 1,000 courts in July 2025 and had 68 in 2019."),
    ("How many people play padel in the US?", "About 1,073,000 Americans played padel in 2025, according to the SFIA 2026 Topline Participation Report reported by USA Padel. 238,000 of them played 8 times or more."),
    ("Is padel growing?", "Yes. Worldwide the FIP counted about 18% more courts in a year. In Great Britain players went from 15,000 in 2019 to 1.5 million in October 2026, and courts from 68 to 2,445."),
    ("Are more men or women playing padel?", "The FIP World Padel Report 2026 gives a split of 53% men and 47% women."),
]
page("padel-statistics.html", "Padel Statistics 2026: Players, Courts and Growth",
     "Padel statistics 2026: 40M+ players and 91,234 courts worldwide (FIP), 1.5M players and 2,445 courts in Britain (LTA), 1.07M in the US. Growth chart.",
     ps, ps_faq, "Padel statistics 2026")
DEMAND_PAGES += ["padel-statistics.html"]

exec((ROOT / "demand30.py").read_text())
