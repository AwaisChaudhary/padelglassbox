# ---------------- DEMAND RUN 28 (29 Nov 2026): padel mental game (pressure plan builder + reset timer), padel trivia quiz ----------------
# Executed from demand26.py (shares page(), quick(), href(), e(), AD, _bq2, _cards, json).

# ---------- 1. PADEL MENTAL GAME: NERVES AND PRESSURE ----------
# Evidence: search 29 Nov 2026 'padel mental game nerves pressure how to stay calm' returned 20 dedicated results: The Padel School x4
# ('Building mental toughness: how to stay calm under pressure', 'How to master the mental side of competitive padel', nerves course pages),
# Tienda Padel Point x15 (managing nerves in amateur tournaments, mental routines, calm at decisive moments, pressure FAQs), padelmagazine.fr
# ('Psychology: the game under pressure'). 'padel y/z/a' sweep also surfaced Tienda Padel Point 'FAQs manage pressure padel'. 0 pages on our site.
MG_SIT = [("before", "Nerves before the match"), ("big", "Big points (40-40, set point)"), ("mistake", "After a mistake"),
          ("lead", "Losing a lead"), ("better", "Against better players"), ("partner", "Tension with my partner")]
MG_SYM = [("tight", "Tight arm, short swing"), ("rush", "I rush and go for winners"), ("think", "I overthink every shot"),
          ("talk", "Negative self-talk"), ("passive", "I freeze and play too safe")]
MG = {
    "sit": {
        "before": ("Arrive early and follow the same warm-up every time", "Nerves before a match are normal and often mean you care. A fixed routine (arrive 20 to 30 minutes early, the same warm-up, the same first shots) gives your mind something known to hold on to.", "Play the first games with high, safe targets: deep lobs and cross-court balls. Let the nerves settle before you take risks."),
        "big": ("Play the percentage shot you trust most", "On a deciding point most points are lost, not won. Agree with your partner which shot you will play (a deep lob or a firm cross-court ball) before the point starts.", "Serve or return to the middle or the backhand of the weaker player, aim high over the net and let the other pair take the risk."),
        "mistake": ("Use a 15-second reset before the next point", "A mistake is over the moment the ball is dead. Turn away from the net, breathe out slowly, fix your strings and say your cue word. Then the next point starts from zero.", "Next point, play one safe, simple ball first. Do not try to 'win back' the error with a winner."),
        "lead": ("Keep doing what built the lead", "Players often change tactics when they get close to winning. Remind each other what earned the lead (for example, lobbing their left player) and keep doing it.", "Stay at the net when you can and keep the same patterns. Think one point at a time, not about the score."),
        "better": ("Set goals you control", "You cannot control their level, only your effort, your choices and your attitude. Set small goals like 'make 8 of 10 returns' or 'lob every second ball'.", "Keep the ball in play, use the lob a lot and make them hit many overheads. Stronger pairs also make errors when rallies are long."),
        "partner": ("Agree on one calm sentence for bad moments", "Tension between partners spreads fast. Agree before the match that after any error you say something short and positive, like 'next one' or 'good idea, keep going'.", "Talk about the next point (who covers the middle, what you will serve), never about the last error."),
    },
    "sym": {
        "tight": ("Loosen your grip", "Hold the racket at about 3 or 4 out of 10 grip pressure between shots and breathe out as you hit."),
        "rush": ("Slow your tempo", "Take your full time between points, bounce the ball the same number of times before you serve and choose a safe target first."),
        "think": ("Use one simple cue", "Pick one cue for the whole point, like 'watch the ball' or 'split step', instead of a list of technique thoughts."),
        "talk": ("Change the words", "Replace 'don't miss' with what you want: 'deep and high'. Speak to yourself like you would to a friend."),
        "passive": ("Commit to a plan", "Decide your shot early and hit it fully. A committed safe shot is better than a half-hearted one."),
    },
}
mg_js = json.dumps({"sit": {k: {"h": a, "p": b, "t": c} for k, (a, b, c) in MG["sit"].items()},
                    "sym": {k: {"h": a, "p": b} for k, (a, b) in MG["sym"].items()}})
