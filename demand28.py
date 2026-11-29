# ---------------- DEMAND RUN 29 (29 Nov 2026): how to become a padel coach (pathway planner), level scales converter (merged into /level-calculator) ----------------
# Executed from demand27.py (shares page(), quick(), href(), e(), AD, _bq2, _cards, json).

# ---------- 1. HOW TO BECOME A PADEL COACH ----------
# Evidence: search 29 Nov 2026 'how to become a padel coach qualification' returned 19 official results: LTA 'How to become a tennis or padel coach',
# LTA Padel 'LTA Padel Instructor', 'Why become a padel coach', LTA coaching qualifications pathway, LTA padel coach courses (5+ listing pages);
# 'USPA padel coach certification' returned USA Padel certifications (RSPA, RB Padel Academy), USPTA Padel Certification (Padelmba).
# Our /padel-lessons only had one line on coach qualifications. 0 pages on how to become a coach.
PC_WHERE = [("uk", "Great Britain"), ("us", "United States"), ("other", "Somewhere else")]
PC_GOAL = [("club", "Run group sessions at my club"), ("career", "Make coaching my job"), ("juniors", "Coach juniors"), ("tennis", "I already coach tennis")]
PC = {
    "uk": {
        "h": "Your route: the LTA Padel Instructor course",
        "steps": [
            "Play regularly first. LTA Padel says the role suits intermediate and advanced players, so be confident with the glass, the volley and the bandeja.",
            "Check the course and assessment prerequisites and take the Padel Instructor readiness test on the LTA Padel site before you book.",
            "Book the LTA Padel Instructor course: five days, four core days plus one elective chosen from two.",
            "On the course you learn to run game-based group lessons for adults and juniors on one court, with communication, inclusion and the LTA tactical and technical frameworks.",
            "You finish formally trained in competition organisation and safeguarding, and you get lesson plans and videos for LTA Padel Xpress sessions.",
            "Then look at LTA padel coach accreditation and the padel coach development (CPD) courses to keep growing.",
        ],
        "src": "LTA and LTA Padel coaching pages, checked 29 Nov 2026.",
    },
    "us": {
        "h": "Your route: a USA Padel endorsed certification",
        "steps": [
            "USA Padel does not run coaching courses itself. It endorses independent padel coaching organisations after a review of their curriculum, instructors, course structure, safety and continuing education.",
            "Endorsed options listed by USA Padel include the RSPA Padel Certification and RB Padel Academy. USPTA names Padelmba USA as its padel certification provider.",
            "RSPA format: about 12 hours of online coursework (technique, feeding, business), then a 2-day workshop in person. Day 2 has the teaching and technical assessments.",
            "Your result from that one process sets your level: Level 1 Padel Instructor or Level 2 Padel Professional.",
            "Higher levels need experience. On the USPTA path, Elite (Level 3) asks for 100 hours of teaching plus set courses; Master (Level 4) asks for 500 hours, helping on three certification courses and 2+ years running padel at a club.",
            "USA Padel does not place coaches in jobs or sponsor visas: contact its member clubs about work.",
        ],
        "src": "USA Padel certifications and RSPA pages, USPTA Padel Certification page, checked 29 Nov 2026.",
    },
    "other": {
        "h": "Your route: start with your national federation",
        "steps": [
            "Find your country's padel federation. Most member federations of the International Padel Federation (FIP) run or approve coaching courses.",
            "Ask which entry course they recognise, how long it is, what it costs and what you need before you start (playing level, age, first aid, background checks).",
            "Check the course teaches group lessons, safety and safeguarding, not only technique.",
            "Get insurance before you charge for lessons. Many coaching bodies include or offer liability cover.",
            "Build hours: assist an experienced coach and run beginner sessions. Higher coaching levels usually ask for logged teaching hours.",
        ],
        "src": "General advice in our own words. Rules differ by country, so always follow your federation.",
    },
}
PC_GOAL_TIP = {
    "club": "For club group sessions, the entry course is usually enough. Start with beginner and Americano-style sessions: our <a href=\"%s\">30-day beginner plan</a> and <a href=\"%s\">drills planner</a> give you ready sessions." % (href("padel-beginner-plan.html"), href("drills.html")),
    "career": "For a career, plan the next level from day one: log every teaching hour, assist experienced coaches, and learn the business side (pricing, bookings). See what players pay on our <a href=\"%s\">padel lessons cost guide</a>." % href("padel-lessons.html"),
    "juniors": "For juniors, safeguarding training matters most. Use short games, light rackets and lots of touches: see our <a href=\"%s\">junior padel guide</a> and <a href=\"%s\">kids racket sizes</a>." % (href("junior-padel.html"), href("padel-racket-for-kids.html")),
    "tennis": "Tennis coaches already know feeding and group management. The new parts are the glass, the lob and the net game, and you still need a padel qualification. Brush up on the <a href=\"%s\">wall rules</a> and <a href=\"%s\">padel tactics</a>." % (href("wall-rules.html"), href("padel-tactics.html")),
}
_pc_ev = 'Clubs often ask coaches to run Americano, Mexicano and league nights. Our <a href="%s">Americano generator</a> and <a href="%s">league generator</a> do the draw for you.' % (href("americano.html"), href("padel-league.html"))
pc_js = json.dumps({"r": PC, "g": PC_GOAL_TIP})
pc = f'''<header class="hero"><div class="wrap"><h1>How to become a padel coach (UK, US and elsewhere)</h1>
<p class="lead">Padel is short of coaches in many countries. Pick where you live and what you want to do, and get your step-by-step route: the course to take, how long it is and what comes next. Facts from the LTA, LTA Padel, USA Padel and USPTA pages.</p>
{quick("In Great Britain the entry route is the <strong>LTA Padel Instructor</strong> course: <strong>five days</strong>, after which you can run group lessons for adults and juniors on one court. In the US, <strong>USA Padel endorses</strong> independent courses such as the <strong>RSPA Padel Certification</strong> (about 12 hours online plus a 2-day workshop) and RB Padel Academy; USPTA works with Padelmba USA. Elsewhere, start with your national padel federation.", "2026-11-29")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="pc">
<div>{_bq2("pc", "where", "Where will you coach?", PC_WHERE, "uk")}{_bq2("pc", "goal", "What do you want to do?", PC_GOAL, "club")}</div>
<aside class="result" id="pc-out" aria-live="polite"><h2>Your coaching route</h2><p>Pick a country and a goal to see your steps.</p></aside>
</div></div></section>
<script>window.PC={pc_js};</script>
{AD.format("pc-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel coaching qualifications compared</h2><p class="muted">What the official pages say, checked 29 Nov 2026. Costs are not published on these pages, so ask the provider.</p></div>
<div class="tbl"><table><thead><tr><th>Course</th><th>Where</th><th>Length</th><th>What it lets you do</th></tr></thead><tbody>
<tr><td>LTA Padel Instructor</td><td>Great Britain</td><td>5 days (4 core + 1 elective)</td><td>Group lessons for adults and juniors on one court; trained in competition organisation and safeguarding</td></tr>
<tr><td>RSPA Padel Certification (USA Padel endorsed)</td><td>United States</td><td>About 12 hours online + 2-day workshop</td><td>Level 1 Padel Instructor or Level 2 Padel Professional, set by your assessments</td></tr>
<tr><td>USPTA Padel Certification (Padelmba USA)</td><td>United States</td><td>Workshop (length not stated)</td><td>Recreational Padel Coach, Padel Instructor or Padel Professional, by test score; first year of USPTA membership included</td></tr>
<tr><td>USPTA Elite (Level 3)</td><td>United States</td><td>100 teaching hours + set courses</td><td>Next step after Professional (Level 2)</td></tr>
<tr><td>USPTA Master (Level 4)</td><td>United States</td><td>500 teaching hours, assist 3 courses, 2+ years running club padel</td><td>Top level of the USPTA path</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Am I ready to start a padel coaching course?</h2><p class="muted">Tick what is true. It is a checklist in our own words, not an entry test.</p></div>
<div class="card" id="pc-check">
<ul class="check" id="pc-list"><li><label><input type="checkbox"><span>I play padel every week and can rally off the back and side glass</span></label></li><li><label><input type="checkbox"><span>I can hit a controlled volley, lob and bandeja</span></label></li><li><label><input type="checkbox"><span>I can explain the serve, wall and scoring rules</span></label></li><li><label><input type="checkbox"><span>I have helped run a group session or Americano night</span></label></li><li><label><input type="checkbox"><span>I have checked the course prerequisites on the provider's site</span></label></li><li><label><input type="checkbox"><span>I know how I will get insurance before I charge for lessons</span></label></li></ul>
<p id="pc-score" style="font-weight:700;margin:12px 0 0" aria-live="polite">0 of 6 ticked</p>
</div>
<p class="muted" style="margin-top:12px">Weak on the rules? Take the <a href="{href("padel-rules-quiz.html")}">padel rules quiz</a>. Need to sharpen your own overheads? Use the <a href="{href("bandeja-vs-vibora.html")}">bandeja vs víbora guide</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What does a padel coach actually do?</h2></div><div class="grid">{_cards([
    ("Group lessons", "Most new coaches run sessions for 2 to 4 players on one court: a warm-up, a game-based drill, then points. The LTA course is built around this."),
    ("Feeding", "Feeding the ball well (the right height, speed and spot, again and again) is a core coaching skill, and part of the RSPA workshop."),
    ("Safety and safeguarding", "Coaches are responsible for a safe court and for protecting children and adults at risk. LTA Padel instructors finish the course trained in safeguarding."),
    ("Running events", _pc_ev),
])}</div>
<p class="muted" style="margin-top:14px">Looking for a coach instead? See <a href="{href("padel-lessons.html")}">padel lessons: cost and what to expect</a>.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 29 Nov 2026: LTA "How to become a tennis or padel coach" (four entry points, incl. LTA Padel Instructor); LTA Padel "LTA Padel Instructor" (five days, four core + one elective, group lessons for adults and juniors on a single court, competition organisation and safeguarding, Padel Xpress resources) and "Why become a padel coach"; USA Padel "Padel coaching" certifications page (endorses independent organisations; RSPA and RB Padel Academy listed; no job placement or visas) and RSPA certification page (about 12 hours online + 2-day workshop, Levels 1 to 4); USPTA "Padel Certification" (Padelmba USA, Levels 1 to 4 and teaching hours). Course prices were not published on these pages. The "elsewhere" route and the readiness checklist are our own general advice.</p></div></section>'''
pc_faq = [
    ("How do I become a padel coach in the UK?", "Take the LTA Padel Instructor course. It lasts five days (four core days and one elective) and qualifies you to run group lessons for adults and juniors on one court. Check the prerequisites and readiness test on the LTA Padel site first."),
    ("How long does it take to become a padel coach?", "In Great Britain the LTA Padel Instructor course is five days. In the US the RSPA certification is about 12 hours online plus a 2-day workshop. Higher levels take longer because they need logged teaching hours."),
    ("How do I get a padel coaching certification in the US?", "USA Padel does not run courses itself. It endorses independent providers such as the RSPA Padel Certification and RB Padel Academy. USPTA offers padel certification through Padelmba USA."),
    ("Do I need to be a good player to coach padel?", "You need to be a solid, regular player. LTA Padel says the role suits intermediate and advanced players. Check the provider's prerequisites before you book."),
    ("Can a tennis coach teach padel?", "Tennis skills help, but you still need a padel qualification. In Britain the LTA lists the LTA Padel Instructor course as the entry point for padel coaching."),
    ("How much does a padel coaching course cost?", "The official LTA, USA Padel and USPTA pages we checked do not publish prices. Ask the provider, and check whether insurance or membership is included (USPTA includes the first year of membership)."),
    ("What comes after the LTA Padel Instructor course?", "LTA padel coach accreditation and padel coach development (CPD) courses. The LTA also offers further qualifications to specialise, for example in performance or working with juniors."),
]
page("padel-coach.html", "How to Become a Padel Coach: UK and US Courses, Step by Step",
     "How to become a padel coach: LTA Padel Instructor (5 days) in the UK, USA Padel endorsed RSPA and USPTA courses in the US. Free route planner and readiness checklist.",
     pc, pc_faq, "How to become a padel coach")
DEMAND_PAGES += ["padel-coach.html"]
exec((ROOT / "demand29.py").read_text())
