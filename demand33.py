# ---------------- DEMAND RUN 37 (30 Nov 2026): FIP Padel World Cup 2026 results + past winners; best padel players of all time ----------------
# Executed from demand32.py (shares page(), quick(), href(), e(), AD, _bq2, _cards).
# Demand: 'padel world cup 2026 results' (Red Bull results page in 7 locales, Peninsula, Kuwait Times, Qatar Tribune, News of Bahrain,
# padelspeak): 0 pages on our site mention the World Cup. 'best padel player in the world' / 'best padel players of all time'
# ('best padel' autocomplete #1 and #5, P12 open since 25 Nov; LTA Padel + Red Bull 'greatest of all time' articles in 3+ locales).

# ---------- 1. FIP PADEL WORLD CUP ----------
_wc_m = [
    ("1", "Goñi / Lebrón (Spain)", "Di Nenno / Augsburger (Argentina)", "5-7 7-5 6-2", "Spain"),
    ("2", "Navarro / Sanz (Spain)", "Tapia / Chingotto (Argentina)", "1-6 2-6", "Argentina"),
    ("3", "Coello / Nieto (Spain)", "Alfonso / Libaak (Argentina)", "6-3 6-2", "Spain"),
]
_wc_w = [
    ("1", "Sánchez / Ustero (Spain)", "Osoro / Fassio (Argentina)", "6-3 6-3", "Spain"),
    ("2", "Triay / Josemaría (Spain)", "Brea / Jensen (Argentina)", "6-2 6-7 6-3", "Spain"),
    ("3", "Not played", "", "", "Spain had already won 2-0"),
]
def _wc_rows(rows):
    return "".join(f'<tr><td>{n}</td><td>{e(a)}</td><td>{e(b)}</td><td>{e(s)}</td><td>{e(w)}</td></tr>' for n, a, b, s, w in rows)

def _tie_match(n):
    return f'''<div class="card" style="padding:16px 18px"><h3 style="margin-bottom:8px">Match {n}</h3>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px">
<label class="muted" style="font-size:.85rem">Set 1<input class="search" id="wt-{n}-1" inputmode="numeric" placeholder="6-4" style="width:100%;margin:4px 0 0"></label>
<label class="muted" style="font-size:.85rem">Set 2<input class="search" id="wt-{n}-2" inputmode="numeric" placeholder="3-6" style="width:100%;margin:4px 0 0"></label>
<label class="muted" style="font-size:.85rem">Set 3<input class="search" id="wt-{n}-3" inputmode="numeric" placeholder="" style="width:100%;margin:4px 0 0"></label>
</div></div>'''

# Men's national-team roll of honour: FIP "FIP World Cup Teams Men" (padelfip.com/roll-of-honour-world/, read 12 Dec 2026)
_wc_hist = [
    (2026, "Doha, Qatar", "Spain", "Argentina", "Portugal"), (2024, "Doha, Qatar", "Argentina", "Spain", "Portugal"),
    (2022, "Dubai, UAE", "Argentina", "Spain", "France"), (2021, "Doha, Qatar", "Spain", "Argentina", "Brazil"),
    (2018, "Asunción, Paraguay", "", "", "Brazil"), (2016, "Cascais, Portugal", "Argentina", "Spain", "Brazil"),
    (2014, "Palma de Mallorca, Spain", "Argentina", "Spain", "Paraguay"), (2012, "Riviera Maya, Mexico", "Argentina", "Brazil", "Paraguay"),
    (2010, "Riviera Maya, Mexico", "Spain", "Argentina", "Brazil"), (2008, "Calgary, Canada", "Spain", "Argentina", "Brazil"),
    (2006, "Murcia, Spain", "Argentina", "Brazil", "Spain"), (2004, "Buenos Aires, Argentina", "Argentina", "Spain", "Brazil"),
    (2002, "Mexico City, Mexico", "Argentina", "Spain", "Brazil"), (2000, "Toulouse, France", "Argentina", "Spain", "Brazil"),
    (1998, "Mar del Plata, Argentina", "Spain", "Argentina", "Brazil"), (1996, "Madrid, Spain", "Argentina", "Spain", "Brazil"),
    (1994, "Mendoza, Argentina", "Argentina", "Spain", "Uruguay"), (1992, "Madrid and Seville, Spain", "Argentina", "Spain", "Uruguay"),
]
def _wc_medals():
    m = {}
    for y, h, g, s_, b in _wc_hist:
        for k, c in enumerate((g, s_, b)):
            if c: m.setdefault(c, [0, 0, 0])[k] += 1
    return sorted(m.items(), key=lambda kv: (-kv[1][0], -kv[1][1], -kv[1][2], kv[0]))
def _wc_hist_rows():
    out = ""
    for y, h, g, s_, b in _wc_hist:
        gg = e(g) if g else "Final not played"
        ss = e(s_) if s_ else "Final not played"
        out += f'<tr data-g="{e(g)}" data-s="{e(s_)}" data-b="{e(b)}" data-y="{y}"><th scope="row">{y}</th><td>{e(h)}</td><td>{gg}</td><td>{ss}</td><td>{e(b)}</td></tr>'
    return out
def _wc_medal_rows():
    return "".join(f'<tr><th scope="row">{e(c)}</th><td>{v[0]}</td><td>{v[1]}</td><td>{v[2]}</td><td>{sum(v)}</td></tr>' for c, v in _wc_medals())
def _wc_cbtns():
    return "".join(f'<button type="button" class="opt" data-v="{e(c)}" aria-pressed="false">{e(c)}</button>' for c, v in _wc_medals())

