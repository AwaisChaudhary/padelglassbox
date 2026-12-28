# ---------- PRO PADEL 2027 CATEGORY HUB (growth strategist 28 Nov) ----------
# Evidence: autocomplete "premier padel 2027 schedule|calendario|london|tickets|dates|miami", "premier padel calendar 2026|calendario 2027|schedule"; Trends 7d "Premier Padel" topic +850% (28 Nov).
# Sources checked 28 Nov 2026: padeli.com (2027 calendar not published, last checked 28 Oct; 2025 calendar out 23 Dec 2024, 2026 around 18 Dec 2025);
# padelfip.com 18 Dec 2025 + padeladdict + Red Bull (2026: 26 tournaments, 18 countries, Riyadh P1 opener 9 Feb);
# padelfip.com 11 Aug 2026 + 21 Oct 2026 + sportcal (Hexagon World Series 2027: Madrid 21-24 Jan at Caja Magica, North America March, Scandinavia June, Abu Dhabi 21-24 Oct, eight teams);
# miamipremierpadel.com (official event site: Miami P1, March 2027, Miami Beach Convention Center); padelfip.com 11 Jun 2026 (2027 changes: more ranking points in opening rounds).
# 28 Dec 2026 competitor watch: full 2027 calendar published 22 Dec 2026. Sources: ESPN (22 Dec, full table with dates), Gulf Times (22 Dec, all 25 stops + categories), Gulf News (24 Dec),
# Abu Dhabi Media Office (24 Dec: Abu Dhabi P1 15-21 Feb, Finals 6-12 Dec), Diari de Tarragona (24 Dec: Abu Dhabi, Gijon, Qatar, Munich, Durban, Finals, Portugal ICC dates), Padel Magazine (23 Nov: Brussels, Bordeaux, Paris).
# Row: (start, end, event, tier, city, country, check) ; check 2 = exact days in 2+ sources, 1 = exact days in one source (stop/tier/month confirmed by a second).
PP27_CAL = [
    ("15 Feb", "21 Feb", "Abu Dhabi P1", "P1", "Abu Dhabi", "UAE", 2, "Season opener; first Premier Padel event in Abu Dhabi"),
    ("1 Mar", "7 Mar", "Gijón P2", "P2", "Gijón", "Spain", 2, "Palacio de Deportes de La Guía"),
    ("15 Mar", "21 Mar", "Cancún P2", "P2", "Cancún", "Mexico", 1, ""),
    ("22 Mar", "28 Mar", "Miami P1", "P1", "Miami", "USA", 2, "Miami Beach Convention Center"),
    ("5 Apr", "10 Apr", "Qatar Major", "Major", "Doha", "Qatar", 2, "First Major of the year"),
    ("12 Apr", "17 Apr", "NewGiza P2", "P2", "NewGiza (Cairo)", "Egypt", 1, ""),
    ("19 Apr", "25 Apr", "Brussels P2", "P2", "Brussels", "Belgium", 2, "Padel Magazine lists it from 18 April"),
    ("3 May", "9 May", "Asunción P2", "P2", "Asunción", "Paraguay", 1, "Back to back with Buenos Aires"),
    ("10 May", "16 May", "Buenos Aires P1", "P1", "Buenos Aires", "Argentina", 1, "Manu Ginóbili is the promoter"),
    ("31 May", "6 Jun", "Italy Major", "Major", "Rome", "Italy", 2, "Foro Italico; earlier reports said from 30 May"),
    ("14 Jun", "20 Jun", "Bordeaux P2", "P2", "Bordeaux", "France", 2, ""),
    ("28 Jun", "4 Jul", "Valladolid P2", "P2", "Valladolid", "Spain", 1, ""),
    ("12 Jul", "18 Jul", "Valencia P1", "P1", "Valencia", "Spain", 1, ""),
    ("19 Jul", "25 Jul", "Germany P2", "P2", "Munich", "Germany", 2, "New: SAP Garden, moves from Düsseldorf"),
    ("2 Aug", "8 Aug", "London P1", "P1", "London", "UK", 1, "Second year in London"),
    ("30 Aug", "5 Sep", "Madrid P1", "P1", "Madrid", "Spain", 2, ""),
    ("6 Sep", "12 Sep", "Paris Major", "Major", "Paris", "France", 2, "Roland-Garros; Padel Magazine lists it from 5 September"),
    ("20 Sep", "26 Sep", "Málaga P1", "P1", "Málaga", "Spain", 1, "Moves from July to September"),
    ("27 Sep", "3 Oct", "Rotterdam P2", "P2", "Rotterdam", "Netherlands", 1, ""),
    ("4 Oct", "10 Oct", "Milan P1", "P1", "Milan", "Italy", 1, ""),
    ("25 Oct", "31 Oct", "Durban P1", "P1", "Durban", "South Africa", 2, "New: first Premier Padel event in South Africa's Durban"),
    ("1 Nov", "7 Nov", "FIP World Cup Pairs", "World Cup", "Kuwait", "Kuwait", 1, "Returns to Kuwait"),
    ("8 Nov", "14 Nov", "Dubai P1", "P1", "Dubai", "UAE", 1, ""),
    ("22 Nov", "28 Nov", "Mexico Major", "Major", "Acapulco", "Mexico", 1, "Last Major of the year"),
    ("6 Dec", "12 Dec", "Premier Padel Finals", "Finals", "Barcelona", "Spain", 2, "Top pairs of the season"),
]
assert len(PP27_CAL) == 25
_pp27_countries = {}
for _r in PP27_CAL:
    _pp27_countries[_r[5]] = _pp27_countries.get(_r[5], 0) + 1