mg = f'''<header class="hero"><div class="wrap"><h1>Padel mental game: how to handle nerves and pressure</h1>
<p class="lead">Many club players play well in practice and tight in matches. Pick when the pressure hits and how it shows up, and get a short plan for that moment: a reset, a safe shot and what to say to your partner. Then practise the 15-second reset between points with the timer.</p>
{quick("To stay calm under pressure in padel: <strong>use the same routine before every point</strong> (turn away, breathe out slowly, pick a target), <strong>play the safe percentage shot</strong> on big points (a deep lob or a firm cross-court ball), <strong>let mistakes go</strong> with a short reset, <strong>focus on things you control</strong> (effort, choices, attitude) instead of the score, and <strong>talk to your partner about the next point</strong>, never the last one.", "2026-11-29")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="mg">
<div>{_bq2("mg", "sit", "When does the pressure hit you?", MG_SIT, "big")}{_bq2("mg", "sym", "How does it show up?", MG_SYM, "tight")}</div>
<aside class="result" id="mg-out" aria-live="polite"><h2>Your pressure plan</h2><p>Pick a moment and a symptom to see your plan.</p></aside>
</div></div></section>
<script>window.MG={mg_js};</script>
<section style="padding-top:0"><div class="wrap"><div class="card" id="mgt" style="text-align:center">
<h2 style="font-size:1.5rem">15-second reset timer</h2>
<p class="muted">Practise it in training until it is automatic. Tap start after a point ends.</p>
<p id="mgt-step" style="font-size:1.3rem;font-weight:700;margin:12px 0 4px">Ready</p>
<p id="mgt-clock" style="font-family:Unbounded,sans-serif;font-size:2.4rem;margin:0">15</p>
<div class="btns" style="justify-content:center;margin-top:12px"><button class="btn lime sm" type="button" id="mgt-go">Start reset</button><button class="btn sm ghost" type="button" id="mgt-stop">Stop</button></div>
</div></div></section>
{AD.format("mg-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>The 15-second reset between points</h2><p class="muted">The same four steps after every point, good or bad. It works because it is always the same.</p></div>
<div class="tbl"><table><thead><tr><th>Seconds</th><th>Step</th><th>What you do</th></tr></thead><tbody>
<tr><td>0 to 4</td><td>Let go</td><td>Turn away from the net. Good point or bad point, it is finished.</td></tr>
<tr><td>4 to 8</td><td>Breathe</td><td>One slow breath in through the nose, a longer breath out through the mouth. Loosen your grip.</td></tr>
<tr><td>8 to 12</td><td>Plan</td><td>Agree one thing with your partner: the serve target, who takes the middle, or the shot you will play.</td></tr>
<tr><td>12 to 15</td><td>Ready</td><td>Say your cue word ("deep", "watch the ball"), bounce the ball or take your position, and go.</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Do not hold up play. Use only the time your match or event allows between points.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Why do I play worse in matches than in training?</h2></div><div class="grid">{_cards([
    ("Pressure changes your body", "When a result matters, your muscles tighten and your breathing speeds up. In padel that shows as a short, stiff swing, late contact and balls into the net."),
    ("You think about the result", "Thinking about the score or what others think pulls attention away from the ball. Bring it back to small things you control: the next target, the split step."),
    ("Training has no consequences", "In practice a miss costs nothing, so you swing freely. Add a little pressure in training (play points to 7 with a forfeit, or practise golden points) so matches feel familiar."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How to stay calm on the golden point and Star Point</h2></div>
<div class="card"><p>On a deciding point the receiving pair chooses who receives. Choose the player with the most reliable return, not the one who hits hardest. Servers: a deep, safe serve to the body or the backhand beats an ace attempt. Both pairs: aim high over the net, use the lob and let the other side take the risk. Agree the plan before the point, then commit to it. More on the formats in <a href="{href("golden-point-star-point.html")}">golden point vs Star Point</a>.</p></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Mental drills you can do in training</h2></div><div class="grid">{_cards([
    ("Golden point games", "Play sets where every game is one deciding point at 40-40. You get used to big points very quickly."),
    ("Two-ball rule", "After an error, the next two balls must go deep and high. It stops the 'win it back' reflex."),
    ("Routine every point", "Use the 15-second reset in every training game, not just matches, until you do it without thinking."),
    ("Score your choices", "Your partner gives you a point for every good decision, even if the shot misses. It trains you to judge the choice, not the result."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Make better choices</h3><p>Which shot to play from where: <a href="{href("padel-tactics.html")}">padel tactics trainer</a> and <a href="{href("padel-defence.html")}">how to defend</a>.</p></div>
<div class="card"><h3>Talk to your partner</h3><p>The short calls that stop confusion: <a href="{href("padel-communication.html")}">partner calls and the middle ball</a>.</p></div>
<div class="card"><h3>Track your matches</h3><p>See where points are lost under pressure: <a href="{href("padel-match-tracker.html")}">padel match tracker</a>.</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 29 Nov 2026: The Padel School, "Building mental toughness: how to stay calm under pressure in padel" and "How to master the mental side of competitive padel"; Tienda Padel Point guides on managing nerves in amateur padel tournaments, mental routines and staying calm at decisive moments; Padel Magazine, "Psychology: the game under pressure"; FIP rules of padel for the deciding point. These sources agree on routines between points, controlled breathing, process goals and safe shot choice on big points. This is general coaching advice, written in our own words, not medical advice: if anxiety affects your daily life, talk to a doctor.</p></div></section>'''
mg_faq = [
    ("How do I stop being nervous in padel matches?", "Use the same warm-up and the same routine before every point, play safe high-percentage shots in the first games, and focus on what you control (effort, choices, attitude) instead of the result. Nerves usually drop after the first few games."),
    ("How do you stay calm under pressure in padel?", "Turn away after each point, breathe out slowly, loosen your grip and agree one simple plan with your partner. On big points, play your most reliable shot, usually a deep lob or a firm cross-court ball."),
    ("Why do I play worse in matches than in training?", "Pressure tightens your muscles and pulls your attention to the score. Add small pressure to training (golden point games, points with a forfeit) and use a fixed routine so matches feel familiar."),
    ("What should I do after a mistake in padel?", "Take a short reset: turn away, breathe, say a cue word and start the next point from zero. Play the next ball safe and deep; do not try to win the point back with a winner."),
    ("Who should receive the golden point in padel?", "The receiving pair chooses. Pick the player with the most reliable return, then aim high and deep and let the serving pair take the risk."),
    ("How do I deal with a frustrated partner?", "Agree before the match on one short, positive sentence after errors, like 'next one'. Talk about the next point, never the last one, and keep body language calm."),
]
page("padel-mental-game.html", "Padel Mental Game: Beat Nerves and Pressure (Free Plan)",
     "Padel nerves and pressure: build a plan for big points, mistakes and tight arms, practise the 15-second reset with a timer, and learn mental drills for matches.",
     mg, mg_faq, "Padel mental game")