# 18 Dec 2026 striking distance 3rd pass: 2026 road to the final (FIP day reports, padelfip.com, 4-5 Nov 2026)
_wc_groups = {
    "m": [("A", ["Argentina", "Netherlands", "France", "Australia"]), ("B", ["Spain", "Sweden", "Paraguay", "UAE"]),
          ("C", ["Portugal", "Germany", "Chile", "Qatar"]), ("D", ["Italy", "Brazil", "Mexico", "USA"])],
    "w": [("A", ["Spain", "Brazil", "Great Britain", "Germany"]), ("B", ["Argentina", "France", "Belgium", "Chile"]),
          ("C", ["Italy", "Sweden", "Indonesia", "Egypt"]), ("D", ["Netherlands", "Portugal", "USA", "Paraguay"])],
}
_wc_qf = {
    "m": [("Argentina", "Germany", "3-0"), ("Italy", "Sweden", "2-0"), ("Spain", "Brazil", "2-0"), ("Portugal", "Netherlands", "2-0")],
    "w": [("Spain", "Sweden", "3-0"), ("France", "Netherlands", "2-0"), ("Argentina", "Portugal", "3-0"), ("Italy", "Brazil", "2-0")],
}
# Path per team after the groups (winner first in each line). Only results in our sources; unknown = not listed.
_wc_after = {
    "m": {
        "Spain": ["Quarter-final: beat Brazil 2-0", "Semi-final: beat Portugal", "Final: beat Argentina 2-1", "Finished 1st (gold)"],
        "Argentina": ["Quarter-final: beat Germany 3-0", "Semi-final: beat Italy", "Final: lost to Spain 1-2", "Finished 2nd (silver)"],
        "Portugal": ["Quarter-final: beat the Netherlands 2-0", "Semi-final: lost to Spain", "Third-place tie: beat Italy 2-1", "Finished 3rd (bronze)"],
        "Italy": ["Quarter-final: beat Sweden 2-0", "Semi-final: lost to Argentina", "Third-place tie: lost to Portugal 1-2", "Finished 4th"],
        "Sweden": ["Quarter-final: lost to Italy 0-2 (first top-8 finish)", "Places 5-8: beat Germany", "Fifth-place tie: beat Brazil 2-0", "Finished 5th"],
        "Brazil": ["Quarter-final: lost to Spain 0-2", "Places 5-8: beat the Netherlands", "Fifth-place tie: lost to Sweden 0-2", "Finished 6th"],
        "Netherlands": ["Quarter-final: lost to Portugal 0-2 (first quarter-final)", "Places 5-8: lost to Brazil", "Seventh-place tie: beat Germany 2-0", "Finished 7th"],
        "Germany": ["Quarter-final: lost to Argentina 0-3 (first quarter-final)", "Places 5-8: lost to Sweden", "Seventh-place tie: lost to the Netherlands 0-2", "Finished 8th"],
        "France": ["Places 9-16: played Qatar", "Ninth-place tie: beat Paraguay 2-0", "Finished 9th"],
        "Paraguay": ["Places 9-16: played the USA", "Ninth-place tie: lost to France 0-2", "Finished 10th"],
        "Qatar": ["Places 9-16: lost to France"], "USA": ["Places 9-16: lost to Paraguay"],
        "Mexico": ["Places 9-16: played the UAE (result not in our sources)"], "UAE": ["Places 9-16: played Mexico (result not in our sources)"],
        "Chile": ["Places 9-16: played Australia (result not in our sources)"], "Australia": ["Places 9-16: played Chile (result not in our sources)"],
    },
    "w": {
        "Spain": ["Quarter-final: beat Sweden 3-0", "Semi-final: beat France", "Final: beat Argentina 2-0", "Finished 1st (gold, 7th title in a row)"],
        "Argentina": ["Quarter-final: beat Portugal 3-0", "Semi-final: beat Italy", "Final: lost to Spain 0-2", "Finished 2nd (silver)"],
        "Italy": ["Quarter-final: beat Brazil 2-0", "Semi-final: lost to Argentina", "Third-place tie: beat France 2-0", "Finished 3rd (bronze)"],
        "France": ["Quarter-final: beat the Netherlands 2-0", "Semi-final: lost to Spain", "Third-place tie: lost to Italy 0-2", "Finished 4th"],
        "Sweden": ["Quarter-final: lost to Spain 0-3", "Places 5-8: played the Netherlands (result not in our sources)"],
        "Netherlands": ["Quarter-final: lost to France 0-2", "Places 5-8: played Sweden (result not in our sources)"],
        "Portugal": ["Quarter-final: lost to Argentina 0-3", "Places 5-8: played Brazil (result not in our sources)"],
        "Brazil": ["Quarter-final: lost to Italy 0-2", "Places 5-8: played Portugal (result not in our sources)"],
        "Great Britain": ["Places 9-16: played Egypt (result not in our sources)"], "Egypt": ["Places 9-16: played Great Britain (result not in our sources)"],
        "USA": ["Places 9-16: played Chile (result not in our sources)"], "Chile": ["Places 9-16: played the USA (result not in our sources)"],
        "Belgium": ["Places 9-16: played Paraguay (result not in our sources)"], "Paraguay": ["Places 9-16: played Belgium (result not in our sources)"],
        "Indonesia": ["Places 9-16: played Germany (result not in our sources)"], "Germany": ["Places 9-16: played Indonesia (result not in our sources)"],
    },
}
# 24 Dec 2026 striking distance 4th pass: how each team reached Doha (FIP 13 Jul, 22 Sep, 26 Sep, 29-30 Oct 2026; Tennis Tonic; LTA Padel)
_WC_TOP9 = "Automatic place: top nine at the 2024 World Cup"
_wc_q = {
    "m": {**{c: _WC_TOP9 for c in ["Argentina", "Spain", "Portugal", "Italy", "UAE", "Brazil", "France", "Chile", "Sweden"]},
          "Qatar": "Automatic place: host nation",
          "USA": "Qualifier in Toronto (31 Jul-2 Aug): one of the two men's places",
          "Mexico": "Qualifier in Toronto (31 Jul-2 Aug): one of the two men's places",
          "Paraguay": "Qualifier in Asunción (20-22 Aug): won the one men's place, beating Uruguay 3-0",
          "Germany": "Qualifier in Madrid (22-26 Sep): beat Great Britain 2-1 in the deciding tie",
          "Netherlands": "Qualifier in Madrid (22-26 Sep): beat Belgium in the deciding tie",
          "Australia": "Qualifier in Kuwait City (26-30 Oct): beat Egypt 2-1 in the final, winning the last match 7-6 7-5"},
    "w": {**{c: _WC_TOP9 for c in ["Spain", "Argentina", "Italy", "Portugal", "Netherlands", "Sweden", "France", "Brazil", "Belgium"]},
          "USA": "Qualifier in Toronto (31 Jul-2 Aug): won the one women's place",
          "Paraguay": "Qualifier in Asunción (20-22 Aug): topped the group, beating Venezuela 3-0",
          "Chile": "Qualifier in Asunción (20-22 Aug): second place, ahead of Uruguay and Venezuela on matches won",
          "Germany": "Qualifier in Madrid (22-26 Sep): beat Denmark 2-1 in the deciding tie",
          "Great Britain": "Qualifier in Madrid (22-26 Sep): beat Poland 2-0 and did not lose a tie",
          "Indonesia": "Qualifier in Kuwait City (26-30 Oct): beat Japan 2-1",
          "Egypt": "Qualifier in Kuwait City (26-30 Oct): beat Tunisia 2-0"},
}
# Teams that played a qualifier but missed Doha (deciding ties only, as reported by the FIP)
_wc_miss = {
    "Great Britain": {"m": "Missed out: lost the deciding tie to Germany 1-2 in the Madrid qualifier (two matches went to a third set)."},
    "Belgium": {"m": "Missed out: lost the deciding tie to the Netherlands in the Madrid qualifier."},
    "Egypt": {"m": "Missed out: lost the Kuwait qualifier final to Australia 1-2 after winning the first match."},
    "Qatar": {"w": "Listed by the FIP as host in July 2026, but not in the women's groups in Doha. The two women's places from the Kuwait qualifier went to Indonesia and Egypt. The FIP reports we read do not explain the change."},
    "Denmark": {"w": "Missed out: lost the deciding tie to Germany 1-2 in the Madrid qualifier."},
    "Poland": {"w": "Missed out: lost the deciding tie to Great Britain 0-2 in the Madrid qualifier."},
    "Japan": {"w": "Missed out: lost to Indonesia 1-2 in the Kuwait qualifier."},
    "Tunisia": {"w": "Missed out: lost to Egypt 0-2 in the Kuwait qualifier."},
    "Uruguay": {"m": "Missed out: lost to Paraguay 0-3 in the Asunción qualifier.", "w": "Missed out: level on points with Chile in Asunción, but behind on matches won."},
    "Venezuela": {"w": "Missed out: lost to Paraguay 0-3 in Asunción and finished behind Chile on matches won."},
}
def _wc_path_data():
    d = {}
    for ev in ("m", "w"):
        for g, teams in _wc_groups[ev]:
            for i, t in enumerate(teams):
                d.setdefault(t, {})[ev] = {"g": g, "p": i + 1, "mates": [x for x in teams if x != t], "after": _wc_after[ev].get(t, []), "q": _wc_q[ev].get(t, "")}
    for t, mm in _wc_miss.items():
        d.setdefault(t, {})["miss"] = mm
    return d
def _wc_group_rows(ev):
    return "".join(f'<tr><th scope="row">{g}</th>' + "".join(f'<td>{e(t)}</td>' for t in teams) + '</tr>' for g, teams in _wc_groups[ev])
def _wc_qf_rows():
    out = ""
    for (a, b, sc), (c, d_, sc2) in zip(_wc_qf["m"], _wc_qf["w"]):
        out += f'<tr><td>{e(a)} {sc} {e(b)}</td><td>{e(c)} {sc2} {e(d_)}</td></tr>'
    return out
_WCP_JSON = json.dumps(_wc_path_data(), ensure_ascii=False).replace("'", "&#39;")
def _wc_country_opts():
    return "".join(f'<option value="{e(c)}">{e(c)}</option>' for c in sorted(_wc_path_data()))

def _wc_bars():
    rows = [("Argentina men", 12, False), ("Spain women", 10, True), ("Argentina women", 8, False), ("Spain men", 5, True)]
    out = ""
    for i, (n, v, y) in enumerate(rows):
        yy = i * 30
        out += f'<text x="0" y="{yy + 16}" font-size="12" fill="currentColor">{e(n)}</text>'
        out += f'<rect x="130" y="{yy + 4}" width="{v * 30}" height="16" rx="8" fill="{"#d4f53c" if y else "#5b8cff"}"><title>{e(n)}: {v} titles</title></rect>'
        out += f'<text x="{136 + v * 30}" y="{yy + 16}" font-size="12" fill="currentColor">{v}</text>'
    return f'<svg viewBox="0 0 530 120" role="img" aria-label="World titles: Argentina men 12, Spain women 10, Argentina women 8, Spain men 5" style="width:100%;height:auto;max-width:640px;color:inherit">{out}</svg>'

