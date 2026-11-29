# ---------------- DEMAND RUN 27 (29 Nov 2026): is padel an Olympic sport (games checker), padel fitness test (tracker), Hexagon format H2 ----------------
# Executed from demand25.py (shares page(), quick(), href(), e(), AD, _bq2, _cards).

# ---------- 1. IS PADEL AN OLYMPIC SPORT? (games checker) ----------
# Evidence: classic 'people also ask' question; search 29 Nov 2026 'padel Olympics 2032' returned FIP (Oct 2026 'World Padel Day with renewed call for
# Olympic inclusion'), OCA (17 Nov 2025 padel in Asian Games), SCMP, Valencia Plaza, Padel Paper (European Games 2027), Los Berger, Kitchen Pickle,
# onesports.ph; 'Asian Games 2026 padel gold' returned QNA, NST, Qatar Tribune, Bernama, FIP, Wikipedia (debut Sep-Oct 2026).
OG = [
    # id, name, when, status(yes/no/tbc), headline, detail
    ("p24", "Paris 2024 Olympics", "Jul to Aug 2024", "no", "Not on the programme",
     "Padel was not part of Paris 2024. The FIP had aimed for Paris, but the sport was not added (Valencia Plaza, Aug 2022)."),
    ("la28", "Los Angeles 2028 Olympics", "Jul 2028", "no", "Not on the programme",
     "LA 2028 added five extra sports (baseball and softball, cricket, flag football, lacrosse and squash). Padel is not one of them, and the FIP was not invited to propose it (Valencia Plaza, Aug 2022; The Padel Paper, Mar 2026)."),
    ("b32", "Brisbane 2032 Olympics", "Jul to Aug 2032", "tbc", "Not decided",
     "Brisbane 2032 is padel's next real chance. The Olympic Council of Asia says adding padel to the Asian Games 'paves the way' for a possible Brisbane place, but padel has not been confirmed."),
    ("eg23", "European Games 2023, Kraków", "Jun to Jul 2023", "yes", "Yes: first multi-sport debut",
     "Padel made its debut with men's, women's and mixed events, about 100 players from 23 countries, and finals on a court in Kraków's Market Square (The Padel Paper)."),
    ("ag26", "Asian Games 2026, Aichi-Nagoya", "28 Sep to 3 Oct 2026", "yes", "Yes: debut, with medals",
     "Men's and women's pairs at the Higashi Sports Center in Nagoya. Qatar won the men's gold, beating Malaysia 6-3, 6-1 in the final (QNA, New Straits Times). Japan won the women's gold against Indonesia (FIP)."),
    ("eg27", "European Games 2027, Istanbul", "16 to 27 Jun 2027", "yes", "Yes: on the programme",
     "Padel is one of 26 sports for the 2027 European Games in Türkiye, as a medal sport (The Padel Paper, Mar 2026, with the European Olympic Committees)."),
]
og_js = json.dumps([{"id": i, "n": n, "w": w, "s": s, "h": h, "d": d} for i, n, w, s, h, d in OG])
_ogs = {"yes": "Yes", "no": "No", "tbc": "Not decided"}
og_rows = "".join(f"<tr><td>{e(n)}</td><td>{e(w)}</td><td>{_ogs[s]}</td></tr>" for _, n, w, s, _h, _d in OG)
og = f'''<header class="hero"><div class="wrap"><h1>Is padel an Olympic sport? Where padel stands in 2026</h1>
<p class="lead">Padel is one of the fastest-growing sports in the world, so many players ask when it will be at the Olympics. Here is the honest answer, the big multi-sport games padel is already part of, and what has to happen next.</p>
{quick("<strong>No, padel is not an Olympic sport yet.</strong> It was not at Paris 2024 and it is not on the Los Angeles 2028 programme. The next chance is <strong>Brisbane 2032</strong>, but nothing is decided. Padel is already a medal sport at other big games: it made its debut at the <strong>European Games 2023</strong> in Kraków, was played for medals at the <strong>Asian Games 2026</strong> in Nagoya (Qatar won the men's gold, Japan the women's), and is on the programme of the <strong>European Games 2027</strong> in Istanbul.", "2026-11-29")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="og">
<div>{_bq2("og", "g", "Pick a Games", [(i, n) for i, n, *_ in OG], "la28")}</div>
<aside class="result" id="og-out" aria-live="polite"><h2>Is padel in it?</h2><p>Pick a Games to see padel's status.</p></aside>
</div></div></section>
<script>window.OG={og_js};</script>
{AD.format("og-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel at the Olympics and other multi-sport games</h2></div>
<div class="tbl"><table><thead><tr><th>Games</th><th>When</th><th>Is padel in it?</th></tr></thead><tbody>{og_rows}</tbody></table></div>
<p class="muted" style="margin-top:12px">We update this table when organisers confirm a programme. "Not decided" means no official decision has been announced.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Why is padel not in the Olympics yet?</h2></div><div class="grid">{_cards([
    ("Still young worldwide", "Padel is huge in Spain, Argentina, Italy, Sweden and the Middle East, but in many countries clubs only opened in the last few years. Olympic sports need to be played widely across all continents."),
    ("Programmes are full", "The Olympics limit the number of sports and athletes. New sports usually come in as extra sports chosen by the host city, as squash did for LA 2028."),
    ("A stepping-stone path", "Sports normally prove themselves at regional games first. Padel has now done that in Europe (2023, 2027) and Asia (2026), which is why the FIP keeps pushing for a place."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel at the 2026 Asian Games: results</h2></div>
<div class="card"><p>Padel's Asian Games debut ran from <strong>28 September to 3 October 2026</strong> at the Higashi Sports Center in Nagoya, Japan, with a men's pairs and a women's pairs event. In the men's final, Qatar's top seeds beat Malaysia's Christian Chin and Aidan Yunus <strong>6-3, 6-1</strong> in 55 minutes, Qatar's first padel gold at the Asian Games. On the way, the Qatari pair beat pairs from Kuwait, the UAE and Iran. In the women's event, the FIP reports a home gold for <strong>Japan</strong>, who played Indonesia in the final. Malaysia's men took a historic silver.</p></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Pro padel now</h3><p>Who is on top of the pro game: <a href="{href("padel-rankings.html")}">padel world rankings</a>, the <a href="{href("premier-padel-finals.html")}">Premier Padel Finals 2026</a> and the <a href="{href("premier-padel-2027.html")}">2027 calendar</a>.</p></div>
<div class="card"><h3>Where it came from</h3><p>From Acapulco in 1969 to the Asian Games: <a href="{href("history-of-padel.html")}">history of padel</a>.</p></div>
<div class="card"><h3>Start playing</h3><p>New to the game? Read the <a href="{href("rules.html")}">padel rules</a> and the <a href="{href("beginners.html")}">beginner's guide</a>.</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 29 Nov 2026: Olympic Council of Asia, "OCA includes padel at Aichi-Nagoya 2026 Asian Games" (17 Nov 2025); Wikipedia, "Padel at the 2026 Asian Games" (venue, dates, events); Qatar News Agency (3 Oct 2026) and New Straits Times (3 Oct 2026), men's final; FIP news (Oct 2026), "Japan and Qatar win historic gold"; The Padel Paper, "European Games Türkiye 2027 padel" (18 Mar 2026: Kraków 2023 debut, Istanbul 16 to 27 Jun 2027, Brisbane 2032 as next chance); Valencia Plaza (18 Aug 2022: Paris 2024 and LA 2028 missed); FIP (Oct 2026) renewed call for Olympic inclusion. Written in our own words.</p></div></section>'''
og_faq = [
    ("Is padel an Olympic sport?", "No, not yet. Padel was not at Paris 2024 and is not on the Los Angeles 2028 programme. The earliest realistic chance is Brisbane 2032, but no decision has been announced."),
    ("Will padel be in the 2028 Olympics?", "No. LA 2028 added baseball and softball, cricket, flag football, lacrosse and squash as extra sports. Padel is not one of them."),
    ("Will padel be in the 2032 Olympics in Brisbane?", "It is possible but not confirmed. The Olympic Council of Asia says padel's Asian Games debut paves the way for a possible Brisbane 2032 place, and the FIP keeps campaigning for it."),
    ("Was padel in the Asian Games?", "Yes. Padel made its Asian Games debut in Aichi-Nagoya, Japan, from 28 September to 3 October 2026, with men's and women's pairs. Qatar won the men's gold and Japan the women's."),
    ("Is padel in the European Games?", "Yes. Padel made its debut at the 2023 European Games in Kraków, Poland, and is on the programme of the 2027 European Games in Istanbul, 16 to 27 June 2027."),
    ("Who runs padel worldwide?", "The International Padel Federation (FIP). It runs the world championships and, with Premier Padel, the pro tour, and leads the push for Olympic inclusion."),
]
page("is-padel-an-olympic-sport.html", "Is Padel an Olympic Sport? 2028, 2032 and Asian Games",
     "Is padel an Olympic sport? Not yet: not at LA 2028, Brisbane 2032 undecided. Padel is a medal sport at the Asian Games 2026 and European Games. Check any Games.",
     og, og_faq, "Is padel an Olympic sport?")