assert len(_pp27_countries) == 16
assert [sum(1 for r in PP27_CAL if r[3] == t) for t in ('Major', 'P1', 'P2')] == [4, 10, 9]
_pp27_n2 = sum(1 for _r in PP27_CAL if _r[6] == 2)
_pp27_months = {}
for _r in PP27_CAL:
    _m = _r[0].split()[1]
    _pp27_months[_m] = _pp27_months.get(_m, 0) + 1
_pp27_rows = "".join(
    f'<tr><td>{a} to {b}</td><td><strong>{ev}</strong></td><td>{tier}</td><td>{city}, {ctry}</td><td>{"Dates in 2+ sources" if ck == 2 else "Dates in 1 source"}</td><td>{note}</td></tr>'
    for a, b, ev, tier, city, ctry, ck, note in PP27_CAL)
_pp27_ctry_rows = "".join(f'<tr><td>{c}</td><td>{n}</td><td>{", ".join(r[2] for r in PP27_CAL if r[5] == c)}</td></tr>'
    for c, n in sorted(_pp27_countries.items(), key=lambda x: (-x[1], x[0])))
_MN = {"Jan": "January", "Feb": "February", "Mar": "March", "Apr": "April", "May": "May", "Jun": "June", "Jul": "July", "Aug": "August", "Sep": "September", "Oct": "October", "Nov": "November", "Dec": "December"}
_pp27_top = max(_pp27_months.values())
_pp27_busy = [_MN[m] for m in _MN if _pp27_months.get(m) == _pp27_top]
pp = f'''<header class="hero"><div class="wrap"><h1>Premier Padel 2027 calendar: all 25 tournaments and dates.</h1>
<p class="lead">The full 2027 pro padel season, in date order, with what we could confirm in more than one place and our own count by country and month.</p>
{quick("The <strong>Premier Padel 2027 calendar has 25 tournaments in 16 countries</strong>, published on 22 December 2026. It opens with the <strong>Abu Dhabi P1 on 15 to 21 February</strong> and ends with the <strong>Finals in Barcelona on 6 to 12 December</strong>. The four Majors are <strong>Qatar (5 to 10 April), Rome (31 May to 6 June), Paris (6 to 12 September) and Mexico (22 to 28 November)</strong>. New stops: Abu Dhabi, Munich and Durban.", "28 Dec 2026")}</div></header>
<section id="calendar"><div class="wrap"><div class="sh"><h2>Premier Padel 2027 full calendar</h2><p class="muted">In date order, all dates 2027. Checked 28 Dec 2026. "Dates in 2+ sources" means at least two separate outlets give the same week; "Dates in 1 source" means the stop and its tier are confirmed by a second outlet but the exact days so far come from one. Check with the organiser before you book travel.</p></div>
<div class="tbl"><table><thead><tr><th>Dates</th><th>Event</th><th>Tier</th><th>Where</th><th>How sure</th><th>Note</th></tr></thead><tbody>
{_pp27_rows}
</tbody></table></div>
<p class="muted" style="margin-top:14px">{_pp27_n2} of the 25 have the same dates in at least two sources. Not part of the 25: the first FIP Intercontinental Cup, in Portugal on 24 to 30 May 2027 (Diari de Tarragona; Gulf Times and Gulf News say May).</p></div></section>
<section style="padding-top:0" id="by-country"><div class="wrap"><div class="sh"><h2>Which countries host Premier Padel in 2027?</h2><p class="muted">Our count from the calendar above.</p></div>
<div class="tbl"><table><thead><tr><th>Country</th><th>Events</th><th>Which</th></tr></thead><tbody>{_pp27_ctry_rows}</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Spain still leads</h3><p>{_pp27_countries["Spain"]} of the 25 events are in Spain, including the Finals. No other country has more than two.</p></div>
<div class="card"><h3>Busiest months</h3><p>{", ".join(_pp27_busy[:-1]) + " and " + _pp27_busy[-1] if len(_pp27_busy) > 1 else _pp27_busy[0]} each have {_pp27_top} events (counted by start date). January has none: the year starts with the Hexagon Cup team event in Madrid before the tour opens in Abu Dhabi.</p></div>
<div class="card"><h3>Travelling to watch?</h3><p>Two pairs of events run in back-to-back weeks in the same region: Cancún then Miami in March, and Asunción then Buenos Aires in May. Madrid and the Paris Major also follow each other at the start of September.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Hexagon World Series 2027 dates</h2><p class="muted">A team competition with eight teams, run under FIP. It is separate from the Premier Padel ranking tournaments, but it sits on the same calendar.</p></div>
<div class="tbl"><table><thead><tr><th>Event</th><th>Dates</th><th>Where</th><th>Status</th></tr></thead><tbody>
<tr><td>Hexagon Cup Madrid</td><td>21 to 24 January 2027</td><td>Caja Mágica, Madrid, Spain</td><td>Confirmed by FIP</td></tr>
<tr><td>North America</td><td>March 2027</td><td>City TBC</td><td>Confirmed by FIP</td></tr>
<tr><td>Scandinavia</td><td>June 2027</td><td>City TBC</td><td>Confirmed by FIP</td></tr>
<tr><td>Abu Dhabi</td><td>21 to 24 October 2027</td><td>Abu Dhabi, UAE</td><td>Confirmed by FIP</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What is the Hexagon World Series 2027 and how does the format work?</h2></div>
<div class="grid">
<div class="card"><h3>Eight teams, four events</h3><p>Madrid (21 to 24 January), North America (March), Scandinavia (June) and the finale in Abu Dhabi (21 to 24 October). Each event now runs over four days instead of five. One season ranking links all four, and the overall champion is crowned in Abu Dhabi.</p></div>
<div class="card"><h3>Men and women count the same</h3><p>Each team has one men's pair and one women's pair. Every team clash is one men's match and one women's match with equal weight, and FIP says prize money is equal. Seven teams are named so far, including AD/vantage (2024 and 2026 champions), KRÜ Padel (2025 champions), the Rafa Nadal Academy team and the new UAE team Dalma.</p></div>
<div class="card"><h3>Super tie-breaks, not sets</h3><p>Matches are the best of five super tie-breaks. The first four go to 10 points and a deciding fifth to 6. At 10-10 the <a href="{href("golden-point-star-point.html")}">Star Point</a> decides it. Teams play in two groups of four, then a final round by group place. Points per event: 25 for the winner, then 18, 15, 12, 9, 6, 3 and 0.</p></div>
</div></div></section>
{AD.format("pp27-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How the Premier Padel tour works</h2></div>
<div class="grid">
<div class="card"><h3>Four tiers</h3><p>Majors are the top events (four a season, 2,000 points for the winners), then P1 and P2 tournaments. In 2027 that is 4 Majors, 10 P1s and 9 P2s, plus the FIP World Cup Pairs and the Finals. The season ends with the Finals for the top eight pairs. See <a href="{href("padel-rankings.html")}">padel rankings explained</a>.</p></div>
<div class="card"><h3>How big is the tour?</h3><p>2027 has 25 tournaments in 16 countries, one fewer event and two fewer countries than 2026 (26 in 18, opened by the Riyadh P1 on 9 February). Abu Dhabi, Munich and Durban are new for 2027.</p></div>
<div class="card"><h3>What changes in 2027?</h3><p>More ranking points for the early rounds, 21 results counted instead of 22, and new limits on top players entering lower FIP events. Details just below.</p></div>
</div></div></section>
<section style="padding-top:0" id="changes-2027"><div class="wrap"><div class="sh"><h2>What changes in pro padel in 2027?</h2><p class="muted">Announced by Premier Padel and FIP on 10 June 2026 in Rome. They were "outlined" for 2027, so small details may still change.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Change</th><th scope="col">2026</th><th scope="col">2027</th></tr></thead><tbody>
<tr><td>Results that count in the ranking</td><td>Best 22</td><td>Best 21</td></tr>
<tr><td>Major quarter-final</td><td>360 points</td><td>380 points</td></tr>
<tr><td>Major round of 16 / 32 / 64</td><td>180 / 90 / 35</td><td>200 / 100 / 50</td></tr>
<tr><td>P1 semi-final / quarter-final</td><td>360 / 180</td><td>380 / 200</td></tr>
<tr><td>P1 round of 16 / 32 / 64</td><td>90 / 45 / 22</td><td>110 / 55 / 35</td></tr>
<tr><td>P2 final / semi-final / quarter-final</td><td>360 / 180 / 90</td><td>380 / 200 / 110</td></tr>
<tr><td>P2 round of 16 / 32</td><td>45 / 22</td><td>55 / 35</td></tr>
<tr><td>Winners' points (Major 2,000, P1 1,000, P2 600)</td><td colspan="2">No change</td></tr>
</tbody></table></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt mt-plain"><thead><tr><th scope="col">CUPRA FIP Tour event</th><th scope="col">Men who can't enter</th><th scope="col">Women who can't enter</th></tr></thead><tbody>
<tr><td>FIP Gold</td><td>Ranked 1 to 4 (5 to 16 only with a wildcard)</td><td>Ranked 1 to 4 (5 to 16 only with a wildcard)</td></tr>
<tr><td>FIP Silver</td><td>Ranked 1 to 24</td><td>Ranked 1 to 20</td></tr>
<tr><td>FIP Bronze</td><td>Ranked 1 to 50</td><td>Ranked 1 to 40</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Why fewer results count</h3><p>Counting 21 results instead of 22 gives top players a little more room to skip an event and rest. Players' representatives asked for it on health and schedule grounds; some commentators called the change small.</p></div>
<div class="card"><h3>Two events in one week</h3><p>A player may enter two FIP-run events in the same week only with the same partner and with direct entry to the main draw of the FIP Tour event. The two results are averaged, and if the average is lower than the Premier Padel result, the Premier Padel points stand.</p></div>
<div class="card"><h3>Qualifying draws</h3><p>The men's qualifying draw at Premier Padel events will be the same size as the women's. No numbers have been published yet.</p></div>
</div>
<p class="muted" style="margin-top:12px">Work out what a run is worth under the old and new points with the <a href="{href("padel-rankings.html")}">padel rankings calculator</a>. The scoring of matches (golden point, Star Point) is not part of these changes.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Before 2027 starts</h2></div>
<p>The 2026 season ended with the <a href="{href("premier-padel-finals.html")}">Premier Padel Finals in Barcelona</a>, 10 to 13 December 2026. The last Major of the year was in Acapulco: see <a href="{href("premier-padel-mexico-major.html")}">Premier Padel Mexico Major 2026</a>. New to watching? Learn how scoring works, including the golden point, in <a href="{href("golden-point-star-point.html")}">golden point and star point</a>, and the basics in our <a href="{href("rules.html")}">padel rules</a> guide. Where to stream it: <a href="{href("how-to-watch-premier-padel.html")}">how to watch Premier Padel</a>.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources: 2027 calendar checked 28 Dec 2026 in ESPN ("El calendario completo de la temporada 2027 de Premier Padel", 22 Dec 2026: every date), Gulf Times (22 Dec 2026: all 25 stops, tiers, 16 countries), Gulf News (24 Dec 2026), Abu Dhabi Media Office (24 Dec 2026: Abu Dhabi P1 and Finals dates), Diari de Tarragona (24 Dec 2026: Abu Dhabi, Gijón, Qatar, Munich, Durban, Finals and Portugal dates) and Padel Magazine (23 Nov 2026: Brussels, Bordeaux and Paris). Earlier dates for Gijón, Miami, Rome and Madrid: Actu Padel, PadelReview and Radio Mitre (Dec 2026). The country and month counts are ours. 2027 changes checked 4 Dec 2026 on Premier Padel "Premier Padel and FIP outline 2027 changes to support player welfare and sustainable growth" (10 Jun 2026), Padel Addict (10 Jun 2026) and Padel Magazine (12 and 16 Jun 2026), which agree on every number. Other facts checked 28 Nov 2026: FIP (2026 calendar announcement, Hexagon World Series 2027 announcements, 2027 ranking changes), Red Bull and Padel Addict (2026 calendar), Sportcal (Hexagon 2027, 12 Aug 2026), FIP 21 Oct 2026 (Hexagon 2027 format, teams and points), Padeli (2027 calendar status), Miami Premier Padel official site. We have no link with Premier Padel or FIP.</p></div></section>'''
pp_faq = [
    ("When does the 2027 Premier Padel season start?", "The first Premier Padel event of 2027 is the Abu Dhabi P1, 15 to 21 February 2027. Before that, the Hexagon Cup team event is in Madrid on 21 to 24 January."),
    ("How many tournaments are on the Premier Padel tour in 2027?", "25 tournaments in 16 countries: 4 Majors, 10 P1s, 9 P2s, the FIP World Cup Pairs in Kuwait and the Finals in Barcelona. Spain hosts 6 of them."),
    ("When are the Premier Padel Majors in 2027?", "Qatar Major 5 to 10 April, Italy Major in Rome 31 May to 6 June (Foro Italico), Paris Major 6 to 12 September (Roland-Garros) and Mexico Major in Acapulco 22 to 28 November."),
    ("When and where are the Premier Padel Finals 2027?", "In Barcelona, 6 to 12 December 2027."),
    ("Is there a Premier Padel event in Miami in 2027?", "Yes. The Miami P1 is 22 to 28 March 2027 at the Miami Beach Convention Center, the week after the Cancún P2."),
    ("Where is the Germany Premier Padel P2 in 2027?", "In Munich, at the SAP Garden, 19 to 25 July 2027. It moves from Düsseldorf."),
    ("Is there a Premier Padel event in London in 2027?", "Yes, a London P1 on 2 to 8 August 2027, its second year on the tour."),
    ("What is the Hexagon Cup format?", "In 2027 the Hexagon World Series has eight teams, each with a men's and a women's pair. Matches are the best of five super tie-breaks (four to 10 points, a fifth to 6), with the Star Point at 10-10. Four events (Madrid, North America, Scandinavia, Abu Dhabi) count towards one season ranking."),
    ("What are the Premier Padel ranking changes for 2027?", "From 2027 the ranking counts each player's best 21 results instead of 22, and early rounds give more points (for example a Major quarter-final goes from 360 to 380 points and a P1 round of 16 from 90 to 110). Winners' points don't change."),
    ("Where can I watch Premier Padel?", "In 2026, Red Bull TV showed every event from the quarter-finals on, and earlier rounds were on Premier Padel's YouTube channel. In Latin America, ESPN says the 2027 Majors are live on Disney+. See our how-to-watch page for the latest."),
]
page("premier-padel-2027.html", "Premier Padel 2027 Calendar: All 25 Tournaments and Dates",
     "Premier Padel 2027 calendar: all 25 events in 16 countries, from Abu Dhabi (15 Feb) to the Barcelona Finals (6-12 Dec), with the 4 Majors and how sure each date is.",
     pp, pp_faq, "Premier Padel 2027")
DEMAND_PAGES += ["premier-padel-2027.html"]
exec((ROOT / "demand18.py").read_text())