# 30 Dec 2026 striking distance 5th pass: who played in the 2026 finals, with FIP ranks (our 14 Dec 2026 table on /padel-rankings)
# Men's pairs + scores: The Peninsula, Kuwait Times/KUNA, Qatar Tribune, News of Bahrain (read 30 Nov). Women's pairs + scores also
# FIP "Spain, here you go again: seventh title in a row" (8 Nov 2026) and Padel Addict (7 Nov 2026), read 30 Dec 2026.
_WCF_PL = [  # name, country, event, match, partner, opponents, result, FIP rank 14 Dec 2026 (None = outside top 20)
    ("Aimar Goñi", "Spain", "Men", 1, "Juan Lebrón", "Di Nenno / Augsburger", "Won 5-7 7-5 6-2", None),
    ("Juan Lebrón", "Spain", "Men", 1, "Aimar Goñi", "Di Nenno / Augsburger", "Won 5-7 7-5 6-2", "5"),
    ("Paquito Navarro", "Spain", "Men", 2, "Jon Sanz", "Tapia / Chingotto", "Lost 1-6 2-6", "10"),
    ("Jon Sanz", "Spain", "Men", 2, "Paquito Navarro", "Tapia / Chingotto", "Lost 1-6 2-6", "9"),
    ("Arturo Coello", "Spain", "Men", 3, "Coki Nieto", "Alfonso / Libaak", "Won 6-3 6-2", "1"),
    ("Coki Nieto", "Spain", "Men", 3, "Arturo Coello", "Alfonso / Libaak", "Won 6-3 6-2", None),
    ("Martín Di Nenno", "Argentina", "Men", 1, "Leo Augsburger", "Goñi / Lebrón", "Lost 7-5 5-7 2-6", "11"),
    ("Leo Augsburger", "Argentina", "Men", 1, "Martín Di Nenno", "Goñi / Lebrón", "Lost 7-5 5-7 2-6", "5"),
    ("Agustín Tapia", "Argentina", "Men", 2, "Federico Chingotto", "Navarro / Sanz", "Won 6-1 6-2", "1"),
    ("Federico Chingotto", "Argentina", "Men", 2, "Agustín Tapia", "Navarro / Sanz", "Won 6-1 6-2", "3"),
    ("Gonzalo Alfonso", "Argentina", "Men", 3, "Tino Libaak", "Coello / Nieto", "Lost 3-6 2-6", "13"),
    ("Tino Libaak", "Argentina", "Men", 3, "Gonzalo Alfonso", "Coello / Nieto", "Lost 3-6 2-6", "14"),
    ("Ari Sánchez", "Spain", "Women", 1, "Andrea Ustero", "Osoro / Fassio", "Won 6-3 6-3", "5"),
    ("Andrea Ustero", "Spain", "Women", 1, "Ari Sánchez", "Osoro / Fassio", "Won 6-3 6-3", "5"),
    ("Gemma Triay", "Spain", "Women", 2, "Paula Josemaría", "Brea / Jensen", "Won 6-2 6-7 6-3", "1"),
    ("Paula Josemaría", "Spain", "Women", 2, "Gemma Triay", "Brea / Jensen", "Won 6-2 6-7 6-3", "3"),
    ("Aranzazu Osoro", "Argentina", "Women", 1, "Martina Fassio", "Sánchez / Ustero", "Lost 3-6 3-6", "16*"),
    ("Martina Fassio", "Argentina", "Women", 1, "Aranzazu Osoro", "Sánchez / Ustero", "Lost 3-6 3-6", None),
    ("Delfi Brea", "Argentina", "Women", 2, "Claudia Jensen", "Triay / Josemaría", "Lost 2-6 7-6 3-6", "2"),
    ("Claudia Jensen", "Argentina", "Women", 2, "Delfi Brea", "Triay / Josemaría", "Lost 2-6 7-6 3-6", "10"),
]
def _wcf_rows():
    out = ""
    for n, c, ev, m, pa, op, r, rk in _WCF_PL:
        out += f'<tr><td>{e(ev)}</td><td>{e(c)}</td><td>{m}</td><td>{e(n)}</td><td>{e(rk or "Outside top 20")}</td><td>{e(r)}</td></tr>'
    return out
def _wcf_opts():
    return "".join(f'<option value="{i}">{e(n)} ({e(c)}, {e(ev).lower()})</option>' for i, (n, c, ev, *_r) in enumerate(_WCF_PL))
import json as _json
_WCF_JSON = e(_json.dumps([list(x) for x in _WCF_PL], ensure_ascii=False))
_WCF_SEC = f'''<section style="padding-top:0" id="players"><div class="wrap"><div class="sh"><h2>Who played in the 2026 Padel World Cup finals?</h2><p class="muted">Twenty players took part in the two finals in Doha on 7 November 2026: six for each country in the men's tie and four for each in the women's, where the third match was not needed. Next to each name is the player's place in the FIP world ranking of 14 December 2026, five weeks after the final.</p></div>
<div id="wcpl" class="card" style="padding:16px 18px;margin-bottom:14px" data-wcpl="{_WCF_JSON}">
<h3 style="margin-bottom:8px"><label for="wcpl-s">Find a player in the finals</label></h3>
<p class="muted" style="margin:0 0 10px">Pick a player to see their partner, who they played, the score and how their ranking compared with the other side of the net.</p>
<select class="search" id="wcpl-s" style="max-width:360px"><option value="">Choose a player</option>{_wcf_opts()}</select>
<div id="wcpl-out" aria-live="polite" style="margin-top:12px"><p class="muted" style="margin:0">Choose a player to see their World Cup final.</p></div></div>
<div class="tbl"><table><thead><tr><th scope="col">Event</th><th scope="col">Country</th><th scope="col">Match</th><th scope="col">Player</th><th scope="col">FIP rank (14 Dec 2026)</th><th scope="col">Result in the final</th></tr></thead><tbody>{_wcf_rows()}</tbody></table></div>
<div class="grid" style="margin-top:14px">{_cards([
    ("Rankings did not decide the men's final", "All six Argentine players were in the world top 14. Spain had two players outside the top 20, Aimar Goñi and Coki Nieto, and still won 2-1: both of them won their match."),
    ("Tour partners on opposite sides", "Arturo Coello and Agustín Tapia, the joint world No.1 pair on the tour, play for different countries. In Doha Coello played with Nieto and won; Tapia played with Chingotto and won. Only one of them could lift the trophy."),
    ("Spain's women: the top of the ranking", "All four Spanish players in the women's final were in the world top 6. Argentina's best pair, Delfi Brea (No.2) and Claudia Jensen (No.10), took a set off Triay and Josemaría but lost the third 6-3."),
], pill="Final")}</div>
<p class="muted" style="margin-top:12px">Pairs and scores: The Peninsula, Kuwait Times / KUNA, Qatar Tribune and News of Bahrain (men and women), plus the FIP report "Spain, here you go again: seventh title in a row" (8 Nov 2026) and Padel Addict (7 Nov 2026) for the women's final. Ranks: the FIP ranking of 14 December 2026 as published on our <a href="{href("padel-rankings.html")}">padel rankings</a> page (Padel Addict, Tennis Tonic, StudyPadel). *Women's places 11 to 20 come from one source (Padel Addict). "Outside top 20" means the player was not in that top 20, not that they are unranked. Rankings move every week, so a player's rank on the day of the final was a little different.</p></div></section>
'''