DEMAND_PAGES += ["is-padel-an-olympic-sport.html"]

# ---------- 2. PADEL FITNESS TEST (tracker) ----------
# Evidence: search 29 Nov 2026 'padel fitness test agility conditioning' returned 19 results, mostly research papers on fitness testing in padel
# (PMC, MDPI Sports, Biology of Sport 2025, Science & Sports 2020, preprints, Motricidade), and no simple player-facing test tool.
FT = [
    # id, name, unit, better(lower/higher), how, ref
    ("shuttle", "10 x 5 m shuttle run", "s", "lower", "Mark two lines 5 m apart. Run between them 10 times (5 there, 5 back) as fast as you can. Time it with a partner or a phone.",
     "Top-50 pros: men about 15.7 to 16.6 s, women about 17.6 s (Pradas et al., Biology of Sport 2025)."),
    ("jump", "Jump and reach (vertical jump)", "cm", "higher", "Stand side-on to a wall and mark your highest standing reach. Dip and jump with an arm swing, mark the wall again. The gap is your jump.",
     "Top-50 pros, jump with arm swing: men about 35 to 43 cm (Pradas et al. 2025). Without arm swing, trained youth players about 37 cm (Ryman Augustsson et al., Sports 2024)."),
    ("hopR", "Side hop, right leg (30 s)", "hops", "higher", "Put a strip of tape on the floor. Stand on your right leg and hop sideways over it and back as many times as you can in 30 seconds.",
     "Trained 15 to 18 year old players: about 57 to 63 hops (Ryman Augustsson et al. 2024)."),
    ("hopL", "Side hop, left leg (30 s)", "hops", "higher", "Same as above on your left leg. A big gap between legs is worth working on.",
     "Trained 15 to 18 year old players: about 56 to 64 hops (Ryman Augustsson et al. 2024)."),
    ("situp", "Sit-ups (30 s)", "reps", "higher", "Lie on your back, knees bent, feet flat. Count full sit-ups in 30 seconds.",
     "Trained 15 to 18 year old players: about 22 to 25 (Ryman Augustsson et al. 2024)."),
    ("hrr", "Heart-rate drop in 60 s", "bpm", "higher", "Right after the shuttle run, take your pulse (or read your watch). Rest still for 60 seconds and take it again. Enter how many beats it fell.",
     "No padel norm. Better players recovered faster after 60 s (Courel-Ibáñez and Herrera-Gálvez, Science & Sports 2020)."),
]
ft_js = json.dumps([{"id": i, "n": n, "u": u, "b": b} for i, n, u, b, _h, _r in FT])
ft_inputs = "".join(f'<div class="q"><h3><label for="ft-{i}">{e(n)} ({u})</label></h3><input class="search" id="ft-{i}" data-ft="{i}" type="number" step="0.1" min="0" inputmode="decimal" style="margin:0;max-width:200px"></div>' for i, n, u, _b, _h, _r in FT)
ft_rows = "".join(f"<tr><td>{e(n)}</td><td>{e(h)}</td><td>{e(r)}</td></tr>" for _i, n, _u, _b, h, r in FT)
ft = f'''<header class="hero"><div class="wrap"><h1>Padel fitness test: six simple tests and a free tracker</h1>
<p class="lead">Test the fitness padel actually uses: quick changes of direction, jumping, one-leg control, core strength and how fast you recover between points. You need a phone, some tape and 20 minutes. Save your scores, test again in six weeks and see what improved.</p>
{quick("A good padel fitness test checks <strong>agility</strong> (10 x 5 m shuttle run), <strong>leg power</strong> (vertical jump), <strong>one-leg control</strong> (30 s side hops on each leg), <strong>core</strong> (30 s sit-ups) and <strong>recovery</strong> (how far your heart rate drops in 60 s). These are the same kinds of tests sports scientists use with padel players. For reference, top-50 pro men run the 10 x 5 m shuttle in about 16 seconds. Test every 6 to 8 weeks and compare with yourself, not the pros.", "2026-11-29")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="ft">
<div>
<div class="q"><h3>Timer</h3><div class="opts" role="group" aria-label="Timer"><button type="button" class="opt" id="ft-t30">30 s countdown</button><button type="button" class="opt" id="ft-t60">60 s countdown</button><button type="button" class="opt" id="ft-sw">Stopwatch</button></div><p id="ft-clock" style="font-family:Unbounded,sans-serif;font-size:2rem;margin:10px 0 0" aria-live="polite">0.0 s</p></div>
{ft_inputs}
<p><button type="button" class="btn" id="ft-save">Save today's results</button> <button type="button" class="opt" id="ft-clear">Clear history</button></p>
</div>
<aside class="result" id="ft-out" aria-live="polite"><h2>Your results</h2><p>Enter a score for any test and save it. Your history stays on this device.</p></aside>
</div>
<p class="muted" style="margin-top:12px">Warm up for 10 minutes first (try the <a href="{href("warm-up.html")}">warm-up timer</a>). Stop if anything hurts. If you have a heart condition or an injury, ask a doctor or physio before testing.</p>
</div></section>
<script>window.FT={ft_js};</script>
{AD.format("ft-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How to do each padel fitness test</h2><p class="muted">Do them in this order, with 2 to 3 minutes of rest between tests. Use the best of two tries for the shuttle and the jump.</p></div>
<div class="tbl"><table><thead><tr><th>Test</th><th>How to do it</th><th>Reference from research</th></tr></thead><tbody>{ft_rows}</tbody></table></div>
<p class="muted" style="margin-top:12px">The reference numbers come from small studies of top pros and trained young players, measured with lab kit. Your home test will not match a lab exactly, so use them as a rough guide and track your own change.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What fitness matters most in padel?</h2></div><div class="grid">{_cards([
    ("Recovery between points", "A study comparing better and weaker club players found the better ones had faster heart-rate recovery after 60 seconds. Padel is short bursts with short rests, so recovering quickly matters."),
    ("Balance and leg strength", "The same study found dynamic balance was weak in both groups, and the authors advise lower-body strength and balance work. Side hops and one-leg drills train this."),
    ("Quick changes of direction", "Padel points are full of short sprints, stops and turns. The 10 x 5 m shuttle tests exactly that: accelerating, braking and turning."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you improve your padel fitness test scores?</h2></div>
<div class="card"><p>Train two or three times a week next to your playing. For the shuttle and side hops, add short agility and footwork work: the <a href="{href("padel-footwork.html")}">footwork and split-step trainer</a> is a good start. For jump and core, build a plan in the <a href="{href("padel-workout.html")}">padel workout builder</a>. For recovery, short interval sessions (for example 20 s hard, 20 s easy) help more than slow, long runs. Retest after 6 to 8 weeks with the tracker above.</p></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Plan your week</h3><p>Mix fitness with court time: <a href="{href("padel-training-plan.html")}">padel training plan generator</a>.</p></div>
<div class="card"><h3>Stay injury-free</h3><p>Warm up, cool down and protect knees and elbows: <a href="{href("padel-injuries.html")}">padel injuries</a> and the <a href="{href("padel-cool-down.html")}">cool-down timer</a>.</p></div>
<div class="card"><h3>Fuel for it</h3><p>What to eat before and after: <a href="{href("padel-nutrition.html")}">padel nutrition planner</a>.</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 29 Nov 2026: Pradas F. et al., "Physical fitness in professional padel: performance differences according to players' gender and playing side position", Biology of Sport 2025;42(4):231-239 (30 top-50 pros: 10 x 5 m shuttle, jumps, VO2max, handgrip); Ryman Augustsson S. et al., "Changes in physical fitness in youth padel players during one season", Sports 2024;12(7):193 (jumps, 30 s side hop, 30 s sit-ups); Courel-Ibáñez J. and Herrera-Gálvez J.J., "Fitness testing in padel: performance differences according to players' competitive level", Science &amp; Sports 2020;35(1) (heart-rate recovery, dynamic balance). Home versions of the tests and all wording are our own.</p></div></section>'''
ft_faq = [
    ("What is a good fitness test for padel?", "Use tests that match the game: a 10 x 5 m shuttle run for agility, a vertical jump for leg power, 30 s side hops on each leg for balance and control, 30 s sit-ups for core, and heart-rate drop in 60 s for recovery."),
    ("How fast do pro padel players run the 10 x 5 m shuttle?", "In a 2025 study of top-50 pros, men averaged about 15.7 to 16.6 seconds and women about 17.6 seconds."),
    ("How often should I do a padel fitness test?", "Every 6 to 8 weeks is enough to see real change. Test at the same time of day, after the same warm-up, on the same surface."),
    ("Do I need equipment for a padel fitness test?", "No special kit. You need a phone timer, some tape or cones, a wall for the jump and a way to check your pulse."),
    ("What fitness do you need for padel?", "Padel needs short bursts of speed, fast changes of direction, good balance and quick recovery between points more than long-distance endurance. Research also shows better players recover their heart rate faster."),
    ("Is my data saved?", "Your results are saved only in your own browser on this device. Nothing is sent to us."),
]
page("padel-fitness-test.html", "Padel Fitness Test: 6 Simple Tests and a Free Tracker",
     "Padel fitness test: six home tests (shuttle run, jump, side hops, sit-ups, heart-rate recovery) with a timer, a results tracker and pro reference scores.",
     ft, ft_faq, "Padel fitness test")
DEMAND_PAGES += ["padel-fitness-test.html"]
exec((ROOT / "demand27.py").read_text())
