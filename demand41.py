# ---------------- DEMAND RUN 47 (5 Dec 2026): first padel tournament planner ----------------
# Executed from demand40.py (shares page(), quick(), href(), AD, checklist(), go(), AFF_ATTR, AFF_NOTE).
# Evidence: search 5 Dec 2026 'padel open tournament how to enter first tournament beginner LTA padel' returned LTA Padel
# 'How to start competing', LTA 'Padel competitions', LTA Padel 'Local, county, regional and national competitions',
# LTA Padel news 23 Feb 2026 'What padel tournaments are coming up in 2026', an LTA competitions-portal entry PDF and a
# retailer 'New to padel tournaments? A beginner's playbook' (Jan 2026). People ask how to find, enter and prepare for a
# first tournament; we had a bracket generator for organisers but no page for players about to enter one.
# Facts: LTA Padel grades 5 (Local Tour, first come first served, no ranking needed) to 1 (British Tour), grades 4-1 entry
# by LTA Padel Rankings; entering = LTA Advantage account -> competitions.lta.org.uk search -> pick event -> enter online
# (LTA Padel competitions pages, read 5 Dec 2026). Scoring, serve and rest times come from our FIP-sourced pages
# (/golden-point-star-point, /serve-rules, /score, /padel-match-length). Food timing from /padel-nutrition.

def _fq(name, title, opts, on):
    b = "".join(f'<button type="button" class="opt" data-v="{val}" aria-pressed="{"true" if val == on else "false"}">{e(lab)}</button>' for val, lab in opts)
    return f'<div class="q"><h3>{e(title)}</h3><div class="opts" data-fpt="{name}" role="group" aria-label="{e(title)}">{b}</div></div>'

FPT_Q = [
    ("where", "1. Where do you play?", [("uk", "UK"), ("other", "Somewhere else")], "uk"),
    ("time", "2. How long have you played padel?", [("new", "Under 6 months"), ("mid", "6 to 18 months"), ("long", "Over 18 months")], "mid"),
    ("games", "3. How many scored matches do you play a month?", [("0", "None yet, just rallies"), ("1", "1 to 3"), ("4", "4 or more")], "1"),
    ("partner", "4. Do you have a partner to enter with?", [("yes", "Yes, a regular partner"), ("maybe", "Someone I could ask"), ("no", "Not yet")], "maybe"),
    ("goal", "5. What do you want from it?", [("fun", "Fun and new people"), ("test", "Test my level"), ("rank", "Start a ranking")], "test"),
]
FPT_BAG = ["Racket you already know (and a spare if you own one)", "Padel shoes with a grip sole", "Two spare overgrips", "A can of balls (some events ask you to bring one)",
           "Two shirts, so you can change between matches", "Towel and wristband", "1.5 to 2 litres of water", "Simple carb snacks: banana, cereal bar, dried fruit",
           "Plasters and any tape you normally use", "Phone with the entry email, order of play and organiser's number", "Warm layer for between matches", "Your partner's number and a meeting time"]