wc = f'''<header class="hero"><div class="wrap"><h1>Padel World Cup 2026: results, winners and the next edition.</h1>
<p class="lead">Spain won both titles at the 2026 FIP Padel World Cup in Doha. Here are the final scores pair by pair, every group and quarter-final, a tool to follow any country through Doha, the medal places, how the 16-team event works, how every team qualified, the full winners list since 1992 with a country record finder, the 2028 edition and a tie scorer for your own club team matches.</p>
{quick("Spain won the men's and women's FIP Padel World Cup 2026 in Doha (2-7 November 2026): the men beat Argentina 2-1 and the women beat Argentina 2-0. The next Padel World Cup is in Doha again in 2028, with a €1.35 million prize fund. Argentina has the most men's titles (12 of the 17 finals played since 1992, Spain the other 5); Spain's women have won 10, the last 7 in a row. Spain beat Portugal (men) and France (women) in the semi-finals. Each event had 16 teams: the top nine from 2024 got in automatically, plus host Qatar's men, and the rest came through four regional qualifiers (Toronto, Asunción, Madrid, Kuwait City).", "2026-12-24")}
<p class="muted" style="margin-top:10px">Jump to: <a href="#results">2026 results</a> · <a href="#players">who played in the finals</a> · <a href="#road">groups, quarter-finals, semis</a> · <a href="#how-it-works">format</a> · <a href="#qualify">how teams qualify</a> · <a href="#records">titles by country</a> · <a href="#past-winners">winners list since 1992</a> · <a href="#next">2028</a> · <a href="#tie-scorer">tie scorer</a> · <a href="#wc-sources">how we check</a></p></div></header>
<section style="padding-top:10px" id="results"><div class="wrap"><div class="sh"><h2>Who won the Padel World Cup 2026?</h2><p class="muted">Finals on Saturday 7 November 2026 at the Khalifa International Tennis and Squash Complex, Doha, Qatar. The men's final went past midnight.</p></div>
<h3>Men's final: Spain 2-1 Argentina</h3>
<div class="tbl"><table><thead><tr><th>Match</th><th>Spain</th><th>Argentina</th><th>Score (Spain first)</th><th>Point to</th></tr></thead><tbody>{_wc_rows(_wc_m)}</tbody></table></div>
<h3 style="margin-top:18px">Women's final: Spain 2-0 Argentina</h3>
<div class="tbl"><table><thead><tr><th>Match</th><th>Spain</th><th>Argentina</th><th>Score (Spain first)</th><th>Point to</th></tr></thead><tbody>{_wc_rows(_wc_w)}</tbody></table></div>
<p class="muted" style="margin-top:12px">Andrea Ustero played her first World Cup. The Triay / Josemaría match lasted 2 hours 38 minutes. Sources, read 30 Nov 2026: The Peninsula (9 Nov 2026), Kuwait Times / KUNA, Qatar Tribune and News of Bahrain. All four agree on the final scores; name spellings differ a little between them.</p></div></section>
<section style="padding-top:0" id="places"><div class="wrap"><div class="sh"><h2>Final placings 2026</h2></div>
<div class="tbl"><table><thead><tr><th>Place</th><th>Men</th><th>Women</th></tr></thead><tbody>
<tr><td>1st</td><td>Spain</td><td>Spain</td></tr>
<tr><td>2nd</td><td>Argentina</td><td>Argentina</td></tr>
<tr><td>3rd</td><td>Portugal (beat Italy 2-1)</td><td>Italy (beat France 2-0)</td></tr>
<tr><td>4th</td><td>Italy</td><td>France</td></tr>
<tr><td>5th</td><td>Sweden (beat Brazil 2-0)</td><td>-</td></tr>
<tr><td>7th</td><td>Netherlands (beat Germany 2-0)</td><td>-</td></tr>
<tr><td>9th</td><td>France (beat Paraguay 2-0)</td><td>-</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Places 3 to 9 come from one source, The Peninsula (9 Nov 2026); we did not find a second report of them, and no source we read listed the women's places below 4th.</p></div></section>
{_WCF_SEC}<section style="padding-top:0" id="road"><div class="wrap"><div class="sh"><h2>Padel World Cup 2026: groups, quarter-finals and semi-finals</h2><p class="muted">How every team got on in Doha, from the four groups to the medal ties. Group places and quarter-final scores are from the FIP's own day reports (4 and 5 November 2026).</p></div>
<div id="wcp" class="card" style="padding:16px 18px;margin-bottom:14px" data-wcp='{_WCP_JSON}'>
<h3 style="margin-bottom:8px"><label for="wcp-c">Follow a country from the qualifiers to the final</label></h3>
<p class="muted" style="margin:0 0 10px">Pick any of the 20 countries that played, or one of 6 more that just missed out. You get how it qualified, its group, where it finished, every knockout tie we could confirm and its final place, for the men's and women's events.</p>
<select class="search" id="wcp-c" style="max-width:320px"><option value="">Choose a country</option>{_wc_country_opts()}</select>
<div id="wcp-out" aria-live="polite" style="margin-top:12px"><p class="muted" style="margin:0">Choose a country to see its 2026 World Cup.</p></div></div>
<h3>Group stage: final order in each group</h3>
<div class="tbl"><table><caption class="muted" style="text-align:left;padding-bottom:6px">Men</caption><thead><tr><th scope="col">Group</th><th scope="col">1st</th><th scope="col">2nd</th><th scope="col">3rd</th><th scope="col">4th</th></tr></thead><tbody>{_wc_group_rows("m")}</tbody></table></div>
<div class="tbl" style="margin-top:12px"><table><caption class="muted" style="text-align:left;padding-bottom:6px">Women</caption><thead><tr><th scope="col">Group</th><th scope="col">1st</th><th scope="col">2nd</th><th scope="col">3rd</th><th scope="col">4th</th></tr></thead><tbody>{_wc_group_rows("w")}</tbody></table></div>
<p class="muted" style="margin-top:10px">The top two in each group went into the quarter-finals for places 1 to 8. Third and fourth played for places 9 to 16. In the women's Group A, Brazil took second ahead of Great Britain on matches won.</p>
<h3 style="margin-top:18px">Quarter-finals (5 November 2026)</h3>
<div class="tbl"><table><thead><tr><th scope="col">Men</th><th scope="col">Women</th></tr></thead><tbody>{_wc_qf_rows()}</tbody></table></div>
<p class="muted" style="margin-top:10px">A 2-0 means the third match was not played because the tie was already decided.</p>
<h3 style="margin-top:18px">Semi-finals and medal ties</h3>
<div class="tbl"><table><thead><tr><th scope="col">Round</th><th scope="col">Men</th><th scope="col">Women</th></tr></thead><tbody>
<tr><td>Semi-final 1 (6 Nov)</td><td>Spain beat Portugal</td><td>Spain beat France</td></tr>
<tr><td>Semi-final 2 (6 Nov)</td><td>Argentina beat Italy</td><td>Argentina beat Italy</td></tr>
<tr><td>Third place (7 Nov)</td><td>Portugal 2-1 Italy</td><td>Italy 2-0 France</td></tr>
<tr><td>Final (7 Nov)</td><td>Spain 2-1 Argentina</td><td>Spain 2-0 Argentina</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:14px">{_cards([
    ("Three first-timers", "The Netherlands, Sweden and Germany all reached the men's quarter-finals for the first time (FIP, 4 Nov 2026). The Dutch did it in both events."),
    ("Spain's women won 3-0, then 3-0", "Spain's women beat Brazil 3-0 in the group and Sweden 3-0 in the quarter-final, losing no more than two games in any set of that quarter-final."),
    ("Italy in both semi-finals", "Italy topped its group in both events. The women took bronze; the men lost the bronze tie to Portugal 2-1."),
], pill="2026")}</div>
<p class="muted" style="margin-top:12px">Sources: FIP "Men's Day 3" and "Women's Day3" (4 Nov 2026), FIP "Men's Day 4" and "Women's Day4" (5 Nov 2026), all on padelfip.com, read 18 Dec 2026. The semi-final pairings are in the FIP day 4 reports; who won them follows from the finals and third-place ties reported by The Peninsula, Qatar Tribune and Kuwait Times. Semi-final tie scores, the women's places 5 to 16 and some men's 9-16 results were not in the sources we read, so we leave them out. Men's group places for third and fourth come from the FIP's 9-16 draw (3A, 4A and so on).</p></div></section>
<section style="padding-top:0" id="how-it-works"><div class="wrap"><div class="sh"><h2>How did the 2026 Padel World Cup work?</h2><p class="muted">The FIP's own preview (23 Oct 2026) set out the format; Qatar Tribune and padel.fyi give the same team count and prize fund.</p></div>
<div class="tbl"><table><thead><tr><th>Stage</th><th>What happened</th><th>Days (Nov 2026)</th></tr></thead><tbody>
<tr><td>Teams</td><td>16 men's and 16 women's national teams: 32 in all, in two separate events</td><td>Opening and draw 1 Nov</td></tr>
<tr><td>Groups</td><td>4 groups of 4 in each event. Each team plays the other three in its group</td><td>2-4 Nov</td></tr>
<tr><td>Quarter-finals</td><td>Top two in each group go through. The rest play for places 9 to 16</td><td>From 5 Nov</td></tr>
<tr><td>Semi-finals</td><td>Last four in each event</td><td>6 Nov</td></tr>
<tr><td>Finals</td><td>Third-place ties and the two finals on the Central Court</td><td>7 Nov</td></tr>
<tr><td>Each tie</td><td>Three pairs matches, best of three sets each; win two matches to win the tie</td><td>Every round</td></tr>
<tr><td>Places for everyone</td><td>Teams that lose keep playing classification ties, so every country gets a final place, from 1st to 16th</td><td>5-7 Nov</td></tr>
<tr><td>Prize fund</td><td>€1.2 million, split equally between the men's and women's events</td><td>-</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Squad sizes were not in the sources we read, so we leave them out. How each country got its place is in the next section.</p></div></section>
<section style="padding-top:0" id="qualify"><div class="wrap"><div class="sh"><h2>How do teams qualify for the Padel World Cup?</h2><p class="muted">Short answer: the best teams of the last World Cup and the host get in automatically; everyone else plays a regional qualifier. For 2026 that meant 10 automatic places per event and 6 from qualifiers on four continents.</p></div>
<div class="tbl"><table><thead><tr><th scope="col">Route to Doha 2026</th><th scope="col">Where and when</th><th scope="col">Places (men / women)</th><th scope="col">Who got in</th></tr></thead><tbody>
<tr><th scope="row">Top nine at the 2024 World Cup</th><td>Automatic</td><td>9 / 9</td><td>Men: Argentina, Spain, Portugal, Italy, UAE, Brazil, France, Chile, Sweden. Women: Spain, Argentina, Italy, Portugal, Netherlands, Sweden, France, Brazil, Belgium</td></tr>
<tr><th scope="row">Host nation</th><td>Automatic</td><td>1 / 1</td><td>Qatar men. Qatar women were listed as hosts in July but did not appear in the women's groups in Doha</td></tr>
<tr><th scope="row">North and Central America</th><td>Toronto, Canada, 31 Jul-2 Aug</td><td>2 / 1</td><td>Men: Mexico, USA. Women: USA</td></tr>
<tr><th scope="row">South America</th><td>Asunción, Paraguay, 20-22 Aug</td><td>1 / 2</td><td>Men: Paraguay (3-0 v Uruguay). Women: Paraguay, Chile</td></tr>
<tr><th scope="row">Europe</th><td>Madrid, Spain, 22-26 Sep</td><td>2 / 2</td><td>Men: Germany (2-1 v Great Britain), Netherlands (beat Belgium). Women: Germany (2-1 v Denmark), Great Britain (2-0 v Poland)</td></tr>
<tr><th scope="row">Asia and Africa</th><td>Kuwait City, Kuwait, 26-30 Oct</td><td>1 / 2</td><td>Men: Australia (2-1 v Egypt). Women: Indonesia (2-1 v Japan), Egypt (2-0 v Tunisia)</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:14px">{_cards([
    ("Ten automatic places", "Nine for the best-placed teams of the 2024 World Cup and one for the host. Holders get no extra place: Argentina's men and Spain's women got in as part of the top nine."),
    ("Six places from qualifiers", "Europe and Asia-Africa gave the most places. Europe was the biggest qualifier: the FIP's entry list named 55 teams from 29 countries."),
    ("Two qualifiers reached the last eight", "Germany's and the Netherlands' men came through Madrid and then reached their first World Cup quarter-finals. All eight women's quarter-finalists had automatic places."),
], pill="Qualifying")}</div>
<p class="muted" style="margin-top:12px">Sources, read 24 Dec 2026: FIP "FIP World Cup: North, Central and South American Qualifiers in Toronto and Asunción" (13 Jul 2026), FIP Asia-Africa qualifier preview (22 Sep 2026), FIP "Germany secure double qualification" (26 Sep 2026), FIP Kuwait reports (29 and 30 Oct 2026), FIP "What a celebration in Asunción!" (Aug 2026), Tennis Tonic (Sep 2026) and LTA Padel "Qualification marks new era for GB women's padel". The count of women's places from Kuwait differs between FIP previews (one) and the results (two, Indonesia and Egypt); we follow the results and the Doha groups. The FIP has not yet said how teams qualify for 2028.</p></div></section>
{AD.format("wc-mid")}
<section style="padding-top:0" id="tie-scorer"><div class="wrap"><div class="sh"><h2>Team tie scorer: who wins a three-match padel tie?</h2><p class="muted">The World Cup uses the same format as many club and inter-club team matches: three pairs play one match each, and the team that wins two matches wins the tie. Type set scores like 6-4 (your team first). Leave match 3 empty if it was not played.</p></div>
<div class="quiz" id="wt"><div>
<div class="card" style="padding:16px 18px;margin-bottom:12px"><div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px">
<label class="muted" style="font-size:.85rem">Your team<input class="search" id="wt-a" value="Our club" style="width:100%;margin:4px 0 0"></label>
<label class="muted" style="font-size:.85rem">Opponents<input class="search" id="wt-b" value="Visitors" style="width:100%;margin:4px 0 0"></label></div></div>
<div class="grid" style="grid-template-columns:1fr;gap:12px">{_tie_match(1)}{_tie_match(2)}{_tie_match(3)}</div>
<div class="btns" style="margin-top:12px"><button class="btn sm" type="button" id="wt-demo">Load the 2026 men's final</button> <button class="btn sm" type="button" id="wt-clear">Clear</button></div>
</div>
<aside class="result" id="wt-out" aria-live="polite"><span class="pill b">Tie result</span><h2 style="margin-top:10px">Enter scores</h2><p>Type the set scores of each match.</p></aside>
</div>
<p class="muted" style="margin-top:12px">Sets and games won are shown because many club leagues use them to split teams level on wins in a group. Check your own league's rules: they differ.</p></div></section>
<section style="padding-top:0" id="records"><div class="wrap"><div class="sh"><h2>Which country has won the most padel world titles?</h2></div>
<div class="grid">{_cards([
    ("Men: Argentina, 12 titles", "Argentina has the most men's world titles: its 2024 win was its 12th (FIP roll of honour, The Peninsula 2024, Wikipedia medal table). It won 6 of the first 7 editions, from 1992 to 2004 (Spain won in 1998)."),
    ("Men: Spain, 5 titles", "Spain's 2026 win was its 5th men's title (Kuwait Times, Qatar Tribune), after 1998, 2008, 2010 and 2021 (Qatar Tribune). It ended Argentina's run of two in a row."),
    ("Women: Spain, 10 titles", "Spain's women won their 10th world title and their 7th in a row in 2026 (News of Bahrain, Qatar Tribune, Kuwait Times)."),
], pill="Record")}</div>
<div class="card" style="padding:18px;margin-top:14px"><h3 style="margin-bottom:10px">World titles by country</h3>{_wc_bars()}
<p class="muted" style="margin:10px 0 0;font-size:.9rem">Yellow = includes the 2026 title. Argentina's 8 women's titles come from the Wikipedia medal table only (checked 6 Dec 2026); the other three counts are in 2+ reports named above.</p></div></div></section>
<section style="padding-top:0" id="past-winners"><div class="wrap"><div class="sh"><h2>Padel World Cup winners list: every edition since 1992</h2><p class="muted">The men's national-team World Cup has been played 18 times. This is the FIP's own roll of honour: gold, silver and bronze for every edition, with the host city.</p></div>
<div id="wcf" class="card" style="padding:16px 18px;margin-bottom:12px">
<h3 style="margin-bottom:8px">Country record finder</h3>
<p class="muted" style="margin:0 0 10px">Pick a country to see its medals and highlight its years in the table.</p>
<div class="opts" role="group" aria-label="Country" data-wcf="c"><button type="button" class="opt" data-v="all" aria-pressed="true">All</button>{_wc_cbtns()}</div>
<div id="wcf-out" aria-live="polite" style="margin-top:12px"><p style="margin:0"><strong>All editions:</strong> 17 men's titles awarded (no final in 2018). Argentina 12, Spain 5.</p></div></div>
<div class="tbl"><table id="wcf-t"><thead><tr><th scope="col">Year</th><th scope="col">Host</th><th scope="col">Gold</th><th scope="col">Silver</th><th scope="col">Bronze</th></tr></thead><tbody>{_wc_hist_rows()}</tbody></table></div>
<p class="muted" style="margin-top:12px">Source: FIP roll of honour "FIP World Cup Teams Men" (padelfip.com, updated after the 2026 event, read 12 Dec 2026). Spain's five titles (1998, 2008, 2010, 2021, 2026) match Qatar Tribune (Nov 2026), and Argentina's 12 match the Wikipedia medal table and The Peninsula (2024). In 2018 in Asunción the FIP lists the final as not played and gives no gold or silver. The FIP page has no women's team list, so we do not print one.</p>
<h3 style="margin-top:22px">Men's medal table, 1992 to 2026</h3>
<div class="tbl"><table><thead><tr><th scope="col">Country</th><th scope="col">Gold</th><th scope="col">Silver</th><th scope="col">Bronze</th><th scope="col">Total</th></tr></thead><tbody>{_wc_medal_rows()}</tbody></table></div>
<p class="muted" style="margin-top:12px">Counted by us from the FIP roll of honour above. One bronze per edition. Wikipedia's medal table (to 2024) gives Brazil 9 bronzes; the FIP list gives 10 to 2024. We follow the FIP.</p>
<h3 style="margin-top:22px">Recent finals, men and women</h3>
<div class="tbl"><table><thead><tr><th>Year</th><th>Host</th><th>Men's final</th><th>Women's final</th></tr></thead><tbody>
<tr><td>2026</td><td>Doha, Qatar</td><td>Spain 2-1 Argentina</td><td>Spain 2-0 Argentina</td></tr>
<tr><td>2024</td><td>Doha, Qatar</td><td>Argentina 2-1 Spain (deciding match: Augsburger / Libaak beat Yanguas / Navarro 3-6 7-5 7-6)</td><td>Spain 2-0 Argentina</td></tr>
<tr><td>2022</td><td>Dubai, UAE</td><td>Argentina beat Spain</td><td>Spain (part of the 7-title run)</td></tr>
<tr><td>2021</td><td>Doha, Qatar</td><td>Spain beat Argentina (its 4th men's title)</td><td>Spain (part of the 7-title run)</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">2024: The Peninsula (3 Nov 2024), Gulf Times and FIP. 2022: Dubai Media Office and Gulf News. The first World Championships were played in 1992, a year after the FIP was founded (see our <a href="{href("history-of-padel.html")}">history of padel</a>). Argentina's men, led by Alejandro Lasaigues and Roby Gattiker, won the early 1990s editions (FIP, Wikipedia, Red Bull).</p></div></section>
<section style="padding-top:0" id="next"><div class="wrap"><div class="sh"><h2>When is the next Padel World Cup?</h2><p class="muted">The World Cup is played every two years. The FIP and the Qatar Padel Federation confirmed in July 2026 that Doha hosts both the 2026 and 2028 editions.</p></div>
<div class="tbl"><table><thead><tr><th>Edition</th><th>Host and venue</th><th>Prize fund</th><th>Status</th></tr></thead><tbody>
<tr><td>2026</td><td>Doha, Khalifa International Tennis and Squash Complex</td><td>€1.2 million</td><td>Played 2-7 Nov: Spain won both</td></tr>
<tr><td>2028</td><td>Doha, same venue</td><td>€1.35 million</td><td>Confirmed; dates not yet announced</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:14px">{_cards([
    ("Every two years", "Qatar Tribune calls it the FIP's flagship biennial event; padel.fyi says the same."),
    ("Equal pay", "Both the 2026 and 2028 prize funds are split equally between men and women (FIP, Qatar Tribune, padel.fyi)."),
    ("Doha's fourth World Cup", "Doha also hosted in 2021, 2024 and 2026, so 2028 will be its fourth edition."),
], pill="2028")}</div>
<p class="muted" style="margin-top:12px">Sources read 6 Dec 2026: FIP "The world's Padel elite in Doha from 2 to 7 November" (23 Oct 2026), Qatar Tribune "Doha to host 2026 and 2028 editions of FIP World Cup" (9 Jul 2026), padel.fyi (8 Jul 2026). We will add the 2028 dates when the FIP publishes them.</p></div></section>
<section style="padding-top:0" id="pairs"><div class="wrap"><div class="sh"><h2>What is the FIP World Cup Pairs?</h2></div>
<p>A separate event for pairs, not national teams, first played in Kuwait City in 2025. Pairs can mix countries.</p>
<div class="tbl"><table><thead><tr><th>2025</th><th>Winners</th><th>Final</th></tr></thead><tbody>
<tr><td>Men</td><td>Ale Galán (Spain) / Federico Chingotto (Argentina)</td><td>Beat Tapia / Coello 2-6 7-5 6-2</td></tr>
<tr><td>Women</td><td>Ariana Sánchez / Paula Josemaría (Spain)</td><td>Beat Brea / Triay 6-3 6-3</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Sources: Wikipedia "Padel World Championship" and Red Bull "Best padel players of all time" (updated 12 Nov 2026).</p></div></section>
<section style="padding-top:0" id="wc-sources"><div class="wrap"><div class="card"><h3>How we check this page</h3><p>Last checked 30 Dec 2026 by the Padel Glass Box team. Results and places come from the FIP's own reports on padelfip.com (day reports 4-5 Nov 2026, final report 8 Nov 2026, qualifier reports July to October 2026) and the FIP roll of honour for the men's winners since 1992, checked against at least one news report (The Peninsula, Qatar Tribune, Kuwait Times / KUNA, News of Bahrain, Gulf Times, Padel Addict). Where sources disagree we say which one we follow; where only one source reports something we say so or leave it out. We do not print a women's winners list by year: the FIP's women's team list is not readable on its site and the other lists we found do not agree. Still open: the 2028 dates and qualifying rules, which the FIP has not published. The tie scorer, the country and player finders and the medal counts are our own work. Spotted something out of date? Tell us via the <a href="{href("about.html")}">About page</a>.</p></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">{_cards([
    ("The greatest players", f'Belasteguín, Lebrón, Navarro, Triay and the world No.1 timeline: <a href="{href("best-padel-players.html")}">best padel players of all time</a>.'),
    ("World rankings now", f'Men\'s and women\'s top 20 and how ranking points work: <a href="{href("padel-rankings.html")}">padel rankings</a>.'),
    ("Padel at the big games", f'Asian Games 2026 results and the Olympic bid: <a href="{href("is-padel-an-olympic-sport.html")}">is padel an Olympic sport?</a>'),
], pill="Next")}</div></div></section>'''
wc_faq = [
    ("Who won the Padel World Cup 2026?", "Spain won both. The men beat Argentina 2-1 and the women beat Argentina 2-0 in the finals in Doha on 7 November 2026."),
    ("Where was the 2026 FIP Padel World Cup?", "In Doha, Qatar, at the Khalifa International Tennis and Squash Complex, from 2 to 7 November 2026. Doha also hosted in 2021 and 2024."),
    ("Who won the men's padel world title in 2024?", "Argentina, beating Spain 2-1 in Doha. Augsburger and Libaak won the deciding match 7-6 in the third set."),
    ("Which country has won the most padel World Cups?", "Argentina, with 12 men's titles. Spain's women have won 10 titles, including the last 7 in a row, and Spain's men have won 5."),
    ("How many matches are in a padel World Cup tie?", "Three pairs matches. The first team to win two matches wins the tie, so the third match is often not played."),
    ("When is the next Padel World Cup?", "In 2028, in Doha, Qatar, at the Khalifa International Tennis and Squash Complex. The FIP confirmed it in July 2026; dates are not announced yet. The prize fund rises to €1.35 million."),
    ("How often is the Padel World Cup held?", "Every two years. Recent editions were 2021 (Doha), 2022 (Dubai), 2024 (Doha) and 2026 (Doha)."),
    ("How many teams play in the Padel World Cup?", "In 2026, 16 men's and 16 women's national teams: four groups of four in each event, then quarter-finals for the top two of each group."),
    ("How much prize money is there at the Padel World Cup?", "€1.2 million in 2026 and €1.35 million in 2028, split equally between the men's and women's events."),
    ("Who won the first Padel World Cup?", "Argentina. The first men's World Championships for national teams were played in Madrid and Seville in 1992; Argentina won, Spain were second and Uruguay third (FIP roll of honour)."),
    ("Has Brazil ever won the Padel World Cup?", "Not the men's team event. Brazil has 2 silver medals (2006 and 2012) and 10 bronze medals in the FIP roll of honour, more bronzes than any other country."),
    ("Was there a Padel World Cup final in 2018?", "No. The FIP roll of honour lists the 2018 men's final in Asunción, Paraguay, as not played, so no gold or silver was given that year. Brazil took bronze."),
    ("Which countries have hosted the Padel World Cup?", "Spain has hosted 4 men's editions (1992, 1996, 2006, 2014), Qatar 3 (2021, 2024, 2026, with 2028 next), Argentina 3 and Mexico 3. Canada, France, Portugal, Paraguay and the UAE have hosted once each."),
    ("Who did Spain beat in the 2026 Padel World Cup semi-finals?", "Spain's men beat Portugal and Spain's women beat France in the semi-finals on 6 November 2026. In the other semi-finals Argentina beat Italy in both events."),
    ("What were the 2026 Padel World Cup quarter-final results?", "Men: Argentina 3-0 Germany, Italy 2-0 Sweden, Spain 2-0 Brazil, Portugal 2-0 Netherlands. Women: Spain 3-0 Sweden, France 2-0 Netherlands, Argentina 3-0 Portugal, Italy 2-0 Brazil (FIP, 5 Nov 2026)."),
    ("Which teams played in the 2026 Padel World Cup?", "Men: Argentina, Netherlands, France, Australia, Spain, Sweden, Paraguay, UAE, Portugal, Germany, Chile, Qatar, Italy, Brazil, Mexico and the USA. Women: Spain, Brazil, Great Britain, Germany, Argentina, France, Belgium, Chile, Italy, Sweden, Indonesia, Egypt, Netherlands, Portugal, the USA and Paraguay."),
    ("How did Great Britain do at the 2026 Padel World Cup?", "Great Britain played in the women's event only. The women qualified in Madrid in September (2-0 against Poland in the deciding tie), then finished third in Group A behind Spain and Brazil, missing the quarter-finals on matches won, and played Egypt in the 9-16 places draw. The men lost their deciding qualifier tie to Germany 1-2, so they did not play in Doha."),
    ("How do teams qualify for the Padel World Cup?", "Two ways. The top nine teams from the previous World Cup and the host nation get automatic places. The other places go to the winners of regional qualifiers. For 2026 these were Toronto (North and Central America), Asunción (South America), Madrid (Europe) and Kuwait City (Asia and Africa)."),
    ("How many teams qualify automatically for the Padel World Cup?", "In 2026, ten per event: the nine best-placed teams from the 2024 World Cup plus host Qatar. The remaining six places in each 16-team event came from the four regional qualifiers."),
    ("Which countries came through the qualifiers for the 2026 Padel World Cup?", "Men: USA and Mexico (Toronto), Paraguay (Asunción), Germany and the Netherlands (Madrid) and Australia (Kuwait City). Women: USA (Toronto), Paraguay and Chile (Asunción), Germany and Great Britain (Madrid), and Indonesia and Egypt (Kuwait City)."),
    ("Did the USA qualify for the Padel World Cup 2026?", "Yes, in both events. The USA won places at the North and Central America qualifier in Toronto (31 July to 2 August 2026), alongside Mexico's men. In Doha the US men played in Group D with Italy, Brazil and Mexico, and the US women in Group D with the Netherlands, Portugal and Paraguay."),
    ("Who played for Spain in the 2026 Padel World Cup final?", "Men: Aimar Goñi and Juan Lebrón, Paquito Navarro and Jon Sanz, and Arturo Coello and Coki Nieto. Goñi / Lebrón and Coello / Nieto won their matches, so Spain won 2-1. Women: Ari Sánchez and Andrea Ustero, and Gemma Triay and Paula Josemaría, who both won for a 2-0 victory."),
    ("Who played for Argentina in the 2026 Padel World Cup final?", "Men: Martín Di Nenno and Leo Augsburger, Agustín Tapia and Federico Chingotto, and Gonzalo Alfonso and Tino Libaak; only Tapia / Chingotto won. Women: Aranzazu Osoro and Martina Fassio, and Delfi Brea and Claudia Jensen, who lost 2-6 7-6 3-6 to Triay / Josemaría."),
    ("Did Coello and Tapia play together at the Padel World Cup?", "No. They are the world No.1 pair on the Premier Padel tour, but Coello is Spanish and Tapia is Argentine, so they played against each other's country. In the 2026 final Coello won with Coki Nieto and Tapia won with Federico Chingotto; Spain took the tie 2-1."),
    ("Do the best-ranked players always win the Padel World Cup?", "No. In the 2026 men's final all six Argentine players were in the FIP top 14, while two of Spain's six, Aimar Goñi and Coki Nieto, were outside the top 20 (FIP ranking, 14 Dec 2026). Both won their matches and Spain won the title."),
    ("What is the difference between the World Cup and the World Cup Pairs?", "The World Cup is for national teams. The World Cup Pairs, first played in Kuwait in 2025, is for pairs, who can come from different countries."),
]
page("padel-world-cup.html", "Padel World Cup 2026: Results, Winners List and Next Edition",
     "Padel World Cup 2026 results: Spain won both finals in Doha. Groups, knockouts, how every team qualified, all winners since 1992 and the 2028 edition.",
     wc, wc_faq, "Padel World Cup 2026")