DEMAND_PAGES += ["padel-mental-game.html"]

# ---------- 2. PADEL TRIVIA QUIZ ----------
# Evidence: search 29 Nov 2026 'padel trivia quiz questions and answers' returned QuestionPro 'padel trivia questions' templates (x3 domains),
# LTA Padel quiz, Padel Addict quiz, a padel trivia game, a Wayground padel history test, funtrivia, Red Bull 'facts about padel' and
# 'history of padel' (x4 locales), LTA 'ten things you probably didn't know about padel'. DEMAND.md B6 open since 29 Nov.
# Every answer comes from one of our own sourced pages (linked as data-l).
TV = [
    ("History", "In which country was padel invented?", ["Spain", "Mexico", "Argentina", "Sweden"], 1,
     "Enrique Corcuera built the first court at his home in Acapulco, Mexico.", "history-of-padel"),
    ("History", "In which year was padel invented?", ["1949", "1969", "1981", "1991"], 1,
     "1969, which makes padel more than 55 years old.", "history-of-padel"),
    ("History", "Who brought padel to Spain, building courts at the Marbella Club?", ["Enrique Corcuera", "Prince Alfonso de Hohenlohe", "Juan Carlos I", "Manolo Santana"], 1,
     "Prince Alfonso de Hohenlohe played it in Mexico and built the first Spanish courts in Marbella in the early 1970s.", "history-of-padel"),
    ("History", "When was the International Padel Federation (FIP) founded?", ["1969", "1975", "1991", "2005"], 2,
     "The FIP was founded in 1991, and the first World Championships followed in 1992.", "history-of-padel"),
    ("History", "Which tour became the official pro tour in 2022?", ["World Padel Tour", "Premier Padel", "Padel Pro Tour", "Hexagon Cup"], 1,
     "Premier Padel started in 2022. The World Padel Tour ran until 2023.", "history-of-padel"),
    ("Court", "How big is a doubles padel court?", ["20 m x 10 m", "23.77 m x 10.97 m", "18 m x 9 m", "13.4 m x 6.1 m"], 0,
     "20 m long and 10 m wide inside the walls. 23.77 m x 10.97 m is a tennis court.", "court-dimensions"),
    ("Court", "How high is the net in the middle?", ["0.80 m", "0.88 m", "0.91 m", "1.07 m"], 1,
     "0.88 m in the middle and 0.92 m at the posts.", "court-dimensions"),
    ("Court", "How far is the service line from the net?", ["5.5 m", "6.4 m", "6.95 m", "7.5 m"], 2,
     "6.95 m, which leaves 3.05 m to the back wall.", "court-dimensions"),
    ("Court", "How high is the back wall in total?", ["2 m", "3 m", "4 m", "5 m"], 2,
     "4 m: 3 m of glass with 1 m of metal mesh on top.", "court-dimensions"),
    ("Gear", "What is the maximum length of a padel racket?", ["40 cm", "45.5 cm", "50 cm", "68.5 cm"], 1,
     "The FIP rules allow 45.5 cm long, 26 cm wide and 38 mm thick at most.", "racket-balance"),
    ("Gear", "How many balls are usually in a can of padel balls?", ["2", "3", "4", "6"], 1,
     "Usually 3. For social games a can lasts about three to five sessions.", "padel-balls"),
    ("Gear", "Compared with a tennis ball, a padel ball has...", ["More pressure", "Less pressure", "The same pressure", "No pressure"], 1,
     "LTA Padel gives about 11 psi for a padel ball and about 14 psi for a tennis ball.", "padel-balls"),
    ("Gear", "What does '12K' on a padel racket describe?", ["The weight", "The carbon weave", "The price band", "The core hardness"], 1,
     "It is the number of carbon fibres in each woven bundle, about 12,000, usually in the outer layer.", "padel-racket-materials"),
    ("Words", "What does 'bandeja' mean in Spanish?", ["Tray", "Snake", "Wall", "Small one"], 0,
     "Tray: you hold the racket face up like a waiter's tray. Víbora means viper.", "glossary"),
    ("Words", "Partners shout 'mía' to say...", ["Yours", "Mine", "Out", "Wait"], 1,
     "Mía means mine and tuya means yours, for balls down the middle.", "glossary"),
    ("Pro game", "What deciding-point format did the pro tours use from 2026?", ["Golden point", "Star Point", "Advantage only", "Tie-break at 40-40"], 1,
     "Star Point: play advantage twice; at the third 40-40 one point decides the game.", "golden-point-star-point"),
    ("Pro game", "How many FIP ranking points does winning a Major give?", ["600", "1,000", "1,500", "2,000"], 3,
     "2,000. A P1 is 1,000, a P2 600, and the season Finals 1,500.", "padel-rankings"),
    ("Pro game", "Where are the Premier Padel Finals 2026 played?", ["Madrid", "Barcelona", "Doha", "Paris"], 1,
     "At the Palau Sant Jordi in Barcelona, 10 to 13 December 2026.", "premier-padel-finals"),
    ("Pro game", "Is padel on the Los Angeles 2028 Olympic programme?", ["Yes", "No", "Only mixed doubles", "As a demo sport"], 1,
     "No. Padel's next realistic chance is Brisbane 2032, but nothing is decided.", "is-padel-an-olympic-sport"),
    ("Pro game", "At which 2026 games did padel make its debut with medals in Asia?", ["Commonwealth Games", "Asian Games", "World Games", "Youth Olympics"], 1,
     "The Asian Games in Aichi-Nagoya, Japan (28 Sep to 3 Oct 2026). Qatar won the men's gold and Japan the women's.", "is-padel-an-olympic-sport"),
]
_tv_cats = ["History", "Court", "Gear", "Words", "Pro game"]
def _tv_html():
    out = []
    for i, (cat, q, opts, c, why, slug) in enumerate(TV):
        b = "".join(f'<button type="button" class="opt" data-v="{j}">{e(o)}</button>' for j, o in enumerate(opts))
        out.append(f'<div class="tv-q" data-c="{c}" data-cat="{cat}" data-l="{slug}"{"" if i == 0 else " hidden"}><p class="muted" style="margin:0 0 6px"><span class="pill b">{e(cat)}</span> Question <span class="tv-n">{i + 1}</span> of <span class="tv-of">{len(TV)}</span></p><h3>{e(q)}</h3>'
                   f'<div class="opts" role="group" aria-label="{e(q)}">{b}</div><p class="tv-why" hidden>{e(why)}</p></div>')
    return "".join(out)