fpt = f'''<header class="hero"><div class="wrap"><h1>Your first padel tournament: what to enter and how to get ready.</h1>
<p class="lead">Answer five questions and get the right first event for you, then plan your whole day, from breakfast to the last match. Ends with a kit list you can tick off the night before.</p>
{quick("Start with an event made for newer players: a club Americano or social, a club tournament with a beginner category or, in the UK, an LTA Padel Grade 5 Local Tour event, which is first come, first served and needs no ranking. To enter an LTA event you need a free LTA Advantage account; then search the LTA competitions site, pick the event and enter online. Play a few scored matches first, agree the deuce rule (golden point or Star Point) and arrive 30 to 45 minutes early to check in and warm up.", "2026-12-05")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="fpt">
<div class="card">{"".join(_fq(*q) for q in FPT_Q)}</div>
<aside class="result" id="fpt-out" aria-live="polite"><h2>Your first event</h2><p>Pick your answers and your plan appears here.</p></aside>
</div></div></section>
{AD.format("fpt-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Plan your tournament day</h2></div>
<p class="muted" style="margin-top:0">Put in your first match time and the format. You get a timeline with when to eat, arrive, warm up and when you will probably finish. The real order of play comes from the organiser, so treat this as an estimate.</p>
<div class="quiz" id="fpd">
<div class="card">
<div class="q"><h3><label for="fpd-start">First match starts at</label></h3><input class="search" type="time" id="fpd-start" value="10:00" style="max-width:180px"></div>
<div class="q"><h3><label for="fpd-n">Matches you expect to play</label></h3><select class="search" id="fpd-n" style="max-width:320px"><option value="2">2 (short knockout)</option><option value="3" selected>3 (group of 4 pairs)</option><option value="4">4 (group of 4, then a semi)</option><option value="5">5 (group, semi and final)</option><option value="6">6 (long Americano style day)</option></select></div>
<div class="q"><h3><label for="fpd-f">Match format</label></h3><select class="search" id="fpd-f" style="max-width:320px"><option value="25">Timed match, about 25 min</option><option value="30" selected>One set, about 30 min</option><option value="60">2 sets + super tie-break, about 60 min</option><option value="70">Best of 3 sets, golden point, about 70 min</option></select></div>
<div class="q"><h3><label for="fpd-gap">Usual wait between your matches</label></h3><select class="search" id="fpd-gap" style="max-width:320px"><option value="15">About 15 min</option><option value="30" selected>About 30 min</option><option value="60">About 1 hour</option><option value="90">About 1.5 hours</option></select></div>
<div class="q"><h3><label for="fpd-travel">Travel time to the venue</label></h3><select class="search" id="fpd-travel" style="max-width:320px"><option value="15">15 min</option><option value="30" selected>30 min</option><option value="60">1 hour</option><option value="90">1.5 hours</option><option value="120">2 hours</option></select></div>
</div>
<aside class="result" id="fpd-out" aria-live="polite"><h2>Your day</h2><p>Set the times and your timeline appears here.</p></aside>
</div></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:900px"><div class="sh"><h2>Tournament bag: tick it off the night before</h2></div>
<div class="card">{checklist("fpt-bag", FPT_BAG)}<p class="muted" style="margin:6px 0 0;font-size:.9rem">Your ticks are saved on this device. Not sure about shoes or a bag? See <a href="{href("padel-shoes.html")}">padel shoes</a> and the <a href="{href("padel-bags.html")}">padel bag picker</a>.</p></div>
</div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:900px"><div class="sh"><h2>What kinds of padel tournaments are there?</h2></div>
<p>"Tournament" can mean a relaxed evening at your club or a ranked event with a draw sheet. Knowing which one you are entering helps you pick the right level and pack the right things.</p>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Type</th><th scope="col">How it works</th><th scope="col">Good first step?</th></tr></thead><tbody>
<tr><td>Americano or Mexicano</td><td>Short timed rounds; you change partner (Americano) or play people with a similar score (Mexicano). You add up points, not sets.</td><td>Yes, the easiest start. You often enter alone. Try our <a href="{href("americano.html")}">Americano generator</a>.</td></tr>
<tr><td>Club tournament</td><td>Pairs enter a category (beginner, intermediate, open). Usually groups of 3 or 4 pairs, then knockouts for the best.</td><td>Yes, in the lowest category. Groups mean you get several matches even if you lose.</td></tr>
<tr><td>Club league or box</td><td>A fixed group plays each other over weeks, booking their own courts.</td><td>Yes, if a whole day feels like a lot. See the <a href="{href("padel-league.html")}">league generator</a>.</td></tr>
<tr><td>LTA Padel Grade 5 (Local Tour)</td><td>The UK's entry grade, held at local venues. Places go first come, first served; no ranking is needed.</td><td>Yes, the official first rung in the UK.</td></tr>
<tr><td>LTA Padel Grade 4 (County Tour)</td><td>Beginner to intermediate, local venues. Entry is based on LTA Padel Rankings.</td><td>After a few Grade 5 events, once you have ranking points.</td></tr>
<tr><td>LTA Padel Grades 3 to 1</td><td>Regional Tour (3), then the LTA Padel British Tour (2 and 1) at national venues for advanced and top players.</td><td>Later. Entry is by ranking.</td></tr>
</tbody></table></div>
<p style="margin-top:14px">Outside the UK, look at your national padel federation's website (for example the USPA in the United States) and your club's notice board or booking app, where most local events are listed. The <a href="{href("padel-booking-apps.html")}">booking apps guide</a> shows which apps list tournaments.</p>
</div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:900px"><div class="sh"><h2>How do you enter an LTA Padel tournament?</h2></div>
<div class="grid">
<div class="card"><h3>1. Get an LTA Advantage account</h3><p>It is the LTA's free sign-up and gives you a membership number. You need it to enter LTA Padel events.</p></div>
<div class="card"><h3>2. Search for an event</h3><p>Use the LTA competitions search, set "padel", your area and the dates. Filter by grade and pick Grade 5 for your first one.</p></div>
<div class="card"><h3>3. Pick the event and category</h3><p>Check the venue, start time, format and the entry deadline on the event page. Choose the category that matches you and your partner.</p></div>
<div class="card"><h3>4. Enter online with your partner</h3><p>Complete the online entry. Grade 5 places go first come, first served, so enter early. Grades 4 to 1 accept pairs by ranking.</p></div>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Entry fees, deadlines and the exact format are set by each event, so read the event page before you pay. Ranking points from LTA Padel events count toward the LTA Padel Rankings.</p>
</div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:900px"><div class="sh"><h2>What happens on tournament day?</h2></div>
<div class="grid">
<div class="card"><h3>Check in</h3><p>Find the organiser or desk, say your pair name and check the order of play. Ask which court you start on and how results are reported.</p></div>
<div class="card"><h3>Short warm-up</h3><p>At most events you get only a few minutes on court before the first match. Do your body warm-up off court first, with the <a href="{href("warm-up.html")}">10-minute warm-up timer</a>.</p></div>
<div class="card"><h3>Agree the rules</h3><p>Before the first point, confirm the deuce rule, the format and who keeps score. Our <a href="{href("score.html")}">score keeper</a> runs on a phone.</p></div>
<div class="card"><h3>Play and report</h3><p>Shake hands, report the score to the desk straight away and check when you play next. Groups often decide places on sets and games won.</p></div>
<div class="card"><h3>Eat and drink between</h3><p>Small carb snacks and water between matches. A big meal mid-tournament sits heavily. More in <a href="{href("padel-nutrition.html")}">what to eat before padel</a>.</p></div>
<div class="card"><h3>Stay for the end</h3><p>Even if you are out, watching the final is the fastest way to learn, and organisers remember pairs who stay.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:900px"><div class="sh"><h2>Rules that catch out first-timers</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Situation</th><th scope="col">The rule</th><th scope="col">More</th></tr></thead><tbody>
<tr><td>40-40</td><td>Many club events use golden point: one deciding point, and the receiving pair chooses who receives. Many sanctioned events now use Star Point. Ask before the match.</td><td><a href="{href("golden-point-star-point.html")}">Golden point vs Star Point</a></td></tr>
<tr><td>Serve</td><td>Bounce the ball behind the service line and hit it at or below waist height into the diagonal box. A serve that lands in and then hits the metal fence is a fault.</td><td><a href="{href("serve-rules.html")}">Serve rules</a></td></tr>
<tr><td>Walls</td><td>The ball must land in their court before it touches any wall on their side. On your side, you may play it after it hits your glass.</td><td><a href="{href("wall-rules.html")}">Wall and fence rules</a></td></tr>
<tr><td>Touching the net</td><td>If your body, racket or clothes touch the net while the ball is in play, you lose the point.</td><td><a href="{href("net-rules.html")}">Net rules</a></td></tr>
<tr><td>Rest time</td><td>Under the FIP rules: 20 seconds between points, 90 seconds when you change ends, 2 minutes between sets.</td><td><a href="{href("score.html")}">Score keeper and rest timer</a></td></tr>
<tr><td>Tie-break</td><td>At 6-6 most events play a tie-break to 7 (win by 2). A deciding super tie-break goes to 10.</td><td><a href="{href("tie-break.html")}">Tie-break rules</a></td></tr>
</tbody></table></div>
<p style="margin-top:14px">Most amateur events have no umpire, so you call the balls on your own side. Be fair and quick: if you are not sure, the point goes to your opponents. More in <a href="{href("padel-etiquette.html")}">padel etiquette</a>.</p>
</div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:900px"><div class="sh"><h2>How to get ready in the weeks before</h2></div>
<div class="grid">
<div class="card"><h3>Play scored matches</h3><p>Friendly rallies are not the same as a 30-40 point. Play at least four or five full scored matches in the month before, ideally with your tournament partner.</p></div>
<div class="card"><h3>Make the serve boring</h3><p>Double faults lose easy games. Practise a safe, deep serve until you can land 8 of 10, with the <a href="{href("how-to-serve-padel.html")}">serve tracker</a>.</p></div>
<div class="card"><h3>Agree who covers what</h3><p>Decide sides, who takes the middle ball and who calls lobs. Draw it on the <a href="{href("padel-tactics-board.html")}">tactics board</a> and practise the calls in <a href="{href("padel-communication.html")}">partner calls</a>.</p></div>
<div class="card"><h3>Pick an honest level</h3><p>Entering too high gives you a long day of 6-0s. Check yourself with the <a href="{href("level-calculator.html")}">level calculator</a> and choose the lower category if unsure.</p></div>
<div class="card"><h3>Plan for nerves</h3><p>Almost everyone is nervous at a first event. A short routine between points helps; build one with the <a href="{href("padel-mental-game.html")}">pressure plan</a>.</p></div>
<div class="card"><h3>Keep your gear the same</h3><p>Do not use a brand-new racket or new shoes on the day. Play with what your hand and feet already know.</p></div>
</div>
<p class="muted" style="margin-top:16px;font-size:.9rem">Sources: LTA Padel "How to start competing" and "Local, county, regional and national padel competitions" (grades 5 to 1, entry steps), LTA Padel news "What padel tournaments are coming up in 2026" (23 Feb 2026); FIP Rules of Padel for scoring, serve and rest times, as on our linked rules pages. Checked 5 Dec 2026. Running an event yourself? Use the <a href="{href("padel-tournament-bracket.html")}">bracket generator</a> or <a href="{href("padel-group-stage-generator.html")}">group stage generator</a>.</p>
</div></section>
'''
fpt_faq = [
    ("How do I enter my first padel tournament?", "Pick an event made for newer players, such as a club Americano, a beginner category at a club tournament or, in the UK, an LTA Padel Grade 5 Local Tour event. For LTA events, create a free LTA Advantage account, search the LTA competitions site, choose the event and enter online with your partner."),
    ("What is a Grade 5 padel tournament?", "Grade 5 is the LTA Padel Local Tour, the entry level of the UK's five grades. It is held at local venues, places are given first come, first served and you do not need a ranking to enter. Grades 4 to 1 accept pairs based on LTA Padel Rankings."),
    ("When am I ready for a padel tournament?", "If you can serve in most of the time, rally from the back glass and know the scoring, you are ready for a beginner event. Play four or five full scored matches first. Americanos and beginner categories are made for players doing their first event."),
    ("Do I need a partner to play a padel tournament?", "For most pair events, yes, you enter as a pair. For Americanos you usually enter alone and change partner each round. Clubs and organisers often help single players find a partner if you ask."),
    ("How long does a padel tournament take?", "A beginner event with a group of four pairs is usually three matches of about 30 minutes each plus waits, so plan for 3 to 4 hours. Full days with best of three sets and knockouts can last 6 to 8 hours. Use the day planner above for your own times."),
    ("What should I bring to a padel tournament?", "Your usual racket, padel shoes, spare overgrips, two shirts, a towel, 1.5 to 2 litres of water, simple carb snacks, plasters and your phone with the order of play. Some events ask you to bring a can of balls."),
]
page("first-padel-tournament.html", "Your First Padel Tournament: How to Enter and Prepare",
     "Ready for your first padel tournament? Find the right first event, see how LTA Padel grades and entry work, plan your day timeline and tick off a kit list.",
     fpt, fpt_faq, "First padel tournament")
DEMAND_PAGES += ["first-padel-tournament.html"]