DEMAND_PAGES += ["padel-world-cup.html"]

# ---------- 2. BEST PADEL PLAYERS OF ALL TIME ----------
# Facts: LTA Padel 'Who are the greatest padel players of all time?' (6 Aug 2025), Red Bull 'Best padel players of all time'
# (updated 12 Nov 2026), Padel Addict 'These are the players who have been number 1 on the World Padel Tour' (31 May 2023),
# FIP ranking of 23 Nov 2026 (our /padel-rankings), World Cup 2026 reports (above). Where sources disagree, we say so.
_bp = [
    ("Fernando Belasteguín", "m", "Argentina", "pio wpt", "LTA, RB", "World No.1 for 16 years in a row and 230 tournament titles (LTA Padel, Red Bull). Sources give different years for his retirement (2022 and 2024)."),
    ("Juan Martín Díaz", "m", "Argentina", "pio wpt", "LTA, RB", "Belasteguín's partner for about 13 years from 2002; the pair ruled the game before and early in the World Padel Tour (LTA Padel, Red Bull, Padel Addict)."),
    ("Roby Gattiker and Alejandro Lasaigues", "m", "Argentina", "pio", "RB", "The pair of the 1990s; they won the early men's World Championships (Red Bull, Wikipedia)."),
    ("Pablo Lima", "m", "Brazil", "wpt", "RB", "World Padel Tour No.1 with Belasteguín from about 2015 to 2018 (Padel Addict, Red Bull)."),
    ("Juan Lebrón", "m", "Spain", "wpt pp", "LTA, RB", "In 2019 the first Spanish-born world No.1. Won 33 titles with Ale Galán, and the 2026 World Cup with Spain (LTA Padel, Red Bull, World Cup reports)."),
    ("Alejandro Galán", "m", "Spain", "wpt pp", "RB", "World No.1 from 2020 to 2023 with Lebrón (Padel Addict); 33 titles together. Won the first World Cup Pairs in 2025 with Chingotto."),
    ("Agustín Tapia", "m", "Argentina", "wpt pp", "RB", "First reached No.1 in 2023 (Padel Addict, Red Bull). Joint men's No.1 in the FIP ranking of 23 Nov 2026."),
    ("Arturo Coello", "m", "Spain", "pp", "LTA, RB", "Joint men's No.1 with Tapia (FIP ranking, 23 Nov 2026); the pair won at least nine titles in 2024 (LTA Padel, Red Bull). Won his World Cup 2026 match with Coki Nieto."),
    ("Carolina Navarro", "w", "Spain", "pio wpt", "LTA, RB", "Women's No.1 for nine years in a row. Retired in 2025 after more than 30 years of competing (LTA Padel, Red Bull)."),
    ("Icíar Montes", "w", "Spain", "pio", "LTA, RB", "A 21-year career that ended in 2015, with several world titles (sources give five and nine)."),
    ("Alejandra Salazar", "w", "Spain", "wpt pp", "RB", "Several spells at No.1; her career title count was the women's record until 2026 (Red Bull)."),
    ("Gemma Triay", "w", "Spain", "wpt pp", "LTA, RB", "Joint women's No.1 with Delfina Brea (FIP ranking, 23 Nov 2026). Red Bull calls her the most decorated woman in padel after the Kuwait Major in Oct 2026. Won the 2026 World Cup with Spain."),
    ("Delfina Brea", "w", "Argentina", "pp", "RB", "Joint women's No.1 (FIP ranking, 23 Nov 2026) and year-end No.1 for 2025 with Triay (Red Bull)."),
    ("Ariana Sánchez", "w", "Spain", "wpt pp", "RB", "Year-end No.1 in 2023 and 2024 with Paula Josemaría; 44 titles together. Won the first World Cup Pairs in 2025 (Red Bull, Wikipedia)."),
    ("Paula Josemaría", "w", "Spain", "wpt pp", "RB", "Year-end No.1 in 2023 and 2024 with Sánchez; won World Cup ties for Spain in 2024 and 2026."),
    ("Bea González", "w", "Spain", "pp", "RB", "Youngest player to reach a World Padel Tour final, at 17. Won the 2025 Premier Padel Finals (Red Bull)."),
]
_era = {"pio": "Before 2013", "wpt": "World Padel Tour", "pp": "Premier Padel"}
_bp_rows = "".join(
    f'<tr data-g="{g}" data-era="{er}"><th scope="row">{e(n)}</th><td>{e(c)}</td><td>{e(", ".join(_era[x] for x in er.split()))}</td><td>{e(t)}</td><td>{e(s.replace("RB", "Red Bull").replace("LTA", "LTA Padel"))}</td></tr>'
    for n, g, c, er, s, t in _bp)