_tvb = "".join(f'<button type="button" class="opt" data-v="{c}" aria-pressed="false">{e(c)}</button>' for c in _tv_cats)
tv = f'''<header class="hero"><div class="wrap"><h1>Padel trivia quiz: 20 questions with answers</h1>
<p class="lead">How well do you know padel? Twenty trivia questions on its history, the court, the gear, the Spanish words and the pro game. Play all of them or pick one topic. Every answer is explained, so it works for a club social night, a team chat or a quick test on your own.</p>
{quick("A few padel facts most players don't know: padel was invented in <strong>Acapulco, Mexico, in 1969</strong> by Enrique Corcuera; the court is <strong>20 m x 10 m</strong> with a net <strong>0.88 m</strong> high in the middle; a racket can be at most <strong>45.5 cm</strong> long; a padel ball has <strong>less pressure</strong> than a tennis ball; and winning a Premier Padel Major is worth <strong>2,000 ranking points</strong>. Test yourself with the 20 questions below.", "2026-11-29")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz">
<div class="card" id="tv"><div class="q" style="margin-bottom:10px"><h3>Pick a topic (or play all 20)</h3><div class="opts" id="tv-cat" role="group" aria-label="Topic"><button type="button" class="opt" data-v="all" aria-pressed="true">All 20</button>{_tvb}</div></div>
<div class="prog" aria-hidden="true"><i id="tv-bar" style="width:0%"></i></div>{_tv_html()}
<div class="btns" style="margin-top:14px"><button class="btn lime sm" type="button" id="tv-next" hidden>Next question</button></div></div>
<aside class="result" id="tv-out" aria-live="polite"><span class="pill b" id="tv-pill">Score</span><h2 id="tv-h" style="margin-top:10px">0 / 0</h2><p id="tv-p">Pick an answer to start. You see the right answer and the story behind it straight away.</p><p id="tv-t" class="wr-src"></p>
<div class="btns" style="margin-top:10px"><button class="btn lime sm" type="button" id="tv-copy" hidden>Copy my score</button><button class="btn sm ghost" type="button" id="tv-again" hidden>Play again</button></div></aside>
</div></div></section>
{AD.format("tv-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel trivia questions and answers (printable list)</h2><p class="muted">Running a quiz night at your club? Read these out. Answers are in the second column.</p></div>
<div class="tbl"><table><thead><tr><th>Question</th><th>Answer</th></tr></thead><tbody>{"".join(f"<tr><td>{e(q)}</td><td>{e(o[c])}</td></tr>" for _cat, q, o, c, _w, _s in TV)}</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How to run a padel quiz night at your club</h2></div><div class="grid">{_cards([
    ("Teams of four", "Mix new and experienced players so every table has someone who knows the pro game and someone who asks the fresh questions."),
    ("One topic per round", "Use the five topics above as rounds: history, court, gear, words and the pro game. Add a rules round with our 15-question rules quiz."),
    ("Prize ideas", "A can of new balls, a set of overgrips or a free court hour. Our gift ideas page has more."),
])}</div>
<p class="muted" style="margin-top:14px">More quizzes and fun: the <a href="{href("padel-rules-quiz.html")}">padel rules quiz</a>, the <a href="{href("which-side-padel.html")}">left or right side quiz</a> and <a href="{href("padel-gifts.html")}">padel gift ideas</a>. The full story is in the <a href="{href("history-of-padel.html")}">history of padel</a>.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Every answer comes from one of our sourced guides, checked against the FIP rules of padel, LTA Padel, the FIP ranking and official tour sites: history of padel, court dimensions, padel balls, racket materials, glossary, golden point vs Star Point, padel rankings (FIP ranking 23 Nov 2026), Premier Padel Finals 2026 and is padel an Olympic sport. Checked 29 Nov 2026. Written in our own words.</p></div></section>'''
tv_faq = [
    ("Who invented padel?", "Enrique Corcuera invented padel in 1969 at his home in Acapulco, Mexico. Prince Alfonso de Hohenlohe then took it to Marbella, Spain."),
    ("What are some fun facts about padel?", "Padel was invented in Mexico in 1969, the court is 20 m x 10 m, the racket has no strings and is at most 45.5 cm long, padel balls have less pressure than tennis balls, and 'bandeja' means tray in Spanish."),
    ("How many questions are in the padel trivia quiz?", "Twenty, in five topics: history, court, gear, padel words and the pro game. You can play all 20 or pick one topic."),
    ("Can I use these padel trivia questions for a club quiz?", "Yes. Use the printable list of questions and answers on this page and run one round per topic."),
    ("Is there a padel rules quiz too?", "Yes. Our 15-question padel rules quiz covers the serve, walls, net and scoring, with an explanation for each answer."),
    ("Is my score saved?", "No. The quiz runs in your browser and nothing is sent to us. Use 'Copy my score' to share it."),
]
page("padel-trivia.html", "Padel Trivia Quiz: 20 Questions and Answers (Free)",
     "Padel trivia quiz: 20 fun questions with answers on padel history, the court, gear, Spanish padel words and the pro tour. Play by topic or print for a quiz night.",
     tv, tv_faq, "Padel trivia quiz")
DEMAND_PAGES += ["padel-trivia.html"]
exec((ROOT / "demand28.py").read_text())