# Men's world No.1 timeline (World Padel Tour years from Padel Addict 31 May 2023; 2024-2026 from the FIP ranking and Red Bull)
_tl = [("Belasteguín", 2013, 2018), ("J. M. Díaz", 2013, 2015), ("Mieres", 2014, 2014), ("Lima", 2014, 2018), ("Maxi Sánchez", 2018, 2018),
       ("Sanyo Gutiérrez", 2018, 2018), ("Lebrón", 2019, 2023), ("Paquito Navarro", 2019, 2019), ("Galán", 2020, 2023), ("Tapia", 2023, 2026), ("Coello", 2024, 2026)]
def _tl_svg():
    x0, w, y0, h = 120, 440 / 14, 26, 24
    ticks = "".join(f'<text x="{x0 + (y - 2013) * w + w / 2:.1f}" y="16" font-size="10" text-anchor="middle" fill="currentColor" opacity=".7">{str(y)[2:]}</text>' for y in range(2013, 2027))
    bars = ""
    for i, (n, a, b) in enumerate(_tl):
        y = y0 + i * h
        bars += f'<text x="{x0 - 8}" y="{y + 15}" font-size="11.5" text-anchor="end" fill="currentColor">{e(n)}</text>'
        bars += f'<rect x="{x0 + (a - 2013) * w + 1:.1f}" y="{y + 4}" width="{(b - a + 1) * w - 2:.1f}" height="14" rx="7" fill="{"#d4f53c" if b == 2026 else "#5b8cff"}"><title>{e(n)}: {a}{"" if a == b else "-" + str(b)}</title></rect>'
    H = y0 + len(_tl) * h + 6
    return f'<svg viewBox="0 0 570 {H}" role="img" aria-label="Timeline of men\'s world number 1 players, 2013 to 2026" style="width:100%;height:auto;max-width:720px;color:inherit">{ticks}{bars}</svg>'

bp = f'''<header class="hero"><div class="wrap"><h1>Best padel players of all time, and who is number 1 now.</h1>
<p class="lead">The names two big all-time lists agree on, a filter by men, women and era, and a timeline of every men's world No.1 since 2013. Facts only from the sources named on each row.</p>
{quick("Fernando Belasteguín is the player most often called the best ever: world No.1 for 16 years in a row with 230 titles. Carolina Navarro holds the women's mark, nine years in a row at No.1. Today's best are Arturo Coello and Agustín Tapia (joint men's No.1) and Gemma Triay and Delfina Brea (joint women's No.1) in the FIP ranking of 23 November 2026.", "2026-11-30")}</div></header>
<section style="padding-top:10px" id="list"><div class="wrap"><div class="sh"><h2>Who are the greatest padel players ever?</h2><p class="muted">16 players named by LTA Padel's or Red Bull's all-time list. Filter them, then read why each one is there.</p></div>
<div id="bpl" class="card" style="padding:16px 18px;margin-bottom:12px">
<div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center"><div class="opts" role="group" aria-label="Men or women" data-bpl="g"><button type="button" class="opt" data-v="all" aria-pressed="true">All</button><button type="button" class="opt" data-v="m" aria-pressed="false">Men</button><button type="button" class="opt" data-v="w" aria-pressed="false">Women</button></div>
<div class="opts" role="group" aria-label="Era" data-bpl="era"><button type="button" class="opt" data-v="all" aria-pressed="true">Every era</button><button type="button" class="opt" data-v="pio" aria-pressed="false">Before 2013</button><button type="button" class="opt" data-v="wpt" aria-pressed="false">World Padel Tour</button><button type="button" class="opt" data-v="pp" aria-pressed="false">Premier Padel</button></div></div>
<p class="muted" id="bpl-n" style="margin:10px 0 0" aria-live="polite">Showing 16 players.</p></div>
<div class="tbl"><table id="bpl-t"><thead><tr><th>Player</th><th>Country</th><th>Era</th><th>Why they are on the list</th><th>Named by</th></tr></thead><tbody>{_bp_rows}</tbody></table></div>
<p class="muted" style="margin-top:12px">Sources read 30 Nov 2026: LTA Padel "Who are the greatest padel players of all time?" (6 Aug 2025), Red Bull "Best padel players of all time" (updated 12 Nov 2026), Padel Addict "These are the players who have been number 1 on the World Padel Tour" (31 May 2023), the FIP ranking of 23 Nov 2026 and the 2026 World Cup reports. Where they disagree (Díaz's and Belasteguín's dates, Montes's title count, whether Lebrón and Galán led for three or four seasons) we say so or leave the number out. The list is in era order, not a ranking.</p></div></section>
{AD.format("bp-mid")}
<section style="padding-top:0" id="number-1-timeline"><div class="wrap"><div class="sh"><h2>Every men's world number 1 since 2013</h2><p class="muted">Years each player held No.1 at some point (World Padel Tour ranking to 2023, then the FIP ranking). Yellow = joint No.1 in November 2026.</p></div>
<div class="card" style="padding:18px">{_tl_svg()}</div>
<p class="muted" style="margin-top:12px">2013 to 2023: Padel Addict (31 May 2023, 10 players had been No.1). 2024 to 2026: FIP ranking and Red Bull. Bars show the years a player was No.1 at any time, not a full year at the top.</p></div></section>
<section style="padding-top:0" id="right-now"><div class="wrap"><div class="sh"><h2>Who is the best padel player in the world right now?</h2></div>
<div class="grid">{_cards([
    ("Men", f'Arturo Coello (Spain) and Agustín Tapia (Argentina) share No.1 with 20,320 points in the FIP ranking of 30 Nov 2026. Full men&#39;s and women&#39;s top 20 with moves: <a href="{href("padel-rankings.html")}">FIP padel world ranking</a>.'),
    ("Women", "Gemma Triay (Spain) and Delfina Brea (Argentina) share No.1 with 15,460 points in the same ranking."),
    ("Next big test", f'The Premier Padel Finals in Barcelona, 10-13 December 2026: <a href="{href("premier-padel-finals.html")}">who qualified and how it works</a>.'),
], pill="Now")}</div></div></section>
<section style="padding-top:0" id="greatest"><div class="wrap"><div class="sh"><h2>Belasteguín, Lebrón or Coello: who is the GOAT?</h2></div>
<p>There is no official answer, but the records point one way. Belasteguín's 16 straight years at No.1 and 230 titles are numbers no one else is close to, which is why both lists name him. Lebrón changed the game for Spain in 2019 as the first Spanish-born No.1, and Coello and Tapia are the dominant pair of the Premier Padel years. For women, Carolina Navarro's nine years at No.1 is the long-run record, while Gemma Triay leads the current era.</p>
<p class="muted">Play padel yourself? Find out <a href="{href("which-side-padel.html")}">which side you should play</a> or test your knowledge in the <a href="{href("padel-trivia.html")}">padel trivia quiz</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">{_cards([
    ("World Cup 2026", f'Spain won both titles in Doha. Scores and every winner since 1992: <a href="{href("padel-world-cup.html")}">Padel World Cup winners list</a>.'),
    ("How padel began", f'Mexico 1969, Spain, Argentina and the first World Championships: <a href="{href("history-of-padel.html")}">history of padel</a>.'),
    ("Watch the pros", f'TV and streaming by country: <a href="{href("how-to-watch-premier-padel.html")}">how to watch Premier Padel</a>.'),
], pill="Next")}</div></div></section>'''
bp_faq = [
    ("Who is the best padel player of all time?", "Fernando Belasteguín of Argentina is named most often: he was world No.1 for 16 years in a row and won 230 titles. Among women, Carolina Navarro was No.1 for nine years in a row."),
    ("Who is the number 1 padel player in the world?", "In the FIP ranking of 23 November 2026, Arturo Coello and Agustín Tapia share men's No.1, and Gemma Triay and Delfina Brea share women's No.1."),
    ("Who was the first Spanish world number 1 in padel?", "Juan Lebrón, in 2019, together with Paquito Navarro. He then stayed at the top with Ale Galán."),
    ("How many players have been world number 1 in padel?", "Ten men were No.1 on the World Padel Tour from 2013 to May 2023 (Padel Addict), from Belasteguín and Díaz to Tapia. Arturo Coello joined them later as joint No.1 with Tapia."),
    ("Who is the best female padel player?", "Gemma Triay and Delfina Brea share women's No.1 in November 2026. Carolina Navarro holds the record of nine years in a row at No.1."),
    ("Is Belasteguín still playing?", "No, he has retired from the pro tour. Sources give different years (2022 and 2024), so check his own channels for the exact date."),
]
page("best-padel-players.html", "Best Padel Players of All Time + Who Is No.1 Now",
     "Best padel players of all time: Belasteguín, Navarro, Lebrón, Coello, Triay and more, filtered by era, plus every men's world No.1 since 2013 and today's No.1s.",
     bp, bp_faq, "Best padel players of all time")
DEMAND_PAGES += ["best-padel-players.html"]
exec((ROOT / "demand34.py").read_text())
