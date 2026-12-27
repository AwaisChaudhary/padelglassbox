#!/usr/bin/env python3
"""Builds the padel site. `python3 build.py` = live (clean URLs). `python3 build.py --preview` = local files."""
import json, html, pathlib, sys, hashlib
import pathlib as _pl, sys as _sy
_sy.path.insert(0, str(_pl.Path(__file__).resolve().parent / "tools"))
from og import og_image

ROOT = pathlib.Path(__file__).resolve().parent
DOMAIN = "https://padelglassbox.com"
SITE = "Padel Glass Box"
ADSENSE_CLIENT = "ca-pub-1558743317014653"
GA_ID = "G-J1RHDGXZP0"
PREVIEW = "--preview" in sys.argv
D = json.loads((ROOT / "assets" / "data.json").read_text())
UPDATED = D["updated"]
e = html.escape


def v(n): return hashlib.md5((ROOT / "assets" / n).read_bytes()).hexdigest()[:8]
def href(p):
    f, hsh, frag = p.partition("#")  # keep #fragments: "a.html#b" -> "/a#b"
    return p if PREVIEW else ("/" if f == "index.html" else "/" + f[:-5]) + hsh + frag
def canon(p): return DOMAIN + ("/" if p == "index.html" else "/" + p[:-5])
def asset(n): return ("" if PREVIEW else "/") + "assets/" + n + "?v=" + v(n)


NAV = [("racket-finder.html", "Racket finder"), ("score.html", "Score keeper"), ("rules.html", "Rules"), ("shots.html", "Shots"), ("beginners.html", "Beginners")]
LOGO = '<svg viewBox="0 0 40 40" aria-hidden="true"><ellipse cx="17" cy="15" rx="12" ry="13" fill="#1747c9"/><g fill="#f4f6f1"><circle cx="13" cy="11" r="1.6"/><circle cx="19" cy="11" r="1.6"/><circle cx="13" cy="17" r="1.6"/><circle cx="19" cy="17" r="1.6"/><circle cx="16" cy="14" r="1.6"/></g><rect x="14" y="26" width="6" height="12" rx="3" fill="#1747c9"/><circle cx="31" cy="29" r="6" fill="#d4f53c" stroke="#0b1530" stroke-width="1.5"/></svg>'
AD = '<div class="ad-slot" data-ad="{}"><!-- AdSense ad unit goes here --></div>'

# ---- Mega menu (UI upgrade 29 Nov: 5 grouped dropdowns instead of 5 flat links) ----
# Each group: (key, label, featured [(file, label, one-line desc)], more [(file, label)], "see all" (href-file, text))
NAV_MENU = [
    ("tools", "Tools", [
        ("racket-finder.html", "Racket finder", "Six questions, three racket picks"),
        ("score.html", "Score keeper", "Big scoreboard with golden point"),
        ("level-calculator.html", "Level calculator", "Your level on the 1 to 7 scale"),
    ], [("americano.html", "Americano generator"), ("round-robin.html", "Round robin generator"), ("padel-tournament-bracket.html", "Tournament bracket"),
        ("padel-team-generator.html", "Team generator"), ("padel-league.html", "League generator"), ("padel-match-tracker.html", "Match tracker"),
        ("padel-training-plan.html", "Training plan generator"), ("fix-my-padel.html", "Fix my padel"), ("padel-rules-quiz.html", "Rules quiz")],
     ("all-guides.html#ag-0", "All free tools")),
    ("learn", "Learn", [
        ("beginners.html", "Beginners", "Everything for your first games"),
        ("rules.html", "Rules", "Tap the court, see the rule"),
        ("shots.html", "Shots", "Every shot, when to play it"),
    ], [("padel-tactics.html", "Tactics trainer"), ("padel-tactics-board.html", "Tactics board"), ("glossary.html", "Glossary"), ("serve-rules.html", "Serve rules"), ("wall-rules.html", "Wall and fence rules"),
        ("golden-point-star-point.html", "Golden point and Star Point"), ("positioning.html", "Where to stand"), ("padel-smash.html", "How to smash"),
        ("padel-improvement-guide.html", "How to get better"), ("drills.html", "Drills planner"), ("court-dimensions.html", "Court dimensions")],
     ("all-guides.html#ag-2", "All shots and tactics guides")),
    ("gear", "Gear", [
        ("best-padel-rackets-2026.html", "Best rackets 2026", "Our picks by level and budget"),
        ("best-padel-racket-for-beginners.html", "Rackets for beginners", "Forgiving, light and cheap"),
        ("padel-black-friday.html", "Cyber Monday deals", "What a real discount looks like"),
    ], [("intermediate-padel-racket.html", "Intermediate rackets"), ("cheap-padel-rackets.html", "Cheap rackets"), ("control-vs-power-padel-racket.html", "Control vs power"),
        ("padel-racket-shapes.html", "Racket shapes"), ("padel-racket-for-women.html", "Rackets for women"), ("padel-racket-for-kids.html", "Rackets for kids"),
        ("padel-shoes.html", "Padel shoes"), ("padel-bags.html", "Padel bags"), ("padel-balls.html", "Padel balls"), ("padel-equipment.html", "Equipment and what to wear")],
     ("all-guides.html#ag-3", "All gear and cost guides")),
    ("pro", "Pro tour", [
        ("premier-padel-2027.html", "Premier Padel 2027", "Calendar and the new format"),
        ("padel-rankings.html", "World rankings", "Men's and women's top players"),
        ("how-to-watch-premier-padel.html", "How to watch", "TV and streaming by country"),
    ], [("premier-padel-finals.html", "Premier Padel Finals"), ("premier-padel-mexico-major.html", "Mexico Major"), ("is-padel-an-olympic-sport.html", "Is padel Olympic?"),
        ("padel-statistics.html", "Padel statistics 2026"), ("padel-world-cup.html", "Padel World Cup 2026"), ("best-padel-players.html", "Best players of all time"), ("history-of-padel.html", "History of padel")],
     ("all-guides.html#ag-1", "All rules, courts and pro padel")),
    ("pickleball", "Pickleball", [
        ("pickleball-rules.html", "Pickleball rules", "The rules in plain English"),
        ("pickleball-score.html", "Pickleball score keeper", "Calls the score for you"),
        ("pickleball-court-dimensions.html", "Court dimensions", "Sizes, lines and kitchen"),
    ], [("pickleball-serve-rules.html", "Serve rules"), ("best-pickleball-paddles.html", "Best paddles 2026"), ("best-pickleball-shoes.html", "Best shoes 2026"), ("dupr-rating.html", "How to get a DUPR rating"), ("padel-vs-tennis-vs-pickleball.html", "Padel vs tennis vs pickleball"),
        ("court-sizes-compared.html", "Court sizes compared")],
     ("pickleball.html", "Pickleball guide: everything in one place")),
]
MENU_GROUP = {}
for _k, _lab, _feat, _more, _all in NAV_MENU:
    for _x in _feat + _more: MENU_GROUP.setdefault(_x[0], _lab)


def nav_html(file):
    out = []
    for key, lab, feat, more, (af, at) in NAV_MENU:
        files = [x[0] for x in feat + more]
        cur = ' data-current="1"' if file in files else ""
        f_html = "".join(f'<li><a class="mm-f" href="{href(f)}"{" aria-current=\"page\"" if f == file else ""}><b>{e(n)}</b><span>{e(d)}</span></a></li>' for f, n, d in feat)
        m_html = "".join(f'<li><a href="{href(f)}"{" aria-current=\"page\"" if f == file else ""}>{e(n)}</a></li>' for f, n in more)
        a_file, _, a_hash = af.partition("#")
        out.append(f'<li class="nav-g"{cur}><button class="nav-t" type="button" aria-expanded="false" aria-controls="mm-{key}">{lab}<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5l3 3 3-3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></button>'
                   f'<div class="mega" id="mm-{key}"><ul class="mm-feat">{f_html}</ul><ul class="mm-more">{m_html}</ul>'
                   f'<a class="mm-all" href="{href(a_file)}{"#" + a_hash if a_hash else ""}">{e(at)} <span aria-hidden="true">→</span></a></div></li>')
    return "".join(out)


def eyebrow(file):
    g = MENU_GROUP.get(file)
    if not g:
        n = file.lower()
        g = ("Pickleball" if "pickleball" in n or "dupr" in n else "Gear" if any(k in n for k in ("racket", "shoe", "bag", "ball", "gift", "equipment", "overgrip", "cost", "black-friday")) else
             "Pro tour" if any(k in n for k in ("premier", "ranking", "olympic", "statistic")) else
             "Compare" if "-vs-" in n or "dimensions" in n or "compared" in n else "Guide")
    return g


def toc_html(body):
    """'On this page' chips from the section headers (div.sh > h2). Adds ids to those h2s."""
    import re as _re
    items = []
    def _id(m):
        t = _re.sub(r"<[^>]+>", "", m.group(1))
        slug = _re.sub(r"[^a-z0-9]+", "-", html.unescape(t).lower()).strip("-")[:48].strip("-") or "s"
        while any(slug == s for s, _ in items): slug += "-2"
        items.append((slug, t))
        return f'<div class="sh"><h2 id="{slug}">{m.group(1)}</h2>'
    new = _re.sub(r'<div class="sh"><h2>(.*?)</h2>', _id, body)
    if len(items) < 3: return body, ""
    chips = "".join(f'<a href="#{s}">{t}</a>' for s, t in items[:8])
    return new, f'<nav class="toc" aria-label="On this page"><div class="wrap"><span>On this page</span><div class="toc-row">{chips}</div></div></nav>'


def faq_html(faqs):
    if not faqs: return ""
    return '<section class="faq"><div class="wrap"><h2>Questions players ask</h2>' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs) + "</div></section>"


# ---- Email signup (Kit form 10215431). Sign-ups go to Kit; Kit redirects to /thanks, then /welcome after confirming. ----
NL_SKIP = ("thanks.html", "welcome.html", "404.html", "privacy.html")
NOINDEX = ("thanks.html", "welcome.html", "404.html")
def signup(file):
    if file in NL_SKIP:
        return ""
    return """<section class="nl" id="newsletter"><div class="wrap"><div class="nl-card">
<div><h2>Free padel rules cheat sheet</h2><p>All the rules on one printable page, including golden point and the new Star Point. Plus a short email when we add new tools and guides.</p></div>
<form class="nl-form" action="https://app.kit.com/forms/10215431/subscriptions" method="post">
<label class="nl-sr" for="nl-email">Email address</label>
<input id="nl-email" type="email" name="email_address" required placeholder="Your email address" autocomplete="email">
<button type="submit">Send my cheat sheet</button>
</form>
<p class="nl-fine">Free. No spam, unsubscribe in one click. See our <a href="/privacy">privacy policy</a>.</p>
</div></div></section>"""
NL_THANKS = """<section><div class="wrap nl-done"><h1>Check your inbox</h1>
<p>We've just emailed you a confirmation link. Tap the button in that email and your padel rules cheat sheet opens straight away.</p>
<p>Can't see it after a minute? Look in your spam or promotions folder.</p>
<div class="nl-links"><a href="/score">Score keeper</a><a href="/americano">Americano draw maker</a><a href="/racket-finder">Racket finder</a></div></div></section>"""
NL_WELCOME = """<section><div class="wrap nl-done"><h1>You're in!</h1>
<p>Thanks for confirming. Here's your padel rules cheat sheet:</p>
<a class="nl-btn" href="/assets/free/padel-rules-cheat-sheet.pdf" download>Download the PDF</a>
<p>We'll email you when there's something worth knowing, never more than once a week.</p>
<div class="nl-links"><a href="/score">Score keeper</a><a href="/americano">Americano draw maker</a><a href="/racket-finder">Racket finder</a></div></div></section>"""


AFF = {
    "padel-round-rackets": "https://padelmarket.com/en/collections/rackets-round-shape",
    "padel-teardrop-rackets": "https://padelmarket.com/en/collections/rackets-teardrop-shape",
    "padel-diamond-rackets": "https://padelmarket.com/en/collections/rackets-diamond-shape",
    "padel-rackets": "https://padelmarket.com/en/collections/rackets",
    "padel-shoes": "https://padelmarket.com/en/collections/shoes",
    "padel-balls": "https://padelmarket.com/en/collections/padel-balls",
    "padel-bags": "https://padelmarket.com/en/collections/padel-bags-1",
    "padel-overgrips": "https://padelmarket.com/en/collections/accessories-overgrips",
    "padel-black-friday": "https://padelmarket.com/en/collections/black-friday",
    "padel-black-friday-rackets": "https://padelmarket.com/en/collections/black-friday-rackets",
}
# ---- Affiliate links. Pages link to /go/<slug>; _redirects sends it to the store.
# Until a programme approves us these are plain store URLs; when approved, replace the URL with the tracked link and rebuild.
AFF_ATTR = 'rel="sponsored nofollow noopener" target="_blank"'
AFF_TOP = '<div class="aff-disclosure" role="note"><div class="wrap"><strong>Affiliate disclosure:</strong> some links on this page are affiliate links. If you buy through them we may earn a small commission, at no extra cost to you. It never changes what we recommend. <a href="/about#affiliate">How we choose products</a>.</div></div>'
AFF_NOTE = '<p class="aff-note">We may earn a commission if you buy through these links, at no extra cost to you.</p>'
def go(slug): return "/go/" + slug
# 29 Nov 2026: Awin publisher 3161628 approved by Padel Market (advertiser 24562) -> tracked deep links.
from urllib.parse import quote as _q
def _awin(u, mid=24562): return f"https://www.awin1.com/cread.php?awinmid={mid}&awinaffid=3161628&clickref=padelglassbox&ued={_q(u, safe='')}"
AFF = {k: (_awin(v) if v.startswith("https://padelmarket.com") else v) for k, v in AFF.items()}
# Quick answer box (standing AI-answers rule in README)
def quick(txt, upd=None):
    return f'<div class="qa"><b>Quick answer</b><p>{txt}</p><span>Last updated {e(upd or UPDATED)}</span></div>'

def write_redirects(root):
    lines = "".join(f"/go/{k} {v} 302\n" for k, v in AFF.items())
    (root / "_redirects").write_text(lines)


# Contextual "Related guides" links (29 Nov 2026 indexing-first pass: 2+ contextual links into weakly linked pages)
RELATED = {
    "padel-match-length.html": [("tie-break.html", "Tie-break or super tie-break?", "Which events play a tie-break in every set, and who serves each point: {a}.", "padel tie break rules")],  # 5 Dec striking distance
    "first-padel-tournament.html": [("tie-break.html", "6-6 in your first event?", "Serve order, changing ends and the 10-point super tie-break: {a}.", "padel tie break rules and tracker")],  # 5 Dec striking distance
    "padel-league.html": [("tie-break.html", "Using a super tie-break?", "How the 10-point match tie-break works and who serves: {a}.", "padel tie break rules")],  # 5 Dec striking distance
    "padel-rules-quiz.html": [("tie-break.html", "Missed the tie-break question?", "Point-by-point serve order and a score checker: {a}.", "padel tie break rules")],  # 5 Dec striking distance
    "beginners.html": [("first-padel-tournament.html", "Ready for your first event?", "Which tournament to enter first, how LTA Padel grades work and a day planner: {a}.", "first padel tournament guide")],  # 5 Dec run 47
    "level-calculator.html": [("first-padel-tournament.html", "Picking a tournament category?", "Match your level to the right first event with the {a}.", "first tournament picker")],  # 5 Dec run 47
    "padel-tournament-bracket.html": [("first-padel-tournament.html", "Playing, not organising?", "Pick the right first event, plan your day and pack your bag: {a}.", "first padel tournament guide")],  # 5 Dec run 47
    "padel-group-stage-generator.html": [("first-padel-tournament.html", "Sending this to first-timers?", "Share the {a} so new pairs know what to expect.", "first padel tournament guide")],  # 5 Dec run 47
    "padel-mental-game.html": [("first-padel-tournament.html", "First event coming up?", "Which event to enter, a day timeline and a kit list: {a}.", "first padel tournament planner")],  # 5 Dec run 47
    "padel-nutrition.html": [("first-padel-tournament.html", "Tournament day timing", "Get meal, arrival and match times for your whole day in the {a}.", "tournament day planner")],  # 5 Dec run 47
    "cheap-padel-rackets.html": [("padel-equipment.html", "Rent or buy first?", "Work out when a racket pays for itself compared with club hire in the {a}.", "rent or buy calculator")],  # 30 Nov 2026 run 38
    "court-dimensions.html": [("padel-court-cost.html", "Building a court?", "Cost, build time, planning and how much space 1 to 12 courts need: {a}.", "padel court cost and build guide")],  # 30 Nov 2026 run 38
    "padel-lessons.html": [("junior-padel.html", "Lessons for a child?", "Ages, junior sessions, kit and first competitions: {a}.", "junior padel guide for parents")],  # 30 Nov 2026 AUDIT
    "golden-point-star-point.html": [("padel-mental-game.html", "Nerves on the deciding point?", "Build a calm routine for golden point and Star Point moments with the {a}.", "pressure plan and 15-second reset timer")],
    "tie-break.html": [("padel-mental-game.html", "Tight at 6-6?", "Tie-breaks are where nerves show. Make a plan in the {a}.", "padel pressure plan builder")],
    "padel-match-tracker.html": [("padel-mental-game.html", "Lose leads in matches?", "If your tracker shows lost leads, try the {a}.", "padel mental game guide")],
    "junior-padel.html": [("padel-coach.html", "Want to coach juniors?", "UK and US courses, including a route for coaching children: {a}.", "how to become a padel coach"),
                          ("padel-racket-for-kids.html", "The right junior racket", "Weight and size by age: {a}.", "padel racket for kids")],
    "drills.html": [("padel-coach.html", "Running sessions for others?", "Turn your drills into a qualification: {a}.", "how to become a padel coach"), ("padel-tactics-board.html", "Show the pattern first", "Draw the play your drill trains and animate it: {a}.", "padel tactics board")],
    "padel-training-plan.html": [("padel-coach.html", "Planning for a group?", "Qualifications that let you coach at a club: {a}.", "padel coaching courses")],
    "padel-rankings.html": [("best-padel-players.html", "The all-time greats", "Belasteguín, Navarro, Lebrón and every men's No.1 since 2013: {a}.", "best padel players of all time"),
                            ("padel-world-cup.html", "Countries, not pairs", "Spain won both 2026 titles in Doha. Every winner since 1992: {a}.", "Padel World Cup 2026 results and winners"),
                            ("is-padel-an-olympic-sport.html", "Padel at the big games", "Asian Games 2026 results and the Olympic bid: {a}.", "is padel an Olympic sport?"),
                            ("padel-statistics.html", "Padel beyond the pros", "How many people play and how many courts exist: {a}.", "padel statistics 2026")],
    "is-padel-an-olympic-sport.html": [("padel-world-cup.html", "The sport's own world title", "Spain swept the 2026 FIP World Cup in Doha; Argentina leads the all-time list with 12: {a}.", "Padel World Cup winners")],
    "premier-padel-2027.html": [("is-padel-an-olympic-sport.html", "Beyond the tour", "Where padel stands for LA 2028 and Brisbane 2032: {a}.", "padel and the Olympics"),
                                ("padel-world-cup.html", "Country v country", "The next national-team world title is Doha 2028. 2026 results and past winners: {a}.", "Padel World Cup")],  # 6 Dec striking distance
    "premier-padel-finals.html": [("padel-world-cup.html", "The other world title", "Spain swept the national-team event in Doha in November: {a}.", "Padel World Cup 2026 results")],  # 6 Dec striking distance
    "padel-trivia.html": [("padel-world-cup.html", "Know your world champions?", "Every winner since 1992, the medal table and a country record finder: {a}.", "Padel World Cup winners list")],  # 6 Dec striking distance
    "how-to-watch-premier-padel.html": [("padel-world-cup.html", "Watching the national teams", "Results, format and the next edition in Doha 2028: {a}.", "Padel World Cup")],  # 6 Dec striking distance
    "history-of-padel.html": [("best-padel-players.html", "The legends", "From Gattiker and Lasaigues to Coello and Triay: {a}.", "best padel players of all time"),
                              ("padel-world-cup.html", "Every World Cup winner", "From Madrid and Seville 1992 to Doha 2026, with the full medal table: {a}.", "Padel World Cup winners list"),
                              ("padel-trivia.html", "Test what you learned", "Twenty questions on history, gear and the pro game: {a}.", "padel trivia quiz"),
                              ("padel-statistics.html", "How big is padel now?", "40 million players, 91,234 courts and a growth calculator: {a}.", "padel statistics 2026")],
    "positioning.html": [("padel-tactics-board.html", "Draw your own plays", "Drag players, draw runs and shots, animate steps and share a link: {a}.", "padel tactics board")],  # 5 Dec run 46
    "padel-tactics.html": [("padel-tactics-board.html", "Plan it on a board", "Turn a decision into a play you can animate and send to your partner: {a}.", "padel tactics board")],
    "padel-coach.html": [("padel-tactics-board.html", "A free board for sessions", "Draw plays, add steps and send them to your group before the lesson: {a}.", "padel tactics board")],
    "padel-court-cost.html": [("padel-court-revenue-calculator.html", "Will it pay for itself?", "Hours, prices, occupancy and running costs give profit and payback time: {a}.", "padel court revenue calculator"),  # 5 Dec run 45
                              ("padel-statistics.html", "Is there demand for a new court?", "Courts and players over time in Britain, the US and the world: {a}.", "padel statistics 2026")],
    "padel-benefits.html": [("junior-padel.html", "Good for children too", "When kids can start and how junior padel works: {a}.", "junior padel guide"), ("padel-statistics.html", "You are not alone", "How many people play padel worldwide and in the UK: {a}.", "padel statistics")],
    "padel-statistics.html": [("padel-court-revenue-calculator.html", "Thinking of opening a club?", "Test income, costs and payback for your own courts with the {a}.", "padel court revenue calculator")],  # 5 Dec run 45
    "padel-booking-apps.html": [("padel-court-revenue-calculator.html", "Running a club?", "See what booking fees, prices and occupancy do to your profit: {a}.", "padel court revenue calculator"), ("padel-statistics.html", "Why courts are hard to book", "In Britain, players have grown faster than courts since 2019: {a}.", "padel statistics 2026")],
    "padel-injuries.html": [("padel-knee-pain.html", "Sore knees?", "Find the likely cause and what to change with the {a}.", "padel knee pain checker"),
                            ("padel-elbow.html", "Sore elbow?", "Check your arm load with the {a}.", "padel elbow guide"),
                            ("padel-shoulder-pain.html", "Sore shoulder?", "Where and when it hurts, exercises and a return plan: {a}.", "padel shoulder pain checker"),
                            ("padel-wrist-pain.html", "Sore wrist?", "Thumb side or little-finger side, grip size and a return plan: {a}.", "padel wrist pain checker"),  # 4 Dec run 42
                            ("padel-back-pain.html", "Sore lower back?", "Twisting, bending or smashing? Exercises and a return plan: {a}.", "padel back pain checker"),  # 4 Dec run 43
                            ("padel-ankle-sprain.html", "Rolled your ankle?", "How bad it looks, first aid, rehab and when to play again: {a}.", "padel ankle sprain checker")],  # 4 Dec run 44
    "padel-elbow.html": [("padel-shoulder-pain.html", "Shoulder sore too?", "Overheads load the shoulder most. Check it with the {a}.", "padel shoulder pain checker"),
                         ("padel-wrist-pain.html", "Wrist sore too?", "Grip, racket and wrist flicks load the wrist and elbow together. Check it with the {a}.", "padel wrist pain checker")],
    "padel-smash.html": [("padel-shoulder-pain.html", "Smashing hurts your shoulder?", "Why overheads overload the rotator cuff and how to protect it: {a}.", "padel shoulder pain guide"),
                         ("padel-back-pain.html", "Back sore after smashing?", "Arching under deep lobs loads the low back. What to change: {a}.", "padel back pain checker")],
    "bandeja-vs-vibora.html": [("padel-shoulder-pain.html", "Easy on the shoulder", "Why the bandeja is kinder than the smash, plus physio exercises: {a}.", "padel shoulder pain guide")],
    "padel-footwork.html": [("padel-ankle-sprain.html", "Protect your ankles", "Rolled one already? First aid, balance work and a return plan: {a}.", "padel ankle sprain checker")],
    "padel-workout.html": [("padel-shoulder-pain.html", "Shoulder exercises", "Band rotations, T and Y raises and a return-to-play plan: {a}.", "padel shoulder pain guide"),
                           ("padel-wrist-pain.html", "Wrist and forearm exercises", "Curls, slow lowering, ball squeezes and towel wringing: {a}.", "padel wrist pain guide"),
                           ("padel-back-pain.html", "Lower back exercises", "Knee rolls, cat-cow, bridges, bird dogs and planks: {a}.", "padel back pain guide")],
    "best-pickleball-paddles.html": [("best-pickleball-shoes.html", "Shoes next", "Court shoes, not runners: the 2026 pairs reviews agree on in the {a}.", "pickleball shoe finder")],
    "padel-shoes.html": [("best-pickleball-shoes.html", "Play pickleball too?", "Hard-court and gym soles, wide-foot fits and agreed 2026 models: {a}.", "best pickleball shoes"), ("padel-knee-pain.html", "Knees hurt after playing?", "Shoes are one cause among several. Check them all with the {a}.", "knee pain checker"),
                         ("padel-ankle-sprain.html", "Rolled an ankle?", "Shoes, loose balls and balance: first aid and a return plan in the {a}.", "padel ankle sprain checker"),
                         ("padel-black-friday.html", "Buying shoes in the sales?", "Sizes sell out first, so buy early. See {a}.", "Cyber Monday vs Black Friday for padel")],
    "padel-balls.html": [("padel-black-friday.html", "Stock up on balls", "Multi-packs are among the best sale buys. See {a}.", "when padel gear is cheapest")],
    "best-padel-rackets-2026.html": [("padel-black-friday.html", "Wait for a sale?", "What a real racket discount looks like, and the cheapest months: {a}.", "padel Black Friday and Cyber Monday guide"), ("padel-racket-database.html", "All the specs", "Weight, balance, core, face and price for 29 current rackets, plus a similar-racket finder: {a}.", "padel racket database")],  # 3 Dec run 40
    "compare-padel-rackets.html": [("padel-racket-database.html", "Look up real specs", "Filter 29 current rackets by shape, level and weight, or find one like yours, in the {a}.", "padel racket database")],  # 3 Dec run 40
    "padel-racket-shapes.html": [("padel-racket-database.html", "Shapes in real rackets", "See which 2026 models are round, teardrop or diamond in the {a}.", "padel racket database")],  # 3 Dec run 40
    "padel-bags.html": [("padel-black-friday.html", "Bags on sale", "Bags and backpacks are often discounted in late November: {a}.", "padel Cyber Monday deals")],
    "padel-for-seniors.html": [("padel-knee-pain.html", "Look after your knees", "Common causes and simple changes: {a}.", "padel knee pain checker"),
                               ("padel-benefits.html", "Why it is worth it", "Fitness, social and balance benefits: {a}.", "benefits of padel")],
    "padel-racket-for-kids.html": [("junior-padel.html", "Getting a child started", "Courses, competitions and first steps: {a}.", "junior padel guide")],
    "padel-forehand.html": [("padel-backhand.html", "The other side", "Grip, swing and drills for the backhand: {a}.", "how to hit a padel backhand")],
    "padel-grip.html": [("padel-wrist-pain.html", "Wrist hurts?", "A grip that is too thin or squeezed too hard is a common cause. Check it with the {a}.", "padel wrist pain checker"),
                        ("padel-backhand.html", "Grip in action", "How the continental grip works on the backhand: {a}.", "padel backhand guide"),
                        ("padel-forehand.html", "And the forehand", "Same grip, other side: {a}.", "padel forehand guide")],
    "shots.html": [("padel-backhand.html", "Backhand trouble?", "Step-by-step help: {a}.", "how to hit a backhand")],
    "padel-overgrip.html": [("padel-wrist-pain.html", "Thin grip, sore wrist?", "Why a thicker handle and a looser grip ease the wrist: {a}.", "padel wrist pain guide")],
    "padel-volley.html": [("padel-wrist-pain.html", "Wrist sore after volleys?", "Flicked volleys load the wrist. What to change: {a}.", "padel wrist pain checker")],
    "padel-equipment.html": [("padel-bags.html", "Which bag do you need?", "Backpack, racket bag or one with a thermal pocket: the {a}.", "padel bag picker")],
    "padel-gifts.html": [("padel-bags.html", "A bag as a gift", "Match the bag to how they play: {a}.", "padel bag picker")],
    "padel-calories.html": [("padel-benefits.html", "More than calories", "Heart, social and mental benefits: {a}.", "benefits of padel")],
    "padel-vs-tennis-vs-pickleball.html": [("padel-benefits.html", "Why people switch to padel", "What the research says: {a}.", "benefits of padel"),
                                           ("pickleball-serve-rules.html", "Pickleball serving", "Underhand, below the waist, diagonal: {a}.", "pickleball serve rules")],
    "pickleball-rules.html": [("pickleball-serve-rules.html", "Serve rules in detail", "Volley serve, drop serve and faults: {a}.", "pickleball serve rules"),
                              ("best-pickleball-paddles.html", "Which paddle?", "Weight, 14 vs 16 mm core and the 2026 models reviews agree on: {a}.", "best pickleball paddles 2026")],
    "pickleball-score.html": [("pickleball-serve-rules.html", "Who serves next?", "Serve order and the serve itself: {a}.", "pickleball serve rules"),
                              ("best-pickleball-paddles.html", "Need a paddle?", "Find your specs in a minute: {a}.", "pickleball paddle finder")],
}
# 6 Dec 2026 striking distance: /padel-for-seniors (pos ~26) links in with query wording
for _f, _row in [
    ("beginners.html", ("padel-for-seniors.html", "Starting at 50, 60 or 70?", "A gentle first month, kit for older players and senior events: {a}.", "padel for seniors and over 50s")),
    ("padel-lessons.html", ("padel-for-seniors.html", "Lessons for older beginners", "What to ask the club and how to build up safely: {a}.", "padel for over 50s")),
    ("padel-vs-tennis-vs-pickleball.html", ("padel-for-seniors.html", "Choosing as an older player?", "Padel, tennis and pickleball compared for over 50s: {a}.", "padel for seniors")),
    ("padel-racket-weight.html", ("padel-for-seniors.html", "Racket for an older player", "Light, round and soft is the usual start: {a}.", "padel for seniors guide")),
    ("padel-knee-pain.html", ("padel-for-seniors.html", "Playing in your 50s and beyond", "A first-month plan with rest days and strength work: {a}.", "padel for over 50s")),
    # 13 Dec 2026 second pass: age group finder + 2026 Senior World Cup results
    ("padel-world-cup.html", ("padel-for-seniors.html", "The senior world title", "Argentina and Spain won the 2026 FIP Senior World Cup in Buenos Aires: {a}.", "padel for seniors")),
    ("first-padel-tournament.html", ("padel-for-seniors.html", "Entering a 40+, 50+ or 60+ event?", "Find your senior age group by year of birth: {a}.", "senior padel age groups")),
    ("padel-benefits.html", ("padel-for-seniors.html", "Starting padel over 50?", "A safe first month, the right racket and senior events: {a}.", "padel for over 50s")),
    # 19 Dec 2026 third pass: weekly planner + "is padel safe for older players" (Achilles)
    ("padel-injuries.html", ("padel-for-seniors.html", "Over 50? Protect your Achilles", "Why calves and Achilles tendons are the big risk for older players and a weekly plan with rest days: {a}.", "is padel safe for seniors")),
    ("warm-up.html", ("padel-for-seniors.html", "Warming up in your 50s, 60s or 70s?", "Plan your padel week with rest, strength and balance days: {a}.", "padel for seniors weekly planner")),
    ("padel-shoes.html", ("padel-for-seniors.html", "Shoes for older players", "Grip, calves and a safe build-up for over 50s: {a}.", "padel for seniors")),
    ("padel-ankle-sprain.html", ("padel-for-seniors.html", "Coming back over 50?", "How many days a week to play, with rest and balance days built in: {a}.", "padel for over 50s planner")),
    ("padel-workout.html", ("padel-for-seniors.html", "Training in your 50s, 60s or 70s?", "Strength and balance alongside a gentle padel build-up: {a}.", "padel for seniors")),
    # 25 Dec 2026 fourth pass: padel after a hip or knee replacement (#joint)
    ("padel-knee-pain.html", ("padel-for-seniors.html#joint", "Had a knee replacement?", "When people usually return to doubles racket sports, and a step-by-step checker: {a}.", "padel after a knee replacement")),
    ("padel-injuries.html", ("padel-for-seniors.html#joint", "Back after a hip or knee replacement?", "What hospitals advise for racket sports and how to start padel gently: {a}.", "padel after a hip or knee replacement")),
    ("padel-back-pain.html", ("padel-for-seniors.html#joint", "New hip?", "Typical timing and the groundwork before your first game: {a}.", "padel after a hip replacement")),
    ("padel-vs-tennis-vs-pickleball.html", ("padel-for-seniors.html#joint", "Choosing a sport after a joint replacement?", "What hospitals say about doubles pickleball and tennis, and how padel compares: {a}.", "padel after joint replacement")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 13 Dec 2026 striking distance 2nd pass: /how-to-serve-padel ("padel serve" pos ~56) more links in
for _f, _row in [
    ("score.html", ("how-to-serve-padel.html", "Whose serve is it?", "Who serves this game, from which side and who receives: {a}.", "padel serve: who serves now")),
    ("tie-break.html", ("how-to-serve-padel.html", "Serve order in the rest of the set", "Who serves each game, and what to do if someone serves out of turn: {a}.", "padel serve order")),
    ("golden-point-star-point.html", ("how-to-serve-padel.html", "Serving the deciding point", "Where to aim on a big point, and who serves next: {a}.", "padel serve guide")),
    ("padel-etiquette.html", ("how-to-serve-padel.html", "Wrong server? Wrong side?", "What the rules say when it happens in a friendly: {a}.", "padel serve rules and order")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 19 Dec 2026 striking distance 3rd pass: /how-to-serve-padel ("padel serve" pos ~56) double fault calculator, links in
for _f, _row in [
    ("padel-match-tracker.html", ("how-to-serve-padel.html", "Too many double faults?", "Big first serve or safe first serve? Compare both with your own numbers: {a}.", "padel serve double fault calculator")),
    ("padel-mental-game.html", ("how-to-serve-padel.html", "Serving on a big point", "Why the safe first serve usually wins at 40-40, plus where to aim: {a}.", "padel serve")),
    ("drills.html", ("how-to-serve-padel.html", "Serve drills with a tracker", "Ten serves per target, your serve percentage and double faults per match: {a}.", "padel serve practice")),
    ("padel-statistics.html", ("how-to-serve-padel.html", "Your own serve numbers", "First-serve %, second-serve % and double faults per 100 points: {a}.", "padel serve statistics")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 26 Dec 2026 striking distance 4th pass: /padel-volley "volley or let it bounce" links in
for _f, _row in [
    ("padel-back-glass.html", ("padel-volley.html#vlg-s", "Volley it or let it go to the glass?", "Three questions tell you whether to volley or let the ball bounce: {a}.", "volley or let it bounce padel")),
    ("beginners.html", ("padel-volley.html#vlg-s", "Should I volley or let it bounce?", "At the net, at the back and in between, with the FIP rules: {a}.", "should you volley or let the ball bounce in padel")),
    ("padel-tactics.html", ("padel-volley.html#vlg-s", "Take it early or use the glass?", "A quick decision table for every position on court: {a}.", "padel volley or let it bounce")),
    ("fix-my-padel.html", ("padel-volley.html#vlg-s", "Swinging at balls that were going out?", "When to leave a ball that will hit your glass without bouncing: {a}.", "padel volley decision")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 20 Dec 2026 striking distance 3rd pass: /padel-volley net reaction timer links in
for _f, _row in [
    ("padel-footwork.html", ("padel-volley.html#vrt-s", "How much time at the net?", "A firm drive reaches you in about half a second. Work out your own time with the net reaction timer: {a}.", "padel volley reaction timer")),
    ("drills.html", ("padel-volley.html#vrt-s", "Volley drills that feel too fast?", "See how much time each position gives you, then pick your volley: {a}.", "how much time to volley in padel")),
    ("padel-statistics.html", ("padel-volley.html#vrt-s", "How fast is a padel smash?", "Measured smash speeds and what they mean for your reaction time at the net: {a}.", "padel volley timer")),
    ("padel-fitness-test.html", ("padel-volley.html#vrt-s", "Reaction speed at the net", "Why the racket must be up before they hit, in numbers: {a}.", "padel volley")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 13 Dec 2026 striking distance 2nd pass: /padel-volley more links in
for _f, _row in [
    ("padel-smash.html", ("padel-volley.html", "Ball not high enough to smash?", "Can you still hit down? Check it with the volley height checker: {a}.", "padel volley")),
    ("padel-lob.html", ("padel-volley.html", "After the lob, take the net", "How to volley in padel, plus the drop volley and half volley: {a}.", "how to volley in padel")),
    ("padel-return-of-serve.html", ("padel-volley.html", "Serve and volley coming?", "The first volley, the half volley and where to aim: {a}.", "padel volley guide")),
    ("padel-solo-practice.html", ("padel-volley.html", "Wall volleys alone", "Technique and a volley practice counter: {a}.", "padel volley drills")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 6 Dec 2026 striking distance: /padel-volley (pos ~55 for "padel volley") links in with query wording
for _f, _row in [
    ("padel-forehand.html", ("padel-volley.html", "Forehand at the net?", "Grip, step and the short punch, plus a practice counter: {a}.", "padel volley technique")),
    ("padel-backhand.html", ("padel-volley.html", "Backhand volley breaking down?", "Forehand vs backhand volley side by side: {a}.", "padel volley guide")),
    ("positioning.html", ("padel-volley.html", "At the net, what now?", "Where to stand and where to aim each volley: {a}.", "padel volley map")),
    ("net-rules.html", ("padel-volley.html", "Volleying without the fault", "Technique, volley rules and drills: {a}.", "padel volley guide")),
    ("padel-defence.html", ("padel-volley.html", "From defence to the net", "Once you are at the net, pick the right volley: {a}.", "padel volley picker")),
    ("shots.html", ("padel-volley.html", "The shot that keeps you at the net", "Types, rules and a practice counter: {a}.", "padel volley")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 11 Dec 2026 striking distance (run 2): /positioning ("where to stand in padel", "padel positioning") links in with query wording
for _f, _row in [
    ("padel-footwork.html", ("positioning.html", "Where should your feet take you?", "Net, back glass and transition spots for every moment: {a}.", "where to stand in padel")),
    ("padel-communication.html", ("positioning.html", "Moving as a pair", "How far apart to stand and when to go up together: {a}.", "padel positioning guide")),
    ("which-side-padel.html", ("positioning.html", "Picked your side?", "Now see where to stand on it, with a tap-the-court trainer: {a}.", "where to stand in padel")),
    ("how-to-serve-padel.html", ("positioning.html", "After the serve", "Where the server and partner stand, and where to go next: {a}.", "padel positioning")),
    ("beginners.html", ("positioning.html", "Lost on court?", "Test yourself on seven match moments: {a}.", "where to stand in padel trainer")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 11 Dec 2026 striking distance: /padel-defence ("padel defence", "how to defend a smash in padel", "padel block volley", "where to stand when defending") links in with query wording
for _f, _row in [
    ("padel-smash.html", ("padel-defence.html", "On the other end of a smash?", "Where to stand and how to keep it alive, with a defence tracker: {a}.", "how to defend a smash in padel")),
    ("bandeja-vs-vibora.html", ("padel-defence.html", "Facing a bandeja or víbora", "Lob, block or let it off the glass: {a}.", "padel defence")),
    ("positioning.html", ("padel-defence.html", "Defending from the back", "Where both defenders stand, with a court drawing: {a}.", "where to stand when defending in padel")),
    ("padel-back-glass.html", ("padel-defence.html", "Defend the smash", "Read the overhead, block or lob, and the rules for defenders: {a}.", "padel defence tips")),
    ("padel-tactics.html", ("padel-defence.html", "When you are pushed back", "How to defend until you can take the net again: {a}.", "padel defensive tactics")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 11 Dec 2026 striking distance: /padel-chiquita ("chiquita padel", "what is a chiquita in padel", "how to hit a chiquita") links in with query wording
for _f, _row in [
    ("padel-lob.html", ("padel-chiquita.html", "The lob's low partner", "What a chiquita in padel is, where to aim it and a practice tracker: {a}.", "chiquita padel")),
    ("padel-volley.html", ("padel-chiquita.html", "Low ball at your feet?", "How to deal with a chiquita, and how to hit one yourself: {a}.", "what is a chiquita in padel")),
    ("padel-defence.html", ("padel-chiquita.html", "From defence to the net", "A soft, low ball that makes the net pair hit up: {a}.", "how to hit a chiquita")),
    ("padel-tactics.html", ("padel-chiquita.html", "Win back the net", "Chiquita vs lob vs drive, and when each one works: {a}.", "chiquita vs lob")),
    ("padel-return-of-serve.html", ("padel-chiquita.html", "A low return", "When to play a chiquita at the incoming server's feet: {a}.", "chiquita in padel")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 10 Dec 2026 striking distance: /padel-back-glass ("padel back glass", "how to play off the back glass", "padel back wall", "contrapared") links in with query wording
for _f, _row in [
    ("beginners.html", ("padel-back-glass.html", "The hardest skill for new players", "Let it come off the back glass: where to stand, with a rebound viewer: {a}.", "how to play off the back glass")),
    ("padel-defence.html", ("padel-back-glass.html", "Defend off the back wall", "Which shot at which height, the contrapared and drills: {a}.", "padel back wall defence")),
    ("positioning.html", ("padel-back-glass.html", "How far from the back glass?", "See where the ball comes out for slow, medium and fast balls: {a}.", "padel back glass guide")),
    ("padel-racket-for-tennis-players.html", ("padel-back-glass.html", "Coming from tennis?", "The back glass is the big new skill. Basics, drills and rules: {a}.", "playing off the back glass")),
    ("wall-rules.html", ("padel-back-glass.html", "Now play it", "How to return a ball off your back glass, and the contrapared: {a}.", "how to play off the back wall")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 10 Dec 2026 striking distance: /padel-return-of-serve ("padel return of serve", "how to return serve in padel", "where to stand to return serve padel") links in with query wording
for _f, _row in [
    ("serve-rules.html", ("padel-return-of-serve.html", "On the receiving end?", "Return rules with FIP numbers, where to stand and a return tracker: {a}.", "padel return of serve")),
    ("how-to-serve-padel.html", ("padel-return-of-serve.html", "Now return it", "Which return beats each serve, plus a return tracker: {a}.", "how to return serve in padel")),
    ("positioning.html", ("padel-return-of-serve.html", "Receiving the serve", "Where to stand to return serve, and where your partner goes: {a}.", "where to stand to return serve")),
    ("golden-point-star-point.html", ("padel-return-of-serve.html", "Receiving the deciding point", "Which return to play under pressure, and the receiving rules: {a}.", "padel return of serve guide")),
    ("padel-chiquita.html", ("padel-return-of-serve.html", "The chiquita as a return", "When to play it low off the serve, and when to lob: {a}.", "return of serve in padel")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 10 Dec 2026 striking distance: /bandeja-vs-vibora ("bandeja padel", "víbora padel", "how to hit a víbora", "bandeja vs víbora") links in with query wording
for _f, _row in [
    ("padel-smash.html", ("bandeja-vs-vibora.html", "Not an easy smash?", "When to play a bandeja or víbora instead, and how to hit each one: {a}.", "bandeja vs víbora")),
    ("padel-lob.html", ("bandeja-vs-vibora.html", "How they answer your lob", "The bandeja and víbora explained, with the contact point compared: {a}.", "padel bandeja and víbora")),
    ("padel-volley.html", ("bandeja-vs-vibora.html", "Lobbed at the net?", "Bandeja to keep the net, víbora to attack, step by step: {a}.", "how to hit a víbora")),
    ("positioning.html", ("bandeja-vs-vibora.html", "Your overhead from the net", "Pick bandeja, víbora or smash in four questions: {a}.", "bandeja vs víbora chooser")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 10 Dec 2026 striking distance: /padel-lob ("padel lob", "how to lob in padel", "padel lob rules", "types of lob") links in with query wording
for _f, _row in [
    ("padel-smash.html", ("padel-lob.html", "On the other side of the smash", "How to hit a padel lob they cannot smash, plus a lob tracker: {a}.", "padel lob guide")),
    ("padel-return-of-serve.html", ("padel-lob.html", "Returning with a lob?", "High lob or fast lob, where it should land and the lob rules: {a}.", "how to lob in padel")),
    ("bandeja-vs-vibora.html", ("padel-lob.html", "Where the overhead starts", "Lob types, landing zones and how to answer a lob: {a}.", "padel lob")),
    ("padel-tactics.html", ("padel-lob.html", "The shot that wins the net back", "When to lob, which lob and a tracker for your practice: {a}.", "padel lob tactics")),
    ("padel-back-glass.html", ("padel-lob.html", "Lob back after the glass", "Let it drop, lift it high and deep: {a}.", "padel lob technique")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 9 Dec 2026 striking distance: /padel-smash ("padel smash", "how to smash in padel", "x3 / x4 padel") links in with query wording
for _f, _row in [
    ("padel-lob.html", ("padel-smash.html", "Your lob fell short?", "Where the other pair will aim their smash, flat, kick, x3 or x4: {a}.", "padel smash aim map")),
    ("padel-back-glass.html", ("padel-smash.html", "Why some smashes don't come back", "Flat and kick smashes stay in; x3 and x4 fly out. See where each one bounces: {a}.", "padel smash types")),
    ("padel-defence.html", ("padel-smash.html", "Know the smash you are facing", "Flat, kick, x3 or x4, and the rules on each: {a}.", "padel smash guide")),
    ("positioning.html", ("padel-smash.html", "Short lob at the net?", "When to smash it, where to aim and how to finish: {a}.", "how to smash in padel")),
    ("padel-volley.html", ("padel-smash.html", "From volley to smash", "Six steps, an aim map and the x3 and x4 explained: {a}.", "padel smash")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 9 Dec 2026 striking distance: /out-of-court-play links in with query wording
for _f, _row in [
    ("padel-smash.html", ("out-of-court-play.html", "Can they chase your x3?", "Por 3 vs por 4 and the padel out of court rules: {a}.", "padel out of court rules")),
    ("padel-defence.html", ("out-of-court-play.html", "Smash went out the door?", "When you may run outside to play it back: {a}.", "playing outside the court in padel")),
    ("wall-rules.html", ("out-of-court-play.html", "Over the wall, then what?", "Side wall, door or back wall: the out-of-court calls: {a}.", "padel out of court rules")),
    ("padel-back-glass.html", ("out-of-court-play.html", "When the ball leaves the court", "Which balls you may chase outside: {a}.", "out-of-court play checker")),
    ("court-dimensions.html", ("out-of-court-play.html", "Space around the court", "Door sizes and the clear area for out-of-court play: {a}.", "out-of-court play court specs")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 23 Dec 2026 striking distance: /glossary ("padel terms", Dutch "padel termen") links in with query wording
for _f, _row in [
    ("padel-lessons.html", ("glossary.html", "Words your coach will use", "Bandeja, globo, salida de pared and more, with flashcards: {a}.", "padel terms glossary")),
    ("padel-communication.html", ("glossary.html", "Calls in Spanish too", "Mía, tuya, fuera and other court words in English and Spanish: {a}.", "English to Spanish padel terms")),
    ("first-padel-tournament.html", ("glossary.html", "Know the scoring words", "Deuce, golden point, break, super tie-break: {a}.", "padel terms explained")),
    ("padel-beginner-plan.html", ("glossary.html", "Learn the words in week one", "Ten minutes with the padel terms flashcards: {a}.", "padel terms flashcards")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 7 Dec 2026 striking distance: /shots ("padel shots" pos ~36-56) links in with query wording
for _f, _row in [
    ("glossary.html", ("shots.html", "See the shots in action", "Every padel shot type with its Spanish name and ball path: {a}.", "padel shots explained")),
    ("bandeja-vs-vibora.html", ("shots.html", "The other padel shots", "Lob, chiquita, contrapared, bajada and a shot picker: {a}.", "all padel shots")),
    ("padel-lob.html", ("shots.html", "Which shot after the lob?", "Pick the right padel shot for each situation: {a}.", "padel shot picker")),
    ("padel-chiquita.html", ("shots.html", "Every padel shot type", "15 shots with names, levels and ball paths: {a}.", "types of padel shots")),
    ("padel-back-glass.html", ("shots.html", "Shots off the glass and beyond", "Contrapared, bajada and every other padel shot: {a}.", "padel shots")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 13 Dec 2026 striking distance 2nd pass: more links in to /shots with query wording
for _f, _row in [
    ("padel-footwork.html", ("shots.html", "Footwork first, then the shot", "All padel shot types and names, with a picker: {a}.", "types of padel shots")),
    ("padel-defence.html", ("shots.html", "From defence to attack", "Lob, chiquita, bajada and every other padel shot: {a}.", "padel shots explained")),
    ("padel-forehand.html", ("shots.html", "Beyond the forehand", "Every padel shot name, its spin and the shot rules: {a}.", "padel shot names")),
    ("drills.html", ("shots.html", "Know what you are drilling", "All padel shots explained, plus a name-the-shot quiz: {a}.", "padel shots")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 21 Dec 2026 striking distance: /shots (3rd pass) links in
for _f, _row in [
    ("padel-smash.html", ("shots.html#shot-win", "How often does a smash win the point?", "Flat smash, topspin smash and bandeja compared, from 1,015 overheads in pro finals: {a}.", "padel shots that win points")),
    ("padel-tactics.html", ("shots.html#shot-use", "Which shots matter most?", "How often each shot is really used in a match: {a}.", "most used padel shots")),
    ("level-calculator.html", ("shots.html#shot-check", "What should you practise next?", "Rate nine shots and see which one to work on: {a}.", "padel shot check")),
    ("padel-statistics.html", ("shots.html#shot-use", "Shot statistics", "The share of volleys, lobs, bandejas and smashes in a match: {a}.", "padel shots by numbers")),
    ("which-side-padel.html", ("shots.html#shot-use", "Left and right side in numbers", "Which shots each side plays more often: {a}.", "padel shots by side")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 27 Dec 2026 striking distance: /shots 4th pass (padel shots by level) links in
for _f, _row in [
    ("level-calculator.html", ("shots.html#shot-levels", "Which shots go with your level?", "Tick the shots you can play in a match and see your stage and next shot: {a}.", "padel shots by level")),
    ("padel-improvement-guide.html", ("shots.html#shot-levels", "Your next shot to learn", "Shots by level, from the first serve to the víbora: {a}.", "padel shots by level")),
    ("padel-lessons.html", ("shots.html#shot-levels", "What will you learn, and when?", "The shots players usually add at each level: {a}.", "padel shots for each level")),
    ("padel-beginner-plan.html", ("shots.html#shot-levels", "The beginner shot list", "The four shots to own first, and what comes after: {a}.", "what shots a beginner needs")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 24 Dec 2026 striking distance: /rules 3rd pass (one-page printable cheat sheet) links in
for _f, _row in [
    ("padel-lessons.html", ("rules.html#cheat-sheet", "Bring the rules to your lesson", "Every rule a beginner needs on one printable page: {a}.", "padel rules cheat sheet")),
    ("padel-league.html", ("rules.html#cheat-sheet", "Same rules for every team", "Print the one-page sheet with your league's deuce and third-set choice: {a}.", "printable padel rules")),
    ("americano.html", ("rules.html#cheat-sheet", "New players at your Americano?", "Pin up the rules on one page: {a}.", "padel rules on one page")),
    ("padel-beginner-plan.html", ("rules.html#cheat-sheet", "Keep the rules on your phone", "Save the one-page sheet as a PDF before week one: {a}.", "padel rules for beginners")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 7 Dec 2026 striking distance: /how-to-serve-padel (pos ~56 for "padel serve") links in with query wording
for _f, _row in [
    ("serve-rules.html", ("how-to-serve-padel.html", "Legal, now make it good", "Technique, where to aim and a serve picker: {a}.", "padel serve guide")),
    ("padel-return-of-serve.html", ("how-to-serve-padel.html", "The other side of the serve", "Targets, spin and the 2026 serve rules: {a}.", "padel serve")),
    ("beginners.html", ("how-to-serve-padel.html", "Your first serves", "Six steps, the rules and a practice tracker: {a}.", "padel serve for beginners")),
    ("shots.html", ("how-to-serve-padel.html", "Every point starts here", "Where to aim and which serve to hit: {a}.", "padel serve")),
    ("padel-racket-for-tennis-players.html", ("how-to-serve-padel.html", "No more overhead serve", "Padel serve vs tennis serve, side by side: {a}.", "padel serve vs tennis serve")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 8 Dec 2026 striking distance: /net-rules ("padel regler bat over nettet", "can your racket go over the net") links in
for _f, _row in [
    ("padel-volley.html", ("net-rules.html", "Can your racket go over the net?", "Follow-through, touching the net and balls that spin back: {a}.", "padel net rules")),
    ("padel-smash.html", ("net-rules.html", "Your smash spun back over?", "When they may reach over the net to play it: {a}.", "padel net rules checker")),
    ("padel-chiquita.html", ("net-rules.html", "Close to the net?", "What you may and may not touch, with FIP rule numbers: {a}.", "padel net rules")),
    ("positioning.html", ("net-rules.html", "Standing close to the net", "Touching the net, reaching over and jumping over: {a}.", "padel net rules")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 8 Dec 2026 striking distance: /padel-calories (pos ~7 for padel calories) links in with query wording
for _f, _row in [
    ("padel-benefits.html", ("padel-calories.html", "How many calories does padel burn?", "Per hour by your weight, plus padel vs tennis, squash and badminton: {a}.", "padel calories calculator")),
    ("padel-vs-squash.html", ("padel-calories.html", "Which burns more calories?", "Squash, padel, tennis and badminton per hour, side by side: {a}.", "padel calories vs other sports")),
    ("padel-fitness-test.html", ("padel-calories.html", "Calories and heart rate in a match", "What studies measured and your own kcal per hour: {a}.", "padel calories calculator")),
    ("padel-workout.html", ("padel-calories.html", "How much does a match burn?", "Enter weight, time and effort: {a}.", "padel calories calculator")),
    ("padel-nutrition.html", ("padel-calories.html", "How much energy will you use?", "Calories per hour for your weight and match: {a}.", "padel calories burned")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 15 Dec 2026 striking distance 2nd pass: /rules links in with query wording (deep links go in body text)
for _f, _row in [
    ("golden-point-star-point.html", ("rules.html", "What else changed in 2026?", "Warm-up, drinks, dropped rackets and what stayed the same: {a}.", "new padel rules for 2026")),
    ("serve-rules.html", ("rules.html", "Served from the wrong side?", "Which points count and when to fix it: {a}.", "padel rules explained")),
    ("first-padel-tournament.html", ("rules.html", "Know the rules on the day", "Every common call with its FIP rule number: {a}.", "padel rules finder")),
    ("padel-etiquette.html", ("rules.html", "Agree the rules first", "Choose deuce, third set and warm-up, then share the card: {a}.", "padel match rules")),
    ("which-side-padel.html", ("rules.html", "Can partners swap sides?", "Only at the start of a new set when you receive. See {a}.", "padel rules for beginners")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 23 Dec 2026 striking distance 3rd pass: /net-rules odd calls links in
for _f, _row in [
    ("padel-rules-quiz.html", ("net-rules.html#odd-net", "Missed a net question?", "Through the net, a stray ball, a split ball and every touch: {a}.", "padel net rules")),
    ("padel-etiquette.html", ("net-rules.html#odd-net", "Who calls a net touch?", "The fair way when there is no umpire, plus every net call: {a}.", "padel net rules")),
    ("padel-defence.html", ("net-rules.html", "Ball spun back over the net?", "When you may reach over and when a touch loses the point: {a}.", "can your racket go over the net in padel")),
    ("drills.html", ("net-rules.html", "Net drills without net faults", "Follow-through over the net is fine, touching it is not: {a}.", "padel net rules")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 15 Dec 2026 striking distance 2nd pass: /net-rules links in with query wording
for _f, _row in [
    ("serve-rules.html", ("net-rules.html", "Serve hit the net?", "When it is replayed, when it is a fault, and every other net call: {a}.", "padel net rules")),
    ("how-to-serve-padel.html", ("net-rules.html", "Net serve or fault?", "What happens after the ball clips the net: {a}.", "padel serve net rules")),
    ("padel-vs-tennis-vs-pickleball.html", ("net-rules.html", "Can the racket cross the net?", "Padel, tennis and pickleball net rules side by side: {a}.", "net rules compared")),
    ("glossary.html", ("net-rules.html", "Net terms in real calls", "Net cord, reaching over and touching the net: {a}.", "padel net rules explained")),
    ("padel-back-glass.html", ("net-rules.html", "Ball spinning back over the net?", "When you may reach over to play it: {a}.", "can your racket go over the net in padel")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 24 Dec 2026 striking distance 3rd pass: /padel-calories#vs-everyday links in
for _f, _row in [
    ("padel-cost.html", ("padel-calories.html#vs-everyday", "Padel or the gym?", "Calories in padel vs running, walking, cycling and gym sessions: {a}.", "padel vs running calories")),
    ("padel-cool-down.html", ("padel-calories.html#vs-everyday", "How hard was your game?", "See what an hour of padel equals in running, walking or cycling: {a}.", "padel vs other exercise")),
    ("padel-weather.html", ("padel-calories.html#vs-everyday", "Rained off?", "How long a run, walk or gym session matches your padel game: {a}.", "swap padel for another workout")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 15 Dec 2026 striking distance 2nd pass: /padel-calories links in with query wording
for _f, _row in [
    ("padel-match-length.html", ("padel-calories.html", "How many calories does a match burn?", "Total and active calories for your weight and match length: {a}.", "padel calories calculator")),
    ("padel-for-seniors.html", ("padel-calories.html", "Calories and effort over 50", "Add your age to see how hard a game is for you, plus active vs total calories: {a}.", "padel calories by age")),
    ("padel-vs-tennis-vs-pickleball.html", ("padel-calories.html", "Which burns more calories?", "Padel vs tennis, squash and badminton per hour by weight: {a}.", "padel vs tennis calories")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 8 Dec 2026 striking distance: /rules ("padel rules", "how to play padel") links in with query wording
for _f, _row in [
    ("beginners.html", ("rules.html", "The rules in 8 steps", "How to play padel, from the serve to the score: {a}.", "padel rules explained simply")),
    ("padel-rules-quiz.html", ("rules.html", "Check an answer", "Search every common call with its FIP rule number: {a}.", "padel rule finder")),
    ("glossary.html", ("rules.html", "From words to rules", "Serve, walls, net and scoring in plain English: {a}.", "padel rules")),
    ("padel-vs-tennis-vs-pickleball.html", ("rules.html", "Padel rules vs tennis rules", "Serve, walls, net height and deuce, side by side: {a}.", "padel rules guide")),
    ("padel-racket-for-tennis-players.html", ("rules.html", "Rules that catch tennis players out", "Underhand serve, the glass and golden point: {a}.", "padel rules for tennis players")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 14 Dec 2026 striking distance: /padel-grip ("how to hold a padel racket", "padel grip") links in with query wording
for _f, _row in [
    ("padel-racket-for-tennis-players.html", ("padel-grip.html", "Your tennis forehand grip won't work", "Padel uses one grip for almost everything. Compare padel and tennis grips and check yours: {a}.", "padel grip vs tennis grip")),
    ("beginners.html", ("padel-grip.html", "Hold it right from day one", "The continental grip in 6 steps, plus a checker that names the grip you use now: {a}.", "how to hold a padel racket")),
    ("padel-vs-tennis-vs-pickleball.html", ("padel-grip.html", "Padel grip vs tennis grip", "One grip, a compulsory wrist cord and no numbered handle sizes: {a}.", "padel grip guide")),
    ("padel-overgrip.html", ("padel-grip.html#fit", "How many overgrips?", "Finger test plus a planner that says whether to add, keep or remove a layer: {a}.", "how many overgrips on a padel racket")),
    ("padel-wrist-pain.html", ("padel-grip.html#fit", "Is your handle the right size?", "A handle that is too thin makes you squeeze harder. Check yours: {a}.", "padel handle fit planner")),
    ("racket-care.html", ("padel-grip.html#fit", "Re-gripping?", "Decide how many overgrips your hand needs before you wrap: {a}.", "padel overgrip planner")),
    ("padel-elbow.html", ("padel-grip.html", "Check your grip", "Squeezing hard all the time is linked to elbow pain. Check your grip and grip pressure: {a}.", "padel grip checker")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 8 Dec 2026 striking distance: /score ("padel scoring", "how does padel scoring work") links in with query wording
for _f, _row in [
    ("golden-point-star-point.html", ("score.html", "How the whole score works", "Points, sets, ends and breaks, with a score caller: {a}.", "padel scoring explained")),
    ("tie-break.html", ("score.html", "Before 6-6", "How to call every score in a normal game, and what a break point is: {a}.", "padel scoring explained")),
    ("glossary.html", ("score.html", "Scoring words in action", "Love, deuce, break point and set point, with a game played point by point: {a}.", "how padel scoring works")),
    ("padel-match-length.html", ("score.html", "New to the score?", "15, 30, 40, deuce and the official match formats: {a}.", "padel scoring guide")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 9 Dec 2026 striking distance: /wall-rules ("padel wall rules", "can you hit the wall in padel") links in with query wording
for _f, _row in [
    ("padel-back-glass.html", ("wall-rules.html", "Glass or fence: is it still in?", "Every wall call with its FIP rule, and a tap-a-wall court: {a}.", "padel wall rules")),
    ("padel-lob.html", ("wall-rules.html", "When the lob hits the fence or ceiling", "Glass, fence, ceiling and stuck balls, called by the FIP rules: {a}.", "padel wall and fence rules")),
    ("padel-defence.html", ("wall-rules.html", "Which walls can you use?", "Your own glass yes, your own fence no, and every other wall call: {a}.", "padel wall rules explained")),
    ("padel-vs-squash.html", ("wall-rules.html", "Walls work differently in padel", "In padel the ball must bounce before it hits their wall. All the calls: {a}.", "padel wall rules")),
    ("court-dimensions.html", ("wall-rules.html", "What the walls are for", "Which glass and fence you may play off, and when: {a}.", "padel glass and fence rules")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 27 Dec 2026 striking distance: /court-sizes-compared 4th pass ("ceiling height for padel / badminton / tennis") links in to #ceiling
for _f, _row in [
    ("court-dimensions.html", ("court-sizes-compared.html#ceiling", "Ceiling height by sport", "Padel needs 6 m, tennis 9 m, badminton up to 12 m: check your hall: {a}.", "ceiling height for padel, tennis and badminton")),
    ("padel-court-cost.html", ("court-sizes-compared.html#ceiling", "Is your building tall enough?", "Clear height for indoor padel next to other sports, with a hall checker: {a}.", "indoor padel ceiling height")),
    ("badminton-court-dimensions.html", ("court-sizes-compared.html#ceiling", "How high must the hall be?", "6.7 m for fun up to 12 m for top events, next to padel and tennis: {a}.", "badminton ceiling height")),
    ("tennis-court-dimensions.html", ("court-sizes-compared.html#ceiling", "Indoor height compared", "9 m at the net for tennis, against padel, badminton and squash: {a}.", "indoor tennis court ceiling height")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 9 Dec 2026 striking distance: /court-dimensions ("padel court dimensions", "padel court size", "in feet") links in with query wording
for _f, _row in [
    ("padel-court-cost.html", ("court-dimensions.html", "Exact court size", "Every measurement in metres and feet, plus a size and square checker: {a}.", "padel court dimensions")),
    ("court-sizes-compared.html", ("court-dimensions.html", "Just the padel court?", "20 x 10 m in metres and feet, walls, net and space to build: {a}.", "padel court dimensions")),
    ("padel-court-surfaces.html", ("court-dimensions.html", "Lines and size", "Line width and colour, court size and wall heights from the FIP rules: {a}.", "padel court size in m and ft")),
    ("out-of-court-play.html", ("court-dimensions.html", "The whole court, measured", "Court, net, walls and doors in metres and feet: {a}.", "padel court dimensions")),
    ("padel-court-revenue-calculator.html", ("court-dimensions.html", "How much space per court?", "Footprint for 1 to 6 courts and the height you need: {a}.", "padel court dimensions and space")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 21 Dec 2026 striking distance (2nd pass): /court-dimensions distance tool links in with query wording
for _f, _row in [
    ("padel-footwork.html", ("court-dimensions.html", "How far do you really run?", "Net to back wall is 10 m; get the distance between any two spots: {a}.", "padel court dimensions and distances")),
    ("drills.html", ("court-dimensions.html", "Setting out cones?", "Service line, corners and net distances in metres and feet: {a}.", "padel court size and distances")),
    ("padel-statistics.html", ("court-dimensions.html", "The court in numbers", "20 x 10 m, a 0.88 m net and every line measured: {a}.", "padel court dimensions")),
    ("padel-rules-quiz.html", ("court-dimensions.html", "Missed a court question?", "Net height, line width and wall heights from the FIP rules: {a}.", "official padel court dimensions")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 27 Dec 2026 striking distance (3rd pass): /court-dimensions printable plan links in with query wording
for _f, _row in [
    ("padel-court-cost.html", ("court-dimensions.html#plan", "Need a court drawing?", "Print a 1:100 padel court plan or download it as SVG or PNG: {a}.", "padel court dimensions drawing")),
    ("padel-court-surfaces.html", ("court-dimensions.html#plan", "Marking out the lines?", "A labelled plan with every line in metres or feet, ready to print: {a}.", "printable padel court plan")),
    ("padel-coach.html", ("court-dimensions.html#plan", "A court plan for your sessions", "Print the padel court dimensions on A4 to sketch drills on: {a}.", "padel court dimensions plan")),
    ("court-sizes-compared.html", ("court-dimensions.html#plan", "Print the padel court", "A true-to-scale 1:100 padel court drawing in metres and feet: {a}.", "padel court layout drawing")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 11 Dec 2026 striking distance (run 3): /padel-footwork ("padel footwork", "split step padel", "padel footwork drills") links in with query wording
for _f, _row in [
    ("padel-volley.html", ("padel-footwork.html", "Late to the volley?", "Split step as they hit, then shuffle: a step picker for every ball: {a}.", "padel footwork")),
    ("padel-shoes.html", ("padel-footwork.html", "Put the grip to work", "The split step, side shuffle and lob turn, with a reaction trainer: {a}.", "padel footwork and split step")),
    ("drills.html", ("padel-footwork.html", "Footwork-only session", "Shadow split steps, cone shuffles and lob turns, timed: {a}.", "padel footwork drills")),
    ("padel-back-glass.html", ("padel-footwork.html", "Getting to the glass in time", "Turn sideways, side steps back, leave 1 m: {a}.", "padel footwork step picker")),
    ("padel-defence.html", ("padel-footwork.html", "Quicker in defence", "Which step to use for lobs, wide balls and balls at your body: {a}.", "padel footwork")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 12 Dec 2026 striking distance: /padel-forehand ("padel forehand", "types of forehand in padel", "where to aim forehand padel") links in with query wording
for _f, _row in [
    ("shots.html", ("padel-forehand.html", "Flat, topspin or slice?", "The three padel forehands and a picker that shows where to aim: {a}.", "padel forehand types")),
    ("padel-back-glass.html", ("padel-forehand.html", "The forehand off the glass", "Why flat beats topspin off the back glass, step by step: {a}.", "padel forehand guide")),
    ("padel-return-of-serve.html", ("padel-forehand.html", "Forehand return breaking down?", "Four steps, three types and a fault fixer: {a}.", "how to hit a padel forehand")),
    ("padel-lob.html", ("padel-forehand.html", "Lob or drive?", "When the forehand lob beats a low ball, by where the opponents stand: {a}.", "padel forehand picker")),
    ("padel-racket-for-tennis-players.html", ("padel-forehand.html", "Your tennis forehand in padel", "Shorter swing, less topspin, cross-court: {a}.", "padel forehand vs tennis forehand")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 12 Dec 2026 striking distance (run 2): /padel-backhand ("padel backhand", "types of backhand in padel", "two handed backhand padel") links in with query wording
for _f, _row in [
    ("padel-back-glass.html", ("padel-backhand.html", "The backhand off the glass", "Flat when it drops low, slice when it sits up, and where to aim: {a}.", "padel backhand guide")),
    ("padel-return-of-serve.html", ("padel-backhand.html", "Returning on the backhand?", "Flat, slice or lob, picked by ball height and where they stand: {a}.", "padel backhand picker")),
    ("which-side-padel.html", ("padel-backhand.html", "Left side means more backhands", "One or two hands, slice or flat, and a fault fixer: {a}.", "how to hit a padel backhand")),
    ("padel-chiquita.html", ("padel-backhand.html", "Chiquita on the backhand", "When the low backhand to the feet beats a lob: {a}.", "padel backhand types")),
    ("padel-defence.html", ("padel-backhand.html", "Defending on the backhand side", "Slice high balls, play low balls flat, lob when they hold the net: {a}.", "padel backhand guide")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 12 Dec 2026 striking distance: /tie-break 2nd pass ("padel tie break rules" pos ~31) links in with query wording
for _f, _row in [
    ("round-robin.html", ("tie-break.html#super-tie-break", "Short on court time?", "Use a 10-point super tie-break instead of a third set. Who serves first, ends and rest: {a}.", "padel super tie-break rules")),
    ("ladder.html", ("tie-break.html#super-tie-break", "Ladder match at one set all?", "Settle it with a super tie-break to 10, 2 clear: {a}.", "super tie-break rules")),
    ("which-side-padel.html", ("tie-break.html#super-tie-break", "Swap sides for the super tie-break?", "When pairs may change who serves and receives first: {a}.", "padel super tie-break rules")),
    ("premier-padel-finals.html", ("tie-break.html", "How tie-breaks work at the Finals", "Every Premier Padel set is settled by a tie-break at 6-6. Who serves each point: {a}.", "padel tie break rules")),
    ("padel-match-tracker.html", ("tie-break.html", "Lost a close tie-break?", "Who serves each point, and your win chance from any tie-break score: {a}.", "padel tie break rules and calculator")),
    ("padel-mental-game.html", ("tie-break.html", "Down 3-5 in a tie-break?", "See your real chance of a comeback from any score: {a}.", "padel tie break win chance")),
    ("padel-tournament-bracket.html", ("tie-break.html", "Deciding matches with a tie-break?", "Set tie-break, super tie-break or 4-4 in a short set: {a}.", "padel tie break rules")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 24 Dec 2026 striking distance: /padel-world-cup 4th pass (how teams qualify, route-to-Doha tool) links in with query wording
for _f, _row in [
    ("first-padel-tournament.html", ("padel-world-cup.html#qualify", "Dream of playing for your country?", "How national teams win a World Cup place through regional qualifiers: {a}.", "how teams qualify for the Padel World Cup")),
    ("padel-group-stage-generator.html", ("padel-world-cup.html#qualify", "Groups, then knockouts", "The 2026 World Cup qualifiers in Madrid, Kuwait and Asunción used the same shape: {a}.", "Padel World Cup qualifiers 2026")),
    ("padel-tournament-bracket.html", ("padel-world-cup.html#road", "A real bracket to study", "Follow any country from its qualifier to the 2026 final in Doha: {a}.", "Padel World Cup 2026 results")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 18 Dec 2026 striking distance: /padel-world-cup 3rd pass (groups, quarter-finals, country path tool) links in with query wording
for _f, _row in [
    ("padel-league.html", ("padel-world-cup.html", "Team format, world stage", "How 16 nations played groups of four, then knockout ties of three matches: {a}.", "Padel World Cup 2026 groups and results")),
    ("padel-team-generator.html", ("padel-world-cup.html", "Three pairs per team", "The World Cup format your club can copy, and every 2026 result: {a}.", "Padel World Cup 2026")),
    ("padel-statistics.html", ("padel-world-cup.html", "Which countries win?", "Every winner since 1992, the 2026 groups and a medal table: {a}.", "Padel World Cup winners list")),
    ("junior-padel.html", ("padel-world-cup.html", "Country v country", "Follow any of 20 countries through the 2026 World Cup in Doha: {a}.", "Padel World Cup 2026 results")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 18 Dec 2026 striking distance: /tie-break 3rd pass (tie-break mistakes fixer) links in with query wording
for _f, _row in [
    ("padel-etiquette.html", ("tie-break.html", "Arguing over the tie-break?", "Wrong server, wrong side or forgot to swap ends: how the rules fix each one in the {a}.", "padel tie break rules")),
    ("padel-communication.html", ("tie-break.html", "Call the tie-break score out loud", "Who serves each point and what to do if someone serves out of turn: {a}.", "padel tie break rules")),
    ("padel-group-stage-generator.html", ("tie-break.html", "Groups decided by tie-breaks?", "Set tie-break, super tie-break and who serves first: {a}.", "padel tie break rules")),
    ("glossary.html", ("tie-break.html", "Tie-break, super tie-break, match tie-break", "How each one works, point by point: {a}.", "padel tie break rules")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 26 Dec 2026 striking distance 4th pass: /padel-rankings 2027 pairs (#pairs-2027) links in with query wording
for _f, _row in [
    ("premier-padel-2027.html", ("padel-rankings.html#pairs-2027", "Who plays with whom in 2027?", "Every new and continuing pair we could confirm, with their combined ranking points: {a}.", "Premier Padel pairs 2027")),
    ("best-padel-players.html", ("padel-rankings.html#pairs-2027", "Partners for 2027", "Which top pairs stay together and which split for next season: {a}.", "padel new pairs 2027")),
    ("how-to-watch-premier-padel.html", ("padel-rankings.html#pairs-2027", "New pairs to watch in 2027", "Sánchez and Josemaría, González and Ustero and the men's changes, with points: {a}.", "padel pairs 2027")),
    ("premier-padel-finals.html", ("padel-rankings.html#pairs-2027", "After Barcelona: the 2027 pairs", "Who is splitting and who stays together after the Finals: {a}.", "padel partner changes 2027")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 14 Dec 2026 striking distance: /padel-rankings post-Finals refresh ("fip ranking" pos ~27, "padel ranking") links in with query wording
for _f, _row in [
    ("premier-padel-finals.html", ("padel-rankings.html", "Finals results and the ranking", "Who won in Barcelona and who ends 2026 as number 1: {a}.", "padel ranking 2026 and Finals results")),
    ("how-to-watch-premier-padel.html", ("padel-rankings.html", "Know who you are watching", "Men's and women's top 20 with points and the year-end number 1s: {a}.", "FIP padel ranking")),
    ("premier-padel-2027.html", ("padel-rankings.html", "Where 2027 starts from", "The 2026 year-end number 1s, the Finals results and the new 2027 points table: {a}.", "padel world ranking")),
    ("premier-padel-mexico-major.html", ("padel-rankings.html", "After Acapulco", "How the Major moved the top 20 and who won the season Finals: {a}.", "FIP ranking after the Finals")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 20 Dec 2026 striking distance: /padel-rankings 3rd pass (14 Dec post-Finals ranking, points change chart) links in with query wording
for _f, _row in [
    ("padel-statistics.html", ("padel-rankings.html", "Who leads the world ranking?", "The FIP top 20 after the Finals, with points won and lost: {a}.", "FIP padel ranking")),
    ("padel-coach.html", ("padel-rankings.html", "Study the best", "See who sits at the top of the men's and women's game right now: {a}.", "padel world ranking")),
    ("padel-league.html", ("padel-rankings.html", "How the pros are ranked", "Best 22 results, 52 weeks and points per round, with the current top 20: {a}.", "padel ranking explained")),
    ("ladder.html", ("padel-rankings.html", "From club ladder to world ranking", "How FIP points work, and who is number 1 after the 2026 Finals: {a}.", "FIP ranking")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 17 Dec 2026 striking distance: /score 2nd pass ("padel scoring", "how does padel scoring work", "how to read a padel score") links in with query wording
for _f, _row in [
    ("premier-padel-finals.html", ("score.html", "Make sense of the final score", "Type any result and see who won each set, tie-breaks included: {a}.", "how to read a padel score")),
    ("how-to-watch-premier-padel.html", ("score.html", "Follow the score on screen", "15, 30, 40, break points and what 7-6(5) means: {a}.", "padel scoring explained")),
    ("padel-world-cup.html", ("score.html", "Reading the results", "Sets, tie-breaks, RET and W.O. in plain words: {a}.", "how padel scoring works")),
    ("first-padel-tournament.html", ("score.html", "No umpire? Know the score rules", "How to call it, what to do if you disagree, and which set scores are possible: {a}.", "padel scoring rules")),
    ("padel-booking-apps.html", ("score.html", "Result marked as invalid?", "Check whether your set scores are possible before you send them: {a}.", "padel score checker")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 17 Dec 2026 striking distance: /wall-rules 2nd pass ("padel wall rules", "padel glass rules", "padel fence rules") links in with query wording
for _f, _row in [
    ("how-to-serve-padel.html", ("wall-rules.html", "Serve hit the glass, then the fence?", "Good off the glass, fault off the fence. Check the serve touch by touch: {a}.", "padel wall rules for the serve")),
    ("padel-etiquette.html", ("wall-rules.html", "Settle a wall argument", "Tap each thing the ball touched and get the call with its FIP rule: {a}.", "padel glass and fence rules")),
    ("padel-court-surfaces.html", ("wall-rules.html", "Glass, mesh and frame", "Which part counts as wall, which counts as fence, and why it matters: {a}.", "padel wall rules")),
    ("padel-smash.html", ("wall-rules.html", "Smash hit the glass and flew back?", "Who may still play it, and who wins the point: {a}.", "padel wall rules after a smash")),
    ("golden-point-star-point.html", ("wall-rules.html", "Big point, close call", "Was it ground first or fence first? Every wall call: {a}.", "padel wall and fence rules")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 17 Dec 2026 striking distance: /out-of-court-play 2nd pass ("padel out of court rules", "can you play outside the court in padel") links in with query wording
for _f, _row in [
    ("padel-footwork.html", ("out-of-court-play.html", "Could you reach a por 3?", "Set your start point and speed and see if you get outside in time: {a}.", "padel out of court rules and chase calculator")),
    ("how-to-watch-premier-padel.html", ("out-of-court-play.html", "Why do they run out of the court?", "Which balls the pros may chase through the door, and which end the point: {a}.", "playing outside the court in padel")),
    ("padel-court-surfaces.html", ("out-of-court-play.html", "Space outside the doors", "The clear area grew to 3 m in the 2026 rules: {a}.", "padel out of court play rules")),
    ("first-padel-tournament.html", ("out-of-court-play.html", "Ask before you play: is outside on?", "What changes when the organiser allows it, call by call: {a}.", "padel out of court rules")),
    ("positioning.html", ("out-of-court-play.html", "Ready to chase the big smash", "Why a step forward makes the run to the door possible: {a}.", "can you play outside the court in padel")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 25 Dec 2026 striking distance 3rd pass: /out-of-court-play ("padel out of court rules") pro courts: Premier Padel vs club rules (#pro)
for _f, _row in [
    ("premier-padel-finals.html", ("out-of-court-play.html#pro", "Why the pros run out of the court", "Tour courts must allow out-of-court play. What the rulebook asks for, next to club rules: {a}.", "padel out of court rules at Premier Padel")),
    ("premier-padel-2027.html", ("out-of-court-play.html#pro", "Watching a 2027 event?", "Which smashes the pros may chase through the door, and why a ball over the back wall ends the point: {a}.", "padel out of court rules")),
    ("padel-etiquette.html", ("out-of-court-play.html", "Is outside on today?", "Agree before the match, then check each call with the FIP rule: {a}.", "can you play outside the court in padel")),
    ("padel-court-cost.html", ("out-of-court-play.html#pro", "Building for out-of-court play?", "Clear space for club courts and for Premier Padel courts, side by side: {a}.", "padel out of court play space")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 25 Dec 2026 striking distance 4th pass: /how-to-serve-padel ("padel serve" pos ~56) slice, side-spin and topspin serves (#sv-spin)
for _f, _row in [
    ("padel-racket-for-spin.html", ("how-to-serve-padel.html#sv-spin", "Spin on the serve", "How to hit a slice, side-spin or topspin serve, and what each does after the bounce: {a}.", "padel slice serve")),
    ("serve-rules.html", ("how-to-serve-padel.html#sv-spin", "Is a spin serve legal?", "Yes. See how to hit slice, side-spin and topspin serves, with a side and top view: {a}.", "padel spin serves")),
    ("padel-return-of-serve.html", ("how-to-serve-padel.html#sv-spin", "Facing a low slice serve?", "Know what each spin does after the bounce and off the glass: {a}.", "padel serve types")),
    ("padel-backhand.html", ("how-to-serve-padel.html#sv-spin", "Backhand slice serve", "Some players control a backhand slice serve better. How each serve spin works: {a}.", "padel slice serve")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 25 Dec 2026 striking distance 3rd pass: /score ("padel scoring", "is padel scoring the same as tennis") padel vs tennis scoring (#vs-tennis)
for _f, _row in [
    ("padel-vs-tennis-vs-pickleball.html", ("score.html#vs-tennis", "Scoring: padel vs tennis", "What is the same, what changes at 40-40 and one set all: {a}.", "is padel scoring the same as tennis")),
    ("padel-racket-for-tennis-players.html", ("score.html#vs-tennis", "Tennis player? The score is nearly the same", "Golden point, Star Point and the walls, moment by moment: {a}.", "padel scoring vs tennis")),
    ("tennis-court-dimensions.html", ("score.html#vs-tennis", "Same score, different court", "Compare tennis and padel scoring side by side: {a}.", "padel vs tennis scoring")),
    ("net-rules.html", ("score.html#vs-tennis", "Let, fault and the rest of the score", "Every scoring difference between padel and tennis: {a}.", "padel scoring vs tennis scoring")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 25 Dec 2026 striking distance 3rd pass: /wall-rules ("padel wall rules") when the ball hits a player: leave it or play it (#hits-player)
for _f, _row in [
    ("padel-volley.html", ("wall-rules.html#hits-player", "Ball flying long at the net?", "If it would hit your glass on the full, leave it. If it touches you first, you lose: {a}.", "what happens if the ball hits a player in padel")),
    ("padel-return-of-serve.html", ("wall-rules.html#hits-player", "Serve hit you before the bounce?", "That is the server's point. Every ball-hits-a-player call with its FIP rule: {a}.", "padel rules when the ball hits you")),
    ("net-rules.html", ("wall-rules.html#hits-player", "Ball hit you, not the net?", "Body, clothes, racket and partner calls, with a leave-it-or-play-it checker: {a}.", "ball hits a player padel rules")),
    ("padel-communication.html", ("wall-rules.html#hits-player", "Call it out early", "When to let a ball fly into your glass, and why it must not touch you first: {a}.", "padel wall rules: leave it or play it")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 25 Dec 2026 striking distance 2nd pass: /padel-smash ("padel smash", "how to smash in padel") why smashes fail (#fix), smash tracker (#smt), smash drills (#drills)
for _f, _row in [
    ("drills.html", ("padel-smash.html#drills", "Padel smash drills", "Five smash drills with set sizes, plus a tracker for each smash: {a}.", "padel smash drills")),
    ("bandeja-vs-vibora.html", ("padel-smash.html#fix", "Why does your smash fail?", "Five common causes, from grip to contact point, and the fix for each: {a}.", "why my padel smash fails")),
    ("padel-grip.html", ("padel-smash.html#fix", "Smash going flat into the net?", "A forehand grip is a common cause. Check the smash fixes: {a}.", "how to smash in padel")),
    ("padel-shoulder-pain.html", ("padel-smash.html#fix", "Smash with less strain", "Turn side-on and stay relaxed: the smash fix table: {a}.", "padel smash technique")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 25 Dec 2026 striking distance 2nd pass: /padel-lob ("padel lob", "how high should a padel lob be", "padel lob drills") lob height calculator (#height) + drills (#lb-drills)
for _f, _row in [
    ("drills.html", ("padel-lob.html#lb-drills", "Padel lob drills", "Five lob drills with set sizes, from target cones to two up, two back: {a}.", "padel lob drills")),
    ("padel-defence.html", ("padel-lob.html#height", "How high must your lob be?", "Set the net player's height and position and see the lowest safe lob: {a}.", "how high should a padel lob be")),
    ("positioning.html", ("padel-lob.html#height", "Standing at 2.5 m? See the lob it takes", "How each metre back from the net changes the lob needed to pass you: {a}.", "padel lob height calculator")),
    ("padel-tactics.html", ("padel-lob.html#height", "Fast lob or high lob?", "Height, time in the air and the ceiling, worked out for your court: {a}.", "padel lob height")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 26 Dec 2026 striking distance 2nd pass: /bandeja-vs-vibora ("bandeja padel", "types of overhead in padel", "who takes the lob down the middle padel") all 6 overheads (#overhead-types) + middle-lob picker (#middle)
for _f, _row in [
    ("shots.html", ("bandeja-vs-vibora.html#overhead-types", "Types of overhead in padel", "Bandeja, víbora, gancho, smash, rulo and bajada compared, with how often pros use each: {a}.", "all 6 padel overheads")),
    ("padel-communication.html", ("bandeja-vs-vibora.html#middle", "Lob down the middle: whose ball?", "Set your sides and hands and see who takes the overhead: {a}.", "who takes the middle lob")),
    ("which-side-padel.html", ("bandeja-vs-vibora.html#middle", "The left side takes the middle", "Why the middle lob is usually the left-side player's forehand, with a pair picker: {a}.", "who takes the overhead down the middle")),
    ("padel-improvement-guide.html", ("bandeja-vs-vibora.html#overhead-types", "Which overheads to learn first", "Over half of pro overheads are bandejas. See all six and where to start: {a}.", "types of overhead in padel")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 26 Dec 2026 striking distance 2nd pass: /padel-return-of-serve ("padel return of serve", "should you go to the net after the return padel") after the return (#after)
for _f, _row in [
    ("positioning.html", ("padel-return-of-serve.html#after", "After you return serve", "When to move up to the net and when to stay back, in 12 cases: {a}.", "go to the net after the return")),
    ("padel-lob.html", ("padel-return-of-serve.html#after", "Lobbed the return?", "Whether to follow it to the net depends on where it landed: {a}.", "padel return of serve")),
    ("padel-chiquita.html", ("padel-return-of-serve.html#after", "Chiquita on the return, then what?", "Move up or stay back after a low return: {a}.", "how to return serve in padel")),
    ("padel-tactics.html", ("padel-return-of-serve.html#after", "Taking the net from the return", "A go-up-or-stay-back helper for the receiving pair: {a}.", "padel return tactics")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 26 Dec 2026 striking distance 2nd pass: /padel-back-glass ("padel back glass", "how to play off the side wall padel", "double wall padel") side glass and double walls (#side)
for _f, _row in [
    ("wall-rules.html", ("padel-back-glass.html#side", "Side glass, then back glass?", "Which way a two-wall ball comes out, and how to play it: {a}.", "how to play off the side wall in padel")),
    ("padel-footwork.html", ("padel-back-glass.html#side", "Moving for corner balls", "Follow an opening double wall, stay by the wall for a closing one: {a}.", "padel double wall footwork")),
    ("padel-communication.html", ("padel-back-glass.html#side", "Double wall into the middle: whose ball?", "An opening double wall ends near the centre. See the path and who follows it: {a}.", "double wall padel")),
    ("which-side-padel.html", ("padel-back-glass.html#side", "Corner balls on each side", "Forehand or backhand off the side glass, for left and right players: {a}.", "padel side glass and corner balls")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 26 Dec 2026 striking distance 2nd pass: /padel-chiquita ("chiquita padel", "how to return a chiquita", "chiquita drills") answer helper (#answer) + drills (#drills)
for _f, _row in [
    ("padel-volley.html", ("padel-chiquita.html#answer", "A chiquita at your feet?", "What to play off a low ball at the net, by height and by what they do: {a}.", "how to return a chiquita in padel")),
    ("padel-defence.html", ("padel-chiquita.html#answer", "When they play the chiquita on you", "Soft and low, or volley down? A two-question answer helper: {a}.", "how to defend a chiquita")),
    ("positioning.html", ("padel-chiquita.html#answer", "Too many half-volleys at the net?", "Why chiquitas land at your feet, and what to play back: {a}.", "chiquita padel")),
    ("drills.html", ("padel-chiquita.html#drills", "Chiquita drills", "Five drills for hitting and answering the chiquita, for 2 to 4 players: {a}.", "padel chiquita drills")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 26 Dec 2026 striking distance 2nd pass: /padel-forehand ("padel forehand drills", "how to practise padel forehand alone") drill builder (#drills) links in
for _f, _row in [
    ("drills.html", ("padel-forehand.html#drills", "Forehand-only session", "Eight forehand drills, solo to four players, with a session builder: {a}.", "padel forehand drills")),
    ("padel-solo-practice.html", ("padel-forehand.html#drills", "Forehands on your own", "Back-glass rally from 3 to 4 m: aim for 20, then 50, then 100: {a}.", "how to practise padel forehand alone")),
    ("padel-training-plan.html", ("padel-forehand.html#drills", "Forehand block for your plan", "A 10, 20 or 30 minute forehand session, built for you: {a}.", "padel forehand drills")),
    ("padel-backhand.html", ("padel-forehand.html#drills", "Drill the forehand too", "Glass feeds, cross-court rally and the bounce-or-glass call: {a}.", "padel forehand drills")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 26 Dec 2026 striking distance 2nd pass: /padel-defence ("padel defence mistakes", "why do my defensive lobs land short") mistakes checker (#fix)
for _f, _row in [
    ("fix-my-padel.html", ("padel-defence.html#fix", "Losing points in defence?", "Seven defence mistakes with the cause, the fix and a drill: {a}.", "padel defence mistakes")),
    ("padel-tactics.html", ("padel-defence.html#fix", "Stuck at the back?", "Why you never win the net back, and six other defence mistakes: {a}.", "common padel defence mistakes")),
    ("padel-communication.html", ("padel-defence.html#fix", "Middle balls in defence", "Who takes the middle when you are both at the back, and other defence fixes: {a}.", "padel defence tips")),
    ("padel-lob.html", ("padel-defence.html#fix", "Lobs landing short?", "The usual cause and the fix, in a defence mistakes checker: {a}.", "why do my defensive lobs land short")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 27 Dec 2026 striking distance 2nd pass: /positioning ("when to go to the net in padel", "padel formations") (#net-when, #formations)
for _f, _row in [
    ("padel-lob.html", ("positioning.html#net-when", "Good lob? Now go to the net", "When a lob lets you move up, and when to stay back, in 8 cases: {a}.", "when to go to the net in padel")),
    ("padel-tactics.html", ("positioning.html#net-when", "Winning the net back", "Can we go up now? A helper for pairs stuck at the back: {a}.", "when to go to the net in padel")),
    ("padel-communication.html", ("positioning.html#formations", "Both go, or nobody goes", "Both up, both back or one up one back: when each works: {a}.", "padel formations")),
    ("beginners.html", ("positioning.html#net-when", "Should beginners go to the net?", "Yes, after a deep lob. See when to go and when to stay: {a}.", "when to go to the net in padel")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 27 Dec 2026 striking distance 2nd pass: /padel-footwork ("split step timing padel", "padel footwork for bandeja") (#timing, #by-shot)
for _f, _row in [
    ("bandeja-vs-vibora.html", ("padel-footwork.html#by-shot", "Feet first for the bandeja", "Turn early, quick steps back, set your feet: footwork for every padel shot: {a}.", "padel footwork for each shot")),
    ("padel-return-of-serve.html", ("padel-footwork.html#timing", "Split as the server hits", "Test whether your split step lands on time, in 10 swings: {a}.", "split step timing test")),
    ("padel-solo-practice.html", ("padel-footwork.html#timing", "Solo footwork at home", "A split-step timing test and a reaction trainer you can do in a room: {a}.", "padel split step timing")),
    ("padel-smash.html", ("padel-footwork.html#by-shot", "Get behind the ball", "Side steps back, then into the smash: footwork shot by shot: {a}.", "padel footwork for the smash")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 27 Dec 2026 striking distance 4th pass: /padel-grip wrist strap (#strap) links in
for _f, _row in [
    ("rules.html", ("padel-grip.html#strap", "The wrist strap rule", "It is compulsory, not stretchy and 35 cm at most. How to wear it, plus a strap check: {a}.", "how to wear a padel wrist strap")),
    ("padel-equipment.html", ("padel-grip.html#strap", "Strap on, then grip", "How tight the wrist strap should be and when to replace the cord: {a}.", "padel wrist strap guide")),
    ("padel-etiquette.html", ("padel-grip.html#strap", "Keep your racket in your hand", "A flying racket can hurt someone. Wear the strap right: {a}.", "padel wrist strap rules")),
]:
    RELATED.setdefault(_f, []).append(_row)
# 27 Dec 2026 striking distance 2nd pass: /padel-backhand ("padel backhand vs tennis backhand", "two handed backhand padel") (#from-tennis)
for _f, _row in [
    ("padel-racket-for-tennis-players.html", ("padel-backhand.html#from-tennis", "Your tennis backhand in padel", "Grip, swing and spin changes, plus a switch helper for one- and two-handers: {a}.", "padel backhand vs tennis backhand")),
    ("padel-vs-tennis-vs-pickleball.html", ("padel-backhand.html#from-tennis", "Coming from tennis?", "What changes on the backhand, side by side: {a}.", "padel backhand vs tennis backhand")),
    ("padel-grip.html", ("padel-backhand.html#from-tennis", "Leaving the tennis backhand grip", "Why padel uses the continental grip on the backhand too: {a}.", "tennis to padel backhand")),
    ("padel-back-glass.html", ("padel-backhand.html#from-tennis", "Tennis habits off the glass", "Let it pass, turn and move forward: the tennis-to-padel switch helper: {a}.", "tennis to padel backhand")),
]:
    RELATED.setdefault(_f, []).append(_row)
def related_html(file):
    rows = RELATED.get(file)
    if not rows: return ""
    cards = "".join(f'<div class="card"><h3>{h}</h3><p>{t.replace("{a}", f"<a href=\"{href(f)}\">{a}</a>")}</p></div>' for f, h, t, a in rows)
    return f'<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Related guides</h2></div><div class="grid">{cards}</div></div></section>'

# Footer redesign 30 Nov (Awais: 90+ link footer column). Full list lives on /all-guides.
FOOT_GUIDES = [('pickleball.html', 'Pickleball guide'), ('padel-tactics-board.html', 'Padel tactics board'), ('padel-court-revenue-calculator.html', 'Padel court revenue calculator'), ('first-padel-tournament.html', 'Your first padel tournament'), ('glossary.html', 'Glossary'), ('americano.html', 'Americano generator'), ('court-dimensions.html', 'Court dimensions'), ('pickleball-court-dimensions.html', 'Pickleball court dimensions'), ('pickleball-rules.html', 'Pickleball rules'), ('pickleball-score.html', 'Pickleball score keeper'), ('court-sizes-compared.html', 'Court sizes compared'), ('badminton-court-dimensions.html', 'Badminton court dimensions'), ('tennis-court-dimensions.html', 'Tennis court dimensions'), ('padel-court-cost.html', 'Padel court cost'), ('level-calculator.html', 'Level calculator'), ('golden-point-star-point.html', 'Golden point vs Star Point'), ('serve-rules.html', 'Serve rules and checker'), ('positioning.html', 'Where to stand'), ('warm-up.html', 'Warm-up timer'), ('padel-balls.html', 'When to change balls'), ('wall-rules.html', 'Wall and fence rules'), ('padel-vs-tennis-vs-pickleball.html', 'Padel vs tennis vs pickleball'), ('racket-balance.html', 'Racket weight and balance'), ('round-robin.html', 'Round robin generator'), ('padel-shoes.html', 'Padel shoes guide'), ('padel-calories.html', 'Padel calories calculator'), ('ladder.html', 'Padel ladder tracker'), ('net-rules.html', 'Net rules checker'), ('racket-care.html', 'Racket care and health check'), ('drills.html', 'Padel drills planner'), ('king-of-the-court.html', 'King of the Court generator'), ('tie-break.html', 'Tie-break rules and tracker'), ('out-of-court-play.html', 'Out-of-court play rules'), ('padel-injuries.html', 'Padel injuries and prevention'), ('padel-grip.html', 'How to hold a padel racket'), ('bandeja-vs-vibora.html', 'Bandeja vs víbora vs smash'), ('padel-rankings.html', 'Padel world ranking (FIP top 20)'), ('fix-my-padel.html', 'Fix my padel: problem fixer'), ('which-side-padel.html', 'Left or right side quiz'), ('padel-match-tracker.html', 'Padel match tracker'), ('padel-training-plan.html', 'Training plan generator'), ('padel-etiquette.html', 'Padel etiquette'), ('how-to-serve-padel.html', 'How to serve + serve tracker'), ('padel-tactics.html', 'Padel tactics trainer'), ('padel-improvement-guide.html', 'How to get better at padel'), ('padel-beginner-plan.html', '30-day beginner plan'), ('padel-tournament-bracket.html', 'Tournament bracket generator'), ('padel-vs-racquetball.html', 'Padel vs racquetball, platform tennis, paddleball'), ('padel-group-stage-generator.html', 'Group stage generator'), ('padel-vs-squash.html', 'Padel vs squash'), ('padel-booking-apps.html', 'Padel booking apps'), ('history-of-padel.html', 'History of padel'), ('dupr-rating.html', 'How to get a DUPR rating'), ('padel-lob.html', 'How to hit a lob'), ('padel-overgrip.html', 'When to change an overgrip'), ('padel-volley.html', 'How to volley'), ('padel-return-of-serve.html', 'How to return serve'), ('padel-back-glass.html', 'Playing off the back glass'), ('padel-smash.html', 'How to smash (x3, x4)'), ('padel-chiquita.html', 'The chiquita'), ('padel-weather.html', 'Padel in rain, cold and wind'), ('padel-elbow.html', 'Padel elbow + arm-load check'), ('compare-padel-rackets.html', 'Compare two rackets'), ('padel-footwork.html', 'Footwork + split-step trainer'), ('padel-communication.html', 'Partner calls + middle ball'), ('padel-rules-quiz.html', 'Padel rules quiz'), ('junior-padel.html', 'Junior padel guide'), ('padel-cool-down.html', 'Cool-down stretch timer'), ('padel-racket-weight.html', 'Racket weight calculator'), ('padel-court-surfaces.html', 'Court surfaces + checker'), ('padel-solo-practice.html', 'Solo practice + timer'), ('padel-workout.html', 'Padel workout builder'), ('padel-bags.html', 'Padel bag picker'), ('control-vs-power-padel-racket.html', 'Control vs power racket test'), ('padel-racket-for-women.html', 'Padel racket for women'), ('padel-racket-for-tennis-players.html', 'Padel racket for tennis players'), ('padel-racket-for-spin.html', 'Padel racket for spin'), ('padel-forehand.html', 'How to hit a forehand'), ('padel-racket-shapes.html', 'Racket shapes compared'), ('padel-backhand.html', 'How to hit a backhand'), ('padel-team-generator.html', 'Padel team generator'), ('padel-benefits.html', 'Benefits of padel'), ('padel-league.html', 'Padel league generator'), ('padel-match-length.html', 'How long is a padel match?'), ('pickleball-serve-rules.html', 'Pickleball serve rules'), ('padel-knee-pain.html', 'Padel knee pain checker'), ('padel-shoulder-pain.html', 'Padel shoulder pain checker'), ('padel-wrist-pain.html', 'Padel wrist pain checker'), ('padel-back-pain.html', 'Padel back pain checker'), ('padel-ankle-sprain.html', 'Padel ankle sprain checker'), ('premier-padel-finals.html', 'Premier Padel Finals 2026'), ('padel-for-seniors.html', 'Padel for over 50s'), ('padel-nutrition.html', 'What to eat before padel'), ('padel-defence.html', 'How to defend + defence picker'), ('how-long-does-a-padel-racket-last.html', 'Racket lifespan checker'), ('best-padel-rackets-2026.html', 'Best padel rackets 2026'), ('is-padel-an-olympic-sport.html', 'Is padel an Olympic sport?'), ('padel-fitness-test.html', 'Padel fitness test + tracker'), ('padel-mental-game.html', 'Padel nerves and pressure plan'), ('padel-trivia.html', 'Padel trivia quiz'), ('padel-coach.html', 'How to become a padel coach'), ('padel-statistics.html', 'Padel statistics 2026'), ('best-pickleball-paddles.html', 'Best pickleball paddles 2026'), ('best-pickleball-shoes.html', 'Best pickleball shoes 2026'), ('padel-world-cup.html', 'Padel World Cup 2026 results'), ('best-padel-players.html', 'Best padel players of all time')]
FOOT_BUY = [('best-padel-racket-for-beginners.html', 'Best racket for beginners'), ('padel-racket-database.html', 'Padel racket database'), ('cheap-padel-rackets.html', 'Cheap padel rackets'), ('intermediate-padel-racket.html', 'Intermediate rackets'), ('padel-black-friday.html', 'Black Friday and Cyber Monday 2026'), ('padel-gifts.html', 'Padel gift ideas'), ('padel-equipment.html', 'Padel equipment and what to wear'), ('padel-racket-for-kids.html', 'Padel rackets for kids'), ('padel-racket-materials.html', 'Racket materials explained'), ('padel-lessons.html', 'Padel lessons: cost and first lesson'), ('padel-cost.html', 'How much padel costs'), ('best-padel-rackets-2026.html', 'Best padel rackets 2026'), ('racket-finder.html', 'Racket finder')]


def page(file, title, desc, body, faqs=None, crumb=None):
    if len(title) > 60 and title.endswith(" | " + SITE): title = title[:-len(" | " + SITE)]  # Google shows the site name anyway; keep titles <=60
    _og = og_image(file, title, DOMAIN)
    url = canon(file)
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": title, "description": desc, "url": url, "dateModified": UPDATED,
           "isPartOf": {"@type": "WebSite", "name": SITE, "url": DOMAIN + "/"}}]
    if crumb:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"}, {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]})
    if faqs:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","{GA_ID}");</script>' if GA_ID else "")
    crumbs_html = (f'<nav class="crumbs" aria-label="Breadcrumb"><div class="wrap"><ol><li><a href="{href("index.html")}">Home</a></li><li aria-current="page">{e(crumb)}</li></ol></div></nav>' if crumb else "")
    nav = nav_html(file)
    toc = ""
    if '<header class="hero' in body:
        body, toc = toc_html(body)
        body = body.replace('<div class="wrap"><h1>', f'<div class="wrap"><span class="eyebrow">{e(eyebrow(file))}</span><h1>', 1)
        if toc:
            _i = body.find("</header>") + len("</header>")
            body = body[:_i] + toc + body[_i:]
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
{ga}
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="msvalidate.01" content="215145BE38DEE30C2985F40FB4D4041F">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{"noindex, follow" if file in NOINDEX else "index, follow, max-image-preview:large"}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{SITE}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{_og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{_og}"><meta name="theme-color" content="#0e2468">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%231747c9'/%3E%3Ccircle cx='16' cy='16' r='8' fill='%23d4f53c'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@600;700;800&family=Onest:wght@400;600;700&display=swap" rel="stylesheet" media="print" onload="this.media='all'"><noscript><link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@600;700;800&family=Onest:wght@400;600;700&display=swap" rel="stylesheet"></noscript>
<link rel="stylesheet" href="{asset("style.css")}">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="head"><div class="wrap">
<a class="brand" href="{href("index.html")}">{LOGO}Padel <b>Glass Box</b></a>
<button class="burger" type="button" aria-expanded="false" aria-controls="nav"><span class="bg-i" aria-hidden="true"></span>Menu</button>
<ul class="nav" id="nav">{nav}<li class="nav-cta"><a href="{href("racket-finder.html")}">Find my racket</a></li></ul>
</div></header>
<main>
{crumbs_html}{AFF_TOP if '/go/' in body else ''}{body}
{related_html(file)}{faq_html(faqs)}
{signup(file)}
{AD.format(file)}
</main>
<footer><div class="wrap"><div class="fgrid">
<div><a class="brand" href="{href("index.html")}" style="color:#fff">{LOGO}Padel <b style="color:#e8f84a">Glass Box</b></a><p style="margin-top:12px">Free padel tools and plain-English guides: find your racket, keep score, learn the rules and the shots.</p></div>
<div><strong style="color:#fff">Tools</strong><ul>{"".join(f'<li><a href="{href(f)}">{n}</a></li>' for f, n in NAV[:2] + [x for x in FOOT_GUIDES if x[0] in ("americano.html", "level-calculator.html", "round-robin.html")])}</ul></div>
<div><strong style="color:#fff">Learn</strong><ul>{"".join(f'<li><a href="{href(f)}">{n}</a></li>' for f, n in NAV[2:] + [x for x in FOOT_GUIDES if x[0] in ("glossary.html", "court-dimensions.html", "serve-rules.html")])}</ul></div>
<div><strong style="color:#fff">Buying</strong><ul>{"".join(f'<li><a href="{href(f)}">{n}</a></li>' for f, n in FOOT_BUY[:6])}</ul></div>
<div><strong style="color:#fff">Site</strong><ul><li><a class="foot-all" href="{href("all-guides.html")}">All guides, A to Z</a></li><li><a href="{href("about.html")}">About and contact</a></li><li><a href="{href("privacy.html")}">Privacy policy</a></li></ul></div>
</div>
<p class="legal">{SITE} is an independent guide and isn't linked to any padel federation, club or brand. Rules follow the International Padel Federation (FIP); local competitions can use their own formats. Last checked {e(UPDATED)}.</p>
</div></footer>
<script>window.PP={json.dumps({"zones": D["zones"]})};</script>
<script src="{asset("app.js")}"></script>
</body>
</html>
'''
    (ROOT / file).write_text(doc, encoding="utf-8")


ICO = {
    "racket": '<svg viewBox="0 0 32 32"><ellipse cx="14" cy="12" rx="9" ry="10" fill="#1747c9"/><rect x="11.5" y="21" width="5" height="9" rx="2.5" fill="#1747c9"/><circle cx="25" cy="24" r="4.5" fill="#d4f53c" stroke="#0b1530"/></svg>',
    "score": '<svg viewBox="0 0 32 32"><rect x="3" y="6" width="26" height="20" rx="5" fill="#0b1530"/><text x="16" y="21" text-anchor="middle" font-size="11" font-weight="800" fill="#d4f53c" font-family="sans-serif">15-40</text></svg>',
    "court": '<svg viewBox="0 0 32 32"><rect x="5" y="3" width="22" height="26" rx="3" fill="#1747c9"/><path d="M5 16h22M16 7v18M5 7h22M5 25h22" stroke="#fff" stroke-width="1.4"/></svg>',
    "shot": '<svg viewBox="0 0 32 32"><path d="M4 26 Q16 0 28 22" fill="none" stroke="#1747c9" stroke-width="2.5" stroke-dasharray="3 3"/><circle cx="28" cy="22" r="4" fill="#d4f53c" stroke="#0b1530"/></svg>',
    "check": '<svg viewBox="0 0 32 32"><rect x="4" y="4" width="24" height="24" rx="7" fill="#d4f53c"/><path d="M10 16l4 4 8-9" fill="none" stroke="#0b1530" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}

COURT_HERO = '''<svg viewBox="0 0 520 300" role="img" aria-label="Drawing of a padel court with a ball flying over the net">
<rect x="10" y="10" width="500" height="280" rx="10" fill="#1d55e6"/><rect x="10" y="10" width="500" height="280" rx="10" fill="none" stroke="#fff" stroke-width="3"/>
<path d="M260 10v280" stroke="#e8edf8" stroke-width="6"/><path d="M84 10v280M436 10v280M84 150h352" stroke="#fff" stroke-width="3"/>
<rect x="10" y="10" width="500" height="280" rx="10" fill="none" stroke="rgba(255,255,255,0.35)" stroke-width="14"/>
<circle class="ball" cx="100" cy="210" r="12" fill="#d4f53c" stroke="#0b1530" stroke-width="2"/>
</svg>'''

# ---------------- HOME ----------------
RK = '<svg viewBox="0 0 120 200" aria-hidden="true"><ellipse cx="60" cy="62" rx="50" ry="56" fill="#e8f84a"/><g fill="#0e2468">' + "".join(f'<circle cx="{60+x}" cy="{62+y}" r="2.6"/>' for y in range(-36, 37, 12) for x in range(-36, 37, 12) if (x*x)/(34*34)+(y*y)/(38*38) <= 1) + '</g><rect x="52" y="116" width="16" height="70" rx="7" fill="#e8f84a"/></svg>'
RK2 = RK.replace('#e8f84a', '#ffffff').replace('rx="50" ry="56"', 'rx="46" ry="58"')
MINI_COURT = '<svg viewBox="0 0 300 140" aria-hidden="true"><rect x="6" y="6" width="288" height="128" rx="10" fill="#1e46c8"/><path d="M150 6v128" stroke="#e4eef6" stroke-width="5"/><path d="M48 6v128M252 6v128M48 70h204" stroke="#fff" stroke-width="2"/><rect x="6" y="6" width="288" height="128" rx="10" fill="none" stroke="#9cc4ea" stroke-width="7" opacity=".7"/><rect x="49" y="71" width="100" height="62" fill="rgba(255,255,255,0.25)" stroke="#e8f84a" stroke-width="3"/></svg>'
MINI_SHOT = '<svg viewBox="0 0 300 110" aria-hidden="true"><rect width="300" height="110" rx="12" fill="#0e2468"/><path d="M150 62v48" stroke="#e4eef6" stroke-width="5"/><path d="M0 100h300" stroke="#fff" stroke-width="2" opacity=".6"/><rect x="290" y="20" width="10" height="90" fill="#9cc4ea" opacity=".6"/><path d="M30 26 C110 26 200 70 270 96 L290 60 C230 30 140 40 40 74" fill="none" stroke="#e8f84a" stroke-width="2.5" stroke-dasharray="5 6"/><circle r="6" fill="#e8f84a"><animateMotion dur="3.2s" repeatCount="indefinite" path="M30 26 C110 26 200 70 270 96 L290 60 C230 30 140 40 40 74"/></circle></svg>'
R_SERVE = '<svg viewBox="0 0 260 120" aria-hidden="true"><rect x="0" y="0" width="260" height="120" rx="12" fill="#132e80"/><path d="M130 10v100" stroke="#e4eef6" stroke-width="4"/><path d="M40 10v100M220 10v100M40 60h180" stroke="#fff" stroke-width="1.5" opacity=".7"/><rect x="40" y="60" width="90" height="50" fill="none"/><rect x="130" y="10" width="90" height="50" fill="#e8f84a" opacity=".22"/><path d="M28 92 Q110 20 180 36" fill="none" stroke="#e8f84a" stroke-width="2.5" stroke-dasharray="5 5"/><circle cx="28" cy="92" r="6" fill="#e8f84a"/></svg>'
R_WALL = '<svg viewBox="0 0 260 120" aria-hidden="true"><rect width="260" height="120" rx="12" fill="#132e80"/><path d="M0 104h260" stroke="#fff" stroke-width="2" opacity=".7"/><rect x="236" y="14" width="14" height="90" rx="3" fill="#9cc4ea" opacity=".55"/><path d="M20 30 Q120 20 190 104 L236 60 Q170 30 110 50" fill="none" stroke="#e8f84a" stroke-width="2.5" stroke-dasharray="5 5"/><circle cx="190" cy="104" r="4" fill="none" stroke="#fff"/><circle cx="110" cy="50" r="6" fill="#e8f84a"/></svg>'
R_SCORE = '<svg viewBox="0 0 260 120" aria-hidden="true"><rect width="260" height="120" rx="12" fill="#132e80"/>' + "".join(f'<rect x="{16+i*60}" y="30" width="48" height="60" rx="8" fill="{"#e8f84a" if i == 3 else "#1e46c8"}"/><text x="{40+i*60}" y="70" text-anchor="middle" font-family="Unbounded, sans-serif" font-weight="700" font-size="18" fill="{"#0e2468" if i == 3 else "#fff"}">{v}</text>' for i, v in enumerate(["15", "30", "40", "G"])) + '</svg>'
home = f'''<div class="arena"><div class="wrap arena-grid">
<div class="arena-copy"><h1>Learn padel, pick a racket, keep score.</h1>
<p class="lead">Free tools and plain-English guides for new and improving padel players. No sign-up, and it all works on your phone at the court.</p>
<div class="btns"><a class="btn lime" href="{href("racket-finder.html")}">Find my racket</a><a class="btn ghost" href="{href("score.html")}">Open the score keeper</a></div></div>
<div class="stage"><canvas id="court3d" role="img" aria-label="Animated padel court seen from behind the back glass. A rally plays, with the ball bouncing off the glass walls."></canvas>
<div class="hud" aria-hidden="true"><div><b id="hud-shots">0</b><span>Shots this rally</span></div><div><b id="hud-glass">0</b><span>Off the glass</span></div></div>
<p class="stage-hint" id="stage-hint">Tap the court to serve a new rally</p></div>
</div></div>
<section><div class="wrap"><div class="sh"><h2>Tools for every part of your game</h2><p class="muted">Free, quick, and saved on your phone.</p></div>
<div class="bento">
<a class="tile t-finder" href="{href("racket-finder.html")}"><h3>Find the racket that fits your game</h3><p>Three questions about your level, style and arm. You get the shape, weight, balance and materials that suit you, and why.</p><div class="art">{RK}{RK2.replace('#ffffff', 'rgba(255,255,255,0.18)')}</div></a>
<a class="tile t-score" href="{href("score.html")}"><h3>Score keeper</h3><p>Tap the team that wins each point. Golden point, tie-breaks and undo included.</p><div class="art"><div class="mini-board"><span>Team A</span><i>4 games</i><b>40</b><span>Team B</span><i>4 games</i><b>AD</b></div></div></a>
<a class="tile t-rules" href="{href("rules.html")}"><h3>Rules on a court you can tap</h3><p>Touch the net, the glass or the service box to read the rule that goes with it.</p><div class="art">{MINI_COURT}</div></a>
<a class="tile t-shots" href="{href("shots.html")}"><h3>Shot library</h3><p>Bandeja, víbora, chiquita and more, each with its ball path drawn out.</p><div class="art">{MINI_SHOT}</div></a>
<a class="tile t-begin" href="{href("beginners.html")}"><h3>First match checklist</h3><p>What to bring, what to know, and where to find a court near you.</p><div class="art"><ul class="mini-check"><li class="on">Padel racket</li><li class="on">Court shoes</li><li>Padel balls</li></ul></div></a>
<a class="tile t-gloss" href="{href("glossary.html")}"><h3>Padel glossary</h3><p>Padel borrows a lot of Spanish. Look up any word you heard on court.</p><div class="art words"><span>bandeja</span><span>víbora</span><span>chiquita</span><span>bajada</span><span>golden point</span><span>malla</span></div></a>
</div></div></section>
{AD.format("home-mid")}
<section class="band"><div class="wrap"><div class="sh"><h2>Padel in three rules</h2><a class="btn ghost sm" href="{href("rules.html")}">All the rules</a></div>
<div class="rule3">
<div>{R_SERVE}<h3>Serve underhand, diagonally</h3><p>Bounce the ball behind the service line, hit it at or below waist height, and land it in the box across from you. You get two tries.</p></div>
<div>{R_WALL}<h3>Ground first, then the glass</h3><p>On your side the ball may bounce once and then hit the walls, and it's still in play. If it hits a wall before the ground on your side, the other team wins the point.</p></div>
<div>{R_SCORE}<h3>Scored like tennis</h3><p>15, 30, 40, game, with sets to six. At 40-40 many clubs play a golden point, where one deciding point wins the game.</p></div>
</div></div></section>'''
home_faq = [
    ("What is padel?", "Padel is a racket sport played mostly in doubles on an enclosed 20 x 10 m court, smaller than a tennis court. You use a solid, holed racket and can play the ball off the glass walls."),
    ("How big is a padel court?", "A padel court is 20 m long and 10 m wide. The net is 88 cm high in the middle and 92 cm at the posts."),
    ("Is padel easy for beginners?", "Yes. The underhand serve, small court and walls make long rallies possible from the first game, which is why it's one of the fastest-growing sports."),
    ("Is padel scored like tennis?", "Yes: 15, 30, 40 and game, with sets to six. Many matches use a golden point at 40-40, and the 2026 rules also allow a format called Star Point."),
]
page("index.html", "Padel Tennis Rules, Racket Finder and Free Score Keeper | Padel Glass Box",
     "Free padel tools: find the right racket in a minute, keep score on court with your phone, and learn padel rules and shots in plain English.", home, home_faq)

# ---------------- RACKET FINDER ----------------
def q(name, title, opts):
    b = "".join(f'<button type="button" class="opt" data-v="{val}" aria-pressed="{"true" if i == 0 else "false"}">{lab}</button>' for i, (val, lab) in enumerate(opts))
    return f'<div class="q"><h3>{title}</h3><div class="opts" data-q="{name}" role="group" aria-label="{e(title)}">{b}</div></div>'

finder = f'''<header class="hero"><div class="wrap"><h1>Find your padel racket.</h1>
<p class="lead">Three questions. You'll get the racket shape, balance, weight, core and face material that suit your game, and why.</p>
{quick("Most beginners do best with a round padel racket: low balance (under about 260 mm), a weight of about 345 to 360 g, a soft foam core and a fibreglass face. Improving players often move to a teardrop shape, and experienced attacking players to a diamond. If your elbow or shoulder gets sore, stay light, low-balance and soft.")}</div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="quiz">
<div class="card">
{q("level", "1. How long have you played?", [("new", "Under 6 months"), ("improving", "6 months to 2 years"), ("advanced", "2 years or more")])}
{q("style", "2. How do you like to play?", [("control", "Steady and in control"), ("allround", "A bit of everything"), ("attack", "Attack and smash")])}
{q("arm", "3. Do you get sore elbows or shoulders?", [("no", "No"), ("yes", "Sometimes")])}
<p class="muted" style="margin:0;font-size:.92rem">Your answer updates instantly. Try different options to compare.</p>
</div>
<aside class="result" id="result" aria-live="polite"></aside>
</div></section>
{AD.format("finder-mid")}
<section><div class="wrap"><div class="sh"><h2>What are the 3 padel racket shapes?</h2></div><div class="grid">
<div class="card"><span class="pill b">Most control</span><h3 style="margin-top:10px">Round</h3><p>The sweet spot is large and right in the middle, and the weight sits towards the handle. Forgiving, easy to handle, and the usual first racket. Plenty of top players use them too.</p></div>
<div class="card"><span class="pill i">All-round</span><h3 style="margin-top:10px">Teardrop</h3><p>A mix of round and diamond, with medium balance. More punch than a round racket while still being fairly easy to control.</p></div>
<div class="card"><span class="pill a">Most power</span><h3 style="margin-top:10px">Diamond</h3><p>Weight sits towards the head and the sweet spot is smaller and higher up. Big smashes, but less forgiving, so it suits experienced attackers.</p></div>
</div></div></section>
<section><div class="wrap"><div class="sh"><h2>What do padel racket specs mean?</h2></div><div class="grid">
<div class="card"><h3>Weight</h3><p>Most adult rackets weigh roughly 345 to 385 g. Heavier rackets hit harder but tire your arm sooner; lighter ones are quicker at the net. New players usually do best under about 360 g.</p></div>
<div class="card"><h3>Balance</h3><p>Measured in mm from the bottom of the handle. Low balance (under about 260 mm) means control and quick hands. High balance (over about 270 mm) means power but more strain. <a href="{href("racket-balance.html")}">Decode and compare two rackets</a>.</p></div>
<div class="card"><h3>Core foam</h3><p>Soft foam gives easy power and comfort at slow speeds. Hard foam gives control when you swing fast.</p></div>
<div class="card"><h3>Face material</h3><p>Fiberglass is softer and forgiving. Carbon is stiffer and more precise, and usually costs more. <a href="{href("padel-racket-materials.html")}">Decode any racket label</a>.</p></div>
</div></div></section>
<section style="padding-top:0" id="grip"><div class="wrap"><div class="sh"><h2>How do you choose a grip and overgrip?</h2><p class="muted">The cheapest upgrade you can make to any racket. How to hold it: <a href="{href("padel-grip.html")}">padel grip guide</a>. Looking after the rest of it: <a href="{href("racket-care.html")}">racket care</a>.</p></div><div class="grid">
<div class="card"><h3>Grip vs overgrip</h3><p>The base grip is the thick, cushioned layer that comes on the handle. An overgrip is a thin, light tape you wrap over it. It protects the base grip, which is harder to replace, and soaks up sweat.</p></div>
<div class="card"><h3>When to change it</h3><p>Change it when it looks dirty or worn, or when it feels slippery, wet or less sticky. Social players often get a few sessions from one. Players who sweat a lot, or play in heat, change it far more often.</p></div>
<div class="card"><h3>How to put one on</h3><p>Take off the old overgrip. Start at the bottom of the handle, by the butt cap, and wrap up towards the head, keeping each turn parallel and slightly overlapping. Cut the end straight and fix it with the finishing tape.</p></div>
<div class="card"><h3>Handle feels too thin?</h3><p>Padel handles often feel small in bigger hands. Overlap the overgrip more as you wrap, or add a second overgrip, to make the handle thicker. Overlap less for a thinner feel. Use the finger test in the <a href="{href("padel-grip.html")}">grip guide</a> to check.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which racket by level?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Level</th><th scope="col">Shape</th><th scope="col">Balance</th><th scope="col">Feel</th></tr></thead><tbody>
<tr><td>Under 6 months</td><td>Round</td><td>Low (head-light)</td><td>Soft core, fibreglass face</td></tr>
<tr><td>6 months to 2 years</td><td>Round or teardrop</td><td>Low to medium</td><td>Soft to medium</td></tr>
<tr><td>2 years or more, attacking</td><td>Teardrop or diamond</td><td>Medium to high</td><td>Harder core, carbon face</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">A guide, not a rule: try a friend's racket or a demo racket at your club before you buy. Moving on from your first racket? Use the <a href="{href("intermediate-padel-racket.html")}">intermediate upgrade check</a>. Buying for a child? See the <a href="{href("padel-racket-for-kids.html")}">junior racket size finder</a>. Not sure of your level? Use the <a href="{href("level-calculator.html")}">level calculator</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Compare two rackets</h3><p>Type in the weight and balance from the label and see what they mean in the <a href="{href("racket-balance.html")}">balance decoder</a>.</p></div>
<div class="card"><h3>Hold it right</h3><p>One grip does almost everything. Learn it with the <a href="{href("padel-grip.html")}">padel grip guide</a> and grip check.</p></div>
<div class="card"><h3>Make it last</h3><p>Keep it out of the hot car and check it for cracks with the <a href="{href("racket-care.html")}">racket health check</a>.</p></div>
</div></div></section>'''
finder_faq = [
    ("How do I hold a padel racket?", "Use the continental grip: stand the racket on its edge and shake hands with the handle, so the V between your thumb and first finger sits on the top edge. It works for almost every shot."),
    ("What padel racket should a beginner buy?", "Most beginners do best with a round racket: low balance, a lighter weight, soft foam and a fiberglass face. It's forgiving and easy to control."),
    ("Round, teardrop or diamond: which is best?", "Round gives the most control, diamond the most power, and teardrop sits in between. Many players start round, move to teardrop, then try diamond."),
    ("How heavy should a padel racket be?", "Most adult rackets weigh around 345 to 385 g. Pick the lighter end if you're new or have sore elbows, and the heavier end if you hit hard."),
    ("What does the balance number on a padel racket mean?", "It is the distance in millimetres from the bottom of the handle to the point where the racket balances. Under about 260 mm is head-light and easy to control; over about 270 mm is head-heavy and more powerful."),
    ("How often should I change my padel overgrip?", "When it starts to feel slippery or less sticky, or looks dirty and worn. For social players that is often every few sessions; players who sweat a lot change it much more often."),
    ("How do I make my padel racket handle thicker?", "Overlap the overgrip more as you wrap it, or put a second overgrip on top of the first."),
    ("Does a racket help with tennis elbow?", "A lighter racket with a soft core and low balance puts less strain on your arm. If pain continues, see a doctor or physio."),
]
page("racket-finder.html", "Padel Racket Finder: Which Racket Suits You? | Padel Glass Box",
     "Answer 3 questions and find the padel racket shape, weight, balance, core and face that suit your level and style. Free and instant.", finder + f'''<section><div class="wrap"><div class="aff-box"><h3>Shop padel gear</h3><p>Browse rackets by shape, plus the shoes, balls and grips you need for your first match.</p><ul class="aff-links"><li><a href="/go/padel-round-rackets" rel="sponsored nofollow noopener" target="_blank">Round rackets</a></li><li><a href="/go/padel-teardrop-rackets" rel="sponsored nofollow noopener" target="_blank">Teardrop rackets</a></li><li><a href="/go/padel-diamond-rackets" rel="sponsored nofollow noopener" target="_blank">Diamond rackets</a></li><li><a href="/go/padel-shoes" rel="sponsored nofollow noopener" target="_blank">Padel shoes</a></li><li><a href="/go/padel-balls" rel="sponsored nofollow noopener" target="_blank">Balls</a></li><li><a href="/go/padel-bags" rel="sponsored nofollow noopener" target="_blank">Bags</a></li><li><a href="/go/padel-overgrips" rel="sponsored nofollow noopener" target="_blank">Overgrips</a></li></ul>{AFF_NOTE}</div></div></section>''', finder_faq, "Racket finder")

# ---------------- SCORE KEEPER ----------------
score = f'''<header class="hero" style="padding-bottom:10px"><div class="wrap"><h1>Padel scoring explained: how it works + free score keeper</h1>
<p class="lead">How padel scoring works in plain English, a score reader that explains any result such as 7-6(5), and a free scoreboard for your phone. Tap the side that wins each point: it handles deuce, golden point, Star Point, tie-breaks and sets.</p>
{quick("Padel is scored like tennis: points go 0, 15, 30, 40, game. A set is first to 6 games with a 2-game lead, and at 6-6 a tie-break to 7 points (2 clear) decides it. Matches are usually best of three sets. At 40-40 you play advantage, golden point or Star Point, whichever the organiser picks.", "25 December 2026")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="score" id="score">
<div class="score-top"><div class="seg" id="mode" role="group" aria-label="Deuce format"><button type="button" data-v="adv" aria-pressed="true">Advantage</button><button type="button" data-v="golden" aria-pressed="false">Golden point</button><button type="button" data-v="star" aria-pressed="false">Star Point</button></div>
<div class="btns" style="margin:0"><button class="btn sm" type="button" id="rename">Names</button><button class="btn sm" type="button" id="swap-srv">Switch server</button></div></div>
<form id="names" hidden style="display:grid;gap:8px;grid-template-columns:1fr 1fr auto;margin-bottom:12px"><label class="sr-only" for="n0">Team A name</label><input id="n0" class="search" style="margin:0" maxlength="20"><label class="sr-only" for="n1">Team B name</label><input id="n1" class="search" style="margin:0" maxlength="20"><button class="btn lime sm" type="submit">Save</button></form>
<div class="teams">
<button class="team" type="button" data-i="0"><span class="tn"><span class="srv" title="Serving"></span><span class="tname">Team A</span></span><span class="pts">0</span><span class="gs">Games 0</span><span class="tap">Tap when this team wins the point</span></button>
<button class="team b" type="button" data-i="1"><span class="tn"><span class="srv" title="Serving"></span><span class="tname">Team B</span></span><span class="pts">0</span><span class="gs">Games 0</span><span class="tap">Tap when this team wins the point</span></button>
</div>
<div class="msg" id="msg" aria-live="polite"></div><div class="sets" id="sets"></div>
<div class="btns"><button class="btn sm" type="button" id="undo">Undo last point</button><button class="btn sm" type="button" id="reset">New match</button></div>
</div></div></section>
{AD.format("score-mid")}
<section id="say-the-score"><div class="wrap"><div class="sh"><h2>How do you say the score in padel?</h2><p>Call the serving pair's score first: 30-15 means the servers have 30. Pick the score below to see how to call it, what is at stake on the next point and when to change ends.</p></div>
<div class="gen">
<div class="gen-main"><div class="card" id="scall">
<div class="q"><h3>Deuce rule</h3><div class="opts" id="scall-f" role="group" aria-label="Deuce rule"><button class="opt" type="button" data-v="adv" aria-pressed="true">Advantage</button><button class="opt" type="button" data-v="golden" aria-pressed="false">Golden point</button><button class="opt" type="button" data-v="star" aria-pressed="false">Star Point</button></div></div>
<div class="q"><h3>Serving pair's points</h3><div class="opts" id="scall-s" role="group" aria-label="Serving pair's points"><button class="opt" type="button" data-v="0" aria-pressed="true">0</button><button class="opt" type="button" data-v="1" aria-pressed="false">15</button><button class="opt" type="button" data-v="2" aria-pressed="false">30</button><button class="opt" type="button" data-v="3" aria-pressed="false">40</button><button class="opt" type="button" data-v="4" aria-pressed="false">Ad</button></div></div>
<div class="q"><h3>Receiving pair's points</h3><div class="opts" id="scall-r" role="group" aria-label="Receiving pair's points"><button class="opt" type="button" data-v="0" aria-pressed="true">0</button><button class="opt" type="button" data-v="1" aria-pressed="false">15</button><button class="opt" type="button" data-v="2" aria-pressed="false">30</button><button class="opt" type="button" data-v="3" aria-pressed="false">40</button><button class="opt" type="button" data-v="4" aria-pressed="false">Ad</button></div></div>
<div class="q" id="scall-dq" hidden><h3>Which deuce is this?</h3><div class="opts" id="scall-d" role="group" aria-label="Which deuce"><button class="opt" type="button" data-v="1" aria-pressed="true">1st</button><button class="opt" type="button" data-v="2" aria-pressed="false">2nd</button><button class="opt" type="button" data-v="3" aria-pressed="false">3rd</button></div></div>
<div class="gen-nums"><div class="q"><h3><label for="scall-sg">Games: serving pair</label></h3><input class="search" id="scall-sg" type="number" min="0" max="7" value="0" inputmode="numeric"></div>
<div class="q"><h3><label for="scall-rg">Games: receiving pair</label></h3><input class="search" id="scall-rg" type="number" min="0" max="7" value="0" inputmode="numeric"></div></div>
</div></div>
<div class="gen-side"><div class="result" id="scall-out" aria-live="polite"><h2>Love all</h2><p>First point of the game.</p></div></div>
</div>
<p class="muted" style="margin-top:12px">Based on the FIP Rules of Padel (2026 edition), rules 1 and 5. In a tie-break the points are counted 1, 2, 3 instead: use the <a href="{href("tie-break.html")}">tie-break checker</a>.</p></div></section>
<section style="padding-top:0" id="read-a-score"><div class="wrap"><div class="sh"><h2>How do you read a padel score?</h2><p>Each pair of numbers is one set, counted in games, and the winners' games normally come first: 6-4 3-6 7-5 means they won two sets and lost the middle one. Type any result to see what it means and whether it is possible.</p></div>
<div class="gen">
<div class="gen-main"><div class="card" id="srd">
<div class="q"><h3><label for="srd-in">Match result</label></h3><input class="search" id="srd-in" type="text" maxlength="60" value="6-4 3-6 7-6(5)" autocomplete="off" spellcheck="false" aria-describedby="srd-h"><p class="muted" id="srd-h" style="margin:8px 0 0;font-size:.92rem">Put a space between sets. Add RET if a pair stopped, or type WO for a walkover.</p></div>
<div class="q" style="margin-bottom:0"><h3>Or try one</h3><div class="opts" id="srd-ex" role="group" aria-label="Example results"><button class="opt" type="button">7-5 6-7 7-6</button><button class="opt" type="button">6-3 4-6 10-7</button><button class="opt" type="button">6-5 6-2</button><button class="opt" type="button">7-4 6-3</button><button class="opt" type="button">4-2 5-4</button><button class="opt" type="button">6-4 2-1 RET</button></div></div>
</div></div>
<div class="gen-side"><div class="result good" id="srd-out" aria-live="polite"><h3>Won in three sets</h3><ul class="b-why"><li>Set 1, 6-4: the first pair won it.</li><li>Set 2, 3-6: the second pair won it.</li><li>Set 3, 7-6(5): the first pair won it on a tie-break, 7 points to 5.</li></ul></div></div>
</div>
<div class="card" style="padding:8px 16px;overflow-x:auto;margin-top:14px"><table class="mt mt-plain" style="min-width:0"><thead><tr><th scope="col">You see</th><th scope="col">It means</th></tr></thead><tbody>
<tr><td><span style="white-space:nowrap">6-4</span> <span style="white-space:nowrap">6-2</span></td><td>Won in two sets.</td></tr>
<tr><td><span style="white-space:nowrap">7-6(5)</span></td><td>The set went to a tie-break. The number in brackets is the losing pair's tie-break points, so this one ended 7-5. With (8) it ended 10-8.</td></tr>
<tr><td><span style="white-space:nowrap">6-3</span> <span style="white-space:nowrap">4-6</span> <span style="white-space:nowrap">10-7</span></td><td>One set each, then a super tie-break to 10 points instead of a third set. Some apps store it as 1-0 and keep the points in a separate box.</td></tr>
<tr><td>RET</td><td>Retired: a pair could not finish, so the other pair wins.</td></tr>
<tr><td>W.O.</td><td>Walkover: the match was not played. Under FIP rule 2.1 a pair not on court 10 minutes after the start time can lose this way.</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">A real one: Juan Lebrón and Leo Augsburger won the <a href="{href("premier-padel-finals.html")}">2026 Premier Padel Finals</a> 7-5, 6-7, 7-6. They won a close first set, lost the second on a tie-break and won the third on another. The FIP's own draw sheets put the tie-break loser's points in brackets too.</p></div></section>
<section style="padding-top:0" id="possible-scores"><div class="wrap"><div class="sh"><h2>Can a padel set end 6-5? Every possible set score</h2><p class="muted">No. At 6-5 you play one more game: it ends 7-5, or goes to 6-6 and a tie-break.</p></div>
<div class="card" style="padding:8px 16px;overflow-x:auto"><table class="mt mt-plain" style="min-width:0"><thead><tr><th scope="col">Set score</th><th scope="col">Possible?</th><th scope="col">Why</th></tr></thead><tbody>
<tr><td><span style="white-space:nowrap">6-0</span> to <span style="white-space:nowrap">6-4</span></td><td>Yes</td><td>6 games with a lead of 2 or more.</td></tr>
<tr><td><span style="white-space:nowrap">7-5</span></td><td>Yes</td><td>From 5-5, one pair won the next two games.</td></tr>
<tr><td><span style="white-space:nowrap">7-6</span></td><td>Yes</td><td>Tie-break at 6-6. The winner gets one extra game, whatever the tie-break points were.</td></tr>
<tr><td><span style="white-space:nowrap">6-5</span>, <span style="white-space:nowrap">6-6</span></td><td>Not finished</td><td>No 2-game lead yet.</td></tr>
<tr><td><span style="white-space:nowrap">7-0</span> to <span style="white-space:nowrap">7-4</span></td><td>No</td><td>The set was over at 6 games. As the last score, it can be a 7-point tie-break played instead of a third set.</td></tr>
<tr><td><span style="white-space:nowrap">8-6</span>, <span style="white-space:nowrap">9-7</span> and up</td><td>Third set only</td><td>If it was agreed to play the last set without a tie-break.</td></tr>
<tr><td><span style="white-space:nowrap">4-0</span>, <span style="white-space:nowrap">4-1</span>, <span style="white-space:nowrap">4-2</span>, <span style="white-space:nowrap">5-3</span>, <span style="white-space:nowrap">5-4</span></td><td>Mini sets only</td><td>First to 4 games, 2 clear, with a tie-break at 4-4.</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Sending the result in an app? Playtomic marks a result as invalid if it breaks these set rules, so check it here first. Sources: FIP Rules of Padel 2026, rule 1; Playtomic help page on invalid results.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How does padel scoring work?</h2></div><div class="grid">
<div class="card"><h3>Points</h3><p>0, 15, 30, 40, then the game. Exactly like tennis.</p></div>
<div class="card"><h3>Deuce</h3><p>At 40-40 there are three official options: classic advantage, golden point (one deciding point) or the newer Star Point. All three are built in here. Not sure which to pick? See <a href="{href("golden-point-star-point.html")}">golden point vs Star Point</a>.</p></div>
<div class="card"><h3>Sets and tie-breaks</h3><p>A set goes to six games with a two-game lead. At 6-6 a tie-break is played to 7 points, two clear. Most matches are best of three sets. Who serves when: <a href="{href("tie-break.html")}">tie-break rules and tracker</a>.</p></div>
<div class="card"><h3>Golden point side</h3><p>With golden point, the receiving pair chooses which player receives the deciding serve.</p></div>
<div class="card"><h3>Star Point</h3><p>You play advantage twice. If the game comes back to 40-40 a third time, one deciding point wins it. The score keeper counts the deuces for you.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel scoring at a glance</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Part</th><th scope="col">How it is scored</th></tr></thead><tbody>
<tr><td>Points in a game</td><td>0 (called love), 15, 30, 40, game</td></tr>
<tr><td>40-40</td><td>Deuce: advantage, golden point or Star Point</td></tr>
<tr><td>A set</td><td>First to 6 games, 2 games clear (6-4, 7-5)</td></tr>
<tr><td>At 6-6</td><td>Tie-break: first to 7 points, 2 clear (7-6 in the set)</td></tr>
<tr><td>A match</td><td>Usually best of 3 sets</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Social nights often use other formats, scored by points or by rounds instead of sets.</p></div></section>
<section style="padding-top:0" id="win-a-point"><div class="wrap"><div class="sh"><h2>How do you score a point in padel?</h2><p class="muted">You win the point when the other pair make one of these mistakes. Either pair can score, not only the servers.</p></div>
<div class="card" style="padding:8px 16px;overflow-x:auto"><table class="mt mt-plain" style="min-width:0"><thead><tr><th scope="col">You win the point if the other pair</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>let the ball bounce twice on their side</td><td>13.1c</td></tr>
<tr><td>hit the ball straight into your glass or fence, with no bounce on your ground first</td><td>13.1g</td></tr>
<tr><td>hit the ball into their own ground or their own fence</td><td>13.1l</td></tr>
<tr><td>are hit by the ball, on the body or clothes</td><td>13.1j, 13.1k</td></tr>
<tr><td>touch the net or your side of the court during the point</td><td>13.1a</td></tr>
<tr><td>hit the ball before it has crossed the net</td><td>13.1f</td></tr>
<tr><td>serve two faults in a row</td><td>13.1q</td></tr>
<tr><td>cannot return your shot because it bounced on their side and then left over the end wall</td><td>13.1d, 13.1e</td></tr>
<tr><td>see your shot bounce on their side, then stick in the fence or go out through a hole in it</td><td>15.1a</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Not sure about a ball off the glass? Tap the wall it hit on the <a href="{href("wall-rules.html")}">padel wall rules</a> page. Playing balls from outside the court has its own <a href="{href("out-of-court-play.html")}">out of court rules</a>.</p></div></section>
<section style="padding-top:0" id="example-game"><div class="wrap"><div class="sh"><h2>A padel game, point by point</h2><p class="muted">The same game scored two ways. The serving pair's score is always called first.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Point</th><th scope="col">Won by</th><th scope="col">Call with advantage</th><th scope="col">Call with golden point</th></tr></thead><tbody>
<tr><td>1</td><td>Servers</td><td>15-love</td><td>15-love</td></tr>
<tr><td>2</td><td>Receivers</td><td>15 all</td><td>15 all</td></tr>
<tr><td>3</td><td>Servers</td><td>30-15</td><td>30-15</td></tr>
<tr><td>4</td><td>Servers</td><td>40-15 (game point)</td><td>40-15 (game point)</td></tr>
<tr><td>5</td><td>Receivers</td><td>40-30 (game point)</td><td>40-30 (game point)</td></tr>
<tr><td>6</td><td>Receivers</td><td>Deuce</td><td>Deuce: golden point next</td></tr>
<tr><td>7</td><td>Receivers</td><td>Advantage receivers (break point)</td><td>Game to the receivers</td></tr>
<tr><td>8</td><td>Servers</td><td>Deuce</td><td>-</td></tr>
<tr><td>9</td><td>Servers</td><td>Advantage servers (game point)</td><td>-</td></tr>
<tr><td>10</td><td>Servers</td><td>Game to the servers</td><td>-</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">With Star Point, the game above would carry on with advantage until the third deuce, then one deciding point. Compare all three in <a href="{href("golden-point-star-point.html")}">golden point vs Star Point vs advantage</a>.</p></div></section>
<section style="padding-top:0" id="terms"><div class="wrap"><div class="sh"><h2>Padel scoring terms</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Term</th><th scope="col">What it means</th></tr></thead><tbody>
<tr><td>Love</td><td>Zero. 15-0 is said "15-love".</td></tr>
<tr><td>All</td><td>Both pairs have the same score: "15 all", "30 all".</td></tr>
<tr><td>Deuce</td><td>40-40.</td></tr>
<tr><td>Advantage</td><td>The pair that wins the point after deuce. Win the next point too and you win the game; lose it and it goes back to deuce.</td></tr>
<tr><td>Golden point</td><td>At deuce, one deciding point wins the game. The receiving pair chooses who receives (right or left side).</td></tr>
<tr><td>Star Point</td><td>Advantage is played twice; at the third deuce one deciding point wins the game. The receiving pair chooses the side.</td></tr>
<tr><td>Game point</td><td>The serving pair wins the game if they win the next point.</td></tr>
<tr><td>Break point</td><td>The receiving pair wins the game (breaks serve) if they win the next point.</td></tr>
<tr><td>Set point / match point</td><td>Winning the next point wins the set or the match.</td></tr>
<tr><td>Tie-break</td><td>Played at 6-6. Points count 1, 2, 3; first to 7 with a 2-point lead wins the set 7-6.</td></tr>
<tr><td>Super tie-break</td><td>An optional tie-break to 10 points (2 clear) that replaces the third set.</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0" id="change-ends"><div class="wrap"><div class="sh"><h2>When do you change ends in padel, and how long are the breaks?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Moment</th><th scope="col">What happens</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>After game 1, 3, 5, 7 ... of each set</td><td>Change ends. After game 1 there is no rest; later changes allow up to 90 seconds.</td><td>5.1, 2.5</td></tr>
<tr><td>Between points</td><td>Up to 20 seconds, from the end of the point to the next serve.</td><td>2.4, 2.7</td></tr>
<tr><td>End of a set</td><td>Up to 120 seconds of rest.</td><td>2.6</td></tr>
<tr><td>In a tie-break</td><td>Change ends after every 6 points. You get 20 seconds, not a full rest.</td><td>5.2, 2.10</td></tr>
<tr><td>Start of each set</td><td>Each pair may choose which player serves first; the order then stays for the whole set.</td><td>6.8</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">The score caller above tells you when the current game ends on an odd number, so you know to swap sides.</p></div></section>
<section style="padding-top:0" id="score-dispute"><div class="wrap"><div class="sh"><h2>What if you disagree about the score?</h2><p>Keep every point you all agree on, drop the ones you cannot agree on, and carry on from there. The FIP rules give no method for this, so these steps follow the advice tennis bodies give for matches with no umpire.</p></div>
<div class="card"><ol style="margin:0;padding-left:1.3em;line-height:1.65"><li><strong>Stop before the next serve.</strong> Each pair says what they think the score is.</li><li><strong>Go back over the game point by point.</strong> Count only the points both pairs remember the same way.</li><li><strong>Play on from the agreed score.</strong> You say 40-30, they say 30-40, and you agree on two points each: restart at 30 all.</li><li><strong>Do the same with games.</strong> If one game is in doubt, go back to the last game score you all agree on.</li><li><strong>Still stuck?</strong> Go back to any score you all accept, or toss a coin.</li></ol>
<p class="muted" style="margin:12px 0 0;font-size:.92rem">Best prevention: the server says the score out loud before every point. In a tournament, ask the referee. Based on LTA, USTA and Tennis Australia advice for tennis matches without an umpire.</p></div></div></section>
<section style="padding-top:0" id="other-formats"><div class="wrap"><div class="sh"><h2>Other official ways to score a padel match</h2><p class="muted">The FIP rules list these as options the organiser can choose. The normal match is still best of three sets with a tie-break at 6-6.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Format</th><th scope="col">How it works</th><th scope="col">Good for</th></tr></thead><tbody>
<tr><td>Third set with no tie-break</td><td>If agreed before the match, the last set carries on until one pair leads by 2 games.</td><td>Finals with time to spare</td></tr>
<tr><td>Mini set to 4</td><td>First to 4 games, 2 clear; tie-break at 4-4.</td><td>Short leagues and busy club nights</td></tr>
<tr><td>Tie-break instead of a third set</td><td>At one set all, a 7-point tie-break decides the match.</td><td>Saving time with no extra rules to learn</td></tr>
<tr><td>Super tie-break</td><td>At one set all, a 10-point tie-break (2 clear) decides the match.</td><td>Amateur tournaments and leagues</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">How long each format takes: <a href="{href("padel-match-length.html")}">how long is a padel match?</a></p></div></section>
<section style="padding-top:0" id="vs-tennis"><div class="wrap"><div class="sh"><h2>Is padel scoring the same as tennis?</h2>
<p class="muted">Almost. Points, games, sets and the 6-6 tie-break work exactly as in tennis. The real difference is 40-40: many padel games use a golden point or the 2026 Star Point instead of advantage. The walls change how you win a point, not how you count it.</p></div>
<div class="card" id="vt">
<p style="margin:0 0 10px"><b>Coming from tennis? Pick a moment in the match</b></p>
<div class="opts" id="vt-pick" role="group" aria-label="Moment in the match"><button class="opt" type="button" data-v="points" aria-pressed="false">Counting points</button><button class="opt" type="button" data-v="deuce" aria-pressed="true">40-40</button><button class="opt" type="button" data-v="tb" aria-pressed="false">6-6 in a set</button><button class="opt" type="button" data-v="third" aria-pressed="false">One set all</button><button class="opt" type="button" data-v="let" aria-pressed="false">Serve clips the net</button><button class="opt" type="button" data-v="ends" aria-pressed="false">Changing ends</button><button class="opt" type="button" data-v="server" aria-pressed="false">Who serves</button><button class="opt" type="button" data-v="wall" aria-pressed="false">Ball hits a wall</button></div>
<div id="vt-out" aria-live="polite" style="margin-top:14px"></div>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:14px"><table class="mt"><thead><tr><th scope="col">Part of the score</th><th scope="col">Tennis</th><th scope="col">Padel</th><th scope="col">Same?</th></tr></thead><tbody>
<tr><td>Points in a game</td><td>Love, 15, 30, 40, game</td><td>Love, 15, 30, 40, game</td><td>Same</td></tr>
<tr><td>40-40</td><td>Advantage; some events play one deciding point (no-ad)</td><td>Advantage, golden point or Star Point, chosen by the organiser</td><td>Different</td></tr>
<tr><td>Set</td><td>6 games, 2 clear</td><td>6 games, 2 clear</td><td>Same</td></tr>
<tr><td>6-6</td><td>Tie-break to 7, 2 clear</td><td>Tie-break to 7, 2 clear; change ends every 6 points</td><td>Same</td></tr>
<tr><td>One set all</td><td>Full third set; ATP Tour doubles play a 10-point match tie-break; Grand Slams play a 10-point tie-break at 6-6 in the last set</td><td>Full third set; a 10-point super tie-break is an option the organiser can choose</td><td>Similar</td></tr>
<tr><td>Serve clips the net, lands in</td><td>Let: serve again</td><td>Let: serve again, unless the ball then hits the fence (fault)</td><td>Nearly</td></tr>
<tr><td>Serves per point</td><td>Two</td><td>Two</td><td>Same</td></tr>
<tr><td>Who can win a point</td><td>Either side, every rally</td><td>Either pair, every rally</td><td>Same</td></tr>
<tr><td>Changing ends</td><td>After odd games; 90 s rest, 2 min between sets</td><td>After odd games; up to 90 s, up to 120 s between sets</td><td>Same</td></tr>
<tr><td>Walls</td><td>None in play</td><td>Ball may hit the glass after bouncing; your point is lost if it hits their glass or fence first</td><td>Different</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px;font-size:.92rem">Padel: FIP Rules of Padel (2026 edition), rules 1, 2, 5, 6 and 13, and our <a href="{href("net-rules.html")}">padel net rules</a>. Tennis: LTA "Tennis rules and scoring", WTA "Tennis explained", Red Bull tennis scoring guide and the Sportradar tennis scoring types list (checked 25 December 2026). Pro tours and leagues can change formats from year to year, so check the event rules. More on the deciding point: <a href="{href("golden-point-star-point.html")}">golden point vs Star Point</a>. Full side-by-side of the three sports: <a href="{href("padel-vs-tennis-vs-pickleball.html")}">padel vs tennis vs pickleball</a>.</p></div></section>
<section style="padding-top:0" id="score-app"><div class="wrap"><div class="sh"><h2>Do you need a padel score app?</h2><p class="muted">No. The score keeper above runs in your phone's browser, so there is nothing to download and no account to make.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Option</th><th scope="col">Good for</th><th scope="col">Watch out for</th></tr></thead><tbody>
<tr><td>This web score keeper</td><td>Free, no sign-up, golden point and Star Point, saved on your phone</td><td>Needs the page open on a phone at the net post</td></tr>
<tr><td>A score app from the app store</td><td>Some add match history, stats or sharing</td><td>Many need an account, show ads or charge for extras</td></tr>
<tr><td>A smartwatch app</td><td>Score from your wrist without walking to the phone</td><td>Small screen, and you need a supported watch</td></tr>
<tr><td>Counting out loud</td><td>Nothing to carry</td><td>Easy to lose the score after a long point</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:14px">
<div class="card"><h3>Make it feel like an app</h3><p>Open this page and add it to your home screen. iPhone (Safari): tap Share, then Add to Home Screen. Android (Chrome): tap the menu, then Add to home screen or Install. It then opens with one tap.</p></div>
<div class="card"><h3>Keep the screen on</h3><p>Turn auto-lock up to 5 minutes or longer for the match, or tap the screen between points. The score is saved, so a locked screen does not lose it.</p></div>
<div class="card"><h3>Track more than the score</h3><p>Want to know how points are won and lost? Use the <a href="{href("padel-match-tracker.html")}">match tracker</a> alongside it.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Not playing a normal match?</h2></div><div class="grid">
<div class="card"><h3>Americano or Mexicano</h3><p>Each match is a set number of points, such as 24, and you keep every point you win. Use the <a href="{href("americano.html")}">Americano draw maker</a>.</p></div>
<div class="card"><h3>King of the Court</h3><p>Short timed rounds where winners move up a court and losers move down. Run it with the <a href="{href("king-of-the-court.html")}">King of the Court generator</a>.</p></div>
<div class="card"><h3>League with fixed pairs</h3><p>Every pair plays every other pair and the table does the maths: <a href="{href("round-robin.html")}">round robin generator</a>. Want a winner fast? Make a <a href="{href("padel-tournament-bracket.html")}">knockout bracket</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Pick a deuce rule</h3><p>See all three side by side in <a href="{href("golden-point-star-point.html")}">golden point vs Star Point vs advantage</a>.</p></div>
<div class="card"><h3>Settle a call</h3><p>Was that ball in? Check the <a href="{href("wall-rules.html")}">wall rules</a>, <a href="{href("net-rules.html")}">net rules</a> or <a href="{href("serve-rules.html")}">serve rules</a>.</p></div>
<div class="card"><h3>Warm up first</h3><p>Start the match ready with the 10-minute <a href="{href("warm-up.html")}">warm-up timer</a>.</p></div>
<div class="card"><h3>Count your errors</h3><p>Log how each point ends and find your weakest shot with the <a href="{href("padel-match-tracker.html")}">padel match tracker</a>.</p></div>
</div></div></section>'''
score_faq = [
    ("How do you keep score in padel?", "Like tennis: 0, 15, 30, 40 and game. Sets go to six games with a two-game lead, and a tie-break decides 6-6."),
    ("What is the golden point in padel?", "At 40-40, one deciding point is played. The receiving pair chooses which side receives, and whoever wins that point wins the game."),
    ("What is Star Point in padel?", "Star Point is a deuce format used on the pro tours from 2026. You play advantage twice; if the game reaches 40-40 a third time, one deciding point wins it. This score keeper supports it."),
    ("Does this score keeper save my match?", "Yes. The score is saved on your phone, so you can lock the screen or close the page and carry on."),
    ("What happens at 6-6 in padel?", "A tie-break is played. The first team to 7 points with a 2-point lead wins the tie-break, and the set ends 7-6."),
    ("How many sets are in a padel match?", "Most padel matches are best of three sets. Social games and leagues sometimes play one set or a timed match instead."),
    ("Why is zero called love in padel?", "Padel took its scoring from tennis, where zero is called love. So 15-0 is said as fifteen-love."),
    ("Is there a free padel score app?", "Yes. This score keeper is free and runs in your phone's browser with no download or account. Add it to your home screen and it opens like an app."),
    ("Do I need to download an app to keep score in padel?", "No. Open this page on your phone, set the deuce rule and tap the team that wins each point. The score is saved on your phone between points."),
    ("How do you say the score in padel?", "Say the serving pair's score first. If the servers have 30 and the receivers 15, the call is 30-15. Zero is love, equal scores are 15 all or 30 all, and 40-40 is deuce."),
    ("What is a break point in padel?", "A break point is when the receiving pair will win the game if they win the next point, for example at 15-40, 30-40 or advantage to the receivers. A game point is the same chance for the serving pair."),
    ("When do you change ends in padel?", "After the 1st, 3rd, 5th and every other odd game of each set. After the first game there is no rest; later changes allow up to 90 seconds. In a tie-break, change ends after every 6 points."),
    ("What is a super tie-break in padel?", "An optional way to finish a match. At one set all, instead of a third set, the pairs play a tie-break to 10 points with a 2-point lead. The FIP rules list it as an option the organiser can choose."),
    ("How long can you rest between points in padel?", "Up to 20 seconds between points, up to 90 seconds when you change ends, and up to 120 seconds between sets, under the FIP rules."),
    ("How do you score a point in padel?", "You win a point when the other pair let the ball bounce twice, hit the net, hit your walls or fence without a bounce on your ground first, are hit by the ball, touch the net or serve two faults in a row. Either pair can win the point, not only the servers."),
    ("What does 7-6(5) mean in padel?", "The set went to a tie-break and the pair with 7 games won it. The number in brackets is the losing pair's tie-break points, so the tie-break ended 7-5."),
    ("Can a padel set end 6-5?", "No. A set needs 6 games and a 2-game lead. At 6-5 another game is played, so the set ends 7-5 or goes to a tie-break at 6-6."),
    ("What do RET and W.O. mean in a padel result?", "RET means a pair retired during the match, so the other pair won. W.O. means walkover: the match was not played, for example because a pair did not turn up in time."),
    ("What happens if players disagree on the score in padel?", "Without an umpire, keep the points everyone agrees on, drop the ones in doubt and play on from there. If you still cannot agree, go back to a score you all accept or toss a coin. The FIP rules do not set a method, so this follows tennis advice."),
    ("Is padel scoring the same as tennis?", "Nearly. Points (15, 30, 40), games, sets to six and the tie-break at 6-6 are the same. The main difference is 40-40: padel often plays a golden point or Star Point instead of advantage. Walls change how a point is won, not how it is counted."),
    ("Does padel use no-ad scoring like tennis doubles?", "Padel's version is the golden point: at 40-40 one deciding point wins the game, and the receiving pair chooses who receives it. The pro tours use Star Point from 2026, which plays advantage twice before a deciding point."),
    ("Is the third set in padel a super tie-break, like in tennis doubles?", "Not by default. The normal padel match is three full sets with a tie-break at 6-6. Under the FIP rules the organiser may replace the third set with a 10-point super tie-break, and many amateur events do."),
    ("Is there a let on the serve in padel, like in tennis?", "Yes. If the serve touches the net and lands in the correct box, it is a let and you serve again. Unlike tennis, if that ball then hits the metal fence before bouncing again, it is a fault."),
    ("How many games are in a padel match?", "A best of three match has at least 12 games (6-0 6-0) and at most 39 if every set goes to a tie-break (7-6 6-7 7-6)."),
]
page("score.html", "Padel Scoring Explained: How It Works + Free Score Keeper",
     "How padel scoring works: 15, 30, 40, deuce, golden point, sets and tie-breaks. Read any score such as 7-6(5), and keep score free on your phone.", score, score_faq, "Padel scoring")

# ---------------- RULES ----------------
court_svg = '''<svg viewBox="0 0 360 640" role="group" aria-label="Top-down padel court. Select a part to read the rule.">
<g class="zone" data-id="court" tabindex="0" role="button" aria-label="Playing area"><rect class="hit" x="30" y="30" width="300" height="580" fill="#1d55e6"/></g>
<g class="zone" data-id="box" tabindex="0" role="button" aria-label="Service box"><rect class="hit" x="30" y="118" width="150" height="202" fill="rgba(255,255,255,0.06)"/><rect class="hit" x="180" y="320" width="150" height="202" fill="rgba(255,255,255,0.06)"/></g>
<g class="zone" data-id="back" tabindex="0" role="button" aria-label="Back wall"><rect class="hit" x="18" y="14" width="324" height="16" rx="4" fill="#8fd3ff"/><rect class="hit" x="18" y="610" width="324" height="16" rx="4" fill="#8fd3ff"/></g>
<g class="zone" data-id="side" tabindex="0" role="button" aria-label="Side walls"><rect class="hit" x="14" y="30" width="16" height="580" fill="#8fd3ff"/><rect class="hit" x="330" y="30" width="16" height="580" fill="#8fd3ff"/><path d="M14 90v460M346 90v460" stroke="#5b6475" stroke-width="16" stroke-dasharray="3 3" opacity=".7"/></g>
<g class="zone" data-id="service" tabindex="0" role="button" aria-label="Service line"><rect class="hit" x="30" y="110" width="300" height="16" fill="transparent"/><rect class="hit" x="30" y="514" width="300" height="16" fill="transparent"/><path d="M30 118h300M30 522h300" stroke="#fff" stroke-width="3" pointer-events="none"/></g>
<g class="zone" data-id="centre" tabindex="0" role="button" aria-label="Centre line"><rect class="hit" x="172" y="118" width="16" height="404" fill="transparent"/><path d="M180 118v404" stroke="#fff" stroke-width="3" pointer-events="none"/></g>
<g class="zone" data-id="net" tabindex="0" role="button" aria-label="The net"><rect class="hit" x="20" y="310" width="320" height="20" rx="4" fill="#f4f6f1"/><path d="M20 320h320" stroke="#0b1530" stroke-width="2" pointer-events="none"/></g>
<text x="180" y="72" text-anchor="middle" fill="#fff" font-family="sans-serif" font-weight="800" font-size="14" pointer-events="none">10 m wide</text>
<text x="180" y="590" text-anchor="middle" fill="#fff" font-family="sans-serif" font-weight="800" font-size="14" pointer-events="none">20 m long</text>
</svg>'''
rules = f'''<header class="hero"><div class="wrap"><h1>Padel rules: how to play padel, explained simply</h1>
<p class="lead">Padel is doubles tennis in a glass box: serve underhand, let the ball bounce before it touches a wall, and score like tennis. Below: the rules in 8 steps, what changed in 2026, a rule finder with the official FIP rule numbers, a card to agree the rules before you play, and <a href="#cheat-sheet">all the rules on one printable page</a>.</p>
{quick("Padel is played two against two on a 20 x 10 m court with walls. You serve underhand, after one bounce, at or below waist height, diagonally into the box across the net, with two tries. The ball must bounce on the ground before it touches a wall on the other side; after that bounce it may hit the glass and stay in play. Scoring is like tennis: 15, 30, 40, game, sets to six, tie-break at 6-6.", "15 December 2026")}</div></header>
<section style="padding-top:10px"><div class="wrap rules-layout">
<div class="court-art" style="max-width:440px;margin-inline:auto;width:100%">{court_svg}</div>
<aside class="card zpanel" id="zpanel" aria-live="polite"></aside>
</div></section>
{AD.format("rules-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How to play padel: the rules in 8 steps</h2></div>
<div class="card"><ol style="margin:0;padding-left:1.3em;line-height:1.65"><li><strong>Pick sides and serve.</strong> Toss a coin. The winners choose to serve or receive, or choose the side; the other pair takes the other choice (FIP rule 4.1).</li><li><strong>Serve underhand from the right.</strong> Stand behind the service line, bounce the ball, and hit it at or below your waist into the box diagonally across the net. The first point of each game is served from the right (6.1 to 6.5).</li><li><strong>Let the serve bounce.</strong> The receiver must let the serve bounce in their box, then hit it before it bounces again (8.1).</li><li><strong>Rally: one bounce at most.</strong> After the return, you may volley the ball or let it bounce once. Two bounces on your side and you lose the point (13.1c).</li><li><strong>Use the glass after the bounce.</strong> Once the ball has bounced on your side, it may hit your glass or fence and you can still play it (12.3).</li><li><strong>Your shot must land on their ground first.</strong> Your ball must cross the net and bounce on the other side before it touches their wall. You may play it off your own glass, but not off your own metal fence (13.1g, 13.1l, 14.1b).</li><li><strong>Don't touch the net, and don't get hit.</strong> Touching the net or posts, or letting the ball touch you or your partner, loses the point (13.1a, 13.1j).</li><li><strong>Score like tennis.</strong> 15, 30, 40, game. First to 6 games by 2 wins the set, tie-break at 6-6, best of three sets. Change ends after odd games (rules 1 and 5).</li></ol>
<p class="muted" style="margin:12px 0 0;font-size:.9rem">Numbers in brackets are the FIP Rules of Padel (2026 edition). Want to test yourself? Try the <a href="{href("padel-rules-quiz.html")}">padel rules quiz</a>.</p></div></div></section>
<section><div class="wrap"><div class="sh"><h2>What are the basic rules of padel?</h2></div><div class="grid">
<div class="card"><h3>The serve</h3><p>Stand behind the service line with your feet off the lines, bounce the ball, and hit it underhand at or below waist height with one foot on the ground. It must land in the box diagonally opposite. You get two attempts per point.</p></div>
<div class="card"><h3>A serve is a fault if</h3><p>it lands outside the diagonal box, it's hit above the waist, you miss the ball, your foot touches the line, or after bouncing in the box it hits the metal mesh. Not sure? Use our <a href="{href("serve-rules.html")}">serve checker</a>, or test yourself with the <a href="{href("padel-rules-quiz.html")}">padel rules quiz</a>.</p></div>
<div class="card"><h3>Lets</h3><p>If the serve touches the net and still lands in the right box, without touching the metal fence, it is a let and you replay that serve.</p></div>
<div class="card"><h3>Receiving</h3><p>The receiver must let the serve bounce before hitting it. After that, players can volley freely.</p></div>
<div class="card"><h3>Using the walls</h3><p>On your side, the ball can bounce once and then hit the glass or fence; you can still play it. You may also hit the ball into your own glass to get it back over the net, but not into your own metal fence. Not sure about a call? Try the <a href="{href("wall-rules.html")}">wall and fence checker</a>.</p></div>
<div class="card"><h3>Lost points</h3><p>You lose the point if the ball bounces twice on your side, if your shot hits the opponents' wall or fence before their ground, if it hits your own fence, if the ball touches you or your partner, or if you touch the net or posts during the rally. All the net calls: <a href="{href("net-rules.html")}">net rules checker</a>.</p></div>
<div class="card"><h3>Scoring</h3><p>15, 30, 40, game, sets to six with a tie-break at 6-6 (first to 7, 2 clear): see <a href="{href("tie-break.html")}">who serves in a tie-break</a>. At deuce, the organiser chooses advantage, golden point or Star Point: <a href="{href("golden-point-star-point.html")}">see how each one works</a>.</p></div>
<div class="card"><h3>Court size</h3><p>The court is 20 m by 10 m, with the service lines 6.95 m from the net. See every measurement, in metres or feet, on our <a href="{href("court-dimensions.html")}">measured court diagram</a>.</p></div>
<div class="card"><h3>Where to stand</h3><p>Rules tell you what is allowed; position wins points. See where all four players stand at the serve, at the net and at the back on our <a href="{href("positioning.html")}">positioning guide</a>.</p></div>
<div class="card"><h3>Social formats</h3><p>At club nights you often play points, not sets: an Americano or Mexicano. Our <a href="{href("americano.html")}">draw maker</a> sets the partners, courts and leaderboard for you.</p></div>
<div class="card"><h3>Changing ends</h3><p>Change ends after games 1, 3, 5 and every odd game of a set. In a tie-break, change after every 6 points.</p></div>
</div></div></section>
<section style="padding-top:0" id="rule-finder"><div class="wrap"><div class="sh"><h2>Padel rule finder: every common call with its FIP rule</h2></div>
<p>Type what happened, or pick a topic. Each answer shows the rule number in the official FIP Rules of Padel, so you can settle a disagreement on court.</p>
<div class="card" id="rf"><label class="sr-only" for="rf-q">Search the rules</label><input class="search" id="rf-q" type="search" placeholder="Type: net, glass, fence, foot, line, twice..." autocomplete="off">
<div class="opts" role="group" aria-label="Rule topic"><button type="button" class="opt" data-rf="all" aria-pressed="true">All</button><button type="button" class="opt" data-rf="serve" aria-pressed="false">Serve</button><button type="button" class="opt" data-rf="walls" aria-pressed="false">Walls</button><button type="button" class="opt" data-rf="net" aria-pressed="false">Net</button><button type="button" class="opt" data-rf="body" aria-pressed="false">Body and racket</button><button type="button" class="opt" data-rf="scoring" aria-pressed="false">Scoring</button><button type="button" class="opt" data-rf="let" aria-pressed="false">Lets</button></div>
<p class="muted" id="rf-n" aria-live="polite" style="margin:10px 0 6px">37 rules shown</p>
<div class="tbl"><table class="rf-t"><thead><tr><th scope="col">What happened?</th><th scope="col">The rule</th><th scope="col">FIP rule</th></tr></thead><tbody><tr data-t="serve"><td>Where do I stand to serve?</td><td>Behind the service line, between the centre line and the side wall. Serve the first point from the right, then alternate.</td><td style="white-space:nowrap">6.1, 6.5</td></tr><tr data-t="serve"><td>How do I hit the serve?</td><td>Bounce the ball in your own box, then hit it at or below waist height with at least one foot on the ground.</td><td style="white-space:nowrap">6.2, 6.4</td></tr><tr data-t="serve"><td>Can my foot touch the line when I serve?</td><td>No. Touching the service line or the centre line is a fault.</td><td style="white-space:nowrap">6.3, 7.1a</td></tr><tr data-t="serve"><td>How many serves do I get?</td><td>Two. Two faults in a row lose the point (a double fault).</td><td style="white-space:nowrap">6, 13.1q</td></tr><tr data-t="serve"><td>My serve hit the net and landed in. What now?</td><td>A net serve: you repeat that serve. On a second serve you replay only the second serve. If it then hits the metal fence before its second bounce, it is a fault.</td><td style="white-space:nowrap">9.1, 9.2</td></tr><tr data-t="serve"><td>The serve bounced in, then hit the fence. Is it good?</td><td>No. If it touches the metal fence before its second bounce it is a fault. Hitting the glass is fine.</td><td style="white-space:nowrap">7.1e</td></tr><tr data-t="serve"><td>Does a serve on the line count?</td><td>Yes. Lines are part of the service box, so a ball on the line is good.</td><td style="white-space:nowrap">7.1c</td></tr><tr data-t="serve"><td>Can the receiver volley the serve?</td><td>No. The receiver must let it bounce. If the serve hits the receiver before it bounces, the server wins the point.</td><td style="white-space:nowrap">8.1, 8.5</td></tr><tr data-t="serve"><td>Who serves first?</td><td>The pair that wins the toss chooses to serve, receive or pick a side. Before each set the pair decides which player serves first.</td><td style="white-space:nowrap">4.1, 6.8</td></tr><tr data-t="walls"><td>The ball bounced and then hit our glass. Is it still in play?</td><td>Yes. Play it before it bounces a second time on the ground.</td><td style="white-space:nowrap">12.3</td></tr><tr data-t="walls"><td>Can I hit the ball into my own glass?</td><td>Yes, if it then goes over the net and bounces on the other side.</td><td style="white-space:nowrap">14.1b</td></tr><tr data-t="walls"><td>Can I hit the ball into my own metal fence?</td><td>No. If your shot touches the fence on your own side, you lose the point.</td><td style="white-space:nowrap">13.1l</td></tr><tr data-t="walls"><td>My shot hit their glass before their ground. In or out?</td><td>Out: you lose the point. The ball must bounce on their ground first.</td><td style="white-space:nowrap">13.1g</td></tr><tr data-t="walls"><td>The ball got stuck in the fence or on top of the wall.</td><td>If it bounced on the other side first, the pair that hit it wins the point.</td><td style="white-space:nowrap">15.1</td></tr><tr data-t="walls"><td>Can I run outside the court to play the ball?</td><td>Only on courts built for it, when the organiser allows out-of-court play. Otherwise the point ends when the ball leaves the court.</td><td style="white-space:nowrap">16, 13.1d, 13.1e</td></tr><tr data-t="net"><td>Can I touch the net during a rally?</td><td>No. You, your racket or your clothes touching the net or posts loses the point.</td><td style="white-space:nowrap">13.1a</td></tr><tr data-t="net"><td>Can I hit the ball before it crosses the net?</td><td>No. Wait until the ball has come over to your side.</td><td style="white-space:nowrap">13.1f</td></tr><tr data-t="net"><td>The ball clipped the net in a rally and dropped over.</td><td>It is in play. Only on the serve does a net touch mean a replay.</td><td style="white-space:nowrap">14.1e</td></tr><tr data-t="net"><td>The ball hit the net, then went straight onto their glass.</td><td>The pair that hit it loses the point: it must bounce on the ground first.</td><td style="white-space:nowrap">13.1h</td></tr><tr data-t="net"><td>Can I jump over the net?</td><td>No. Jumping over the net while the point is being played loses the point.</td><td style="white-space:nowrap">13.1n</td></tr><tr data-t="body"><td>The ball touched me or my partner.</td><td>You lose the point, unless it touched only your racket.</td><td style="white-space:nowrap">13.1j, 13.1k</td></tr><tr data-t="body"><td>My shot hit an opponent before it bounced.</td><td>You win the point: hitting the ball onto an opponent is a correct return.</td><td style="white-space:nowrap">14.1a, 13.1k</td></tr><tr data-t="body"><td>Can I hit the ball twice?</td><td>No. A double hit loses the point, unless it was one single swing with no real change in the ball's path.</td><td style="white-space:nowrap">13.1i, 14.1h</td></tr><tr data-t="body"><td>Can I throw my racket at the ball?</td><td>No. Hitting the ball with a thrown racket loses the point.</td><td style="white-space:nowrap">13.1m</td></tr><tr data-t="body"><td>Do I have to use the wrist cord?</td><td>In FIP rules the safety cord is compulsory, and dropping the racket or breaking the cord during a point loses it.</td><td style="white-space:nowrap">Racket rules, 13.1r</td></tr><tr data-t="scoring"><td>How do points work?</td><td>15, 30, 40, game. At 40-40 play advantage, a golden point or the Star Point, whichever the event uses.</td><td style="white-space:nowrap">1</td></tr><tr data-t="scoring"><td>How do you win a set?</td><td>First to 6 games with a 2-game lead (so 7-5 is possible). At 6-6, play a tie-break to 7 points, 2 clear.</td><td style="white-space:nowrap">1.2</td></tr><tr data-t="scoring"><td>How many sets is a match?</td><td>Best of three. Many clubs and events replace the third set with a super tie-break to 10.</td><td style="white-space:nowrap">1.3, 1c</td></tr><tr data-t="scoring"><td>When do we change ends?</td><td>After games 1, 3, 5 and every odd game of a set, and every 6 points in a tie-break.</td><td style="white-space:nowrap">5.1, 5.2</td></tr><tr data-t="scoring"><td>How long between points?</td><td>Up to 20 seconds. Up to 90 seconds at a change of ends and 2 minutes between sets.</td><td style="white-space:nowrap">2</td></tr><tr data-t="scoring"><td>We served from the wrong side. Do we replay?</td><td>No. Points already played count. Fix it as soon as someone notices.</td><td style="white-space:nowrap">6.7</td></tr><tr data-t="scoring"><td>The wrong player served. What now?</td><td>The right player takes over as soon as you notice. Points already won stand.</td><td style="white-space:nowrap">6.9</td></tr><tr data-t="scoring"><td>Can we swap who receives on which side?</td><td>Only at the start of a new set. The receiving order stays the same for the whole set and its tie-break.</td><td style="white-space:nowrap">8.2, 8.3</td></tr><tr data-t="body"><td>We both hit the ball. Is that allowed?</td><td>No. Only one partner may hit it. If both of you swing but one hits only the partner's racket, it is not a double hit.</td><td style="white-space:nowrap">13.1o</td></tr><tr data-t="scoring"><td>Can I drink or eat between points?</td><td>No. Wait for a change of ends or the break between sets.</td><td style="white-space:nowrap">2.5</td></tr><tr data-t="let"><td>Something rolled onto the court mid-point.</td><td>Call it at once: the point is replayed as a let. If you play on, you lose the right to a let.</td><td style="white-space:nowrap">10.1</td></tr><tr data-t="let"><td>The ball broke during the point.</td><td>A let: replay the point.</td><td style="white-space:nowrap">10.1</td></tr></tbody></table></div></div>
</div></section>
<section style="padding-top:0" id="rule-changes-2026"><div class="wrap"><div class="sh"><h2>What changed in the padel rules for 2026?</h2></div>
<p>The current FIP Rules of Padel apply <strong>from 1 January 2026</strong>. The way you play a rally is the same. The main news is a third way to play deuce, the Star Point, and stricter match timing.</p>
<div class="tbl"><table><thead><tr><th scope="col">Topic</th><th scope="col">Before</th><th scope="col">From 2026</th><th scope="col">Does it matter at your club?</th></tr></thead><tbody>
<tr><td>Deuce (40-40)</td><td>Advantage or golden point</td><td>Star Point added as a third option (rule 1)</td><td>Only if you choose it. It is used on Premier Padel and the CUPRA FIP Tour</td></tr>
<tr><td>Warm-up together</td><td>5 minutes</td><td>3 minutes (rule 2.2)</td><td>In tournaments, yes. Warm up off court first</td></tr>
<tr><td>Warm-up after a stop</td><td>3 minutes after a 5 to 20 minute stop; 5 after a longer one</td><td>1 minute and 3 minutes (rule 2.11)</td><td>Mostly for outdoor events with rain breaks</td></tr>
<tr><td>Food and drink</td><td>We could not confirm the old wording</td><td>Nothing between points (rule 2.5)</td><td>Drink when you change ends</td></tr>
<tr><td>Dropped racket or broken cord</td><td>Reported as already common practice</td><td>Written down: you lose the point at once (rule 13.1r)</td><td>Yes. Wear the cord</td></tr>
<tr><td>Ball colour</td><td>White or yellow</td><td>Other colours too, if they stand out from the court</td><td>Rarely</td></tr>
<tr><td>Serve height</td><td>At or below the waist</td><td>No change (rule 6.4)</td><td>Same serve as before</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:14px">
<div class="card"><h3>Did the serve change?</h3><p>The height limit did not. The 2026 text also says the ball may not cross the service line, or its imaginary extension, before you hit it (rule 6.2). Test yours with the <a href="{href("serve-rules.html")}">serve checker</a>.</p></div>
<div class="card"><h3>How does the Star Point work?</h3><p>Play advantage as normal. If the game comes back to deuce a third time, one point decides it. Compare all three in <a href="{href("golden-point-star-point.html")}">golden point vs Star Point</a>.</p></div>
<div class="card"><h3>What about 2027?</h3><p>The 2027 changes FIP announced in June 2026 are about the pro tour: ranking points, draws and who may enter. They are not new rules of play. See <a href="{href("premier-padel-2027.html")}">Premier Padel 2027</a>.</p></div>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Sources, checked 15 Dec 2026: FIP Rules of Padel (in force 1 Jan 2026) and FIP Star Point release (Dec 2025) for the current rules; Padel Magazine, El Litoral and Canal26 for what applied before. Padel Magazine (Feb 2026) also confirms that the serve height did not change.</p></div></section>
<section style="padding-top:0" id="wrong-order"><div class="wrap"><div class="sh"><h2>What if you serve from the wrong side or in the wrong order?</h2></div>
<p>It happens in almost every friendly match. The idea in the FIP rules is simple: <strong>points already played count, and you fix the mistake when you notice it</strong>. The receiving order is the one exception.</p>
<div class="tbl"><table><thead><tr><th scope="col">Mistake</th><th scope="col">Do the points count?</th><th scope="col">When do you fix it?</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>Served from the wrong side</td><td>Yes. A first-serve fault also counts</td><td>At once</td><td>6.7</td></tr>
<tr><td>Wrong player served</td><td>Yes</td><td>At once: the right player takes over</td><td>6.9</td></tr>
<tr><td>Receivers swapped sides</td><td>Yes</td><td>At the end of that game or tie-break, not before</td><td>8.4</td></tr>
<tr><td>Forgot to change ends</td><td>Yes. A first-serve fault also counts</td><td>At once</td><td>5.3</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:10px">The <a href="{href("score.html")}">score keeper</a> follows the score for you, and the <a href="{href("tie-break.html")}">tie-break page</a> shows who serves each point.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel scoring options: what happens at 40-40</h2></div>
<p>The FIP rules give three ways to play deuce and three shorter formats. The organiser picks one before the match. Full detail: <a href="{href("golden-point-star-point.html")}">golden point vs Star Point</a> and <a href="{href("tie-break.html")}">tie-break rules</a>.</p>
<div class="tbl"><table><thead><tr><th scope="col">Format</th><th scope="col">How it works</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>Advantage</td><td>Like tennis: at 40-40 you need two points in a row to win the game.</td><td>1, option 1</td></tr>
<tr><td>Star Point</td><td>Up to two advantages are played. At the third deuce, one deciding point; the receivers choose which side receives.</td><td>1, option 2</td></tr>
<tr><td>Golden point</td><td>No advantage: at 40-40 one deciding point wins the game; the receivers choose the side.</td><td>1, option 3</td></tr>
<tr><td>Tie-break</td><td>At 6-6: first to 7 points, 2 clear. One serve, then two each.</td><td>1, tie-break</td></tr>
<tr><td>Mini set</td><td>First to 4 games by 2; tie-break at 4-4.</td><td>1a</td></tr>
<tr><td>Super tie-break</td><td>At one set all, a tie-break to 10 (2 clear) replaces the third set.</td><td>1c</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:10px">Keeping track is easier on a phone: the free <a href="{href("score.html")}">padel score keeper</a> handles all three deuce options.</p></div></section>
<section style="padding-top:0" id="match-card"><div class="wrap"><div class="sh"><h2>Agree the rules before you play: match rules card</h2></div>
<p>Most arguments at club level are about things nobody agreed first. Pick your options, then send the card to the other players.</p>
<div class="card" id="mr"><div class="opts" role="group" aria-label="Start from a preset" style="margin-bottom:14px"><button type="button" class="btn ghost sm" data-mrp="club">Friendly match</button><button type="button" class="btn ghost sm" data-mrp="short">Short on time</button><button type="button" class="btn ghost sm" data-mrp="pro">Like the 2026 pro tour</button></div>
<div class="q"><h3>At 40-40</h3><div class="opts" data-mr="d" role="group" aria-label="At 40-40"><button type="button" class="opt" data-v="g" aria-pressed="true">Golden point</button><button type="button" class="opt" data-v="s" aria-pressed="false">Star Point</button><button type="button" class="opt" data-v="a" aria-pressed="false">Advantage</button></div></div><div class="q"><h3>Sets</h3><div class="opts" data-mr="s" role="group" aria-label="Sets"><button type="button" class="opt" data-v="6" aria-pressed="true">To 6 games</button><button type="button" class="opt" data-v="4" aria-pressed="false">Mini sets to 4</button></div></div><div class="q"><h3>At one set all</h3><div class="opts" data-mr="t" role="group" aria-label="At one set all"><button type="button" class="opt" data-v="10" aria-pressed="true">Super tie-break to 10</button><button type="button" class="opt" data-v="7" aria-pressed="false">Tie-break to 7</button><button type="button" class="opt" data-v="f" aria-pressed="false">Full third set</button></div></div><div class="q"><h3>Playing the ball outside the court</h3><div class="opts" data-mr="o" role="group" aria-label="Playing the ball outside the court"><button type="button" class="opt" data-v="n" aria-pressed="true">Not allowed</button><button type="button" class="opt" data-v="y" aria-pressed="false">Allowed</button></div></div><div class="q"><h3>Warm-up</h3><div class="opts" data-mr="w" role="group" aria-label="Warm-up"><button type="button" class="opt" data-v="3" aria-pressed="true">3 minutes</button><button type="button" class="opt" data-v="5" aria-pressed="false">5 minutes</button></div></div>
</div>
<aside class="result good" aria-live="polite" style="margin-top:14px;position:static"><h3>Your match rules</h3><ul id="mr-out" style="margin:8px 0 12px;padding-left:1.2em;line-height:1.6"><li>At 40-40: golden point. One point decides the game and the receivers choose the side.</li><li>Sets: first to 6 games, 2 clear, tie-break at 6-6.</li><li>At one set all: a super tie-break to 10 points, 2 clear.</li><li>Outside the court: not allowed.</li><li>Warm-up: 3 minutes.</li></ul><div class="btns"><button type="button" class="btn sm" id="mr-copy" style="background:var(--ball);color:var(--deep)">Copy the card</button><a class="btn ghost sm" id="mr-wa" style="border-color:var(--ball);color:var(--ball)" href="https://wa.me/" target="_blank" rel="noopener">Send on WhatsApp</a></div><p class="wr-src" id="mr-msg" role="status"></p></aside>
<p class="muted" style="margin-top:10px">Only allow play outside the court if the doors and the space around it are made for it: see the <a href="{href("out-of-court-play.html")}">out-of-court rules</a>. The 5-minute warm-up is a club habit; FIP says 3.</p></div></section>
<section style="padding-top:0" id="cheat-sheet"><div class="wrap"><div class="sh"><h2>Padel rules on one page: printable cheat sheet</h2></div>
<p>All the rules a beginner needs, short enough for one A4 page. Print it for the club noticeboard, save it as a PDF on your phone, or copy it into your group chat. Tick the box to add the match rules you chose above.</p>
<div class="card cs-tools"><label style="display:flex;gap:10px;align-items:center;font-weight:600;cursor:pointer"><input type="checkbox" id="cs-mr" checked style="width:20px;height:20px;accent-color:var(--turf)"> <span>Add our match rules from the card above</span></label>
<div class="btns" style="margin-top:12px"><button type="button" class="btn sm" id="cs-print">Print or save as PDF</button><button type="button" class="btn ghost sm" id="cs-copy">Copy as text</button></div><p class="muted" id="cs-msg" aria-live="polite" style="margin:8px 0 0"></p></div>
<div class="cs-sheet" id="cs-sheet">
<div class="cs-head"><h3>Padel rules on one page</h3><p>FIP Rules of Padel, 2026 edition. Rule numbers in brackets.</p></div>
<div class="cs-grid">
<div class="cs-b"><h4>1. Start</h4><ul><li>Two against two on a 20 x 10 m court with walls.</li><li>Toss a coin: the winners choose to serve, receive or pick a side (4.1).</li></ul></div>
<div class="cs-b"><h4>2. Serve</h4><ul><li>Behind the service line, feet off the lines.</li><li>Bounce the ball, hit it underhand at or below the waist (6.4).</li><li>Diagonally into the opposite box. Two tries.</li><li>First point of each game from the right.</li></ul></div>
<div class="cs-b"><h4>3. Serve faults and lets</h4><ul><li>Fault: lands outside the box, hits the metal fence after the bounce (7.1e), foot on the line, or a miss.</li><li>The line counts as in (7.1c).</li><li>Let: touches the net, then lands in the box without touching the fence. Replay that serve (9.1).</li></ul></div>
<div class="cs-b"><h4>4. Return and rally</h4><ul><li>The serve must bounce before you return it (8.1).</li><li>After that, volley or let it bounce once.</li><li>Two bounces on your side: point lost (13.1c).</li></ul></div>
<div class="cs-b"><h4>5. Walls</h4><ul><li>After it bounces on your side, the ball may hit your glass or fence and stay in play (12.3).</li><li>Your shot must bounce on their ground before it touches their wall (13.1g).</li><li>You may hit into your own glass, never your own fence (14.1b, 13.1l).</li></ul></div>
<div class="cs-b"><h4>6. You lose the point if</h4><ul><li>you or your racket touch the net or posts (13.1a);</li><li>the ball touches you or your partner, not just a racket (13.1j);</li><li>you drop the racket or break the wrist cord (13.1r);</li><li>you hit the ball before it crosses the net (13.1f).</li></ul></div>
<div class="cs-b"><h4>7. Score</h4><ul><li>15, 30, 40, game. Sets to 6 games, 2 clear.</li><li>40-40: advantage, golden point or Star Point, as agreed.</li><li>6-6: tie-break to 7, 2 clear. One serve, then two each.</li></ul></div>
<div class="cs-b"><h4>8. Ends and time</h4><ul><li>Change ends after games 1, 3, 5 and every odd game; every 6 points in a tie-break.</li><li>20 seconds between points, 90 at a change of ends, 2 minutes between sets.</li><li>Warm-up: 3 minutes.</li></ul></div>
</div>
<div class="cs-b cs-our" id="cs-our"><h4>Our match rules</h4><ul id="cs-our-l"></ul></div>
<p class="cs-foot">Free padel tools and every rule explained: padelglassbox.com/rules</p>
</div>
<p class="muted" style="margin-top:10px;font-size:.9rem">The full official text is the FIP Rules of Padel on padelfip.com. National federations such as LTA Padel use the same rules. Need the rest? The <a href="{href("wall-rules.html")}">wall rules</a>, <a href="{href("net-rules.html")}">net rules</a> and <a href="{href("serve-rules.html")}">serve rules</a> pages have every call.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel rules vs tennis rules: what is different?</h2></div>
<p>If you play tennis, most of the scoring is the same. These are the rule changes that catch tennis players out.</p>
<div class="tbl"><table><thead><tr><th scope="col"></th><th scope="col">Padel</th><th scope="col">Tennis</th></tr></thead><tbody>
<tr><td>Players</td><td>Pairs. The FIP rules do not cover singles</td><td>Singles or doubles</td></tr>
<tr><td>Court</td><td>20 x 10 m, closed by glass walls and fence</td><td>23.77 x 10.97 m (doubles), open</td></tr>
<tr><td>Serve</td><td>Underhand, after a bounce, at or below the waist</td><td>Usually overhead, no bounce</td></tr>
<tr><td>Return of serve</td><td>Must bounce first; the ball may come off the glass</td><td>Must bounce first</td></tr>
<tr><td>Walls</td><td>In play after the ball bounces on the ground</td><td>No walls</td></tr>
<tr><td>Net height</td><td>88 cm in the middle, 92 cm at the ends</td><td>91.4 cm in the middle, 107 cm at the posts</td></tr>
<tr><td>Ball</td><td>Slightly smaller and less pressurised</td><td>Standard tennis ball</td></tr>
<tr><td>Racket</td><td>Solid with holes, no strings, wrist cord compulsory</td><td>Strung</td></tr>
<tr><td>Deuce</td><td>Advantage, golden point or Star Point</td><td>Advantage (some events play no-ad)</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:10px">Coming from tennis? See <a href="{href("padel-racket-for-tennis-players.html")}">which padel racket suits tennis players</a> and how the courts compare in <a href="{href("padel-vs-tennis-vs-pickleball.html")}">padel vs tennis vs pickleball</a>.</p></div></section>
<section style="padding-top:0" id="time-rules"><div class="wrap"><div class="sh"><h2>How long do you have between points in padel? The time rules</h2></div>
<p>Padel is meant to be continuous. Under the FIP rules you get <strong>20 seconds between points</strong>, <strong>90 seconds when you change ends</strong> and <strong>2 minutes between sets</strong>. Use the rest timer below at a tournament, or to keep a friendly match moving. How long a whole match takes: try the <a href="{href("padel-match-length.html")}">match length calculator</a>.</p>
<div class="tbl" style="margin-top:14px"><table><thead><tr><th>Moment</th><th>Time allowed (FIP)</th></tr></thead><tbody>
<tr><td>Between points</td><td>Up to 20 seconds, from the end of the point to the next serve</td></tr>
<tr><td>Change of ends (after games 1, 3, 5...)</td><td>Up to 90 seconds; no rest after game 1 of a set</td></tr>
<tr><td>Change of ends in a tie-break (every 6 points)</td><td>20 seconds to change, no rest</td></tr>
<tr><td>Between sets</td><td>Up to 120 seconds</td></tr>
<tr><td>Warm-up with opponents</td><td>3 minutes in the 2026 FIP rules (it was 5)</td></tr>
<tr><td>Medical time-out</td><td>3 minutes of treatment for an injury; cramp is only treated at changes of ends or set breaks</td></tr>
<tr><td>Late for the match</td><td>Not on court 10 minutes after the start time: you can lose by walkover</td></tr>
</tbody></table></div>
<div class="card" id="rt" style="margin-top:14px"><h3>Rest timer</h3><p class="muted" style="margin:4px 0 10px">Tap the break you are taking. It beeps at 5 seconds left and at zero.</p>
<div class="opts" role="group" aria-label="Break length"><button type="button" class="opt" data-v="20" aria-pressed="false">Point 20 s</button><button type="button" class="opt" data-v="90" aria-pressed="false">Ends 90 s</button><button type="button" class="opt" data-v="120" aria-pressed="false">Set 2 min</button><button type="button" class="opt" data-v="180" aria-pressed="false">Medical 3 min</button></div>
<p style="font-family:Unbounded,sans-serif;font-size:2.6rem;font-weight:800;margin:12px 0 4px" id="rt-clock" aria-live="polite">0:20</p><p class="muted" id="rt-msg" style="margin:0">Pick a break to start.</p>
<div class="btns" style="margin-top:10px"><button class="btn ghost sm" type="button" id="rt-stop">Stop</button></div></div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Sources, checked 28 Nov 2026: FIP "Duties and procedures for officials" (rev. 23 Jan 2026: 20 s, 90 s, 120 s, 3-minute courtesy rally, medical rules) and the FIP / IPF Padel Game Regulations as published by the LTA (20 s, 90 s, 120 s, 3-minute treatment, 10-minute walkover). Repeated delays bring a warning and then penalties from the umpire. Club and social matches often relax these times; agree before you start.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which rule are you checking?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Question</th><th scope="col">Short answer</th><th scope="col">Check it</th></tr></thead><tbody>
<tr><td>Was my serve legal?</td><td>Underhand, at or below the waist, after one bounce, into the diagonal box</td><td><a href="{href("serve-rules.html")}">Serve checker</a></td></tr>
<tr><td>Was that ball in after the wall?</td><td>In if it bounced on the ground first; you can use your own glass but not your own fence</td><td><a href="{href("wall-rules.html")}">Wall checker</a></td></tr>
<tr><td>Can I touch the net?</td><td>No, not you, your clothes or your racket, while the ball is in play</td><td><a href="{href("net-rules.html")}">Net checker</a></td></tr>
<tr><td>What happens at 40-40?</td><td>Advantage, golden point or Star Point, as agreed</td><td><a href="{href("golden-point-star-point.html")}">Deuce formats</a></td></tr>
<tr><td>Who serves in a tie-break?</td><td>One point, then two each; change ends every 6 points</td><td><a href="{href("tie-break.html")}">Tie-break tracker</a></td></tr>
<tr><td>Can I run out of the court to play the ball?</td><td>Only on courts built for it, and before the ball bounces twice</td><td><a href="{href("out-of-court-play.html")}">Out-of-court checker</a></td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Keep score</h3><p>Put a phone by the net with the free <a href="{href("score.html")}">score keeper</a>.</p></div>
<div class="card"><h3>New to padel?</h3><p>What to bring and what to know: the <a href="{href("beginners.html")}">first match checklist</a>.</p></div>
<div class="card"><h3>Learn the words</h3><p>Bandeja, cristal, malla and more in the <a href="{href("glossary.html")}">padel glossary</a>.</p></div>
<div class="card"><h3>Where the rules came from</h3><p>The 20 x 10 m court dates back to the first court in 1969: see the <a href="{href("history-of-padel.html")}">history of padel</a>.</p></div>
</div></div></section>'''
rules_faq = [
    ("What are the basic rules of padel?", "Play two against two. Serve underhand after a bounce, at or below the waist, diagonally into the opposite box. The ball may bounce once on your side and may then come off the glass. Your shot must bounce on the other side before it touches their wall. Do not touch the net. Score 15, 30, 40, game, with sets to six."),
    ("Is padel scored the same as tennis?", "Almost. Points go 15, 30, 40, game, and sets are first to 6 games by 2 with a tie-break at 6-6. The main difference is deuce: many padel events use a golden point or the Star Point instead of playing advantage."),
    ("Do lines count as in in padel?", "Yes. On the serve, a ball that lands on the line of the correct box is good (FIP rule 7.1c). In a rally the lines do not matter, because the ball is in as long as it bounces on the ground inside the court."),
    ("Can you volley in padel?", "Yes, at any time in a rally. The only ball you may not volley is the serve: the receiver must let it bounce first."),
    ("Do you have to wear the wrist cord on a padel racket?", "In FIP rules the safety cord is compulsory. If you drop the racket or break the cord during a point, your pair loses that point. Most clubs also ask you to wear it."),
    ("Can you serve overarm in padel?", "No. The padel serve is always underhand: you bounce the ball and hit it at or below waist height."),
    ("Can the ball hit the wall in padel?", "Yes, after it bounces on the ground on your side. If your shot hits the opponents' wall before bouncing on their ground, you lose the point."),
    ("What happens if the ball hits a player?", "If the ball touches you or your partner (anything except your racket), your pair loses the point (FIP rule 13.1). So if your shot hits an opponent before it bounces, you win the point."),
    ("How high is a padel net?", "88 cm in the middle and 92 cm at the posts."),
    ("Where must the server stand?", "Behind the service line, which is 6.95 m from the net, between the centre line and the side wall, serving diagonally into the opposite service box."),
    ("What is a let in padel?", "A serve that touches the net and then lands in the correct box without touching the metal fence. The serve is replayed. A let on the second serve replays only the second serve."),
    ("Can you play the ball off your own fence in padel?", "No. You may hit the ball into your own glass to send it back over the net, but if your shot hits the metal fence on your side you lose the point."),
    ("What happens at 6-6 in padel?", "A tie-break: first to 7 points with a 2-point lead. One player serves the first point, then each player serves two points in turn, and you change ends every 6 points. The set ends 7-6."),
    ("When do you change ends in padel?", "After the 1st, 3rd and every odd game of a set, and after every 6 points in a tie-break."),
    ("Is a net cord in play during a padel rally?", "Yes. In a rally a ball that touches the net and lands on the other side is in play. Only on the serve does a net touch mean a let."),
    ("How long do you have between points in padel?", "Up to 20 seconds under FIP rules, 90 seconds when you change ends and 2 minutes between sets. There is no rest at the change after the first game of a set."),
    ("How long is a medical time-out in padel?", "3 minutes of treatment for an injury. Cramp cannot get a medical time-out; it can only be treated at changes of ends or between sets."),
    ("How long is the warm-up before a padel match?", "The 2026 FIP rules set 3 minutes with your opponents (it was 5 before). At clubs, agree it before you start; 5 minutes is common."),
    ("What are the new padel rules for 2026?", "The FIP rules in force from 1 January 2026 add the Star Point as a third way to play deuce, cut the warm-up from 5 to 3 minutes, ban food and drink between points, and state that dropping your racket or breaking the cord loses the point. The serve height did not change."),
    ("Can you play padel singles, one against one?", "You can for fun or practice, but the FIP rules only describe padel for two pairs, so there are no official singles rules. Some clubs have narrower singles courts, usually 20 x 6 m. On a full court, agree first which area is in."),
    ("What happens if you serve from the wrong side in padel?", "The points already played count. Correct the side as soon as someone notices (FIP rule 6.7). The same goes if the wrong player served: the right player takes over and the score stays (rule 6.9)."),
    ("Is there a printable padel rules sheet?", "Yes. The cheat sheet on this page puts the rules a beginner needs on one A4 page, with FIP rule numbers. Tap Print or save as PDF, and add the deuce, set and warm-up options you agreed. The full official text is the FIP Rules of Padel, a much longer document on padelfip.com."),
    ("Which padel rules do beginners get wrong most often?", "Four come up all the time: serving above the waist, volleying the serve instead of letting it bounce, hitting the ball into your own metal fence (only your own glass is allowed), and hitting a shot that touches the opponents' wall before it bounces on their ground. All four lose the point or the serve."),
    ("What should you agree before a friendly padel match?", "Five things: how to play 40-40 (advantage, golden point or Star Point), normal sets or mini sets, what happens at one set all (a third set or a super tie-break), whether play outside the court is allowed, and how long the warm-up is. The match rules card on this page lets you pick each one and share it."),
    ("Can you change sides with your partner during a padel set?", "Not for receiving. Each player receives on the same side for the whole set, and you can only change that at the start of a new set (FIP rules 8.2 and 8.3). Once the receiver has hit the return, you can both move anywhere on your side."),
]
page("rules.html", "Padel Rules: How to Play Padel, Explained Simply (2026)",
     "Padel rules explained simply: how to play in 8 steps, serve, walls, net and scoring, what changed in 2026, and a rule finder with FIP rule numbers.", rules, rules_faq, "Rules")

# ---------------- SHOTS ----------------
PATHS = {
    "flat": "M20 70 C80 60 140 58 210 64", "high": "M20 90 C70 -10 160 -10 220 80", "wall-back": "M215 90 L232 72 C180 20 120 30 30 70",
    "slice": "M30 20 C90 30 150 60 215 88", "dip": "M20 80 C80 40 130 50 210 92", "spin": "M30 18 C100 30 160 70 215 70",
    "kick": "M30 20 C100 40 170 90 200 60 L225 40", "wall-attack": "M215 90 L232 60 C190 25 120 40 30 30", "down": "M30 15 C100 40 160 80 210 96", "drop": "M20 70 C70 40 100 50 120 95",
}
LV = {"Beginner": "b", "Intermediate": "i", "Advanced": "a"}
shot_cards = ""
for s in D["shots"]:
    pth = PATHS[s["path"]]
    shot_cards += f'''<article class="card shot" data-level="{s["level"]}"><svg viewBox="0 0 240 110" aria-hidden="true"><rect width="240" height="110" fill="#1d55e6"/><path d="M120 60v50" stroke="#f4f6f1" stroke-width="5"/><path d="M0 100h240" stroke="#fff" stroke-width="2"/><rect x="232" y="20" width="8" height="90" fill="#8fd3ff"/><rect x="0" y="20" width="8" height="90" fill="#8fd3ff"/><path class="path" d="{pth}"/><circle class="sball" r="6"><animateMotion dur="2.4s" repeatCount="indefinite" path="{pth}"/></circle></svg>
<span class="pill {LV[s["level"]]}" style="margin-top:12px">{s["level"]} · {s["where"]}</span><h3>{e(s["name"])}</h3><p>{e(s["text"])}</p><div class="tip"><strong>Tip:</strong> {e(s["tip"])}</div></article>'''
# 7 Dec 2026 striking distance (/shots, 'padel shots' pos ~36-56): shot picker, shot names table, 5 new FAQs.
# Sources (read 7 Dec 2026): Padel Browser 'The Complete Guide to Padel Shots' (23 Jun 2026); Tennis Warehouse 'Padel Terminology';
# Racquet 'Padel Shots: a Lexicon' (27 Apr 2026, chiquita); FIP Rules of Padel 2026 via our rules pages (x3/x4, walls).
def _spq(name, title, opts, on):
    b = "".join(f'<button type="button" class="opt" data-v="{val}" aria-pressed="{"true" if val == on else "false"}">{e(lab)}</button>' for val, lab in opts)
    return f'<div class="q"><h3>{e(title)}</h3><div class="opts" data-spk="{name}" role="group" aria-label="{e(title)}">{b}</div></div>'
_SPK_ROWS = [
    ("Serve", "Saque", "Underhand, after a bounce, below the waist, into the diagonal box", "Back", "Beginner", "how-to-serve-padel.html"),
    ("Return of serve", "Resto", "The first shot after the serve: usually low to the feet or a lob", "Back", "Beginner", "padel-return-of-serve.html"),
    ("Forehand and backhand", "Derecha / revés", "Ground shots after the bounce, often after the ball comes off the glass", "Back", "Beginner", "padel-forehand.html"),
    ("Volley", "Volea", "Hit before the bounce near the net: a short punch, no big swing", "Net", "Beginner", "padel-volley.html"),
    ("Lob", "Globo", "High, deep ball over the net players to take the net back", "Back", "Beginner", "padel-lob.html"),
    ("Chiquita", "Chiquita", "Soft, low ball that dips at the net players' feet so they must volley up", "Back", "Intermediate", "padel-chiquita.html"),
    ("Bandeja", "Bandeja ('tray')", "Sliced overhead against a lob that keeps your team at the net", "Net", "Intermediate", "bandeja-vs-vibora.html"),
    ("Drop shot", "Dejada", "Soft backspin ball that dies just over the net", "Net", "Intermediate", "padel-volley.html"),
    ("Contrapared", "Contrapared", "You hit into your own back or side glass so the ball goes over the net", "Back", "Intermediate", "padel-back-glass.html"),
    ("Víbora", "Víbora ('viper')", "Faster overhead with sidespin that skids low off the side glass", "Net", "Advanced", "bandeja-vs-vibora.html"),
    ("Gancho", "Gancho ('hook')", "Overhead on a lob that has gone a little behind you, hooked across to keep it deep (name used by some coaches)", "Net", "Advanced", "bandeja-vs-vibora.html"),
    ("Bajada", "Bajada ('coming down')", "Attacking overhead after a high ball comes off the back glass", "Back", "Advanced", "padel-back-glass.html"),
    ("Smash", "Remate", "Full-power overhead to end the point", "Net", "Advanced", "padel-smash.html"),
    ("x3 and x4 smash", "Por tres / por cuatro", "A smash that bounces out over the side fence (x3) or back over the back wall (x4)", "Net", "Advanced", "padel-smash.html"),
    ("Rulo", "Rulo", "Topspin smash aimed across at the side fence for an awkward bounce", "Net", "Advanced", "padel-smash.html"),
]
# 21 Dec 2026: shot use counts from Ramon-Llin et al. 2020 (IJERPH 17(21):7838), table 2: right-side player, left-side player
_USE = [("vol", "Volley", 1078, 1111, "padel-volley.html"), ("grd", "Forehand or backhand, no glass", 634, 674, "padel-forehand.html"), ("bk", "Shot after the back glass", 524, 544, "padel-back-glass.html"),
    ("srv", "Serve", 480, 536, "how-to-serve-padel.html"), ("sd", "Shot after the side glass or two walls", 359, 505, "wall-rules.html"), ("lob", "Lob (globo)", 380, 389, "padel-lob.html"),
    ("ban", "Bandeja", 266, 357, "bandeja-vs-vibora.html"), ("sm", "Smash", 148, 282, "padel-smash.html"), ("bo", "Contrapared (into your own wall)", 65, 109, "padel-back-glass.html")]
_uR, _uL = sum(x[2] for x in _USE), sum(x[3] for x in _USE)
assert (_uR, _uL) == (3934, 4507)
_use_tbl = "".join(f'<tr><th scope="row"><a href="{href(f)}">{e(n)}</a></th><td><b>{100*(a+b)/(_uR+_uL):.1f}%</b><span aria-hidden="true" style="display:block;height:7px;margin-top:5px;border-radius:9px;background:#1d55e6;width:{100*(a+b)/(_uR+_uL)/26*100:.0f}%"></span></td><td>{100*a/_uR:.1f}%</td><td>{100*b/_uL:.1f}%</td></tr>' for _k, n, a, b, f in _USE)
_use_q = "".join(f'<div class="q msh-row" data-k="{k}" data-w="{100*(a+b)/(_uR+_uL):.1f}" data-n="{e(n)}" data-u="{href(f)}" style="margin-bottom:14px"><h3 style="font-size:1rem;margin-bottom:6px">{e(n)}</h3><div class="opts" role="group" aria-label="{e(n)}" style="gap:6px">' + "".join(f'<button class="opt" type="button" data-v="{v}" aria-pressed="{"true" if v == 1 else "false"}" style="padding:8px 10px;font-size:.92rem">{t}</button>' for v, t in ((0, "Not yet"), (1, "Sometimes"), (2, "Reliable"))) + '</div></div>' for k, n, a, b, f in _USE)
_spk_tbl = "".join(f'<tr><th scope="row"><a href="{href(f)}">{e(n)}</a></th><td>{e(sp)}</td><td>{e(w)}</td><td>{wh}</td><td>{lv}</td></tr>' for n, sp, w, wh, lv, f in _SPK_ROWS)
# 27 Dec 2026 striking distance: /shots 4th pass - padel shots by level (sources: The Padel School Rating Guide, Bounce "Padel levels" 21 Jul 2026, MATCHi levels, Playtomic levels, Padel Browser 14 Nov 2026)
SHOT_LV_STAGES = [
    (1, "Starting out", "about 1 to 2", "Serves go in, slow rallies, first balls off the back glass, simple volleys."),
    (2, "Developing", "about 2.5 to 3.5", "Aimed serves, volleys with direction, lobs that let you move up, a slow bandeja."),
    (3, "Intermediate", "about 4", "Bandeja with control, the right ball to lob, side glass, putting away easy lobs."),
    (4, "Advanced club", "about 4.5 to 5.5", "Víbora, bandeja under pressure, double walls, bajada, changing pace at the net."),
]
SHOT_LV = [
    ("s1", 1, "Serve underhand into the right box most of the time", "how-to-serve-padel.html", "the padel serve"),
    ("s2", 1, "Rally slowly with forehand and backhand, without the walls", "padel-forehand.html", "the padel forehand"),
    ("s3", 1, "Let a slow ball come off the back glass, then play it back", "padel-back-glass.html", "playing off the back glass"),
    ("s4", 1, "Block a simple volley back over the net", "padel-volley.html", "the padel volley"),
    ("d1", 2, "Aim your serve, for example at the glass or the body", "how-to-serve-padel.html", "where to aim the serve"),
    ("d2", 2, "Volley at a comfortable height and choose where it goes", "padel-volley.html", "volley types and drills"),
    ("d3", 2, "Lob deep enough that you and your partner can move up", "padel-lob.html", "how high and deep to lob"),
    ("d4", 2, "Play most slow back-glass balls back without a mistake", "padel-back-glass.html", "the back glass guide"),
    ("d5", 2, "Hit a slow bandeja back into court (direction can wait)", "bandeja-vs-vibora.html", "how to hit a bandeja"),
    ("i1", 3, "Hit the bandeja with control and pick its direction", "bandeja-vs-vibora.html", "bandeja vs víbora"),
    ("i2", 3, "Use the lob to reset the point, on the right ball", "padel-lob.html", "lob types and when to lob"),
    ("i3", 3, "Return serve with a plan: low, to the feet, or a lob", "padel-return-of-serve.html", "the return of serve"),
    ("i4", 3, "Play balls off the side glass at medium pace", "padel-back-glass.html", "side glass and double walls"),
    ("i5", 3, "Put away a short, easy lob with a smash", "padel-smash.html", "the padel smash"),
    ("i6", 3, "Drop a chiquita at the net players' feet", "padel-chiquita.html", "the chiquita"),
    ("a1", 4, "Hit a víbora that stays low after the bounce", "bandeja-vs-vibora.html", "how to hit a víbora"),
    ("a2", 4, "Keep the bandeja deep when you are under pressure", "bandeja-vs-vibora.html", "overheads under pressure"),
    ("a3", 4, "Defend balls off two walls (back and side) at medium pace", "padel-back-glass.html", "double walls"),
    ("a4", 4, "Attack a high ball off the back glass with a bajada, both sides", "padel-back-glass.html", "the bajada"),
    ("a5", 4, "Change pace and direction on the volley to open the court", "padel-volley.html", "attacking volleys"),
]
_slv_rows = "".join(
    f'<tr><th scope="row">{n}. {e(nm)}</th><td style="white-space:nowrap">{e(lv)}</td><td>{"; ".join(e(x[2]) for x in SHOT_LV if x[1] == n)}</td></tr>'
    for n, nm, lv, _d in SHOT_LV_STAGES)
_slv_boxes = "".join(
    f'<div class="q"><h3>{n}. {e(nm)} <span class="muted" style="font-weight:400">({e(lv)})</span></h3><ul class="check pick">'
    + "".join(f'<li><label><input type="checkbox" data-slv="{k}"><span>{e(t)}</span></label></li>' for k, st, t, _f, _a in SHOT_LV if st == n)
    + "</ul></div>"
    for n, nm, lv, _d in SHOT_LV_STAGES)
SHOT_LV_SEC = f'''<section style="padding-top:0" id="shot-levels"><div class="wrap"><div class="sh"><h2>Padel shots by level: which shots should you have?</h2><p class="muted">Quick answer: a beginner needs the serve, slow rallies, simple volleys and the first balls off the back glass. The bandeja usually arrives around level 3.5 to 4 on the common 1 to 7 club scales, and the víbora and double-wall defence around 4.5 to 5. Tick what you can do in a real match and see where your shots sit.</p></div>
<div class="quiz" id="slv" data-g=\'{e(json.dumps({k: [st, t, f, a] for k, st, t, f, a in SHOT_LV}, ensure_ascii=False))}\' data-s=\'{e(json.dumps([[n, nm, lv] for n, nm, lv, _d in SHOT_LV_STAGES], ensure_ascii=False))}\'>
<div class="card"><h3 style="font-size:1.2rem;margin-bottom:4px">Which shots can you play in a match?</h3><p class="muted" style="margin-top:0">Only tick a shot if it works most of the time in a real game, not just in a drill. Your ticks stay on this device.</p>
{_slv_boxes}<button type="button" class="btn sm ghost" id="slv-reset">Clear my ticks</button></div>
<aside class="result" id="slv-out" aria-live="polite"><span class="pill b" id="slv-pill">Your shots</span><h2 id="slv-h" style="margin-top:10px">Tick the shots you can play</h2><p id="slv-p">Start with the first group.</p><div id="slv-next"></div><p id="slv-t" class="wr-src">A rough guide from published level guides, not an official rating.</p></aside></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption class="muted" style="text-align:left;padding:10px 0">Padel shots at each stage (rough level on 1 to 7 club scales)</caption><thead><tr><th scope="col">Stage</th><th scope="col">Rough level</th><th scope="col">Shots you can play in a match</th></tr></thead><tbody>{_slv_rows}</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Scales do not match</h3><p>Playtomic, MATCHi, Bounce and coaching schools each use their own scale (0 to 7, 1 to 7 or 1 to 10), so "level 4" does not mean the same thing everywhere. Use the stage, not the number. For a number on one scale, try the <a href="{href("level-calculator.html")}">padel level calculator</a>.</p></div>
<div class="card"><h3>Gaps matter more than new shots</h3><p>If you have a víbora but lose easy balls off the back glass, fix the glass first. Lower-stage shots come up far more often: the volley alone is about a quarter of all shots (see <a href="#shot-use">most used shots</a>).</p></div>
<div class="card"><h3>Guides disagree on some shots</h3><p>The chiquita is one example: one guide lists it for upper beginners, another only with advanced tactics. We put it in the intermediate stage. If your coach teaches it earlier, follow your coach.</p></div>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Sources, read 27 Dec 2026: The Padel School "Padel Rating Guide" (1.0 to 7.0: slow bandeja without direction at 3.5; bandeja with control and direction, lob often on the wrong ball and side-glass returns still inconsistent at 4.0; víbora that cannot yet stop the high bounce and double-glass defence at 4.5 to 5.0); Bounce "Padel levels" (21 Jul 2026, 1 to 7: legal serve and short rallies at 1 to 2; aimed serves, controlled lobs and volleys at 3; bandeja, purposeful returns and lobs to reset at 4; bandeja under pressure, víbora and volley change at 5); MATCHi skill levels (1 to 10: overheads still a struggle at 3 to 5, comfortable off the glass at 6); Playtomic "Padel levels" (lobs, chiquitas and bandejas listed with advanced tactics); Padel Browser "Padel levels explained" (14 Nov 2026: a reliable bajada on both sides at 5.0 to 6.0). The stages, the wording and the tick rule are our own summary.</p></div></section>
'''
shots = f'''<header class="hero"><div class="wrap"><h1>Padel shots: every type and name, explained.</h1>
<p class="lead">What each padel shot is for, when to play it, and one tip to get it right. Each card shows the ball's path, with the net in the middle and the glass at the ends. Not sure which shot to hit? Use the shot picker below.</p>
{quick("Padel has about 15 shot types. The basics are the serve, return, forehand, backhand, volley and lob (globo); the overheads are the bandeja, víbora, smash (remate, x3, x4) and rulo; the touch and wall shots are the chiquita, drop shot (dejada), contrapared and bajada. Learn the volley and lob first; the bandeja usually comes around level 3.5 to 4 and the víbora around 4.5 to 5. In a study of 8,441 shots from nine national-level matches, the volley was the most used shot (26%), while the smash was only 5%.", "2026-12-27")}
<div class="btns"><a class="btn lime" href="#shot-picker">Which shot should I play?</a><a class="btn ghost" href="#shot-names">All padel shot names</a><a class="btn ghost" href="#shot-quiz">Name-the-shot quiz</a></div>
<p class="muted" style="margin-top:10px;color:#c9d6f5">Jump to: <a href="#shot-picker">shot picker</a> · <a href="#shot-names">shot names</a> · <a href="#shot-spin">spin and timing</a> · <a href="#shot-use">most used shots</a> · <a href="#shot-levels">shots by level</a> · <a href="#shot-win">which overhead wins</a> · <a href="#shot-rules">shot rules</a> · <a href="#shot-quiz">quiz</a></p></div></header>
<section style="padding-top:10px"><div class="wrap">
<div class="filters seg" id="shot-filter" role="group" aria-label="Filter shots by level" style="background:#fff;border:1px solid var(--line)"><button type="button" data-v="all" aria-pressed="true" style="color:var(--ink)">All</button><button type="button" data-v="Beginner" aria-pressed="false" style="color:var(--ink)">Beginner</button><button type="button" data-v="Intermediate" aria-pressed="false" style="color:var(--ink)">Intermediate</button><button type="button" data-v="Advanced" aria-pressed="false" style="color:var(--ink)">Advanced</button></div>
<div class="grid">{shot_cards}</div></div></section>
<section id="shot-picker" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which padel shot should I play? Shot picker</h2><p class="muted">Tell it where you are, what the ball is doing and where the other pair stands. It picks the shot, where to aim and a safer backup.</p></div>
<div class="quiz" id="spk"><div>
{_spq("pos", "1. Where are you?", [("net", "At the net"), ("back", "At the back")], "net")}
{_spq("ball", "2. What is the ball doing?", [("lobshort", "Lob, short or mid-court"), ("lobdeep", "Lob, deep over my head"), ("low", "Low ball at my feet"), ("mid", "Waist-high ball before the bounce"), ("glasshigh", "Bounced high off the back glass"), ("glasslow", "Coming off the back glass low"), ("past", "Got past me, near the glass")], "lobshort")}
{_spq("opp", "3. Where are the opponents?", [("net", "Both at the net"), ("back", "Both at the back"), ("split", "One up, one back")], "back")}
</div>
<aside class="result" id="spk-out" aria-live="polite"><h2>Your shot</h2><p>Pick the situation.</p></aside>
</div>
<p class="muted" style="margin-top:12px">General coaching advice in our own words for club players. Your answers stay on this device.</p>
</div></section>
{AD.format("shots-mid")}
<section id="shot-names" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel shot names: the full list</h2><p class="muted">Padel comes from Spanish-speaking countries, so many shots keep their Spanish names. Tap a name for the step-by-step guide.</p></div>
<div class="tbl"><table><thead><tr><th scope="col">Shot</th><th scope="col">Spanish name (meaning)</th><th scope="col">What it is</th><th scope="col">Where</th><th scope="col">Level</th></tr></thead><tbody>{_spk_tbl}</tbody></table></div>
<p class="muted" style="margin-top:12px">x3 and x4 winners depend on the court: they need room around the court, and the ball may be chased outside only where the rules and the court allow it (see <a href="{href("out-of-court-play.html")}">out-of-court play</a>). Coaches don't all use the same names: some call any ball played after the back glass a bajada, and gancho is not used everywhere. Meanings of more words: <a href="{href("glossary.html")}">padel glossary</a>.</p></div></section>
<section id="shot-spin" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel shots by spin, timing and job</h2><p class="muted">Two questions decide most padel shots: do you hit the ball before or after it bounces, and do you want to attack, keep the net or defend? Spin is listed only where coaching guides agree.</p></div>
<div class="tbl"><table><thead><tr><th scope="col">Shot</th><th scope="col">When you hit it</th><th scope="col">Usual spin</th><th scope="col">Main job</th></tr></thead><tbody>
<tr><th scope="row">Volley</th><td>Before the bounce, near the net</td><td>Little or none: a short block</td><td>Keep the net, finish easy balls</td></tr>
<tr><th scope="row">Bandeja</th><td>Before the bounce, overhead, against a lob</td><td>Slice (backspin)</td><td>Keep the net; ball stays low off their back glass</td></tr>
<tr><th scope="row">Víbora</th><td>Before the bounce, overhead</td><td>Sidespin and slice</td><td>Attack: ball skids low off the side glass</td></tr>
<tr><th scope="row">Smash</th><td>Before the bounce, overhead, on a short lob</td><td>Flat for power, or spin for a tricky rebound</td><td>Finish the point (x3, x4)</td></tr>
<tr><th scope="row">Rulo</th><td>Before the bounce, overhead</td><td>Topspin</td><td>Attack: awkward bounce off the side fence</td></tr>
<tr><th scope="row">Lob (globo)</th><td>After the bounce, often after your glass</td><td>Varies</td><td>Defend, or win back the net</td></tr>
<tr><th scope="row">Chiquita</th><td>After the bounce, from the back</td><td>A soft push with a little slice</td><td>Make the net players volley up, then move in</td></tr>
<tr><th scope="row">Drop shot (dejada)</th><td>Usually before the bounce, at the net</td><td>Slice (backspin)</td><td>Attack when both opponents are far back</td></tr>
<tr><th scope="row">Forehand and backhand</th><td>After the bounce, often after the glass</td><td>Flat on low balls, light topspin on higher ones, slice to keep it low</td><td>Steady, well-placed ball</td></tr>
<tr><th scope="row">Contrapared</th><td>After the ball has got past you</td><td>Varies</td><td>Escape: you hit into your own glass</td></tr>
<tr><th scope="row">Bajada</th><td>After a high ball comes off your back glass</td><td>Varies</td><td>Turn defence into attack</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Our summary of the HEAD, Babolat and bet365 News padel shot guides (read 13 Dec 2026) and the guides on this site. "Varies" means coaches use more than one spin for it.</p></div></section>
<section id="shot-use" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which padel shots are used most in a match?</h2><p class="muted">The volley, by a long way. Researchers counted every shot in nine men's matches at Spanish national level: 8,441 shots in 1,055 points, or about eight shots per point.</p></div>
<div class="tbl"><table><thead><tr><th scope="col">Shot</th><th scope="col" style="min-width:110px">Share of all shots</th><th scope="col">Right-side player</th><th scope="col">Left-side player</th></tr></thead><tbody>{_use_tbl}</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Almost 1 shot in 4 comes off the glass</h3><p>Add the back glass, side glass and two-wall shots together and you get about 23%. If you avoid the glass, you are missing a big part of the game. Start with the <a href="{href("padel-back-glass.html")}">back glass guide</a>.</p></div>
<div class="card"><h3>The left side hits more smashes</h3><p>The left-side player hit 6.3% smashes against 3.8% on the right, and more shots overall (53% of the total). Choosing a side? See <a href="{href("which-side-padel.html")}">which side to play</a>.</p></div>
<div class="card"><h3>Winners play more overheads</h3><p>Winning pairs used the bandeja (8.7% against 6.0%) and the smash (5.8% against 4.4%) more than losing pairs. They also hit more of their shots from the net area.</p></div>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Source: Ramón-Llin et al., <i>International Journal of Environmental Research and Public Health</i>, 2020, 17(21), 7838 (<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7662292/" rel="noopener">read the study</a>). We added the groups and worked out the overall shares from its tables. The study does not count the return, chiquita, víbora or drop shot separately. These were strong male players, so club matches will differ.</p>
</div></section>
<section id="shot-check" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which padel shot should I practise next?</h2><p class="muted">Rate each shot honestly. The check compares your answers with how often each shot is used in the study above, and shows where practice should help most.</p></div>
<div class="gen" id="msh"><div class="gen-main"><div class="card">{_use_q}</div></div>
<aside class="gen-side"><div class="result" aria-live="polite"><h2 id="msh-t">Your shot check</h2><p id="msh-a">Rate the nine shots to see your result.</p><div id="msh-l"></div><p id="msh-x" class="wr-src"></p><div class="btns"><button type="button" class="btn lime" id="msh-c">Copy my result</button></div></div></aside></div>
<p class="muted" style="margin-top:12px;font-size:.9rem">How it works: "Reliable" counts in full, "Sometimes" counts half and "Not yet" counts zero, each multiplied by that shot's share of the match. It is our own simple guide, not a level rating. For that, use the <a href="{href("level-calculator.html")}">padel level calculator</a>. Your answers stay on this device.</p>
</div></section>
<section id="shot-win" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which overhead wins the most points: smash or bandeja?</h2><p class="muted">The flat smash wins far more points per hit, but the bandeja is hit far more often because its job is to keep the net. These numbers come from 1,015 overheads in eight professional finals in 2019.</p></div>
<div class="tbl"><table><thead><tr><th scope="col">Overhead</th><th scope="col">Share (men / women)</th><th scope="col">Wins at once</th><th scope="col">Loses the point</th><th scope="col">Rally goes on</th></tr></thead><tbody>
<tr><th scope="row"><a href="{href("bandeja-vs-vibora.html")}">Bandeja</a></th><td style="white-space:nowrap">56% / 69%</td><td style="white-space:nowrap">7% / 7%</td><td style="white-space:nowrap">3% / 6%</td><td style="white-space:nowrap">90% / 87%</td></tr>
<tr><th scope="row"><a href="{href("padel-smash.html")}">Flat smash</a></th><td style="white-space:nowrap">27% / 17%</td><td style="white-space:nowrap">52% / 33%</td><td style="white-space:nowrap">4% / 4%</td><td style="white-space:nowrap">44% / 63%</td></tr>
<tr><th scope="row">Topspin smash</th><td style="white-space:nowrap">10% / 5%</td><td style="white-space:nowrap">41% / 29%</td><td style="white-space:nowrap">2% / 8%</td><td style="white-space:nowrap">57% / 63%</td></tr>
<tr><th scope="row"><a href="{href("padel-back-glass.html")}">Overhead after the back glass</a> (bajada)</th><td style="white-space:nowrap">8% / 9%</td><td style="white-space:nowrap">17% / 15%</td><td style="white-space:nowrap">7% / 15%</td><td style="white-space:nowrap">76% / 70%</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">What it means for you: even professionals in a final do not win the point at once with about half of their flat smashes. So smash only the short, comfortable lobs, and play a bandeja on the rest. Each cell shows men first, then women.</p>
<p class="muted" style="font-size:.9rem">Source: Sánchez-Alcaraz et al., <i>International Journal of Environmental Research and Public Health</i>, 2020, 17(19), 7027 (<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7579567/" rel="noopener">read the study</a>), rounded; shares of overheads worked out from its table. The study does not list the víbora on its own.</p>
</div></section>
<section id="shot-rules" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel shot rules: what is allowed?</h2><p class="muted">The rules that matter most when you choose a shot, with the official FIP rule numbers (Rules of Padel 2026).</p></div>
<div class="tbl"><table><thead><tr><th scope="col">Shot or situation</th><th scope="col">The rule</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>Serve</td><td>Bounce the ball behind the service line, then hit it at or below the waist, into the diagonal box. Two tries.</td><td style="white-space:nowrap">6.2, 6.4, 13.1q</td></tr>
<tr><td>Return of serve</td><td>The receiver must let the serve bounce. No volleying the serve.</td><td style="white-space:nowrap">8.1, 8.5</td></tr>
<tr><td>Volley or smash over the net</td><td>Wait until the ball has crossed to your side. Don't touch the net, even on the follow-through.</td><td style="white-space:nowrap">13.1f, 13.1a</td></tr>
<tr><td>Any shot after the bounce</td><td>The ball may bounce once on your side and come off your glass. Play it before the second bounce.</td><td style="white-space:nowrap">12.3</td></tr>
<tr><td>Contrapared</td><td>Allowed: you may hit into your own glass if the ball then goes over the net and bounces on their side.</td><td style="white-space:nowrap">14.1b</td></tr>
<tr><td>Hitting your own metal fence</td><td>Not allowed: your shot touching the fence on your own side loses the point.</td><td style="white-space:nowrap">13.1l</td></tr>
<tr><td>Shot that hits their glass first</td><td>Out: your shot must bounce on their ground before it touches their walls.</td><td style="white-space:nowrap">13.1g</td></tr>
<tr><td>x3 and x4 smashes</td><td>An x4 that bounces out over the back wall wins the point. An x3 out over the side fence wins too, unless out-of-court play is allowed and the opponents run out and play it back.</td><td style="white-space:nowrap">13.1d, 13.1e, 16</td></tr>
<tr><td>Double hit</td><td>Loses the point, unless it was one single swing with no real change in the ball's path.</td><td style="white-space:nowrap">13.1i, 14.1h</td></tr>
<tr><td>Hitting an opponent</td><td>If your shot hits an opponent before it bounces, you win the point.</td><td style="white-space:nowrap">14.1a</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">More rule calls in the <a href="{href("rules.html")}">padel rule finder</a> and the <a href="{href("wall-rules.html")}">wall rules checker</a>.</p></div></section>
<section id="shot-quiz" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Name the padel shot: quick quiz</h2><p class="muted">Ten short situations. Pick the shot's name, see why, and tap through to the guide for any you miss.</p></div>
<div class="card" id="snq" style="max-width:760px"><p class="muted" id="snq-p">Question 1 of 10</p><h3 id="snq-q" style="margin:6px 0 12px">Loading the quiz...</h3><div class="opts fx-opts" id="snq-o" role="group" aria-label="Pick the shot"></div><div id="snq-f" aria-live="polite"></div><div class="btns" style="margin-top:12px"><button type="button" class="btn lime" id="snq-n" hidden>Next question</button></div></div>
<p class="muted" style="margin-top:12px">Your best score stays on this device.</p></div></section>
<section><div class="wrap"><div class="sh"><h2>Which padel shots should I learn first?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Stage</th><th scope="col">Shots</th><th scope="col">Why</th></tr></thead><tbody>
<tr><td>1. First weeks</td><td><a href="{href("padel-volley.html")}">Volley</a>, <a href="{href("padel-lob.html")}">lob (globo)</a>, <a href="{href("padel-return-of-serve.html")}">return of serve</a></td><td>The lob gets you to the net; the volley keeps you there.</td></tr>
<tr><td>2. Playing regular matches</td><td>Bandeja, <a href="{href("padel-chiquita.html")}">chiquita</a>, contrapared, drop shot</td><td>Safe ways to keep the net and to escape when you are pushed back.</td></tr>
<tr><td>3. Strong club level</td><td>Víbora, <a href="{href("padel-back-glass.html")}">bajada</a>, rulo, <a href="{href("padel-smash.html")}">smash (x3, x4)</a></td><td>Attacking shots. Play them when the ball is right, not every time.</td></tr>
</tbody></table></div></div></section>
{SHOT_LV_SEC}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What makes padel shots different from tennis?</h2></div><div class="grid">
<div class="card"><h3>Shorter swings</h3><p>The court is small and the ball comes back off the glass, so compact swings and control beat raw power.</p></div>
<div class="card"><h3>Let it come off the glass</h3><p>Many balls are easier after the back glass. Wait for the rebound instead of rushing: <a href="{href("padel-back-glass.html")}">how to play off the back glass</a>. The <a href="{href("wall-rules.html")}">wall rules checker</a> shows what is in and out.</p></div>
<div class="card"><h3>Overheads that keep the net</h3><p>The bandeja and víbora are not smashes. Their job is to keep your team at the net, so placement matters more than pace. Not sure which one to play? Try the <a href="{href("bandeja-vs-vibora.html")}">overhead chooser</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Shot keeps going wrong?</h3><p>Pick the problem in the <a href="{href("fix-my-padel.html")}">padel problem fixer</a> and get three fixes and a drill.</p></div>
<div class="card"><h3>Stand in the right place</h3><p>Good shots start with good positions. See the <a href="{href("positioning.html")}">positioning guide</a>.</p></div>
<div class="card"><h3>Learn the words</h3><p>Bandeja, víbora, chiquita and more, with pronunciation, in the <a href="{href("glossary.html")}">padel glossary</a>.</p></div>
<div class="card"><h3>Match your racket</h3><p>Control or power? The <a href="{href("racket-finder.html")}">racket finder</a> picks a shape for your game.</p></div>
<div class="card"><h3>Practise the shots</h3><p>Turn these shots into a timed practice plan for one, two or four players with the <a href="{href("drills.html")}">padel drills planner</a>.</p></div>
</div></div></section>'''
shots_faq = [
    ("What is a bandeja in padel?", "A controlled overhead with slice, played after a lob. Its job is to keep your team at the net, not to win the point outright."),
    ("What's the difference between a bandeja and a víbora?", "Both are overheads, but the víbora adds sidespin and pace to attack, while the bandeja is safer and about placement. Learn the bandeja first."),
    ("What is a chiquita?", "A soft, low ball from the back of the court that drops at the net players' feet, so your team can move forward."),
    ("What is a rulo?", "A topspin smash aimed across the court at the side fence, where the ball bounces unpredictably."),
    ("Which padel shot should a beginner learn first?", "The volley and the lob. The lob moves the other team back so you can take the net, and the volley is how you win points once you are there."),
    ("What is a contrapared in padel?", "A shot where you hit the ball into your own back or side glass so it travels over the net. It is an escape shot when the ball has got past you."),
    ("Is the smash or the bandeja better in padel?", "It depends on the lob. On a short, easy lob, smash: in eight professional finals the flat smash won the point at once 52% of the time for men and 33% for women. On a deeper lob, play the bandeja: it wins at once only about 7% of the time, but it rarely misses and keeps your team at the net."),
    ("How many types of shots are there in padel?", "About 15 in common use: serve, return, forehand, backhand, volley, lob, chiquita, bandeja, drop shot (dejada), contrapared, víbora, bajada, smash, x3/x4 smash and rulo. Some coaches add names such as the gancho for small variations."),
    ("What is the most important shot in padel?", "Coaches name different ones, but the lob, the volley and the return of serve come up most. The lob wins back the net, the volley keeps it, and every point you receive starts with the return. Among overheads, the bandeja matters most."),
    ("What is a gancho in padel?", "A name some coaches use for the overhead you hit when a lob has gone slightly behind you: you reach back and hook across the ball to send it deep and stay near the net. It sits between a bandeja and a víbora."),
    ("What do x3 and x4 mean in padel?", "They are smashes that leave the court. An x3 (por tres) bounces and goes out over the side fence; an x4 (por cuatro) usually means it bounces out over the back wall. An x3 can be chased outside where out-of-court play is allowed; an x4 over the back wall wins the point on every court (FIP rule 13.1(e))."),
    ("What is a bajada in padel?", "An attacking overhead you hit after a high ball has come off your back glass. Instead of just lobbing back, you meet the ball as it comes down and drive it low and deep."),
    ("Can you hit the ball into your own wall in padel?", "Yes, into your own glass. A contrapared is legal if the ball then goes over the net and bounces on the other side (FIP rule 14.1b). Hitting your own metal fence is not: you lose the point (13.1l)."),
    ("Is a double hit allowed in padel?", "No. Touching the ball twice loses the point, unless it happened in one single swing and the ball's path did not really change (FIP rules 13.1i and 14.1h)."),
    ("What spin is used for padel shots?", "The bandeja uses slice (backspin) so the ball stays low off the back glass; the víbora adds sidespin; the rulo uses topspin; the chiquita and drop shot use a little slice. Volleys are mostly short blocks with little spin."),
    ("What is a globo in padel?", "Globo is the Spanish word for the lob: a high, deep ball over the net players. It is the main way to push the other pair back and take the net yourself."),
    ("What is the most used shot in padel?", "The volley. In a study of 8,441 shots from nine Spanish national-level men's matches, the volley made up about 26% of all shots. Next came forehands and backhands without the glass (15.5%) and shots after the back glass (about 13%)."),
    ("How often do you smash in padel?", "Less than most people think. In the same study only about 5% of all shots were smashes, or roughly one shot in 20, and about 7% were bandejas. The left-side player smashed more often than the right-side player (6.3% against 3.8%)."),
    ("How many shots are in a padel point?", "About eight on average in that study: 8,441 shots in 1,055 points, counting both teams and the serve. Club rallies can be shorter or longer."),
    ("What shots should a beginner padel player have?", "The underhand serve into the right box, slow forehand and backhand rallies, a simple blocked volley and the first slow balls off the back glass. Level guides from Bounce and The Padel School put these at about level 1 to 2.5 on 1 to 7 club scales. The lob and an aimed serve come next."),
    ("At what level do you learn the bandeja in padel?", "Usually around level 3.5 to 4. The Padel School's rating guide has a slow bandeja without direction at 3.5 and a controlled bandeja with direction at 4.0; Bounce lists the bandeja at level 4 and a bandeja under pressure at level 5."),
    ("When should you learn the víbora in padel?", "After the bandeja is reliable, usually around level 4.5 to 5. The Padel School guide says a 4.5 player can hit the víbora but cannot yet stop the high bounce, and Bounce lists it in the full shot menu of an advanced club player (level 5)."),
    ("What shots does an intermediate padel player have?", "A controlled bandeja, lobs used to reset the point, a return of serve with a plan, balls off the side glass at medium pace and a smash on short, easy lobs. Double walls, the víbora and the bajada usually come after that."),
    ("Which padel shot should I practise first to win more?", "Start with the shot you use often but cannot trust yet. For most new players that is the volley, then the ball after the back glass, then the lob. Use the shot check on this page to find yours."),
]
page("shots.html", "Padel Shots: All Types and Names Explained (Picker + Quiz)",
     "Every padel shot type and name in plain English: volley, lob, bandeja, víbora, chiquita, bajada, smash. Plus the most used shots, a shot picker and a quiz.", shots, shots_faq, "Shots")

# ---------------- BEGINNERS ----------------
kit = ["A padel racket (a round one is easiest to start with)", "Padel balls, not tennis balls (they have less pressure)", "Court shoes with good grip for artificial grass", "A wrist strap on your racket, and wear it", "Comfortable sports clothes and water", "A booked court and three other players"]
know = ["Serve underhand, below the waist, diagonally", "Let the ball bounce once, then it can hit your walls", "Never let your shot hit their wall before the ground", "Agree on advantage or golden point before you start", "Stay with your partner: move up and back together", "When in doubt, lob and go to the net"]
def checklist(name, items):
    return f'<div class="prog"><i id="{name}-bar"></i></div><p class="muted" id="{name}-count" style="margin:-8px 0 12px"></p><ul class="check" data-check="{name}">' + "".join(f'<li><label><input type="checkbox"><span>{e(x)}</span></label></li>' for x in items) + "</ul>"
beg = f'''<header class="hero"><div class="wrap"><h1>Your first padel match.</h1>
<p class="lead">Tick these off and you'll walk onto court ready. Your ticks are saved on this device.</p>
{quick("For your first padel match you need a padel racket (clubs often rent them), padel balls, court shoes with grip, sports clothes and water, plus a booked court and three other players. Know four rules: serve underhand and diagonally, let the ball bounce once on your side, never hit their wall before their ground, and agree the 40-40 rule before you start.")}</div></header>
<section style="padding-top:10px"><div class="wrap grid" style="grid-template-columns:repeat(auto-fit,minmax(320px,1fr))">
<div class="card"><h2 style="font-size:1.6rem">What do you need for your first padel match?</h2>{checklist("kit", kit)}</div>
<div class="card"><h2 style="font-size:1.6rem">What rules do beginners need to know?</h2>{checklist("know", know)}</div>
</div></section>
{AD.format("beg-mid")}
<section><div class="wrap"><div class="sh"><h2>Where can beginners play padel, and what helps?</h2></div><div class="grid">
<div class="card"><h3>Booking apps</h3><p>Many clubs list their courts on booking apps such as Playtomic, where you can also find open matches at your level. Compare them in <a href="{href("padel-booking-apps.html")}">padel booking apps</a>.</p></div>
<div class="card"><h3>National federations</h3><p>Your country's padel or tennis federation usually lists clubs and beginner sessions. In the UK, that's LTA Padel.</p></div>
<div class="card"><h3>Join a social night</h3><p>Many clubs run Americano evenings where you change partner each round. They are a friendly way to meet players at your level. Running one yourself? Use our <a href="{href("americano.html")}">Americano generator</a>.</p></div>
<div class="card"><h3>Practise between matches</h3><p>A short practice once a week speeds things up. The <a href="{href("drills.html")}">drills planner</a> builds a 20 to 60 minute session with a timer.</p></div>
<div class="card"><h3>Know your level</h3><p>Open matches and clubs often ask for your level. Our <a href="{href("level-calculator.html")}">padel level calculator</a> gives you a quick estimate.</p></div>
<div class="card"><h3>Know where to stand</h3><p>Move up and back with your partner, and stay about 1 metre off the back glass. Our <a href="{href("positioning.html")}">positioning guide</a> shows every situation on a court.</p></div>
<div class="card"><h3>Warm up first</h3><p>Ten minutes of jogging, moving stretches and soft rallies makes the first games easier on your body. Our <a href="{href("warm-up.html")}">warm-up timer</a> talks you through it step by step.</p></div>
<div class="card"><h3>Coming from tennis or pickleball?</h3><p>Your hands will help, but the walls, the underhand serve and the scoring work a little differently. See <a href="{href("padel-vs-racquetball.html")}">padel vs racquetball and platform tennis</a> or <a href="{href("padel-vs-tennis-vs-pickleball.html")}">padel vs tennis vs pickleball</a> for the key changes.</p></div>
<div class="card"><h3>Pick the right shoes</h3><p>Grip matters more than looks. A herringbone sole suits most sandy courts, and running shoes slip. Our <a href="{href("padel-shoes.html")}">padel shoe finder</a> tells you which sole to look for.</p></div>
<div class="card"><h3>Is it a good workout?</h3><p>An hour of padel burns roughly 400 to 600 kcal for an average adult. Work out your own number with the <a href="{href("padel-calories.html")}">padel calories calculator</a>.</p></div>
<div class="card"><h3>Start with a lesson</h3><p>One group lesson teaches the serve and the walls much faster than working it out alone.</p></div>
<div class="card"><h3>Follow a 30-day plan</h3><p>One short task a day for your first month, with court sessions and rest days: the <a href="{href("padel-beginner-plan.html")}">30-day padel beginner plan</a>.</p></div>
<div class="card"><h3>What will it cost?</h3><p>Court hire is usually split four ways. Work out your cost per game and per month with the <a href="{href("padel-cost.html")}">padel cost calculator</a>.</p></div>
</div></div></section>
<section style="padding-top:0" id="first-session"><div class="wrap"><div class="sh"><h2>What happens in your first padel session?</h2><p class="muted">Usually four players, one court, and a lot of balls off the glass.</p></div>
<p style="max-width:760px">Your first session is about fun, not rules. You play doubles, four people on a court about a third the size of a tennis court. You warm up, rally, learn the underarm serve and start letting the ball come off the back glass. Most points at this level are won by the pair that keeps the ball in play, not the pair that hits hardest.</p>
<div class="grid">
<div class="card"><h3>1. Warm up</h3><p>Five to ten minutes of easy movement for arms, shoulders, thighs and calves. Then soft rallies. Use the <a href="{href("warm-up.html")}">warm-up timer</a>.</p></div>
<div class="card"><h3>2. Strap on, short swing</h3><p>Put the racket strap round your wrist and keep it there all session. Hold the racket loosely and use a short backswing on both sides.</p></div>
<div class="card"><h3>3. Rally half-court</h3><p>Rally cross-court in one half. Aim for a target, say 10 shots in a row without a mistake, before you add more.</p></div>
<div class="card"><h3>4. Try the glass</h3><p>Stand side-on, give yourself space, and wait for the ball to come off the back glass in front of your leading foot. Slow ball? Move closer to the glass.</p></div>
<div class="card"><h3>5. Learn the serve</h3><p>Drop the ball, let it bounce, and hit it underarm into the opposite service box. Miss the first and you get a second serve. Check yours with the <a href="{href("serve-rules.html")}">serve checker</a>.</p></div>
<div class="card"><h3>6. Play some points</h3><p>Keep score loosely, move up and back with your partner and call "mine" for middle balls. Lost count? The <a href="{href("score.html")}">score keeper</a> does it for you.</p></div>
</div>
<p class="muted" style="margin-top:12px">Control beats power: hitting softer keeps rallies going and makes the glass easier to read. Nervous about the first game? Book a <a href="{href("padel-lessons.html")}">beginner lesson</a> or follow the <a href="{href("padel-beginner-plan.html")}">30-day plan</a>.</p>
<p class="muted" style="margin-top:8px;font-size:.9rem">Sources, checked 29 Nov 2026: LTA Padel "What to expect from your first padel session" (16 Oct 2026: four players, court a third of a tennis court, underarm serve with a second serve, keep the ball in play, less power more control, side-on to the glass with the ball in front of the leading foot, strap round the wrist); LTA Padel "Six padel tips for beginners" (warm-up, short backswing, read the ball speed off the glass, short side steps, practise one skill at a time with a target). Steps and wording are our own.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Is padel hard to learn?</h2></div>
<p style="max-width:760px">No. Padel is one of the easiest racket sports to start. The serve is underhand, the court is small and the walls keep the ball in play, so most beginners have fun rallies in their first session. The hard part is the glass: learning to let the ball bounce off the back wall before you hit it usually takes a few weeks. Here is what a typical start looks like if you play about once a week.</p>
<div class="tbl"><table><thead><tr><th>When</th><th>What usually happens</th><th>Focus on</th></tr></thead><tbody>
<tr><td>Session 1</td><td>Short rallies, lots of laughs, many balls hit too early off the glass</td><td>Serve underhand, let the ball bounce, keep it in play</td></tr>
<tr><td>Sessions 2 to 4</td><td>Longer rallies; you start to read the back glass</td><td>Wait for the ball to come off the glass, move with your partner</td></tr>
<tr><td>Month 2 to 3</td><td>You can play a full match and keep score</td><td>Volleys, the lob and where to stand at the net</td></tr>
<tr><td>Month 3 to 6</td><td>Real tactics start: who takes the middle, when to attack</td><td>The bandeja, side-glass balls, partner calls</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">A rough guide, not a rule: everyone learns at their own speed, and tennis or squash players often move faster. A month of short steps: the <a href="{href("padel-beginner-plan.html")}">30-day beginner plan</a>. Compare with other sports: <a href="{href("padel-vs-tennis-vs-pickleball.html")}">is padel or pickleball easier?</a></p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What mistakes do new padel players make?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Mistake</th><th scope="col">Try this instead</th><th scope="col">Read more</th></tr></thead><tbody>
<tr><td>Hitting the ball before it reaches the back glass</td><td>Let it bounce and come off the glass, then play it</td><td><a href="{href("wall-rules.html")}">Wall rules</a></td></tr>
<tr><td>Serving overhead like in tennis</td><td>Bounce the ball and hit it at or below waist height</td><td><a href="{href("serve-rules.html")}">Serve checker</a></td></tr>
<tr><td>Hitting every ball hard</td><td>Keep the ball in play; a lob often wins more points than a smash</td><td><a href="{href("shots.html")}">Shot library</a></td></tr>
<tr><td>Standing far apart from your partner</td><td>Move up and back together, like a pair joined by a rope</td><td><a href="{href("positioning.html")}">Where to stand</a></td></tr>
<tr><td>Both going for the ball in the middle</td><td>Agree who takes it and call "mine" early</td><td><a href="{href("glossary.html")}">Court calls</a></td></tr>
<tr><td>Running out of the court for a ball</td><td>Only where the court and club allow it</td><td><a href="{href("out-of-court-play.html")}">Out-of-court play</a></td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Keep improving</h3><p>What to learn next at your level: <a href="{href("padel-improvement-guide.html")}">how to get better at padel</a>.</p></div>
<div class="card"><h3>Avoid beginner mistakes</h3><p>See the ten most common padel mistakes and their fixes in the <a href="{href("fix-my-padel.html")}">problem fixer</a>.</p></div>
<div class="card"><h3>Keep score</h3><p>Not sure how scoring works? Use the free <a href="{href("score.html")}">score keeper</a> on your phone.</p></div>
<div class="card"><h3>Find your racket</h3><p>Three questions and you'll know the shape and weight to look for: <a href="{href("racket-finder.html")}">racket finder</a>.</p></div>
<div class="card"><h3>Learn the rules</h3><p>Tap any part of the <a href="{href("rules.html")}">interactive rules court</a>.</p></div>
<div class="card"><h3>Pack your bag</h3><p>Get a packing list and what to wear for your game: <a href="{href("padel-equipment.html")}">padel equipment checklist</a>.</p></div>
<div class="card"><h3>Know the etiquette</h3><p>No smashing in the warm-up, and call your own double bounces: <a href="{href("padel-etiquette.html")}">padel etiquette and quiz</a>.</p></div>
<div class="card"><h3>Book a first lesson</h3><p>See typical prices and what a first lesson covers: <a href="{href("padel-lessons.html")}">padel lessons guide and cost checker</a>.</p></div>
</div></div></section>'''
beg_faq = [
    ("What happens in a first padel session?", "You play doubles with three others, warm up, rally cross-court, learn the underarm serve and start letting the ball come off the back glass, then play a few points. LTA Padel's advice for the first time: have fun, keep the ball in play and use control rather than power."),
    ("What should I focus on in my first padel game?", "Keeping the ball in play. Most beginner points are lost on mistakes, so hit softer, stand side-on to the glass and let the ball come off it in front of your leading foot. Keep the racket strap round your wrist."),
    ("Is padel hard to learn?", "No. Padel is one of the easiest racket sports to start: the serve is underhand, the court is small and the walls keep the ball in play, so most people rally in their first session. Learning to use the back glass usually takes a few weeks."),
    ("How long does it take to get good at padel?", "Playing about once a week, many beginners can play a full match after 2 to 3 months, and start real tactics like the bandeja and partner calls after 3 to 6 months. Lessons and playing more often speed this up."),
    ("What do I need for my first padel game?", "A racket, padel balls, court shoes with grip, comfy sports clothes and water. Many clubs rent rackets if you don't have one yet."),
    ("Can I use tennis balls for padel?", "It's better not to. Padel balls have less pressure inside (about 11 psi against 14 psi for tennis, according to LTA Padel), so they bounce lower and play the way padel should."),
    ("How should I warm up for padel?", "Spend 10 to 15 minutes on an easy jog, moving stretches, a few squats and lunges, then soft rallies, volleys, lobs and serves. Save long, held stretches for after you play."),
    ("Do I need special shoes for padel?", "Tennis shoes are fine to start. Padel shoes with a herringbone sole grip sandy artificial grass best; running shoes slip and give little side support."),    ("Do I need to own a racket to start padel?", "No. Many clubs rent rackets, so you can try a few before you buy. When you do buy, a round shape with a medium weight is the easiest to start with."),
    ("What are the most important padel rules for beginners?", "Serve underhand and diagonally, let the ball bounce once on your side before it hits your walls, make sure your shot lands on their ground before their walls, and don't touch the net."),
    ("Can you leave the court to play the ball in padel?", "Only on courts built for out-of-court play and when the club allows it. Otherwise, a ball that bounces on your side and leaves the court is a point for the other team."),
]
page("beginners.html", "Padel for Beginners: First Match Checklist | Padel Glass Box",
     "Padel for beginners: what to bring to your first match, the four rules to know, common mistakes and where to play. Tick-off checklists saved on your phone.", beg + f'''<section><div class="wrap"><div class="aff-box"><h3>Shop padel gear</h3><p>Browse rackets by shape, plus the shoes, balls and grips you need for your first match.</p><ul class="aff-links"><li><a href="/go/padel-round-rackets" rel="sponsored nofollow noopener" target="_blank">Round rackets</a></li><li><a href="/go/padel-teardrop-rackets" rel="sponsored nofollow noopener" target="_blank">Teardrop rackets</a></li><li><a href="/go/padel-diamond-rackets" rel="sponsored nofollow noopener" target="_blank">Diamond rackets</a></li><li><a href="/go/padel-shoes" rel="sponsored nofollow noopener" target="_blank">Padel shoes</a></li><li><a href="/go/padel-balls" rel="sponsored nofollow noopener" target="_blank">Balls</a></li><li><a href="/go/padel-bags" rel="sponsored nofollow noopener" target="_blank">Bags</a></li><li><a href="/go/padel-overgrips" rel="sponsored nofollow noopener" target="_blank">Overgrips</a></li></ul>{AFF_NOTE}</div></div></section>''', beg_faq, "Beginners")

# ---------------- GLOSSARY ----------------
GL_LINK = {"Bandeja": "shots.html", "Víbora": "shots.html", "Chiquita": "shots.html", "Bajada": "shots.html", "Golden point": "golden-point-star-point.html", "Star Point": "golden-point-star-point.html",
           "Saque": "serve-rules.html", "Let": "serve-rules.html", "Salida de pista": "out-of-court-play.html", "Contrapared": "wall-rules.html", "Malla": "wall-rules.html", "Americano": "americano.html",
           "Mexicano": "americano.html", "Round robin": "round-robin.html", "Overgrip": "racket-finder.html", "Herringbone sole": "padel-shoes.html", "Drive": "positioning.html", "Revés": "positioning.html",
           "Por 3": "padel-smash.html", "Por 4": "padel-smash.html", "Remate": "padel-smash.html", "Globo": "padel-lob.html", "Volea": "padel-volley.html", "Half volley": "padel-volley.html", "Resto": "padel-return-of-serve.html",
           "Deuce": "golden-point-star-point.html", "Iguales": "golden-point-star-point.html", "Ventaja": "golden-point-star-point.html", "Tie-break": "tie-break.html", "Super tie-break": "tie-break.html",
           "Fault": "serve-rules.html", "Break": "score.html", "Service box": "court-dimensions.html", "Red": "net-rules.html", "King of the Court": "king-of-the-court.html", "Pala": "padel-racket-materials.html", "EVA": "padel-racket-materials.html"}
GL_CATS = ["Shots", "Court", "Scoring", "Players", "Formats", "Gear"]
def _gl(r):
    t, d, say, lit, cat = r
    extra = (f'<i class="gl-say">Say it: {e(say)}</i>' if say else "") + (f'<i class="gl-lit">Means: “{e(lit)}”</i>' if lit else "")
    more = f' <a href="{href(GL_LINK[t])}">More</a>' if t in GL_LINK else ""
    return f'<div data-cat="{cat}"><b>{e(t)}</b><span class="pill">{cat}</span>{extra}<span>{e(d)}{more}</span></div>'
gl = "".join(_gl(r) for r in D["glossary"])
gl_spanish = sum(1 for r in D["glossary"] if r[2])
glos = f'''<header class="hero"><div class="wrap"><h1>Padel terms glossary: every word, decoded.</h1>
<p class="lead">Padel borrows lots of Spanish. Search any padel term you've heard on court, see how to say it and what it means in English, then test yourself with the flashcards.</p>
{quick(f"Padel terms are the words players use for shots, the court, scoring and formats, and many of them are Spanish. The ones you'll hear most are bandeja (a controlled overhead, said ban-DEH-ha), víbora (a spin smash, VEE-bo-ra), chiquita (a soft low ball, chee-KEE-ta), globo (a lob), pared (wall), malla (the metal fence, MAH-ya) and golden point (one deciding point at 40-40). This glossary has {len(D['glossary'])} terms, {gl_spanish} of them Spanish with a simple way to say each one.", "23 Dec 2026")}</div></header>
<section style="padding-top:10px"><div class="wrap"><label class="sr-only" for="gsearch">Search the glossary</label><input class="search" id="gsearch" type="search" placeholder="Search: bandeja, golden point, malla...">
<div class="seg gl-seg" id="gcat" role="group" aria-label="Filter by type"><button type="button" data-v="" aria-pressed="true">All</button>{"".join(f'<button type="button" data-v="{c}" aria-pressed="false">{c}</button>' for c in GL_CATS)}</div>
<p class="muted" id="gcount" aria-live="polite"></p><div class="gl" id="glist">{gl}</div>
<p class="muted" style="margin-top:16px">How to read the sounds: the part in capitals is stressed. In Spanish a "v" sounds close to a soft "b", "j" and "g" before e or i sound like the "h" in "hat", and "ll" sounds like the "y" in "yes" in most of Spain. Accents vary between countries, so you will hear small differences on court.</p>
<p class="muted" style="margin-top:8px">Coaches and clubs don't all use the same meanings. The LTA calls a rulo a topspin smash aimed cross-court at the fence, while other guides use it for a kick smash off the back glass; some call any shot after the back glass a bajada. If your coach uses a word differently, go with your coach.</p></div></section>
<section style="padding-top:0" id="flashcards"><div class="wrap"><div class="sh"><h2>Padel terms flashcards: test yourself</h2><p class="muted">Pick a group, read the word, try to say what it means, then flip the card. Words you know are saved on this device, so you can come back and finish the rest.</p></div>
<div class="card fc" id="gfc">
<div class="seg gl-seg" id="gfc-cat" role="group" aria-label="Flashcard group"><button type="button" data-v="" aria-pressed="true">All</button>{"".join(f'<button type="button" data-v="{c}" aria-pressed="false">{c}</button>' for c in GL_CATS)}</div>
<div class="fc-card" id="gfc-card" aria-live="polite"><p class="fc-term" id="gfc-term">Loading...</p><p class="fc-say muted" id="gfc-say"></p><p class="fc-mean" id="gfc-mean" hidden></p></div>
<div class="btns" style="margin-top:12px"><button class="btn sm ghost" type="button" id="gfc-hear">Hear it</button><button class="btn sm lime" type="button" id="gfc-flip">Show meaning</button><button class="btn sm ghost" type="button" id="gfc-no" hidden>Not yet</button><button class="btn sm lime" type="button" id="gfc-yes" hidden>I knew it</button></div>
<p class="muted" id="gfc-prog" style="margin-top:10px"></p><button class="btn sm ghost" type="button" id="gfc-reset" style="margin-top:6px">Start again</button>
</div></div></section>
<section style="padding-top:0" id="english-spanish"><div class="wrap"><div class="sh"><h2>English to Spanish padel terms</h2><p class="muted">The same thing, two names. Useful at clubs in Spain, on Spanish coaching videos and when a coach mixes both.</p></div>
<div class="tbl"><table><thead><tr><th>English</th><th>Spanish</th><th>Say it</th></tr></thead><tbody>
<tr><td>Racket</td><td>Pala</td><td>PAH-la</td></tr><tr><td>Court</td><td>Pista</td><td>PEES-ta</td></tr><tr><td>Net</td><td>Red</td><td>RED</td></tr>
<tr><td>Glass wall</td><td>Cristal / pared</td><td>kriss-TAL / pa-RED</td></tr><tr><td>Metal fence</td><td>Malla</td><td>MAH-ya</td></tr>
<tr><td>Serve</td><td>Saque</td><td>SAH-keh</td></tr><tr><td>Return of serve</td><td>Resto</td><td>RESS-toh</td></tr><tr><td>Volley</td><td>Volea</td><td>bo-LEH-a</td></tr>
<tr><td>Lob</td><td>Globo</td><td>GLOH-boh</td></tr><tr><td>Smash</td><td>Remate</td><td>reh-MAH-teh</td></tr><tr><td>Drop shot</td><td>Dejada</td><td>deh-HA-da</td></tr>
<tr><td>Deuce (40-40)</td><td>Iguales</td><td>ee-GWAH-less</td></tr><tr><td>Advantage</td><td>Ventaja</td><td>ben-TAH-ha</td></tr><tr><td>Golden point</td><td>Punto de oro</td><td>POON-toh deh OH-roh</td></tr>
<tr><td>Partner</td><td>Pareja</td><td>pa-REH-ha</td></tr><tr><td>Mine / yours</td><td>Mía / tuya</td><td>MEE-a / TOO-ya</td></tr><tr><td>Out</td><td>Fuera</td><td>FWEH-ra</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which Spanish padel words should beginners learn first?</h2></div><div class="grid">
<div class="card"><h3>Calls on court</h3><p><b>Mía</b> (MEE-a, "mine") and <b>tuya</b> (TOO-ya, "yours") tell your partner who takes the ball. <b>Fuera</b> (FWEH-ra) means out. Short, clear calls stop both of you going for the same ball.</p></div>
<div class="card"><h3>The shots you'll hear</h3><p>Bandeja, víbora, globo, chiquita and bajada. See each one move in the <a href="{href("shots.html")}">shot library</a>.</p></div>
<div class="card"><h3>The court</h3><p>Pared and cristal for the glass, malla for the fence, and red (RED) for the net. The <a href="{href("wall-rules.html")}">wall rules checker</a> shows which ones you can use.</p></div>
</div></div></section>
<section style="padding-top:0" id="pronounce"><div class="wrap"><div class="sh"><h2>How do you pronounce padel?</h2></div>
<p>In English most people say <b>PAD-uhl</b>, the same as "paddle". Merriam-Webster lists two ways: PAD-uhl and puh-DEL, and Dictionary.com gives PAD-uhl for American English. In Spanish, where the game grew up, it is <b>pádel</b>, said <b>PAH-del</b>, with a short "a" as in "father" and the stress on the first part. Both are fine on court.</p>
<div class="card" id="pron" style="margin-top:14px"><h3>Hear it</h3><div class="btns" style="margin-top:8px"><button class="btn sm lime" type="button" data-say="paddle" data-lang="en-GB">English: PAD-uhl</button><button class="btn sm ghost" type="button" data-say="pádel" data-lang="es-ES">Spanish: PAH-del</button></div><p class="muted" id="pron-note" style="margin-top:8px;font-size:.9rem">Uses your device's own voice, so it can sound slightly different on each phone.</p></div>
<div class="tbl" style="margin-top:14px"><table><thead><tr><th>Word</th><th>Say it</th><th>Note</th></tr></thead><tbody>
<tr><td>Padel (English)</td><td>PAD-uhl</td><td>Sounds like "paddle". Most common in the UK and US.</td></tr>
<tr><td>Padel (also heard)</td><td>puh-DEL</td><td>Stress on the end. Listed by Merriam-Webster.</td></tr>
<tr><td>Pádel (Spanish)</td><td>PAH-del</td><td>Stress on the first part, written with an accent.</td></tr>
<tr><td>Paddle tennis</td><td>PAD-uhl TEN-is</td><td>A different US sport. Padel is not spelled "paddle".</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Why the spelling: Merriam-Webster and Wiktionary say the English word "padel" was borrowed from Spanish pádel, which itself came from the English "paddle" (as in paddle tennis). Checked 27 Nov 2026: Merriam-Webster "padel", Dictionary.com "padel", Wiktionary "padel". More on where the game began: <a href="{href("history-of-padel.html")}">history of padel</a>.</p></div></section>
<section style="padding-top:0" id="nederlands" lang="nl"><div class="wrap"><div class="sh"><h2>Padel termen uitgelegd (Nederlands)</h2><p class="muted" lang="en">A short summary in Dutch for our readers in the Netherlands and Belgium.</p></div>
<p>In padel hoor je veel Spaanse woorden, ook op Nederlandse en Belgische banen. De belangrijkste padel termen in het kort:</p>
<div class="tbl" style="margin-top:12px"><table><thead><tr><th>Term</th><th>Betekenis</th><th>Uitspraak</th></tr></thead><tbody>
<tr><td>Bandeja</td><td>Rustige smash met slice, zodat je bij het net blijft</td><td>ban-DEH-ha</td></tr>
<tr><td>Víbora</td><td>Aanvallende smash met zijspin</td><td>VIE-bo-ra</td></tr>
<tr><td>Chiquita</td><td>Zachte, lage bal naar de voeten van de netspelers</td><td>tsjie-KIE-ta</td></tr>
<tr><td>Globo</td><td>Lob: hoge bal over de tegenstanders heen</td><td>GLO-bo</td></tr>
<tr><td>Bajada</td><td>Aanvallende slag na een bal die hoog van de achterwand komt</td><td>ba-HA-da</td></tr>
<tr><td>Por 3 / por 4</td><td>Smash die over de zijwand (x3) of achterwand (x4) de baan uit stuitert</td><td>por TRES / por KWA-tro</td></tr>
<tr><td>Malla</td><td>Het metalen hek rond de baan</td><td>MA-ja</td></tr>
<tr><td>Golden point</td><td>Bij 40-40 beslist één punt de game; de ontvangers kiezen de kant</td><td>-</td></tr>
<tr><td>Drive / revés</td><td>Speler aan de rechterkant / linkerkant van de baan</td><td>-</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:10px">Wil je weten hoe je het racket vasthoudt? Lees <a href="{href("padel-grip.html")}#nederlands">hoe houd je een padel racket vast</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Learn the rules</h3><p>Tap any part of the <a href="{href("rules.html")}">interactive rules court</a>.</p></div>
<div class="card"><h3>Find your side</h3><p>Drive or revés? Take the <a href="{href("which-side-padel.html")}">left or right side quiz</a> and read <a href="{href("positioning.html")}">where to stand</a>.</p></div>
<div class="card"><h3>New to padel?</h3><p>Start with the <a href="{href("beginners.html")}">first match checklist</a>.</p></div>
<div class="card"><h3>Why the Spanish words?</h3><p>Padel was born in Mexico and grew up in Spain and Argentina. See the <a href="{href("history-of-padel.html")}">history of padel timeline</a>.</p></div>
</div></div></section>'''
glos_faq = [
    ("How do you pronounce padel?", "In English most people say PAD-uhl, like paddle; puh-DEL is also heard. In Spanish it is pádel, said PAH-del, with the stress on the first part."),
    ("Why is it spelled padel and not paddle?", "The English word was borrowed from Spanish pádel, which came from the English paddle (as in paddle tennis). Padel and paddle tennis are now different sports."),
    ("How do you pronounce bandeja in padel?", "Say ban-DEH-ha. The Spanish j sounds like the h in hat. Bandeja means tray, because you hold the racket face up like a waiter's tray."),
    ("How do you pronounce víbora?", "Say VEE-bo-ra, with the stress on the first part. In Spanish the v sounds close to a soft b, so you will also hear BEE-bo-ra."),
    ("What does mía and tuya mean in padel?", "Mía means mine and tuya means yours. Partners shout them to say who will take a ball down the middle."),
    ("What is the difference between a bandeja and a víbora?", "Both are overheads played from near the net. A bandeja is flatter and controlled to keep your place at the net; a víbora has more sidespin and speed and is more attacking."),
    ("What does malla mean in padel?", "Malla is the metal mesh fence around the sides of the court. Balls that hit it bounce unpredictably, and you can't play off your own fence."),
    ("What are drive and revés in padel?", "Drive is the player on the right side of the court and revés is the player on the left. In Spanish the words also mean forehand and backhand."),
    ("What are the most common padel terms?", "Bandeja, víbora, chiquita, globo (lob), remate (smash), bajada, pared and cristal (the glass), malla (the fence), golden point, drive and revés. Learn these first and you will follow most talk on court."),
    ("What do x3 and x4 mean in padel?", "An x3 (por tres) is a smash that bounces out of the court over the 3 m side wall. An x4 (por cuatro) bounces out over the 4 m back wall. Both are winners unless the other pair may chase the ball outside."),
    ("What does nevera mean in padel?", "Nevera means fridge. It is the tactic of sending almost every ball to one opponent, so their partner stands cold and out of rhythm."),
    ("What is the Spanish word for a padel racket?", "Pala, said PAH-la. Raqueta is also understood, but most Spanish players and shops say pala."),
    ("Wat betekent bandeja bij padel?", "Bandeja betekent dienblad. Het is een rustige smash met slice die je slaat om bij het net te blijven, niet om het punt meteen te winnen."),
]
page("glossary.html", f"Padel Terms Glossary: {len(D['glossary'])} Words + How to Say Them | Padel Glass Box",
     f"{len(D['glossary'])} padel terms in plain English: bandeja, víbora, chiquita, x3, golden point and more, with Spanish pronunciation, flashcards and a Dutch list.", glos, glos_faq, "Glossary")

# ---------------- AMERICANO / MEXICANO GENERATOR ----------------
def pts_opts():
    return "".join(f'<button class="opt" type="button" data-v="{p}" aria-pressed="{"true" if p == 24 else "false"}">{p} points</button>' for p in (16, 21, 24, 32))
amer = f'''<header class="hero"><div class="wrap"><h1>Americano and Mexicano draw maker.</h1>
<p class="lead">Type in your players, pick a format and get every round with partners and courts. Enter the points after each match and the leaderboard updates live. Free, no sign-up, saved on this device.</p>
{quick("An Americano is a social padel format for 4 or more players: you change partner every round, each match is a fixed number of points (often 16, 21, 24 or 32) and you keep every point you win. The highest total wins. A Mexicano works the same way, but only round 1 is random: each later round is drawn from the leaderboard, usually 1st and 4th against 2nd and 3rd on court 1, so similar players meet. Seven rounds of 24 points fit about a two-hour booking.")}</div></header>
<section style="padding-top:10px"><div class="wrap gen">
<div class="gen-main">
<div class="card" id="mx-setup">
<h2 style="font-size:1.6rem">Set up your session</h2>
<div class="q"><h3>Format</h3><div class="opts" data-mx="fmt" role="group" aria-label="Format"><button class="opt" type="button" data-v="americano" aria-pressed="true">Americano</button><button class="opt" type="button" data-v="mexicano" aria-pressed="false">Mexicano</button></div><p class="muted" id="mx-fmt-note" style="margin:10px 0 0"></p></div>
<div class="q"><h3>Points per match</h3><div class="opts" data-mx="pts" role="group" aria-label="Points per match">{pts_opts()}</div></div>
<div class="q"><h3><label for="mx-names">Players, one name per line (4 to 24)</label></h3><textarea class="search" id="mx-names" rows="8" placeholder="Sam&#10;Priya&#10;Omar&#10;Lucia&#10;..."></textarea><p class="muted" id="mx-count" style="margin:-6px 0 0"></p></div>
<div class="gen-nums"><div class="q"><h3><label for="mx-courts">Courts</label></h3><input class="search" id="mx-courts" type="number" min="1" max="6" value="1" inputmode="numeric"></div>
<div class="q" id="mx-rounds-q"><h3><label for="mx-rounds">Rounds</label></h3><input class="search" id="mx-rounds" type="number" min="1" max="30" value="7" inputmode="numeric"></div></div>
<p class="msg" id="mx-err" role="alert" style="color:#a43c13;min-height:0"></p>
<div class="btns" style="margin-top:4px"><button class="btn lime" type="button" id="mx-start">Make the draw</button><button class="btn ghost" type="button" id="mx-demo">Fill 8 sample names</button></div>
</div>
<div id="mx-live" hidden>
<div class="card gen-bar"><div><span class="pill b" id="mx-sum"></span></div><div class="btns" style="margin:0"><button class="btn ghost sm" type="button" id="mx-copy">Copy results</button><button class="btn ghost sm" type="button" id="mx-new">New session</button></div></div>
<div id="mx-rounds-list"></div>
<div class="btns"><button class="btn" type="button" id="mx-next">Add next round</button></div>
</div>
</div>
<aside class="gen-side"><div class="lb" id="mx-board"><h2>Leaderboard</h2><p>Make the draw and enter scores to see who leads.</p></div></aside>
</div></section>
{AD.format("americano-mid")}
<section><div class="wrap"><div class="sh"><h2>How do Americano and Mexicano work?</h2></div><div class="grid">
<div class="card"><h3>Americano</h3><p>You change partner every round. The aim is that you play with, and against, as many different people as possible. Nobody is knocked out.</p></div>
<div class="card"><h3>Mexicano</h3><p>Round one is random. After that, each round is made from the leaderboard, so players with similar scores meet. A common way, used here, is 1st and 4th against 2nd and 3rd on the top court, then the next four, and so on.</p></div>
<div class="card"><h3>Points, not games</h3><p>Each match is a fixed number of points, such as 24. Every point counts, even if your team loses: lose 10-14 and you still add 10 to your total. The player with the most points at the end wins.</p></div>
<div class="card"><h3>Serving</h3><p>A simple rule many clubs use: each player serves a block of points (often four in a row for 16, 24 or 32 points), then the serve passes to the other team. Agree the rule before you start.</p></div>
<div class="card"><h3>Odd numbers of players</h3><p>It works best with 4, 8, 12 or 16 players. With other numbers, some players sit out each round. This tool spreads the rests as evenly as it can, and the leaderboard shows points per match so it stays fair.</p></div>
<div class="card"><h3>Want more competition?</h3><p>Try <a href="{href("king-of-the-court.html")}">King of the Court</a>: winners move up a court, losers move down, and everyone fights for court 1.</p></div>
<div class="card"><h3>Need fair pairs first?</h3><p>The <a href="{href("padel-team-generator.html")}">padel team generator</a> balances pairs by level and puts close pairs on the same court.</p></div><div class="card"><h3>Playing in fixed pairs?</h3><p>If teams want to keep the same partner all night, use the <a href="{href("round-robin.html")}">round robin generator</a>: every pair plays every other pair, with a standings table.</p></div>
<div class="card"><h3>How long it takes</h3><p>A 24-point match often takes around 10 to 15 minutes, and 32 points a bit longer. Seven rounds of 24 points fits a typical two-hour court booking with time for changes.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How does Mexicano pick the next round?</h2><p class="muted">An example with 8 players on 2 courts after round 1.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Leaderboard place</th><th scope="col">Round 2 court</th><th scope="col">Team</th></tr></thead><tbody>
<tr><td>1st and 4th</td><td>Court 1</td><td>Team A</td></tr>
<tr><td>2nd and 3rd</td><td>Court 1</td><td>Team B</td></tr>
<tr><td>5th and 8th</td><td>Court 2</td><td>Team A</td></tr>
<tr><td>6th and 7th</td><td>Court 2</td><td>Team B</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Pairing the top player with the 4th keeps each match close. Some clubs use other pairings (such as 1st and 3rd against 2nd and 4th); agree the rule before you start. The tool above uses 1st and 4th against 2nd and 3rd.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which social format should you pick?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Format</th><th scope="col">Partners</th><th scope="col">Best for</th></tr></thead><tbody>
<tr><td>Americano</td><td>Change every round, planned</td><td>Mixing a group that doesn't know each other</td></tr>
<tr><td>Mexicano</td><td>Change every round, by score</td><td>Mixed levels: close games as the night goes on</td></tr>
<tr><td><a href="{href("king-of-the-court.html")}">King of the Court</a></td><td>Change every round</td><td>Competitive nights on 2 or more courts</td></tr>
<tr><td><a href="{href("round-robin.html")}">Round robin</a></td><td>Fixed pairs</td><td>Teams that want to play together all night</td></tr><tr><td><a href="{href("padel-tournament-bracket.html")}">Knockout bracket</a></td><td>Fixed pairs</td><td>A quick winner with lots of pairs</td></tr>
<tr><td><a href="{href("ladder.html")}">Ladder</a></td><td>Fixed pairs or players</td><td>A league that runs for weeks</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0" id="christmas"><div class="wrap"><div class="sh"><h2>How do you run a Christmas padel Americano?</h2><p class="muted">December is the busiest month for club socials. Pick a theme, plan the time, then make the draw above.</p></div>
<div class="card" style="margin-bottom:14px"><h3 style="margin-top:0">How many rounds fit your booking?</h3>
<div class="gen-nums" style="grid-template-columns:repeat(3,minmax(0,1fr))"><div class="q"><h3><label for="xm-players">Players</label></h3><input class="search" id="xm-players" type="number" min="4" max="24" value="12" inputmode="numeric"></div>
<div class="q"><h3><label for="xm-courts">Courts</label></h3><input class="search" id="xm-courts" type="number" min="1" max="6" value="3" inputmode="numeric"></div>
<div class="q"><h3><label for="xm-mins">Minutes</label></h3><input class="search" id="xm-mins" type="number" min="45" max="300" step="15" value="120" inputmode="numeric"></div></div>
<div class="tbl"><table class="mt mt-plain"><thead><tr><th scope="col">Points</th><th scope="col">Rounds</th><th scope="col">Matches each</th></tr></thead><tbody id="xm-rows"></tbody></table></div>
<p class="muted" id="xm-note" aria-live="polite" style="margin:10px 0 0"></p></div>
<div class="grid">
<div class="card"><h3>Christmas jumper Americano</h3><p>Players wear a festive top for the warm-up. Give a small prize for the best one as well as for the most points, so everyone has a reason to dress up.</p></div>
<div class="card"><h3>Secret Santa partners</h3><p>Use Americano, not fixed pairs: the draw gives everyone a new partner each round, which works like a partner swap. Read the next round out loud as a reveal.</p></div>
<div class="card"><h3>12 rounds of Christmas</h3><p>Short matches give more rounds and more partners. On a two-hour booking, 12-point matches fit about 12 rounds, one for each day of Christmas. Check the table above for your numbers.</p></div>
<div class="card"><h3>Bring-a-friend night</h3><p>Pick Mexicano when levels are mixed. After round one, newer players meet players with similar scores, so the games stay close and nobody feels out of place.</p></div>
<div class="card"><h3>Winners and prizes</h3><p>Use points per match on the leaderboard if some players rest, so the winner is fair. Small prizes work well: a tube of balls, overgrips or a mince pie for last place.</p></div>
<div class="card"><h3>Playing outside in December?</h3><p>Warm up for longer and keep the ball tubes warm in a bag between rounds. Check our <a href="{href("padel-weather.html")}#winter">winter padel tips</a> and the <a href="{href("padel-gifts.html")}">padel gift ideas</a> for prizes.</p></div>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">The round planner assumes about 30 seconds per point (a 24-point match is often 10 to 15 minutes) plus 3 minutes to change partners and courts, with 10 minutes held back for the warm-up. Real speed depends on level and long rallies.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Players of mixed level?</h3><p>Ask everyone to try the <a href="{href("level-calculator.html")}">level calculator</a>, then play Mexicano so levels sort themselves out.</p></div>
<div class="card"><h3>Warm up first</h3><p>Start the night with the <a href="{href("warm-up.html")}">10-minute warm-up timer</a> on court.</p></div>
<div class="card"><h3>Bring the right kit</h3><p>Fresh balls for every court make a big difference: see the <a href="{href("padel-equipment.html")}">equipment checklist</a> and <a href="{href("padel-balls.html")}">when balls are dead</a>.</p></div>
</div></div></section>'''
amer_faq = [
    ("What is an Americano in padel?", "A social format where you change partner every round and play a set number of points per match. Each player keeps the points they win, and the highest total at the end wins."),
    ("What is the difference between Americano and Mexicano?", "In Americano the partners are planned in advance so everyone mixes. In Mexicano each new round is built from the current scores, so players of a similar level end up playing together."),
    ("How many players do you need for an Americano?", "At least four. Multiples of four (8, 12, 16) fill every court in every round. Other numbers work too, with a few players resting each round."),
    ("How many points per match in an Americano?", "Clubs often use 16, 21, 24 or 32. Fewer points means quicker matches and more rounds in the same court time."),
    ("Do you need an app to run an Americano?", "No. This page makes the draw, keeps the scores and shows the leaderboard in your browser. It saves on your device, so you can close it and come back."),
    ("How are teams picked in Mexicano padel?", "Round one is random. After each round the players are ranked by total points, and the top four play on court 1 with 1st and 4th against 2nd and 3rd. The next four play on court 2 the same way, and so on."),
    ("Who wins a padel Americano?", "The player with the most points in total after the last round. If players have played a different number of matches because of rests, compare points per match."),
    ("How long does a padel Americano take?", "It depends on the points per match and the number of rounds. Seven rounds of 24 points usually fits a two-hour court booking, with short breaks to change partners."),
    ("How do you run a Christmas padel Americano?", "Pick a theme (Christmas jumpers, short 12- or 16-point rounds, or a bring-a-friend Mexicano), check how many rounds fit your court time with the planner on this page, then make the draw. Give prizes for most points per match and for the best festive top."),
    ("How many rounds of Americano fit in two hours?", "With 24 points per match, about 7 rounds. With 16 points, about 10 rounds. That allows roughly 30 seconds per point, 3 minutes to change partners and 10 minutes to warm up."),
]
page("americano.html", "Padel Americano and Mexicano Generator: Draw + Leaderboard",
     "Free padel Americano and Mexicano generator for 4 to 24 players: every round with partners and courts, points entry, a live leaderboard and format tips.", amer, amer_faq, "Americano generator")

# ---------------- COURT DIMENSIONS ----------------
def dt(m, x, y, extra=""):
    return f'<text class="dt" data-m="{m}" x="{x}" y="{y}" text-anchor="middle"{extra}>{m} m</text>'
def arrow(x1, y1, x2, y2):
    return f'<path class="da" d="M{x1} {y1}L{x2} {y2}" marker-start="url(#ah)" marker-end="url(#ah)"/>'
TOP = f'''<svg viewBox="0 0 1000 600" role="img" aria-label="Padel court seen from above with its measurements: 20 metres long, 10 metres wide, service lines 6.95 metres from the net.">
<defs><marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1L9 5L0 9z" fill="#e8f84a"/></marker></defs>
<rect x="100" y="110" width="800" height="400" fill="#1e46c8"/>
<g stroke="#fff" stroke-width="3" fill="none"><rect x="100" y="110" width="800" height="400"/><path d="M222 110v400M778 110v400M214 310h572"/></g>
<g stroke="#9cc4ea" stroke-width="10"><path d="M100 105v410M900 105v410M100 105h160M740 105h160M100 515h160M740 515h160"/></g>
<g stroke="#7a8ba8" stroke-width="6" stroke-dasharray="4 5"><path d="M260 105h480M260 515h480"/></g>
<path d="M500 100v420" stroke="#e4eef6" stroke-width="7"/>
<g class="dim" data-k="len">{arrow(104, 560, 896, 560)}{dt(20, 500, 590)}</g>
<g class="dim" data-k="wid">{arrow(55, 114, 55, 506)}{dt(10, 40, 310, ' transform="rotate(-90 40 310)"')}</g>
<g class="dim" data-k="svc">{arrow(504, 70, 774, 70)}{dt(6.95, 639, 55)}</g>
<g class="dim" data-k="back">{arrow(782, 70, 896, 70)}{dt(3.05, 839, 55)}</g>
<g class="dim" data-k="box">{arrow(360, 116, 360, 304)}{dt(5, 400, 215)}</g>
<g class="dim" data-k="glassl">{arrow(104, 30, 256, 30)}{dt(4, 180, 22)}</g>
<g class="dim" data-k="ext">{arrow(222, 330, 214, 330)}<text class="dt" data-m="0.2" x="232" y="360">0.2 m</text></g>
<text x="500" y="135" text-anchor="middle" class="lab">net</text>
<text x="161" y="300" text-anchor="middle" class="lab">back area</text><text x="361" y="420" text-anchor="middle" class="lab">service box</text>
</svg>'''
SIDE = f'''<svg viewBox="0 0 1000 300" role="img" aria-label="Side view of the padel court walls: 3 metre glass at the back, stepping down to 2 metres, with metal mesh in the middle. The back wall is 4 metres high in total.">
<path d="M60 250h880" stroke="#fff" stroke-width="2" opacity=".7"/>
<g fill="#9cc4ea" fill-opacity=".45" stroke="#9cc4ea" stroke-width="2"><path d="M100 250V130H180V170H260V250Z"/><path d="M900 250V130H820V170H740V250Z"/></g>
<g fill="url(#mesh)" stroke="#7a8ba8" stroke-width="2"><path d="M180 130H820V170H740V250H260V170H180Z"/></g>
<defs><pattern id="mesh" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M0 0L10 10M10 0L0 10" stroke="#7a8ba8" stroke-width="1" opacity=".7"/></pattern></defs>
<g stroke-width="8"><path d="M100 250V130M900 250V130" stroke="#9cc4ea"/><path d="M100 130V90M900 130V90" stroke="#7a8ba8" stroke-dasharray="4 4"/></g>
<path d="M500 250V213" stroke="#e4eef6" stroke-width="6"/>
<g class="dim" data-k="glass3">{arrow(140, 246, 140, 134)}{dt(3, 140, 120)}</g>
<g class="dim" data-k="step2">{arrow(220, 246, 220, 174)}{dt(2, 220, 160)}</g>
<g class="dim" data-k="back4">{arrow(60, 246, 60, 94)}{dt(4, 60, 80)}</g>
<g class="dim" data-k="steplen">{arrow(104, 272, 176, 272)}{arrow(184, 272, 256, 272)}<text class="dt" x="270" y="280"><tspan data-m="2">2 m</tspan> + <tspan data-m="2">2 m</tspan></text></g>
<text x="500" y="200" text-anchor="middle" class="lab">net</text><text x="500" y="150" text-anchor="middle" class="lab">metal mesh</text><text x="140" y="200" text-anchor="middle" class="lab">glass</text>
</svg>'''
NETSVG = f'''<svg viewBox="0 0 1000 230" role="img" aria-label="The net seen from the side of the court: 10 metres long, 88 centimetres high in the middle and 92 centimetres at the posts.">
<path d="M60 200h880" stroke="#fff" stroke-width="2" opacity=".7"/>
<path d="M100 62Q500 74 900 62V200H100Z" fill="url(#net)" stroke="#e4eef6" stroke-width="2"/>
<defs><pattern id="net" width="14" height="14" patternUnits="userSpaceOnUse"><path d="M0 0H14M0 0V14" stroke="#e4eef6" stroke-width="1" opacity=".55"/></pattern></defs>
<path d="M100 62Q500 74 900 62" stroke="#fff" stroke-width="7" fill="none"/>
<path d="M96 200V40M904 200V40" stroke="#e4eef6" stroke-width="8"/>
<g class="dim" data-k="neth">{arrow(500, 196, 500, 72)}<text class="dt" data-m="0.88" x="560" y="140" text-anchor="middle">0.88 m</text>{arrow(140, 196, 140, 66)}<text class="dt" data-m="0.92" x="200" y="140" text-anchor="middle">0.92 m</text></g>
<g class="dim" data-k="netl">{arrow(104, 22, 896, 22)}{dt(10, 500, 14)}</g>
</svg>'''
DIMS = [("len", "Length"), ("wid", "Width"), ("svc", "Net to service line"), ("back", "Service line to back wall"), ("box", "Service box width"), ("ext", "Centre line extension"),
        ("glassl", "Side glass length"), ("glass3", "Glass height"), ("step2", "Side step height"), ("back4", "Back wall total"), ("neth", "Net height"), ("netl", "Net length")]
dbtn = "".join(f'<button class="opt" type="button" data-k="{k}" aria-pressed="false">{n}</button>' for k, n in DIMS)
# 21 Dec 2026 striking distance (weekly quality pass): distance tool + no-tape checks
def _ftin(m):
    inch = round(m / 0.0254); return f"{inch // 12} ft {inch % 12} in" if inch % 12 else f"{inch // 12} ft"
CD_PTS = [("nc", "Net, middle", 10, 5), ("nl", "Net post, left side", 10, 0), ("nr", "Net post, right side", 10, 10),
    ("v", "Volley spot, 2.5 m from the net", 7.5, 5), ("t", "Your service line, middle", 3.05, 5), ("sl", "Your service line, left wall", 3.05, 0), ("sr", "Your service line, right wall", 3.05, 10),
    ("bc", "Your back wall, middle", 0, 5), ("bl", "Your back corner, left", 0, 0), ("br", "Your back corner, right", 0, 10),
    ("ot", "Their service line, middle", 16.95, 5), ("osl", "Their service line, left wall", 16.95, 0), ("osr", "Their service line, right wall", 16.95, 10),
    ("obc", "Their back wall, middle", 20, 5), ("obl", "Their back corner, left", 20, 0), ("obr", "Their back corner, right", 20, 10)]
_cdp = {k: (x, y) for k, _, x, y in CD_PTS}
def _cdd(a, b): return ((_cdp[a][0] - _cdp[b][0]) ** 2 + (_cdp[a][1] - _cdp[b][1]) ** 2) ** .5
_cdopt = lambda sel: "".join(f'<option value="{k}" data-x="{x}" data-y="{y}"{" selected" if k == sel else ""}>{n}</option>' for k, n, x, y in CD_PTS)
_cdrows = "".join(f"<tr><td>{n}</td><td style='white-space:nowrap'>{_cdd(a, b):.2f} m</td><td style='white-space:nowrap'>{_ftin(_cdd(a, b))}</td><td>{w}</td></tr>" for n, w, a, b in [
    ("Net to back wall", "The full depth of your half", "nc", "bc"),
    ("Volley spot (2.5 m from the net) to back wall", "How far you turn and run for a deep lob", "v", "bc"),
    ("Middle of the service line to a back corner", "Chasing a ball into the corner glass", "t", "br"),
    ("Middle of the net to a back corner", "The longest run inside your own half from the middle of the net", "nc", "br"),
    ("Service line to service line", "Straight down the middle", "t", "ot"),
    ("Middle of your service line to the far corner of the service box", "A wide serve hit from next to the centre line", "t", "osr"),
    ("Side wall to side wall", "The full width two partners share", "nl", "nr"),
    ("Back wall to back wall", "Down the line", "bl", "obl"),
    ("Back corner to opposite back corner", "Cross-court, the longest line on the court", "bl", "obr")])
DIST = f'''<section style="padding-top:0" id="distance"><div class="wrap"><div class="sh"><h2>How far is it from one spot on a padel court to another?</h2><p class="muted">Net to back wall is 10 m, and corner to corner is 22.36 m. Pick two spots, or tap them on the court, to get any other distance. Left and right are as you face the net from your side.</p></div>
<div class="tool card" id="cdd">
<div class="grid"><div class="q"><h3><label for="cdd-a">From</label></h3><select class="search" id="cdd-a">{_cdopt("v")}</select></div>
<div class="q"><h3><label for="cdd-b">To</label></h3><select class="search" id="cdd-b">{_cdopt("bc")}</select></div></div>
<div class="court-art dims" style="margin-top:14px"><svg viewBox="0 0 880 480" role="img" aria-label="Padel court from above with a line between the two spots you picked">
<rect x="40" y="40" width="800" height="400" fill="#1e46c8" stroke="#9cc4ea" stroke-width="6"/><path d="M162 40v400M718 40v400M154 240h572" stroke="#fff" stroke-width="3" fill="none"/><path d="M440 32v416" stroke="#e4eef6" stroke-width="7"/>
<text x="101" y="462" text-anchor="middle" class="lab">you</text><text x="779" y="462" text-anchor="middle" class="lab">them</text>
<path id="cdd-line" class="da" d="M340 240L40 240"/>
<g id="cdd-dots">{"".join(f'<g data-k="{k}" style="cursor:pointer"><circle cx="{40 + x * 40:g}" cy="{40 + y * 40:g}" r="30" fill="transparent"/><circle class="pt" cx="{40 + x * 40:g}" cy="{40 + y * 40:g}" r="9" fill="#0b1a4a" stroke="#fff" stroke-width="3"/></g>' for k, _, x, y in CD_PTS)}</g></svg></div>
<div class="result" id="cdd-out" aria-live="polite"></div></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:14px"><table class="mt mt-plain"><thead><tr><th scope="col">Distance</th><th scope="col">Metres</th><th scope="col">Feet</th><th scope="col">When it matters</th></tr></thead><tbody>{_cdrows}</tbody></table></div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Our own maths from the FIP court sizes: straight lines along the floor, inside the walls. The 2.5 m volley spot is a coaching guide, not a rule.</p>
</div></section>'''
NOTAPE = f'''<section style="padding-top:0" id="no-tape"><div class="wrap"><div class="sh"><h2>How do you check a padel court without a tape measure?</h2><p class="muted">Use your racket. The FIP allows a racket up to 45.5 cm long, so two of them end to end are almost the height of the net.</p></div>
<div class="tool card" id="cdr"><div class="q" style="max-width:340px"><h3><label for="cdr-l">Length of your racket (cm)</label></h3><input id="cdr-l" class="search" type="number" step="0.1" min="30" max="45.5" value="45.5"></div>
<div class="result" id="cdr-out" aria-live="polite"></div></div>
<div class="grid" style="margin-top:14px">
<div class="card"><h3>Net sagging?</h3><p>The middle should be 0.88 m and the posts 0.92 m, and the FIP allows 5 mm either way. If your two rackets show a bigger gap, ask the club to tighten the net before a match.</p></div>
<div class="card"><h3>A ball and the lines</h3><p>Lines are 5 cm wide. A padel ball is 6.35 to 6.77 cm across, so a ball sitting on a line should stick out a little on both sides.</p></div>
<div class="card"><h3>A ball and the mesh</h3><p>The largest mesh hole allowed is 7.08 cm from corner to corner, which is a square of about 5 cm. A ball should not fit through. If it does, the fence is damaged or not to size.</p></div>
<div class="card"><h3>Square corners</h3><p>Stretch one long piece of string from corner to corner and mark it. Do the other diagonal. Same length means square corners.</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Quick checks, not a survey. Racket, ball, line, net and mesh sizes are from the FIP Rules of Padel (in force from 1 January 2026).</p>
</div></section>'''
court = f'''<header class="hero"><div class="wrap"><h1>Padel court dimensions: size in metres and feet</h1>
<p class="lead">Every official measurement from the FIP rules (in force from 1 January 2026) on one court you can explore, a full table in metres and feet, the distance between any two spots, the space you need to build one, and simple ways to check a court is right.</p>
{quick("A padel court is 20 m long and 10 m wide inside the walls (65 ft 7 in × 32 ft 10 in), with the service lines 6.95 m from the net. The net is 0.88 m high in the middle and 0.92 m at the posts, the back walls are 4 m high (3 m glass + 1 m mesh), and indoor courts need at least 6 m of clear height.", "21 December 2026")}
<p class="muted" style="margin-top:12px">Jump to: <a href="#dim-table">full table (m + ft)</a> · <a href="#distance">distance between two spots</a> · <a href="#no-tape">check with your racket</a> · <a href="#square">check a court</a> · <a href="#plan">printable plan</a> · <a href="#space">space to build</a> · <a href="#walls">wall types</a> · <a href="#singles">singles court</a></p></div></header>
<section style="padding-top:10px"><div class="wrap">
<div class="dim-bar"><div class="seg" id="unit" role="group" aria-label="Units"><button type="button" data-v="m" aria-pressed="true">Metres</button><button type="button" data-v="ft" aria-pressed="false">Feet</button></div></div>
<div class="dims-layout">
<div class="court-art dims" id="dims"><h2 class="sr-only">Court from above</h2>{TOP}<h3 class="dims-h">The walls from the side</h3>{SIDE}<h3 class="dims-h">The net from the side (height not to scale)</h3>{NETSVG}</div>
<aside class="card zpanel"><h2 style="font-size:1.4rem">Tap a measurement</h2><div class="opts" id="dim-btns">{dbtn}</div><div id="dim-info" aria-live="polite" style="margin-top:18px"></div></aside>
</div></div></section>
{AD.format("court-mid")}
<section id="all"><div class="wrap"><div class="sh"><h2>Padel court dimensions in metres and feet</h2><p class="muted">All inside measurements, from the court section of the FIP Rules of Padel (in force from 1 January 2026). Feet are rounded to the nearest inch.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt" id="dim-table"><thead><tr><th scope="col">Part of the court</th><th scope="col">Metres</th><th scope="col">Feet and inches</th></tr></thead><tbody>
<tr><td>Playing area (doubles), inside the walls</td><td>20 × 10 m</td><td>65 ft 7 in × 32 ft 10 in</td></tr><tr><td>Allowed building tolerance</td><td>± 0.5%</td><td>about ± 4 in on the length</td></tr><tr><td>Area</td><td>200 m²</td><td>about 2,153 sq ft</td></tr><tr><td>Each half (one team's side)</td><td>10 × 10 m</td><td>32 ft 10 in × 32 ft 10 in</td></tr><tr><td>Net to service line</td><td>6.95 m</td><td>22 ft 10 in</td></tr><tr><td>Service line to back wall</td><td>3.05 m</td><td>10 ft</td></tr><tr><td>Each service box</td><td>6.95 × 5 m</td><td>22 ft 10 in × 16 ft 5 in</td></tr><tr><td>Centre service line past the service line</td><td>at least 20 cm</td><td>at least 7.9 in</td></tr><tr><td>Line width</td><td>5 cm</td><td>2 in</td></tr><tr><td>Line colour</td><td>white or black preferred</td><td>-</td></tr><tr><td>Net length</td><td>10 m</td><td>32 ft 10 in</td></tr><tr><td>Net height in the middle</td><td>0.88 m</td><td>34.6 in (2 ft 10.6 in)</td></tr><tr><td>Net height at the posts</td><td>0.92 m</td><td>36.2 in (3 ft 0.2 in)</td></tr><tr><td>Allowed error on net height</td><td>± 5 mm</td><td>± 0.2 in</td></tr><tr><td>Net posts (maximum height)</td><td>1.05 m</td><td>3 ft 5 in</td></tr><tr><td>Back wall, total height</td><td>4 m</td><td>13 ft 1 in</td></tr><tr><td>Back wall: glass (or solid wall), then mesh</td><td>3 m + 1 m</td><td>9 ft 10 in + 3 ft 3 in</td></tr><tr><td>Side glass, stepped court</td><td>3 m high × 2 m, then 2 m high × 2 m</td><td>9 ft 10 in × 6 ft 7 in, then 6 ft 7 in × 6 ft 7 in</td></tr><tr><td>Side glass, crystal court</td><td>3 m high × 4 m long</td><td>9 ft 10 in × 13 ft 1 in</td></tr><tr><td>Mesh opening (diagonal)</td><td>5 to 7.08 cm</td><td>2 to 2.8 in</td></tr><tr><td>Clear height above the court</td><td>6 m minimum (8 m suggested for new venues)</td><td>19 ft 8 in (26 ft 3 in)</td></tr><tr><td>Door, one per side</td><td>1.05 × 2 m to 2.2 × 2.2 m</td><td>3 ft 5 in × 6 ft 7 in to 7 ft 3 in × 7 ft 3 in</td></tr><tr><td>Doors, two per side (each)</td><td>0.72 × 2 m to 1.1 × 2.2 m</td><td>28.3 in × 6 ft 7 in to 3 ft 7 in × 7 ft 3 in</td></tr><tr><td>Clear area outside each door (out-of-court play)</td><td>at least 3 m wide (4 m better) × 4 m</td><td>9 ft 10 in (13 ft 1 in) × 13 ft 1 in</td></tr><tr><td>Clear height outside the doors (out-of-court play)</td><td>at least 3 m</td><td>9 ft 10 in</td></tr><tr><td>Padding around the door openings</td><td>at least 2 cm thick</td><td>0.8 in</td></tr><tr><td>Floor flatness</td><td>under 3 mm of difference along a 3 m straight edge</td><td>under 0.12 in along 9 ft 10 in</td></tr><tr><td>Diagonal, corner to corner (checks the court is square)</td><td>22.36 m</td><td>73 ft 4 in</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">FIP figures except the diagonal, which is simple maths (√(20² + 10²)). The LTA's 2025 build guidance shows the centre line crossing the service line by 10 cm, where the FIP rules ask for at least 20 cm: if you build a court, check with your national federation. For the walls in play, see the <a href="{href("wall-rules.html")}">padel wall and glass rules</a>; for the net, the <a href="{href("net-rules.html")}">net rules</a>.</p>
</div></section>
{DIST}
<section style="padding-top:0" id="square"><div class="wrap"><div class="sh"><h2>Is this padel court the right size? Check it</h2><p class="muted">Measured a court, a hall or lines you painted yourself? Enter the inside length, width and both diagonals. The tool checks them against the FIP size and its 0.5% tolerance, and tells you if the corners are square.</p></div>
<div class="tool card" id="sqc-tool">
<div class="seg" id="sqc-unit" role="group" aria-label="Units"><button type="button" data-v="m" aria-pressed="true">Metres</button><button type="button" data-v="ft" aria-pressed="false">Feet</button></div>
<div class="grid" style="margin-top:14px">
<div class="q"><h3><label for="sqc-l">Length (back wall to back wall)</label></h3><input id="sqc-l" class="search" type="number" step="0.01" min="0" value="20"></div>
<div class="q"><h3><label for="sqc-w">Width (side to side)</label></h3><input id="sqc-w" class="search" type="number" step="0.01" min="0" value="10"></div>
<div class="q"><h3><label for="sqc-d1">Diagonal 1 (optional)</label></h3><input id="sqc-d1" class="search" type="number" step="0.01" min="0" placeholder="e.g. 22.36"></div>
<div class="q"><h3><label for="sqc-d2">Diagonal 2 (optional)</label></h3><input id="sqc-d2" class="search" type="number" step="0.01" min="0" placeholder="e.g. 22.36"></div>
</div>
<div class="result" id="sqc-out" aria-live="polite"></div></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:14px"><h3 style="margin-top:14px">Marking out lines? Measure these</h3><table class="mt mt-plain"><thead><tr><th scope="col">Measure</th><th scope="col">Metres</th><th scope="col">Feet</th></tr></thead><tbody>
<tr><td>Net line: halfway along each side wall</td><td>10 m from each back wall</td><td>32 ft 10 in</td></tr>
<tr><td>Service line: from each back wall</td><td>3.05 m</td><td>10 ft</td></tr>
<tr><td>Centre service line: from each side wall</td><td>5 m</td><td>16 ft 5 in</td></tr>
<tr><td>Diagonal of the whole court</td><td>22.36 m</td><td>73 ft 4 in</td></tr>
<tr><td>Diagonal of one half (back corner to the far net post)</td><td>14.14 m</td><td>46 ft 5 in</td></tr>
<tr><td>Diagonal of one service box</td><td>8.56 m</td><td>28 ft 1 in</td></tr>
</tbody></table><p class="muted">Diagonals are maths from the FIP sizes. If both diagonals of a rectangle match, its corners are square. Lines are 5 cm wide, so mark which edge you measure to and keep it the same for every line.</p></div>
</div></section>
<section style="padding-top:0" id="plan"><div class="wrap"><div class="sh"><h2>Padel court dimensions drawing: print or download a plan</h2><p class="muted">A clean, labelled court plan for marking out lines, briefing a builder or pinning on the club wall. Pick your units and wall type, then print it on A4 landscape at 100% for a true 1:100 top view (the 20 m court comes out 20 cm long), or download it as SVG or PNG.</p></div>
<div class="tool card">
<div class="grid">
<div class="q"><h3>Units</h3><div class="seg" id="cpl-unit" role="group" aria-label="Plan units"><button type="button" data-v="m" aria-pressed="true">Metres</button><button type="button" data-v="ft" aria-pressed="false">Feet</button><button type="button" data-v="both" aria-pressed="false">Both</button></div></div>
<div class="q"><h3>Side walls</h3><div class="seg" id="cpl-wall" role="group" aria-label="Side wall type"><button type="button" data-v="stepped" aria-pressed="true">Stepped</button><button type="button" data-v="crystal" aria-pressed="false">Crystal</button></div></div>
<div class="q"><h3>Show</h3><div class="check pick"><label><input type="checkbox" id="cpl-diag" checked><span>Diagonal check line</span></label><label><input type="checkbox" id="cpl-notes" checked><span>Net, lines and height notes</span></label></div></div>
</div>
<div id="cpl-out" class="cpl-out" style="margin-top:16px;background:#fff;border-radius:12px;overflow:hidden"></div>
<div class="btns"><button class="btn" type="button" id="cpl-print">Print plan (A4)</button><button class="btn ghost" type="button" id="cpl-png">Download PNG</button><button class="btn ghost" type="button" id="cpl-svg">Download SVG</button></div>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:14px"><h3 style="margin-top:14px">What the plan shows, and where each figure comes from</h3><table class="mt mt-plain"><thead><tr><th scope="col">On the plan</th><th scope="col">Figure</th><th scope="col">Source</th></tr></thead><tbody>
<tr><td>Court inside the walls</td><td>20 × 10 m (± 0.5%)</td><td>FIP Rules of Padel, court section</td></tr>
<tr><td>Service lines</td><td>6.95 m from the net, 3.05 m from the back wall</td><td>FIP</td></tr>
<tr><td>Centre service line</td><td>5 m from each side wall, at least 20 cm past the service line</td><td>FIP</td></tr>
<tr><td>Lines</td><td>5 cm wide (drawn 0.5 mm wide at 1:100, so true to scale)</td><td>FIP</td></tr>
<tr><td>Net</td><td>0.88 m middle, 0.92 m at the posts, posts up to 1.05 m</td><td>FIP</td></tr>
<tr><td>Walls</td><td>Back 3 m glass + 1 m mesh; side glass 4 m long at each end (stepped: 3 m then 2 m high; crystal: 3 m all the way)</td><td>FIP, two allowed layouts</td></tr>
<tr><td>Diagonal</td><td>22.36 m</td><td>Our maths: √(20² + 10²)</td></tr>
</tbody></table><p class="muted">The side view is a simple sketch to explain the two wall layouts, not a building drawing. Builders work from the FIP court approval document and their national federation's guidance (in the UK, the LTA Padel Court Construction Guidance Note 2025).</p></div>
</div></section>
{NOTAPE}
<section style="padding-top:0" id="space"><div class="wrap"><div class="sh"><h2>How much space do you need for a padel court?</h2><p class="muted">The court is 20 × 10 m, but the frame, the gaps between courts and the room above it add up. Figures from the LTA Padel Court Construction Guidance Note (2025) and the FIP rules.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Courts side by side</th><th scope="col">Enclosure footprint (m)</th><th scope="col">Footprint (ft)</th></tr></thead><tbody>
<tr><td>1</td><td>20.8 × 10.8</td><td>68 ft 3 in × 35 ft 5 in</td></tr>
<tr><td>2</td><td>20.8 × 22.3</td><td>68 ft 3 in × 73 ft 2 in</td></tr>
<tr><td>3</td><td>20.8 × 33.8</td><td>68 ft 3 in × 110 ft 11 in</td></tr>
<tr><td>4</td><td>20.8 × 45.3</td><td>68 ft 3 in × 148 ft 7 in</td></tr>
<tr><td>6</td><td>20.8 × 68.3</td><td>68 ft 3 in × 224 ft 1 in</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:14px">
<div class="card"><h3>Height</h3><p>At least 6 m clear above the whole court, with no lights or beams in the way (FIP). For new venues the FIP suggests 8 m, and the LTA asks for 8 m over the net for elite events. Lobs need the room.</p></div>
<div class="card"><h3>Out-of-court play</h3><p>Courts with two openings per side need a clear area outside each one of at least 3 m wide (4 m recommended) and 4 m long (FIP). Without it, players can't run out to play the ball. More on <a href="{href("out-of-court-play.html")}">padel out-of-court rules</a>.</p></div>
<div class="card"><h3>Paths and extras</h3><p>Add room for access paths, benches, lighting poles outside the court and, outdoors, drainage. Outdoor courts are best laid north to south (FIP), so the sun is not in anyone's eyes for long.</p></div>
<div class="card"><h3>Planning a build?</h3><p>Count courts for your plot with the <a href="{href("court-sizes-compared.html")}#csp">court space planner</a>, and price it with the <a href="{href("padel-court-cost.html")}">padel court cost calculator</a>.</p></div>
</div></div></section>
<section style="padding-top:0" id="walls"><div class="wrap"><div class="sh"><h2>Stepped vs crystal padel courts</h2><p class="muted">The FIP rules allow two side wall layouts. The playing area is the same 20 × 10 m on both.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col"></th><th scope="col">Stepped (variant 1)</th><th scope="col">Crystal (variant 2)</th></tr></thead><tbody>
<tr><td>Side glass at each end</td><td>3 m high for 2 m, then 2 m high for 2 m</td><td>3 m high for the full 4 m, no step</td></tr>
<tr><td>Mesh on the sides</td><td>Up to 3 m high in the middle 6 m, 4 m at the ends</td><td>Mesh completes the sides, 4 m high in the outer 2 m</td></tr>
<tr><td>Back walls</td><td>4 m: 3 m glass + 1 m mesh</td><td>4 m: 3 m glass + 1 m mesh</td></tr>
<tr><td>What changes in play</td><td>A ball over the lower 2 m step hits mesh sooner</td><td>More glass near the corners, so more balls come back off glass</td></tr>
</tbody></table></div>
</div></section>
<section style="padding-top:0" id="singles"><div class="wrap"><div class="sh"><h2>Singles padel court dimensions</h2></div><div class="grid">
<div class="card"><h3>20 × 6 m</h3><p>Singles courts keep the 20 m length but are only 6 m wide (65 ft 7 in × 19 ft 8 in, 120 m²). The FIP rules don't set singles sizes, so treat this as the common club size reported by padel outlets, not an official rule.</p></div>
<div class="card"><h3>Singles on a doubles court</h3><p>Most clubs have no singles courts. If you play one against one on a full court, each player has 10 m of width to cover instead of 5 m. A simple fix is to agree to play cross-court only, so each of you covers one half: that is a practice game, not an official format.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What the measurements mean for your game</h2></div><div class="grid">
<div class="card"><h3>Cross-court gives you more room</h3><p>Back wall to back wall is 20 m down the line, but 22.36 m from corner to corner. That is 2.36 m (12%) more court to hit into, and the ball also crosses the net away from the higher posts. Compare it with other sports on <a href="{href("court-sizes-compared.html")}">court sizes compared</a>.</p></div>
<div class="card"><h3>A short back area</h3><p>Only about 3 m sits behind the service line. Balls reach the back glass quickly, so learning to let the ball come off the wall matters early. Tennis has 5.49 m there: see the <a href="{href("court-sizes-compared.html")}#padel-vs-tennis">padel vs tennis court table</a>.</p></div>
<div class="card"><h3>A low net</h3><p>The middle is 4 cm lower than the posts (0.88 m against 0.92 m), and the FIP allows only 5 mm of error. If you have a choice, aim over the middle.</p></div>
<div class="card"><h3>Five metres each</h3><p>Your team's half is a 10 × 10 m square, so each player looks after a strip about 5 m wide. See where to stand in it on the <a href="{href("positioning.html")}">padel positioning court</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>The net</h3><p>Can you touch it or reach over it? Check the <a href="{href("net-rules.html")}">net rules checker</a>.</p></div>
<div class="card"><h3>Where to stand</h3><p>Use the measurements in play with the <a href="{href("positioning.html")}">positioning court</a>.</p></div>
<div class="card"><h3>The serve</h3><p>The service box in action: the <a href="{href("serve-rules.html")}">serve checker</a>.</p></div>
<div class="card"><h3>The floor</h3><p>Grass, sand, colours and indoor vs outdoor: <a href="{href("padel-court-surfaces.html")}">padel court surfaces</a>.</p></div>
</div></div></section>'''
court_faq = [
    ("How big is a padel court?", "A doubles padel court is 20 m long and 10 m wide inside the walls. That is about 65 ft 7 in by 32 ft 10 in."),
    ("How far is the service line from the net?", "6.95 m on each side. That leaves 3.05 m between the service line and the back wall."),
    ("How high is a padel net?", "0.88 m in the middle and 0.92 m at the posts, which is roughly 2 ft 11 in and 3 ft."),
    ("How high are the walls of a padel court?", "The back wall is 4 m in total: 3 m of glass with 1 m of metal mesh on top. On a stepped court the side glass is 3 m high for 2 m, then 2 m high for 2 m; on a crystal court it is 3 m high for the full 4 m."),
    ("How much ceiling height does indoor padel need?", "The official rules ask for at least 6 m of clear height above the court. Higher is better for lobs."),
    ("How big is a singles padel court?", "Singles courts are usually 20 m long like doubles, but only 6 m wide (65 ft 7 in x 19 ft 8 in). The FIP rules don't set a singles size, so this is the common club format."),
    ("What are padel court dimensions in feet?", "20 x 10 m is 65 ft 7 in x 32 ft 10 in (often rounded to 66 x 33 ft). The service line is 22 ft 10 in from the net, the net is 34.6 in high in the middle and 36.2 in at the posts, and the back wall is 13 ft 1 in high."),
    ("How accurate does a padel court have to be?", "The FIP rules allow a tolerance of 0.5% on the court size, so the length can be about 19.90 to 20.10 m and the width about 9.95 to 10.05 m, measured inside the walls."),
    ("How do you check a padel court is square?", "Measure both diagonals, corner to corner inside the walls. On a 20 x 10 m court each should be about 22.36 m (73 ft 4 in), and the two should match. Use the checker on this page."),
    ("What colour are padel court lines?", "The FIP rules ask for 5 cm wide lines, preferably white or black. The floor should be green, blue or terracotta in a single colour that stands out from the walls."),
    ("What is the difference between a stepped and a crystal padel court?", "The playing area is the same 20 x 10 m. On a stepped court the side glass is 3 m high for 2 m, then 2 m high for 2 m; a crystal court keeps 3 m of glass for the full 4 m from each back wall. Both are allowed by the FIP rules."),
    ("Is a padel court smaller than a tennis court?", "Yes. A padel court is 20 x 10 m (200 square metres). A tennis doubles court is 23.77 x 10.97 m (about 261 square metres), so padel is about three quarters of the area, before counting the space tennis needs around the lines."),
    ("How much space do you need to build a padel court?", "LTA Padel's 2025 guidance asks for an enclosure of at least 20.8 x 10.8 m for one court (the 20 x 10 m court plus its frame), and about 11.5 m of extra width for each court built side by side. Add room for access paths and, indoors, at least 6 m of clear height."),  # 3 Dec run 40 (PS1)
    # 21 Dec 2026 striking distance 2nd pass
    # 27 Dec 2026 striking distance 3rd pass: printable plan
    ("Can I download a padel court dimensions drawing?", "Yes. The plan maker on this page draws the court with every FIP measurement in metres, feet or both. Download it as SVG (for CAD or design apps) or PNG, or print it. It is free and works on your phone."),
    ("What scale should I print a padel court plan at?", "Print the plan on A4 landscape at 100% (no 'fit to page') and the top view is 1:100: the 20 m court is 20 cm long and 10 cm wide on the paper, so 1 cm equals 1 m. The side view is at 1:200."),
    ("How many square feet is a padel court?", "About 2,153 sq ft (200 m²) inside the walls. With the frame, one court needs an enclosure of about 20.8 x 10.8 m (68 ft 3 in x 35 ft 5 in), or about 2,418 sq ft, before paths and run-off."),
    ("How do I mark out padel court lines from a plan?", "Mark the net line halfway along the side walls (10 m from each back wall), then each service line 3.05 m from its back wall and the centre line 5 m from each side wall. Lines are 5 cm wide, so always measure to the same edge, and check both diagonals match (22.36 m) before you paint."),
    ("How far is it from the net to the back wall in padel?", "10 m (32 ft 10 in): 6.95 m from the net to the service line, then 3.05 m from the service line to the back wall. From the middle of the net to a back corner it is 11.18 m (36 ft 8 in)."),
    ("How can you check the net height without a tape measure?", "Stand two padel rackets end to end at the middle of the net. The FIP allows a racket up to 45.5 cm long, so two full-length rackets reach 91 cm and the top of the net should be about 3 cm below that (0.88 m). At the posts it should be about 1 cm above (0.92 m). Measure your own racket first, as some are shorter."),
    ("How long is a padel court from corner to corner?", "22.36 m (73 ft 4 in) inside the walls. That is 2.36 m longer than the 20 m straight down the court, so a cross-court ball has about 12% more room."),
    ("How thick is the glass on a padel court?", "In the UK, the LTA's 2025 guidance gives 10 mm toughened glass for indoor courts and 12 mm for outdoor courts. The FIP rulebook gives no thickness: it sends builders to its separate court approval document, so check with your own federation."),
]
page("court-dimensions.html", "Padel Court Dimensions: Size in Metres and Feet (FIP 2026)",
     "Padel court dimensions: 20 x 10 m (65 ft 7 in x 32 ft 10 in), 6.95 m service line, 0.88 m net, 4 m walls. Full m + ft table and a printable 1:100 court plan.", court, court_faq, "Court dimensions")

# ---------------- LEVEL CALCULATOR ----------------
LVQ = [
    ("rally", "1. How long are your rallies?", [(1, "A few shots, then someone misses"), (2, "5 to 10 shots at a slow pace"), (3, "Long rallies at a medium pace"), (4.5, "Long, fast rallies with few easy mistakes")]),
    ("serve", "2. How are your serve and return?", [(1, "Still learning a legal serve"), (2, "The serve goes in; I return it softly"), (3.5, "I aim my serve and return low or with a lob"), (4.5, "I use spin and pick the target on purpose")]),
    ("glass", "3. What happens when the ball comes off the back glass?", [(1, "I try to hit it before it reaches the glass"), (2.5, "I can return easy balls off the back glass"), (3.5, "I'm happy with back and side glass, including the corner"), (5, "I attack off the glass, even after two walls")]),
    ("net", "4. How do you play at the net?", [(1.5, "I mostly stay at the back"), (2.5, "I can block a volley back"), (3.5, "I volley deep or at an angle on purpose"), (4.5, "I win points at the net and set the pace")]),
    ("over", "5. What do you do with a lob over your head?", [(1.5, "Let it bounce, or miss it"), (2.5, "A basic flat overhead or smash"), (3.5, "A bandeja to keep my place at the net"), (5, "Bandeja, víbora or a smash out of the court, picked for the ball")]),
    ("tact", "6. How do you play with your partner?", [(1, "Still learning where to stand"), (2.5, "We move up and back together most of the time"), (3.5, "We lob to win the net and target the weaker side"), (4.5, "We build points with a plan and read the other pair")]),
    ("comp", "7. What kind of padel do you play?", [("social", "Friendly games only"), ("club", "Club leagues or Americano nights"), ("tour", "Regular tournaments"), ("nat", "Nationally ranked"), ("pro", "Professional tour")]),
]
def lvq(name, title, opts):
    b = "".join(f'<button type="button" class="opt" data-v="{val}" aria-pressed="false">{e(lab)}</button>' for val, lab in opts)
    return f'<div class="q"><h3>{e(title)}</h3><div class="opts" data-lv="{name}" role="group" aria-label="{e(title)}">{b}</div></div>'
lvl = f'''<header class="hero"><div class="wrap"><h1>What is my padel level?</h1>
<p class="lead">Answer seven quick questions about your game. You get an estimated level from 1 to 7, what it means, and the one thing to work on next. Free and private: your answers stay on this device.</p>
{quick("Padel levels run from 0 or 1 (complete beginner) to 7 (professional). Most club players are between 2 and 4.5: about 1 to 2.5 if you are new, 3 to 3.5 if you can rally and use the back glass, 4 to 4.5 if you play a reliable bandeja and think about tactics, and 5 or more if you play regular tournaments. On Playtomic, your level then moves up or down after each competitive match.")}</div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="lvquiz">
<div class="card">
{"".join(lvq(*x) for x in LVQ)}
<div class="btns" style="margin-top:0"><button class="btn ghost sm" type="button" id="lv-reset">Clear my answers</button></div>
</div>
<aside class="result" id="lv-result" aria-live="polite"></aside>
</div></section>
{AD.format("level-mid")}
<section><div class="wrap"><div class="sh"><h2>What do padel levels 1 to 7 mean?</h2><p class="muted">A general guide. Each club or app words it a little differently.</p></div><div class="grid">
<div class="card"><span class="pill b">1 to 2.5</span><h3 style="margin-top:10px">Beginner</h3><p>You are learning the serve, the scoring and how the ball comes off the glass. Rallies are short. Most new players move up quickly here.</p></div>
<div class="card"><span class="pill b">3 to 3.5</span><h3 style="margin-top:10px">Improver</h3><p>You can rally, use the back glass on easy balls and move with your partner. Many tennis and squash players start around here.</p></div>
<div class="card"><span class="pill i">4 to 4.5</span><h3 style="margin-top:10px">Intermediate</h3><p>You control the court, play a bandeja, defend the corners and think about tactics. This is a strong club player.</p></div>
<div class="card"><span class="pill a">5 to 5.5</span><h3 style="margin-top:10px">Advanced</h3><p>You play tournaments, build points on purpose and rarely give away easy errors. Ranked players often sit at 5.5 and up.</p></div>
<div class="card"><span class="pill a">6 to 7</span><h3 style="margin-top:10px">Elite</h3><p>Semi-professional and professional players. Pros are rated by the FIP world ranking instead: see the <a href="{href("padel-rankings.html")}">padel rankings and how pro points work</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Why does your padel level matter?</h2></div><div class="grid">
<div class="card"><h3>Better matches</h3><p>Games are most fun when all four players are close in level. Booking apps use levels to suggest open matches for you.</p></div>
<div class="card"><h3>Different scales</h3><p>Not every system is the same. Playtomic uses 0 to 7 and moves your level after each rated match. The LTA in the UK uses 1.0 to 7.0. A 3 in one place may not be a 3 in another.</p></div>
<div class="card"><h3>Your real level comes from results</h3><p>A quiz gives you a starting point. Rated matches, or a coach watching you play, give a truer number over time.</p></div>
<div class="card"><h3>Running a social night?</h3><p>Ask players for a rough level, then use our <a href="{href("americano.html")}">Mexicano generator</a>: it pairs people with similar scores as the night goes on.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How does the Playtomic level work?</h2><p class="muted">From Playtomic's help pages, checked {e(UPDATED)}. Apps change their rules, so check the app if something looks different.</p></div><div class="grid">
<div class="card"><span class="pill b">Start</span><h3 style="margin-top:10px">One questionnaire</h3><p>When you join, a short set of questions about your experience gives your starting level on a 0 to 7 scale. You can only do it once.</p></div>
<div class="card"><span class="pill b">Moves</span><h3 style="margin-top:10px">Results against expectations</h3><p>After a competitive match, the app compares each team's average level with the result. Beat a stronger pair and you go up more; lose to a weaker pair and you go down more. Even a draw can move levels.</p></div>
<div class="card"><span class="pill i">Reliability</span><h3 style="margin-top:10px">Big jumps at first</h3><p>Each level has a reliability figure. When it is low, your level moves a lot after each match. As you play more competitive matches it rises and the changes get smaller. You can't change it yourself.</p></div>
<div class="card"><span class="pill i">Casual</span><h3 style="margin-top:10px">Not every match counts</h3><p>Only competitive matches with an accepted, valid score count. Pick "casual" when you book if you just want a friendly game that won't touch your level.</p></div>
<div class="card"><span class="pill a">Fix it</span><h3 style="margin-top:10px">Levelling session</h3><p>Certified clubs can run a levelling session with a coach, which sets your level and puts its reliability at 50%. Useful if your starting level was far off.</p></div>
<div class="card"><span class="pill a">Fix it</span><h3 style="margin-top:10px">10-Match Challenge</h3><p>If your reliability is 85% or more and you think your level is wrong, you can opt in to 10 competitive matches where changes count 2, 3 or 4 times. You can't stop once you start, and you can repeat it after 3 months.</p></div>
</div></div></section>
<section style="padding-top:0" id="scales"><div class="wrap"><div class="sh"><h2>Padel level scales compared: LTA 1.0 to 7.0 vs MATCHi 1 to 10</h2><p class="muted">Different apps and federations use different numbers. Pick your level on one scale to see the closest level on the other, matched by the descriptions each system publishes.</p></div>
<div class="card" id="lvconv"><label for="lvc-pick" style="font-weight:700">My level is</label> <select class="search" id="lvc-pick" style="max-width:340px;margin-top:6px"><optgroup label="MATCHi (1 to 10)"><option value="m1">MATCHi 1 (Newcomer)</option><option value="m2">MATCHi 2 (Beginner)</option><option value="m3">MATCHi 3 (Beginner +)</option><option value="m4">MATCHi 4 (Intermediate -)</option><option value="m5">MATCHi 5 (Intermediate)</option><option value="m6">MATCHi 6 (Intermediate +)</option><option value="m7">MATCHi 7 (Advanced)</option><option value="m8">MATCHi 8 (Advanced +)</option><option value="m9">MATCHi 9 (Semi-professional)</option><option value="m10">MATCHi 10 (Professional)</option></optgroup><optgroup label="LTA Padel Rating (1.0 to 7.0)"><option value="l1.0">LTA 1.0</option><option value="l2.0">LTA 2.0</option><option value="l2.5">LTA 2.5</option><option value="l3.0">LTA 3.0</option><option value="l3.5">LTA 3.5</option><option value="l4.0">LTA 4.0</option><option value="l4.5">LTA 4.5</option><option value="l5.0">LTA 5.0</option><option value="l5.5">LTA 5.5</option><option value="l6.0">LTA 6.0</option><option value="l6.5">LTA 6.5</option><option value="l7.0">LTA 7.0</option></optgroup></select>
<p id="lvc-out" style="font-weight:700;margin:12px 0 0" aria-live="polite"></p></div>
<div class="tbl" style="margin-top:14px"><table id="lvc-t"><thead><tr><th>MATCHi</th><th>LTA rating</th><th>MATCHi name</th><th>What it looks like (our summary)</th></tr></thead><tbody><tr data-m="1" data-l="1.0"><td>1</td><td>1.0</td><td>Newcomer</td><td>Still getting the ball in play; learning the rules and scoring</td></tr><tr data-m="2" data-l="2.0"><td>2</td><td>2.0</td><td>Beginner</td><td>Gets the ball over the net, little direction or control yet</td></tr><tr data-m="3" data-l="2.5"><td>3</td><td>2.5</td><td>Beginner +</td><td>Slow rallies with basic shots; first volleys; overheads are hard</td></tr><tr data-m="4" data-l="3.0"><td>4</td><td>3.0</td><td>Intermediate -</td><td>Fairly consistent; starts using the glass and thinking about position</td></tr><tr data-m="5" data-l="3.5 to 4.0"><td>5</td><td>3.5 to 4.0</td><td>Intermediate</td><td>Serve, return, groundstrokes and volleys work; covers the court, basic tactics</td></tr><tr data-m="6" data-l="4.5"><td>6</td><td>4.5</td><td>Intermediate +</td><td>Good control and court cover; comfortable off the glass; local tournaments</td></tr><tr data-m="7" data-l="5.0"><td>7</td><td>5.0</td><td>Advanced</td><td>Experienced tournament player; solid defence; regional events</td></tr><tr data-m="8" data-l="5.5"><td>8</td><td>5.5</td><td>Advanced +</td><td>Steady pressure, more winners than easy errors; nationally ranked</td></tr><tr data-m="9" data-l="6.0"><td>9</td><td>6.0</td><td>Semi-professional</td><td>Strong at every shot; ranked outside the pro top 250 men or top 150 women</td></tr><tr data-m="10" data-l="6.5 to 7.0"><td>10</td><td>6.5 to 7.0</td><td>Professional</td><td>Pro ranking: top 250 men or top 150 women (7.0: top 150 men or top 50 women)</td></tr></tbody></table></div>
<p class="muted" style="margin-top:12px">This is our rough match by description, not an official conversion: neither MATCHi nor the LTA publishes one. Playtomic uses 0 to 7 and moves your level after each competitive match (see below), so it lines up best with match results, not descriptions. Sources, checked 29 Nov 2026: MATCHi "Skill level system" (matchi.se/levels), LTA "What is my padel rating?" (1.0 to 7.0 self-rating in Beginner, Intermediate and Advanced groups), Playtomic "Padel levels". Our own quiz above uses a 1 to 7 scale close to the LTA one.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which skills match which level?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Level</th><th scope="col">You can usually</th><th scope="col">Work on next</th></tr></thead><tbody>
<tr><td>1 to 2.5</td><td>Serve legally, rally slowly, return easy balls</td><td><a href="{href("wall-rules.html")}">The back glass</a> and <a href="{href("rules.html")}">the rules</a></td></tr>
<tr><td>3 to 3.5</td><td>Rally, play easy balls off the glass, move with your partner</td><td><a href="{href("positioning.html")}">Positioning</a> and the bandeja</td></tr>
<tr><td>4 to 4.5</td><td>Bandeja, corners, volleys with direction</td><td><a href="{href("bandeja-vs-vibora.html")}">Picking the right overhead</a></td></tr>
<tr><td>5 to 5.5</td><td>Víbora, attack off the glass, build points on purpose</td><td>Fewer errors under pressure</td></tr>
<tr><td>6 to 7</td><td>Semi-pro and pro play</td><td>You know already</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">A general guide in our own words. Playtomic, the LTA and other systems each describe their levels a little differently.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>What to work on next</h3><p>Three priorities for your level, plus the tools to use: <a href="{href("padel-improvement-guide.html")}">level-by-level improvement guide</a>.</p></div>
<div class="card"><h3>Practise your weak spot</h3><p>Turn your "work on next" into a timed session with the <a href="{href("drills.html")}">drills planner</a>.</p></div>
<div class="card"><h3>Learn the overheads</h3><p>The step from 3.5 to 4.5 is mostly about overheads. Try the <a href="{href("bandeja-vs-vibora.html")}">bandeja vs víbora chooser</a>.</p></div>
<div class="card"><h3>Match your racket</h3><p>Your level changes which racket suits you. Try the <a href="{href("racket-finder.html")}">racket finder</a>.</p></div>
</div></div></section>'''
lvl_faq = [
    ("What padel level am I?", "Most people who play for fun sit between 1 and 4 on a 1 to 7 scale. Beginners are 1 to 2.5, improvers 3 to 3.5, strong club players 4 to 4.5, and tournament players 5 and up. Answer the questions on this page for your estimate."),
    ("What is a good padel level?", "There is no bad level. As a rough guide, a 3 can enjoy long rallies, a 4 is a solid club player and a 5 plays regular tournaments."),
    ("How does the Playtomic level work?", "Playtomic uses a 0 to 7 scale. You start with a level from a short questionnaire, then it goes up or down after each competitive match, based on the result and the average level of each team. Beating stronger players moves you up more."),
    ("Why did my Playtomic level change so much?", "When your level's reliability is low, usually because you haven't played many competitive matches, each result moves it a lot. The changes get smaller as reliability rises."),
    ("Do friendly matches change my Playtomic level?", "Not if you choose a casual match. Only competitive matches with an accepted, valid score change your level."),
    ("Can I change my Playtomic level?", "You can't edit reliability yourself. Options are a levelling session at a certified club, which sets your level, or the 10-Match Challenge if your reliability is 85% or higher."),
    ("How do MATCHi levels compare to the LTA padel rating?", "There is no official conversion. Matched by their descriptions, MATCHi 1 to 4 is roughly LTA 1.0 to 3.0, MATCHi 5 is about 3.5 to 4.0, MATCHi 6 is about 4.5, MATCHi 7 about 5.0, MATCHi 8 about 5.5 and MATCHi 9 to 10 is semi-pro to pro (6.0 to 7.0). Use the converter on this page."),
    ("What is the LTA padel rating?", "A self-rating from 1.0 to 7.0 in half steps, grouped into Beginner (1.0 to 3.0), Intermediate (3.5 to 5.0) and Advanced (5.5 to 7.0). You pick the statement that fits your game; 6.0 and up is semi-professional or professional."),
    ("What is MATCHi level 5 in padel?", "Intermediate: your serve, return, groundstrokes and volleys work well, but overheads still need work and tactics are just starting. That is roughly 3.5 to 4.0 on the LTA scale."),
    ("Is this calculator an official rating?", "No. It's a free estimate to help you pick games and know what to practise. Clubs, apps and federations each run their own rating systems."),
    ("What level is a tennis player starting padel?", "Many good tennis or squash players start around 3 to 3.5, because they already hit the ball well. Learning the glass and the net game usually takes a few months."),
    ("How do I move up a level?", "Fix the weakest part of your game first, as it costs you the most points. For most players that means getting comfortable with the back glass and learning the bandeja."),
]
page("level-calculator.html", "Padel Level Calculator: What Is My Padel Level (1 to 7)? | Padel Glass Box",
     "What is my padel level? Answer 7 quick questions for an estimated level from 1 to 7, what each level means, how Playtomic levels work and what to practise.", lvl, lvl_faq, "Level calculator")

# ---------------- GOLDEN POINT vs STAR POINT ----------------
deuce = f'''<header class="hero"><div class="wrap"><h1>Golden point, Star Point or advantage?</h1>
<p class="lead">Padel has three ways to finish a game at 40-40. Play the same points through all three below and watch how each one decides the game.</p></div></header>
<section style="padding-top:10px"><div class="wrap"><div class="score" id="deuce">
<div class="score-top"><p style="margin:0;font-weight:700">The score is 40-40. Who wins the next point?</p><div class="btns" style="margin:0"><button class="btn sm" type="button" id="dz-rand">Play a random game</button><button class="btn sm" type="button" id="dz-reset">Back to 40-40</button></div></div>
<div class="teams dz-btns"><button class="btn lime" type="button" data-w="0">Team A wins the point</button><button class="btn lime" type="button" data-w="1">Team B wins the point</button></div>
<div class="dz-log" id="dz-log" aria-live="polite"></div>
<div class="dz-cols">
<div class="dz" data-f="adv"><h3>Advantage</h3><b class="dz-s">40-40</b><p class="dz-m">Deuce</p></div>
<div class="dz" data-f="golden"><h3>Golden point</h3><b class="dz-s">40-40</b><p class="dz-m">Next point wins</p></div>
<div class="dz" data-f="star"><h3>Star Point</h3><b class="dz-s">40-40</b><p class="dz-m">First deuce</p></div>
</div></div>
<p class="muted" style="margin-top:14px">Want to use it in a real match? Our <a href="{href("score.html")}">score keeper</a> has all three formats.</p>
</div></section>
{AD.format("deuce-mid")}
<section><div class="wrap"><div class="sh"><h2>How each format works</h2></div><div class="grid">
<div class="card"><span class="pill i">Classic</span><h3 style="margin-top:10px">Advantage</h3><p>At 40-40 (deuce) you need to win two points in a row. Win one and you have the advantage; lose the next and it is deuce again. It can go on for a long time.</p></div>
<div class="card"><span class="pill b">Quickest</span><h3 style="margin-top:10px">Golden point</h3><p>At 40-40 one point decides the game. The receiving pair chooses who receives: the player on the right side or the left. Very common in club games and social padel.</p></div>
<div class="card"><span class="pill a">New in 2026</span><h3 style="margin-top:10px">Star Point</h3><p>At the first deuce you play advantage. If it comes back to 40-40, you play advantage once more. If it comes back to 40-40 a third time, one deciding point, the Star Point, wins the game. The receiving pair chooses the side for that point.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Side by side</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col"></th><th scope="col">Advantage</th><th scope="col">Golden point</th><th scope="col">Star Point</th></tr></thead><tbody>
<tr><td>Points after 40-40 (most)</td><td>No limit</td><td>1</td><td>5</td></tr>
<tr><td>Longest game from 0-0</td><td>No limit</td><td>7 points</td><td>11 points</td></tr>
<tr><td>Can you win from advantage?</td><td>Yes</td><td>No advantage</td><td>Yes, twice</td></tr>
<tr><td>Deciding point?</td><td>No</td><td>At the first deuce</td><td>At the third deuce</td></tr>
<tr><td>Who picks the receiving side</td><td>Normal order</td><td>Receiving pair</td><td>Receiving pair</td></tr>
<tr><td>Where you see it</td><td>Classic matches and some leagues</td><td>Many clubs and social games</td><td>Pro tours and many sanctioned events since 2026</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Who uses which</h2></div><div class="grid">
<div class="card"><h3>Professional padel</h3><p>The International Padel Federation (FIP) approved Star Point in late 2025. From 2026 it is used on Premier Padel, the FIP Tour, FIP Promises and the FIP Beyond amateur events. You can see it at the <a href="{href("premier-padel-mexico-major.html")}">Mexico Major 2026</a>.</p></div>
<div class="card"><h3>National events</h3><p>Some federations follow the pro tours. In the US, USPA-sanctioned tournaments use Star Point from January 2026. Always check the event's own rules.</p></div>
<div class="card"><h3>Your club game</h3><p>Friendly games can use any of the three. Golden point keeps games short when court time is tight. Agree on one before the first serve, so nobody argues at 40-40.</p></div>
<div class="card"><h3>Tie-breaks</h3><p>None of this changes the tie-break. At 6-6 you play to 7 points with a two-point lead. See who serves each point on our <a href="{href("tie-break.html")}">tie-break page</a>.</p></div>
</div></div></section>'''
deuce_faq = [
    ("What is the Star Point in padel?", "A deuce format used from 2026. You play advantage twice. If the game reaches 40-40 a third time, one deciding point, the Star Point, wins the game."),
    ("What is the golden point in padel?", "At 40-40 one point decides the game. The receiving pair chooses which player receives it, and whoever wins the point wins the game."),
    ("Who chooses the side on the golden point?", "The receiving pair. They pick whether the player on the right or the left receives the serve. The same applies to the Star Point."),
    ("Is golden point still used in padel?", "Yes. Many clubs and social games still use it, as it keeps games short. Professional tours moved to Star Point in 2026."),
    ("How many points can a game last with Star Point?", "At most 5 points after the first 40-40, so 11 points in total from 0-0. With classic advantage there is no limit."),
    ("Which deuce format should we use in a friendly game?", "Any of the three is fine. Golden point is quickest, advantage is the most traditional, and Star Point matches the pro game. Just agree before you start."),
]
page("golden-point-star-point.html", "Golden Point vs Star Point vs Advantage in Padel, Explained | Padel Glass Box",
     "How padel games end at 40-40: classic advantage, golden point and the new 2026 Star Point. Try all three on an interactive deuce simulator.", deuce, deuce_faq, "Golden point vs Star Point")


# 27 Dec 2026 striking distance 2nd pass: when to go to the net (#net-when) + formations (#formations)
POS_GTN_OPP = [("net", "Both at the net"), ("back", "Both at the back")]
POS_GTN_SHOT = [("lob", "Deep lob or deep ball"), ("short", "Short lob or a floating ball"), ("feet", "Low, soft ball at their feet"), ("drive", "Hard, flat drive")]
POS_GTN = {
 "net|lob": ("go", "Go up together", "The ball passed over the net players and lands deep, near their back glass, so they have to turn and run. Walk in side by side as soon as you see it pass their rackets, and stop about 2 m from the net with a split step as they hit."),
 "net|short": ("stay", "Stay back and defend", "A lob that lands near the service line is an easy overhead for them. Stay about 1 m in front of your back glass, in line with your partner, and get ready for a bandeja or a smash."),
 "net|feet": ("wait", "Take a few steps, then read it", "A low ball makes the net players volley upwards. Step in and split step as they hit: if they lift it, keep going and volley; if they keep it low and deep, stop where you are. If your ball sat up, stay back: they can volley down at you."),
 "net|drive": ("stay", "Stay back", "A hard ball at two net players usually comes back even faster, before you can cross no man's land. Stay back and wait for a deep lob or a low ball to move in."),
 "back|lob": ("go", "Take the net first", "A deep ball pushes them onto their back glass. While they play it off the glass, walk in with your partner and take the net before they do."),
 "back|short": ("stay", "Stay back", "A short, floating ball lets them step in and attack it, or come to the net themselves. Stay back with your partner and play the next ball deep."),
 "back|feet": ("wait", "Read, then decide", "A short ball pulls them forward from the glass. If they arrive late and have to lift it, move up together. If they reach it early, stay back: they can now attack or take the net."),
 "back|drive": ("wait", "Come in only if it reaches their glass", "If the drive goes deep and they must play it off the back glass, move in together. If they take it early in front of the glass, stay where you are and keep the ball deep."),
}
POS_GTN_PILL = {"go": "Go to the net", "wait": "Read, then decide", "stay": "Stay back"}
_pos_gtn_rows = "".join(f'<tr><td>{e(ol)}</td><td>{e(sl)}</td><td><b>{e(POS_GTN_PILL[POS_GTN[o+"|"+k][0]])}</b>: {e(POS_GTN[o+"|"+k][1])}</td></tr>' for o, ol in POS_GTN_OPP for k, sl in POS_GTN_SHOT)
def _pos_bq(name, title, opts, on):
    b = "".join(f'<button type="button" class="opt" data-v="{val}" aria-pressed="{"true" if val == on else "false"}">{e(lab)}</button>' for val, lab in opts)
    return f'<div class="q"><h3>{e(title)}</h3><div class="opts" data-gtn="{name}" role="group" aria-label="{e(title)}">{b}</div></div>'
POS_NET_WHEN = f'''<section style="padding-top:0" id="net-when"><div class="wrap"><div class="sh"><h2>When should you go to the net in padel?</h2><p class="muted">Quick answer: go to the net after a shot that takes time away from the other pair, most often a deep lob that passes over the net players, and go together with your partner. After a short or floating ball, stay back and defend. Stop about 2 m from the net, not on it.</p></div>
<div class="quiz" id="gtn" data-g='{e(json.dumps({k: list(v) for k, v in POS_GTN.items()}, ensure_ascii=False))}'>
<div class="card"><h3 style="font-size:1.2rem;margin-bottom:4px">Can we go to the net now?</h3><p class="muted" style="margin-top:0">You and your partner are at the back. Pick where the other pair is and the shot you just played.</p>
{_pos_bq("opp", "Where is the other pair?", POS_GTN_OPP, "net")}
{_pos_bq("shot", "What shot did your pair just play?", POS_GTN_SHOT, "lob")}
{_pos_bq("pt", "Where is your partner?", [("back", "Back, in line with me"), ("up", "Already moving forward")], "back")}</div>
<aside class="result" id="gtn-out" aria-live="polite"><span class="pill b" id="gtn-pill">Go to the net</span><h2 id="gtn-h" style="margin-top:10px">Go up together</h2><p id="gtn-p"></p><p id="gtn-t" class="wr-src"></p></aside></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption class="muted" style="text-align:left;padding:10px 0">All 8 cases from the helper above</caption><thead><tr><th scope="col">The other pair</th><th scope="col">Your shot</th><th scope="col">What to do next</th></tr></thead><tbody>{_pos_gtn_rows}</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>The shot first, then the run</h3><p>Start moving when you see your ball is good, not before. Watch your partner's shot: a high, deep lob is your signal to move, a short one is your signal to stay.</p></div>
<div class="card"><h3>Both go, or nobody goes</h3><p>If one of you cannot follow, say so with one word ("stay"). Going up alone leaves a gap through the middle and a ball at the net player's feet.</p></div>
<div class="card"><h3>Arrive balanced</h3><p>Use short, quick steps, not a sprint, and split step as the other pair hits. Stopping a little short of your spot is better than arriving fast and off balance.</p></div>
</div></div></section>
<section style="padding-top:0" id="formations"><div class="wrap"><div class="sh"><h2>Both at the net, both at the back or one up one back?</h2><p class="muted">The three formations you will see in a padel match, and when each one makes sense.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Formation</th><th scope="col">When you use it</th><th scope="col">Strength</th><th scope="col">Weak spot</th></tr></thead><tbody>
<tr><td><b>Both at the net</b></td><td>After a deep lob or a ball that forces a weak reply</td><td>The attacking position: winners mostly come from the net</td><td>Lobs over you: go back together when one passes you</td></tr>
<tr><td><b>Both at the back</b></td><td>When you are lobbed, after a short ball, and while receiving</td><td>Time to use the glass and lob your way back to the net</td><td>You cannot win many points from here: look for the next deep lob</td></tr>
<tr><td><b>One up, one back</b></td><td>Only for a moment, while the pair is moving</td><td>None worth keeping: it is a stage between the other two</td><td>A big gap on the diagonal and through the middle, and the net player is open at the feet</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Sources, read 27 Dec 2026: Padel Browser "How to take the net in padel (subida)" (19 Oct 2026: deep cross-court lob as the main way up, stay back after a short lob, "go together, or neither goes", split step as the opponent hits; it reports a study by Muñoz and colleagues of 416 baseline-to-net moves in men's matches, where 60.6% of them came after a lob) and "Padel doubles strategy for beginners" (14 Apr 2026: about 2 m from the net, about 1 m from the back glass, move forward together after a quality shot, one up one back only for a short time); LTA Padel "Lobs" (a deep lob bounces just past the service line and before the back glass and lets you move forward); Wilson "Key tactics of padel" (lob from the back to win the net back). The 8 cases and the formation table are our own summary of this coaching advice, not rules.</p>
<p class="muted" style="margin-top:10px">How to hit the lob that gets you there: <a href="{href("padel-lob.html")}#height">padel lob height</a>. After the return of serve: <a href="{href("padel-return-of-serve.html")}#after">go up or stay back</a>. When the lob comes back over you: <a href="{href("padel-defence.html")}">how to defend</a>.</p></div></section>
'''
pos_faq_net = [
    ("When should you go to the net in padel?", "After a shot that takes time away from the other pair: a deep lob over the net players, or a deep ball they must play off their back glass. Move up together with your partner and stop about 2 m from the net. After a short or floating ball, stay back."),
    ("What is the best shot to take the net in padel?", "The deep lob, ideally cross-court, landing past the service line and before the back glass. It makes the net players turn and run, which gives you and your partner time to walk in together."),
    ("Is one up, one back OK in padel?", "Only for a moment while you are moving. Held for longer it leaves a gap on the diagonal and through the middle, and the net player is easy to hit at the feet. Move up and back as a pair."),
    ("Should beginners go to the net in padel?", "Yes, after a good deep lob, even if your volleys are not strong yet. Most points are won from the net. Stay back after a short or weak ball, and always go up with your partner, never alone."),
]
# ---------------- POSITIONING ----------------
# Court drawn top-down, 30 px per metre, 20 px padding. Your team at the bottom.
def _m(x, y): return 20 + x * 30, 20 + y * 30
POS_SVG = '''<svg viewBox="0 0 340 640" id="pos-court" role="img" aria-label="Top view of a padel court showing where the four players stand">
<defs><marker id="pos-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#e8f84a"/></marker></defs>
<rect x="20" y="20" width="300" height="600" fill="#1e46c8"/>
<rect x="20" y="20" width="300" height="600" fill="none" stroke="#9cc4ea" stroke-width="8" opacity=".55"/>
<path d="M20 111.5h300M20 528.5h300M170 111.5v417" stroke="#fff" stroke-width="2"/>
<path d="M14 320h312" stroke="#e4eef6" stroke-width="5"/>
<g id="pos-zones"></g><g id="pos-arrows"></g><g id="pos-players"></g>
</svg>'''
pos = f'''<header class="hero"><div class="wrap"><h1>Where to stand in padel.</h1>
<p class="lead">Where to stand in padel for every moment of the point: serving, receiving, at the net and in defence. Pick a moment to see all four players on the court, then test yourself with the position trainer. Your team is at the bottom: you on the left, your partner on the right.</p>
{quick("In padel, stand about 2 to 2.5 metres from the net when you attack, and about 1 to 1.5 metres in front of the back glass when you defend or receive. Move up and back together with your partner, about 3 metres apart, both shading towards the side the ball is on, and never stop between the service line and the net while an opponent is hitting. Go to the net together after a deep lob, and stay back after a short one.", "27 December 2026")}</div></header>
<section style="padding-top:10px"><div class="wrap">
<div class="opts" id="pos-pick" role="group" aria-label="Choose a situation" style="margin-bottom:12px">
<button class="opt" type="button" data-s="serve" aria-pressed="true">Your team serves</button>
<button class="opt" type="button" data-s="receive" aria-pressed="false">You receive</button>
<button class="opt" type="button" data-s="net" aria-pressed="false">Both at the net</button>
<button class="opt" type="button" data-s="back" aria-pressed="false">Both at the back</button>
<button class="opt" type="button" data-s="lob" aria-pressed="false">Lobbed at the net</button>
<button class="opt" type="button" data-s="split" aria-pressed="false">One up, one back</button>
</div>
<div class="dim-bar" id="pos-side-bar"><span class="muted" style="font-weight:600">The ball is on</span><div class="seg" id="pos-side" role="group" aria-label="Which side the ball is on"><button type="button" data-v="L" aria-pressed="true">Your side</button><button type="button" data-v="R" aria-pressed="false">Your partner's side</button></div></div>
<div class="rules-layout" style="margin-top:14px">
<div class="court-art" style="max-width:400px;margin-inline:auto;width:100%">{POS_SVG}
<p class="pos-key"><span><i style="background:#e8f84a"></i>You</span><span><i style="background:#fff"></i>Partner</span><span><i style="background:#ff8a5c"></i>Opponents</span><span><i class="ball"></i>Ball</span></p></div>
<aside class="card zpanel" id="pos-panel" aria-live="polite"></aside>
</div></div></section>
{AD.format("pos-mid")}
<section id="pos-trainer"><div class="wrap"><div class="sh"><h2>Position trainer: tap where you would stand</h2><p class="muted">Seven real match moments. Read the situation, then tap the court where you (yellow) should be. The trainer shows the good zone, how far off you were in metres and why. Your best score is saved on this device only.</p></div>
<div class="rules-layout">
<div class="court-art" style="max-width:400px;margin-inline:auto;width:100%"><svg viewBox="0 0 340 640" id="pt-court" role="img" aria-label="Padel court: tap where you would stand" style="cursor:crosshair;touch-action:manipulation">
<rect x="20" y="20" width="300" height="600" fill="#1e46c8"/>
<rect x="20" y="20" width="300" height="600" fill="none" stroke="#9cc4ea" stroke-width="8" opacity=".55"/>
<path d="M20 111.5h300M20 528.5h300M170 111.5v417" stroke="#fff" stroke-width="2"/>
<path d="M14 320h312" stroke="#e4eef6" stroke-width="5"/>
<text x="326" y="533" text-anchor="end" fill="#c9d6fb" font-family="sans-serif" font-size="11">service line</text>
<text x="326" y="314" text-anchor="end" fill="#c9d6fb" font-family="sans-serif" font-size="11">net</text>
<g id="pt-zone"></g><g id="pt-players"></g><g id="pt-tap"></g>
</svg></div>
<aside class="card zpanel" aria-live="polite">
<p class="muted" id="pt-step" style="margin:0 0 6px">Moment 1 of 7</p>
<h3 id="pt-q">Loading…</h3>
<p id="pt-fb" class="muted">Tap the court where you would stand.</p>
<div class="btns" style="margin-top:12px"><button class="btn sm" type="button" id="pt-next" disabled>Next moment</button><button class="btn sm" type="button" id="pt-again">Start again</button></div>
<p id="pt-score" class="wr-src" style="margin-top:12px"></p>
</aside></div>
<p class="muted" style="margin-top:12px">Zones use coaching rules of thumb from the sources below, not rules. Taller or faster players can stand a little closer to the net; against a strong lobber, stand a little further back.</p>
</div></section>
<section><div class="wrap"><div class="sh"><h2>What are the habits of good padel positioning?</h2></div><div class="grid">
<div class="card"><h3>Move as a pair</h3><p>Imagine a rope of about 3 metres between you and your partner. When one moves up, back or across, the other follows. Gaps open when you move on your own.</p></div>
<div class="card"><h3>Win the net</h3><p>Most points are won at the net. Stand about 2 to 2.5 metres from it, close enough to volley and far enough back to reach a lob.</p></div>
<div class="card"><h3>Give the glass room</h3><p>When you defend, stand about 1 metre in front of the back glass. Too close and the ball comes off the glass into your body. Too far forward and lobs beat you.</p></div>
<div class="card"><h3>Shade with the ball</h3><p>Both players slide towards the side the ball is on. The player nearer the ball covers the line, the other covers the middle.</p></div>
<div class="card"><h3>Agree on the middle</h3><p>Balls down the middle cause the most mix-ups. By default the player with the forehand in the middle takes them. Call "mine" or "yours" early.</p></div>
<div class="card"><h3>Reset after a lob</h3><p>If a lob goes over you, both players go back together, play a safe shot, then look for the next chance to move forward again.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Should I play on the left or the right side in padel?</h2></div><div class="grid">
<div class="card"><span class="pill i">Right side</span><h3 style="margin-top:10px">The drive side</h3><p>For a right-handed player the forehand is on the outside, near the side wall. This player plays more steady, controlled balls and builds the point.</p></div>
<div class="card"><span class="pill a">Left side</span><h3 style="margin-top:10px">The revés side</h3><p>For a right-handed player the forehand is in the middle. This player takes many middle balls and more of the high balls and smashes, so it is often the more attacking role.</p></div>
<div class="card"><span class="pill b">Mixed hands</span><h3 style="margin-top:10px">One right-hander, one left-hander</h3><p>Many pairs put both forehands in the middle: the left-hander on the right side and the right-hander on the left. Try both ways and see what feels natural.</p></div>
</div>
<p class="muted" style="margin-top:14px">New to the shots named here? See the <a href="{href("shots.html")}">shot library</a>. For court measurements, see the <a href="{href("court-dimensions.html")}">court dimensions</a> page.</p>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How far from the net and the glass should you stand?</h2><p class="muted">Rules of thumb that coaches use, in metres and feet, with the court line nearest to each spot. The service line is 6.95 m from the net and 3.05 m from the back glass (FIP court rules). Adjust for your height, speed and the opponents' lobs.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Moment</th><th scope="col">Where to stand</th><th scope="col">On the court</th><th scope="col">Why</th></tr></thead><tbody>
<tr><td>Volleying at the net</td><td>About 2 to 2.5 m (6.5 to 8 ft) from the net</td><td>Roughly a third of the way from the net to the service line</td><td>Close enough to volley, far enough back to reach a lob</td></tr>
<tr><td>Server's partner at the net</td><td>About 2 m from the net, in the middle of their half</td><td>Same spot as a net player</td><td>Ready to volley the return or cover a lob</td></tr>
<tr><td>Defending at the back</td><td>About 1 to 1.5 m (3 to 5 ft) in front of the back glass</td><td>Between the service line and the glass, a step behind the line</td><td>Room to let the ball come off the glass</td></tr>
<tr><td>Receiving the serve</td><td>About 1 m in front of the back glass, a little towards the side wall</td><td>Behind the service line, on your half</td><td>Most serves bounce and then reach the glass</td></tr>
<tr><td>Receiver's partner</td><td>Back level with the receiver, or at the net if your pair is attacking</td><td>Your own half</td><td>Two at the back is the safe default for beginners</td></tr>
<tr><td>Gap to your partner</td><td>About 3 to 3.5 m (10 to 12 ft), moving together</td><td>Level with each other</td><td>No hole in the middle or down the diagonal</td></tr>
<tr><td>Moving forward</td><td>Never stop between the service line and the net while an opponent hits</td><td>The transition zone ("no man's land")</td><td>Balls at your feet there are very hard to play</td></tr>
<tr><td>After a lob goes over you</td><td>Both back together, then forward again</td><td>Back to the defending spot</td><td>One up and one back leaves the diagonal open</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Coaches do not all give the same numbers: Padel Browser (July 2026) gives 2 to 2.5 m from the net and 1 to 1.5 m off the glass, while Stock Padel (June 2025) suggests 70 cm to 1 m off the glass. We show the common middle ground. Where the ball comes out of the glass for slow, medium and fast balls: <a href="{href("padel-back-glass.html")}">back glass viewer</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What is no man's land in padel?</h2><p>The space between the service line and the net is the transition zone. You have to cross it to reach the net, but it is the worst place to stand still.</p></div><div class="grid">
<div class="card"><h3>Why it hurts</h3><p>From there, a low ball lands at your feet and a lob goes over you. You can neither volley well nor let the ball come off the glass.</p></div>
<div class="card"><h3>Cross it in steps</h3><p>Move forward after a shot that puts the opponents under pressure: a deep lob, a deep bandeja or a serve that forces a weak return. Take a split-step each time an opponent hits.</p></div>
<div class="card"><h3>Cross it together</h3><p>Both players move up at the same time. If only one goes, the pair ends up one up and one back, with a gap down the diagonal.</p></div>
</div>
<p class="muted" style="margin-top:12px">Train the split-step with the <a href="{href("padel-footwork.html")}">footwork trainer</a>.</p></div></section>
{POS_NET_WHEN}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Where can you stand? What the rules say</h2><p class="muted">Positioning is mostly tactics, but a few FIP rules (2026 edition) decide where players may stand and what happens if the serve hits someone.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Question</th><th scope="col">The rule</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>Where must the server stand?</td><td>With a foot behind the service line, between the centre line and the side wall, until the ball is hit. Feet may not touch the service line or the centre line.</td><td style="white-space:nowrap">6.1, 6.3</td></tr>
<tr><td>Where may the receiver stand?</td><td>Anywhere on their side of the court. The serve must bounce in the box before they hit it.</td><td style="white-space:nowrap">3.2, 8.1</td></tr>
<tr><td>Where may the two partners stand?</td><td>Anywhere on their own side, for both the server's partner and the receiver's partner.</td><td style="white-space:nowrap">3.2</td></tr>
<tr><td>The serve hit the server's partner</td><td>Fault.</td><td style="white-space:nowrap">7.1(d)</td></tr>
<tr><td>The serve hit a receiving player before it bounced</td><td>Point to the server.</td><td style="white-space:nowrap">8.5</td></tr>
<tr><td>Can we swap who receives on which side?</td><td>Not during a set or tie-break. The pair chooses at the start of each set and keeps that order.</td><td style="white-space:nowrap">8.2, 8.3</td></tr>
<tr><td>Can we change serving order?</td><td>Only at the start of a new set.</td><td style="white-space:nowrap">6.8</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Source: FIP Rules of Padel, applying from 1 January 2026 (padelfip.com). More detail: <a href="{href("serve-rules.html")}">serve rules checker</a> and <a href="{href("rules.html")}">all padel rules</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Partner calls</h3><p>Who takes the middle ball, and the eight calls good pairs use: <a href="{href("padel-communication.html")}">partner communication</a>.</p></div>
<div class="card"><h3>How much court is yours?</h3><p>About 10 × 5 m each, half of what a tennis singles player covers, and the cross-court diagonal is 22.36 m: <a href="{href("court-sizes-compared.html")}#per-player">court per player compared</a>.</p></div>
<div class="card"><h3>What shot should I play?</h3><p>Test your decisions in 10 drawn match situations with the <a href="{href("padel-tactics.html")}">padel tactics trainer</a>.</p></div>
<div class="card"><h3>Practise it</h3><p>Build a session with net and glass work in the <a href="{href("drills.html")}">padel drills planner</a>.</p></div>
<div class="card"><h3>Left or right?</h3><p>Not sure which side to play? Take the <a href="{href("which-side-padel.html")}">which side quiz</a>, or fix a habit with the <a href="{href("fix-my-padel.html")}">padel problem fixer</a>.</p></div>
<div class="card"><h3>Win the net back</h3><p>Learn the overheads that keep you forward in <a href="{href("bandeja-vs-vibora.html")}">bandeja vs víbora vs smash</a>.</p></div>
<div class="card"><h3>Play off the walls</h3><p>Know what is in and out with the <a href="{href("wall-rules.html")}">wall and fence rules</a>.</p></div>
</div></div></section>'''
pos_faq = [
    ("Where should I stand at the net in padel?", "About 2 to 2.5 metres from the net, slightly towards your side of the centre line. The player nearer the ball can be a little closer, with the partner half a step back to cover the middle and the lob."),
    ("How far from the back glass should I stand?", "About 1 metre in front of it when you defend or receive. That gives the ball room to come off the glass so you can play it comfortably."),
    ("Why is one up and one back bad in padel?", "It leaves a big diagonal gap between the two players, and opponents can hit through it or at the feet of the net player. Move up and back together instead."),
    ("Who takes the ball down the middle?", "As a default, the player with the forehand in the middle. For two right-handers that is the player on the left. Whoever calls it first should take it."),
    ("Where does the server's partner stand?", "Usually at the net, about 2 metres from it, on the other half of the court. The rules let the server's partner stand anywhere on their side, but a serve that hits them is a fault."),
    ("Should I play on the left or the right side?", "For right-handers, the left side suits players who like to attack and smash, and the right side suits steady players who like control. Both are important."),
    ("Where should I stand to receive a serve in padel?", "Near the back of your half, about 1 metre in front of the back glass and a little towards the side wall. Most serves bounce and reach the glass, so give the ball room."),
    ("Should both padel players be at the net?", "Yes, when you can. Most points are won at the net, so move forward together after a good lob or a deep ball, and go back together when you are lobbed."),
    ("How far apart should padel partners stand?", "About 3 to 3.5 metres (10 to 12 feet), level with each other. Think of a rope between you: when one moves up, back or across, the other moves the same way."),
    ("Can the receiver's partner stand anywhere in padel?", "Yes. FIP rule 3.2 lets the receiver, the receiver's partner and the server's partner stand anywhere on their own side of the court. Only the server has a fixed spot, behind the service line."),
    ("What is no man's land in padel?", "The area between the service line and the net. You pass through it to reach the net, but you should not stop there while an opponent is hitting, because balls at your feet and lobs over you are both hard to play."),
    ("Can partners swap receiving sides during a set?", "No. Under FIP rules 8.2 and 8.3 the receiving pair decides who receives on which side at the start of each set and keeps that order until the set ends. You can change at the start of the next set."),
]
page("positioning.html", "Where to Stand in Padel: Positioning Guide + Court Trainer",
     "Where to stand in padel: 2-2.5 m from the net, 1-1.5 m off the back glass, moving as a pair. Court trainer, when to go to the net, and the FIP rules.", pos, pos_faq + pos_faq_net, "Where to stand in padel")

# ---------------- SERVE RULES + CHECKER ----------------
def _q(qid, label, opts):
    return f'<div class="q sv-q" data-q="{qid}"><h3>{label}</h3><div class="opts">' + "".join(f'<button class="opt" type="button" data-v="{v}" aria-pressed="false">{t}</button>' for v, t in opts) + '</div></div>'
YN = [("y", "Yes"), ("n", "No")]
serve = f'''<header class="hero"><div class="wrap"><h1>Was that serve legal?</h1>
<p class="lead">Answer a few quick questions about the serve and get the call: good serve, fault or let. Then read every padel serve rule in plain English below.</p>
{quick("Stand behind the service line, bounce the ball once on your side, and hit it at or below waist height with at least one foot on the ground. It must land in the service box diagonally opposite (lines are in). You get two serves. A serve that clips the net and lands in the box is a let (replayed). A serve that bounces in and then hits the metal fence is a fault.")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="svc">
<div>
{_q("try", "Which serve was it?", [("1", "First serve"), ("2", "Second serve")])}
{_q("bounce", "Did the server bounce the ball behind the service line, on their own side of the centre line, before hitting it?", YN)}
{_q("feet", "Were the server's feet clear of the service line and the centre line?", YN)}
{_q("ground", "Was at least one foot on the ground at the moment of contact?", YN)}
{_q("waist", "Was the ball hit at or below waist height?", YN)}
{_q("own", "Did the ball touch the server, their partner or anything on their side before crossing the net?", [("n", "No"), ("y", "Yes")])}
{_q("land", "What happened next?", [("in", "Landed in the diagonal box (lines count)"), ("netin", "Touched the net, then landed in the box"), ("out", "Landed outside the box"), ("netout", "Touched the net, then landed out"), ("miss", "The server missed the ball"), ("body", "Hit the receiver before bouncing")])}
<div class="q sv-q" data-q="after" id="sv-after"><h3>After bouncing in the box, what did the ball hit first?</h3><div class="opts"><button class="opt" type="button" data-v="none" aria-pressed="false">Nothing, it was returned</button><button class="opt" type="button" data-v="glass" aria-pressed="false">The glass</button><button class="opt" type="button" data-v="fence" aria-pressed="false">The metal fence</button></div></div>
<button class="btn sm" type="button" id="sv-reset">Start again</button>
</div>
<aside class="result" id="sv-out" aria-live="polite"><h2>Make the call</h2><p>Answer the questions and the verdict appears here.</p></aside>
</div></div></section>
{AD.format("serve-mid")}
<section><div class="wrap"><div class="sh"><h2>How do you serve in padel, step by step?</h2></div><div class="grid">
<div class="card"><h3>1. Stand in the right place</h3><p>Stand behind the service line, between the centre line and the side wall. Your feet must not touch the service line or the imaginary line that extends the centre line.</p></div>
<div class="card"><h3>2. Bounce the ball</h3><p>Drop the ball and let it bounce once on your side, behind the service line, before you hit it. You may not hit it straight from your hand.</p></div>
<div class="card"><h3>3. Hit at or below the waist</h3><p>Contact must be at or below waist height, so you serve underarm or side-arm, never overhead. Keep at least one foot on the ground: no jump serves.</p></div>
<div class="card"><h3>4. Land it diagonally</h3><p>The ball must cross the net and bounce in the service box diagonally opposite you. A ball that lands on the line is good.</p></div>
<div class="card"><h3>5. The receiver waits for the bounce</h3><p>The receiver must let the serve bounce before playing it. After the bounce the ball may hit the glass and stay in play.</p></div>
<div class="card"><h3>6. Two tries</h3><p>A fault on the first serve gives you a second serve. Two faults in a row is a double fault, and the receivers win the point.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What is a fault or a let on a padel serve?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">What happened</th><th scope="col">The call</th></tr></thead><tbody>
<tr><td>Ball hit above the waist</td><td>Fault</td></tr>
<tr><td>Ball not bounced first, or bounced in the wrong place</td><td>Fault</td></tr>
<tr><td>Foot on the service line or centre line</td><td>Fault</td></tr>
<tr><td>Both feet off the ground (jump serve)</td><td>Fault</td></tr>
<tr><td>Server swings and misses</td><td>Fault</td></tr>
<tr><td>Lands outside the diagonal box</td><td>Fault</td></tr>
<tr><td>Lands in the box, then hits the metal fence before a second bounce</td><td>Fault</td></tr>
<tr><td>Hits the server's partner before crossing the net</td><td>Fault</td></tr>
<tr><td>Lands in the box, then goes straight out through a door (court without out-of-court play)</td><td>Fault</td></tr>
<tr><td>Lands in the box, then hits the glass</td><td>Good, play on</td></tr>
<tr><td>Touches the net, lands in the box, does not touch the fence</td><td>Let: replay that serve</td></tr>
<tr><td>Touches the net, then lands out</td><td>Fault</td></tr>
<tr><td>Served before the receiver was ready (and they did not try to return it)</td><td>Let: replay that serve</td></tr>
<tr><td>Hits the receiver before it bounces</td><td>Point to the serving pair</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">A let replays only that serve. A let on the second serve means you take the second serve again, not two new serves. Calls in the rally are on the <a href="{href("wall-rules.html")}">wall and fence checker</a>, more rules on our <a href="{href("rules.html")}">interactive rules court</a>, and serve tactics on the <a href="{href("positioning.html")}">positioning guide</a>.</p>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Who serves first in padel, and when do you switch?</h2></div><div class="grid">
<div class="card"><h3>Toss for the first serve</h3><p>Before the match, a coin toss (or spin of a racket) decides. The winners choose to serve, receive or pick an end, or let the other pair choose.</p></div>
<div class="card"><h3>Set the order for each set</h3><p>Before each set, each pair decides which partner serves first, and keeps that order for the set. The receiving pair also decides who receives on which side in the first game of the set, and keeps it.</p></div>
<div class="card"><h3>A whole game each</h3><p>One player serves for the whole game. Then the other pair serves the next game, and so on.</p></div>
<div class="card"><h3>Swap sides every point</h3><p>The server changes side after every point, so each point is served diagonally to the other receiver.</p></div>
<div class="card"><h3>Golden point and Star Point</h3><p>On a deciding point the receiving pair chooses which player receives. See <a href="{href("golden-point-star-point.html")}">how deciding points work</a>.</p></div>
<div class="card"><h3>First point from the right</h3><p>Each game starts with a serve from the right-hand side of the court, then the server switches sides every point.</p></div>
<div class="card"><h3>Time between points</h3><p>FIP rules allow up to 20 seconds between points, 90 seconds when you change ends, and 2 minutes between sets.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Learn the technique</h3><p>Six steps, three targets and a practice tracker: <a href="{href("how-to-serve-padel.html")}">how to serve in padel</a>. On the other side of the net: <a href="{href("padel-return-of-serve.html")}">how to return serve</a>.</p></div>
<div class="card"><h3>Serving in a tie-break</h3><p>The serve order changes in a tie-break. Track it point by point with the <a href="{href("tie-break.html")}">tie-break tracker</a>.</p></div>
<div class="card"><h3>Keep score</h3><p>Use the free <a href="{href("score.html")}">score keeper</a> on your phone at the court.</p></div>
<div class="card"><h3>Learn the serve with a coach</h3><p>Most first lessons cover the serve. See <a href="{href("padel-lessons.html")}">what padel lessons cost and what to expect</a>.</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Source: FIP Rules of Padel (review of application 1 Jan 2026): rules 2 (time), 4 (toss), 6 (serve), 7 (faults), 8 (receiving), 9 (net and let serves). Checked 25 Nov 2026.</p></div></section>'''
serve_faq = [
    ("Can you serve overarm in padel?", "No. You must hit the ball at or below waist height after it bounces, so every padel serve is underhand."),
    ("Is it a let if the serve hits the net in padel?", "Yes, if it then lands in the correct box and does not touch the metal fence before bouncing again. If it touches the net and lands out, it is a fault."),
    ("What if the serve hits the fence in padel?", "If the ball bounces in the box and then hits the metal fence before a second bounce, it is a fault. If it hits the glass instead, the ball is in play."),
    ("Does the serve have to bounce in padel?", "Yes. The server must bounce the ball behind the service line before hitting it, and the receiver must let the serve bounce before returning it."),
    ("Can you stand on the line when serving in padel?", "No. Touching the service line or the imaginary extension of the centre line with your foot when you serve is a fault."),
    ("Can you jump when you serve in padel?", "No. At least one foot must be on the ground when you hit the ball."),
    ("How many serves do you get in padel?", "Two. If the first is a fault, you have a second serve. Two faults is a double fault and loses the point."),
    ("Who serves first in padel?", "A coin toss decides. The winning pair chooses to serve or receive, or picks an end. Before each set, each pair also decides which partner serves first."),
    ("How long do you have between points in padel?", "Under FIP rules, up to 20 seconds between points, 90 seconds when you change ends and 2 minutes between sets."),
    ("Which side do you serve from first in padel?", "From the right-hand side. The server then switches sides after every point for the rest of the game."),
]
page("serve-rules.html", "Padel Serve Rules: Is My Serve Legal? Free Serve Checker | Padel Glass Box",
     "Padel serve rules in plain English (FIP 2026): behind the line, bounce, hit at or below the waist, land it diagonally. Faults, lets and a serve checker.", serve, serve_faq, "Serve rules")

# ---------------- WARM-UP TIMER ----------------
# Each step: (seconds quick, seconds full, phase, name, how). 0 seconds = step left out of that routine.
WU = [
    (120, 150, "Get warm", "Easy jog and side steps", "Jog slowly round the court, then side-step along the net and back. Breathe easily: you should still be able to talk."),
    (30, 45, "Move", "Arm and wrist circles", "Ten big arm circles forwards, ten backwards. Then roll and shake out both wrists."),
    (40, 60, "Move", "Leg swings", "Hold the fence. Swing one leg front to back, then side to side, about ten each way. Change legs."),
    (40, 45, "Move", "Walking lunges with a twist", "Step forward into a lunge and turn your chest over the front knee. About ten steps in total."),
    (30, 45, "Activate", "Squats", "Feet shoulder-width apart, sit back as if onto a chair, stand up tall. About ten, slow and controlled."),
    (30, 45, "Activate", "Side lunges", "Step wide to one side, bend that knee, push back to the middle. Five each side."),
    (0, 30, "Activate", "Wall press-ups", "Hands on the glass at chest height, body straight. Ten slow press-ups to wake up your shoulders."),
    (40, 60, "Activate", "Short sprints", "From the service line, sprint a few metres to the net, then walk back. Three or four sprints, changing the leg you start with."),
    (90, 120, "Racket", "Mini rally in the service boxes", "Both pairs stand near the service line and hit soft balls after the bounce. No volleys yet. Try to keep each rally going for ten shots."),
    (60, 120, "Racket", "Volleys at the net", "One pair at the net, one at the back. Calm volleys to the players at the back. Swap roles halfway."),
    (60, 90, "Racket", "Lobs and easy overheads", "The back pair lobs, the net pair plays half-speed bandejas. Build up the pace slowly. No full smashes yet."),
    (30, 45, "Racket", "Practice serves", "Two or three serves each to each side, plus a few returns."),
    (30, 45, "Mind", "Pick three goals", "Agree with your partner on three simple aims, for example: lob more, stay together, get first serves in."),
]
def wu_steps(k):
    return [{"t": s[k], "ph": s[2], "n": s[3], "d": s[4]} for s in WU if s[k]]
WU_JSON = json.dumps({"q": wu_steps(0), "f": wu_steps(1)}, ensure_ascii=False)
def mmss(s): return f"{s // 60}:{s % 60:02d}"
warm = f'''<header class="hero"><div class="wrap"><h1>Padel warm-up timer.</h1>
<p class="lead">Press start and follow the steps. A 10 or 15 minute warm-up that gets your legs, arms and eye ready before the first point. Works on your phone at the court.</p>
{quick("Warm up for 10 to 15 minutes before padel: 2 minutes of easy jogging and side steps, a few minutes of moving stretches (leg swings, arm circles, lunges with a twist), squats, lunges and short sprints, then soft rallies, volleys, lobs, easy overheads and a few serves. Save long, held stretches for after the match.")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="wu" id="wu">
<div class="wu-stage">
<div class="wu-bar"><div class="seg" id="wu-len" role="group" aria-label="Warm-up length"><button type="button" data-v="q" aria-pressed="true">10 minutes</button><button type="button" data-v="f" aria-pressed="false">15 minutes</button></div>
<div class="seg" id="wu-snd" role="group" aria-label="Sound"><button type="button" data-v="on" aria-pressed="true">Beeps on</button><button type="button" data-v="off" aria-pressed="false">Off</button></div></div>
<div class="wu-main">
<svg class="wu-ring" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="52" fill="none" stroke="rgba(255,255,255,0.12)" stroke-width="10"/><circle id="wu-arc" cx="60" cy="60" r="52" fill="none" stroke="#e8f84a" stroke-width="10" stroke-linecap="round" stroke-dasharray="326.7" stroke-dashoffset="0" transform="rotate(-90 60 60)"/></svg>
<div class="wu-time"><b id="wu-clock">2:00</b><span id="wu-of">Step 1 of 12</span></div>
</div>
<div class="wu-now" aria-live="polite"><span class="pill" id="wu-ph">Get warm</span><h2 id="wu-name">Easy jog and side steps</h2><p id="wu-how"></p><p class="wu-next" id="wu-next"></p></div>
<div class="prog"><i id="wu-prog"></i></div>
<div class="wu-ctl"><button class="btn ghost sm" type="button" id="wu-back">Back</button><button class="btn lime" type="button" id="wu-go">Start</button><button class="btn ghost sm" type="button" id="wu-skip">Skip</button></div>
<p class="wu-left" id="wu-left"></p>
</div>
<ol class="wu-list" id="wu-list"></ol>
</div></div></section>
<script>window.WU={WU_JSON};</script>
{AD.format("warm-mid")}
<section><div class="wrap"><div class="sh"><h2>What should a padel warm-up include?</h2></div><div class="grid">
<div class="card"><h3>1. Get warm</h3><p>A couple of minutes of easy jogging raises your heart rate and sends blood to your muscles. Start slow.</p></div>
<div class="card"><h3>2. Move</h3><p>Moving stretches, like leg swings and lunges with a twist, loosen your hips, back and shoulders. Keep them moving: save long, held stretches for after the match.</p></div>
<div class="card"><h3>3. Activate</h3><p>Squats, lunges and short sprints wake up the legs you use for every split step and change of direction. LTA Padel's warm-up advice is built around exercises like these to help avoid hamstring, calf and thigh strains.</p></div>
<div class="card"><h3>4. Racket</h3><p>Start soft and close to the net, then add volleys, lobs and overheads. Build up the pace: your first smash should not be your hardest.</p></div>
<div class="card"><h3>5. Mind</h3><p>Agree three simple goals with your partner. It takes 30 seconds and helps you start the match switched on.</p></div>
<div class="card"><h3>After you play</h3><p>Walk for a couple of minutes, then gently hold stretches for your calves, thighs, hips, forearms and shoulders, about 20 to 30 seconds each.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Short on court time or playing in the cold?</h2></div><div class="grid">
<div class="card"><h3>Do the first half before you go on</h3><p>The jog, moving stretches and squats need no court. Do them by the court while the last game finishes, then use your court time for the racket steps.</p></div>
<div class="card"><h3>Playing early or in the cold?</h3><p>Choose the 15 minute version. Cold muscles need longer, and the balls feel flatter too. Read <a href="{href("padel-balls.html")}">when to change padel balls</a> and the <a href="{href("padel-weather.html")}">padel weather checker</a>.</p></div>
<div class="card"><h3>Warmed up? Now practise</h3><p>Go straight into a planned session with the <a href="{href("drills.html")}">padel drills planner</a> and its timer.</p></div>
<div class="card"><h3>Something hurts?</h3><p>A warm-up is not a fix for an injury. If you feel sharp pain, stop and get advice from a doctor or physiotherapist. See which areas padel players hurt most in the <a href="{href("padel-injuries.html")}">padel injuries guide</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Why warm up before padel?</h2></div><div class="grid">
<div class="card"><h3>Padel injuries are mostly muscles and tendons</h3><p>A 2023 review of padel injury studies found that most injuries were to tendons and muscles, with the elbow, knee, shoulder and lower back reported most. Calf strains also appear often.</p></div>
<div class="card"><h3>Not warming up is a known cause</h3><p>NI Direct, the UK government health site for Northern Ireland, lists not warming up properly among the common causes of sports injuries.</p></div>
<div class="card"><h3>Check your other habits</h3><p>Shoes, grip, rest days and technique matter too. Run the two-minute <a href="{href("padel-injuries.html")}#check">injury prevention check</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>After the match</h3><p>Finish with the 5 to 15 minute <a href="{href("padel-cool-down.html")}">padel cool-down and stretch timer</a>.</p></div>
<div class="card"><h3>Practise with a plan</h3><p>Turn your warm-up into a full session with the <a href="{href("drills.html")}">drills planner</a>.</p></div>
<div class="card"><h3>Keep score</h3><p>Ready to play? Open the <a href="{href("score.html")}">score keeper</a> on your phone.</p></div>
<div class="card"><h3>Protect your body</h3><p>Where padel players get hurt and what helps: the <a href="{href("padel-injuries.html")}">padel injuries guide</a>.</p></div>
</div></div></section>'''
warm_faq = [
    ("How long should a padel warm-up be?", "About 10 to 15 minutes is enough for most players. LTA Padel suggests 10 to 15 minutes, starting with a short jog, then exercises, then a few minutes of rallying."),
    ("Should I stretch before padel?", "Use moving stretches before you play, such as leg swings, arm circles and lunges with a twist. Keep long, held stretches for after the match."),
    ("What should a padel warm-up include?", "A short jog, moving stretches, a few leg exercises such as squats and lunges, short sprints, and then racket work: soft rallies, volleys, lobs, easy overheads and a few serves."),
    ("Can I warm up without a court?", "Yes. The jog, moving stretches, squats, lunges and sprints can all be done next to the court before your booking starts."),
    ("Does warming up prevent padel injuries?", "A warm-up lowers the risk but can't remove it. Not warming up properly is a common cause of sports injuries, and most padel injuries are to muscles and tendons, which a warm-up prepares for play."),
    ("Does the timer work without internet?", "Once the page has loaded, the timer runs in your browser. Keep the screen on, because some phones pause timers when the screen locks."),
]
page("warm-up.html", "Padel Warm-Up Routine With Free Timer (10 or 15 Minutes) | Padel Glass Box",
     "Free padel warm-up timer: a 10 or 15 minute routine step by step, from jogging and moving stretches to volleys, lobs and serves, to help prevent injuries.", warm, warm_faq, "Warm-up timer")

# ---------------- PADEL BALLS ----------------
def _bq(qid, label, opts):
    return f'<div class="q bq" data-q="{qid}"><h3>{label}</h3><div class="opts">' + "".join(f'<button class="opt" type="button" data-v="{v}" aria-pressed="false">{t}</button>' for v, t in opts) + '</div></div>'
balls = f'''<header class="hero"><div class="wrap"><h1>Are your padel balls dead?</h1>
<p class="lead">Six quick checks tell you if a ball is still good for a match, fine for practice, or ready for the bin. Then learn how long padel balls last and how to keep them lively.</p>
{quick("For relaxed social games, a can of padel balls (usually 3 balls) stays playable for about 3 to 5 sessions. For a match that matters, open a new can. A ball is dead when it squashes easily, bounces lower than a new ball, sounds dull and dies off the back glass. Padel balls have less pressure than tennis balls (about 11 psi vs 14 psi), so don't swap one for the other.")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="bchk">
<div>
{_bq("use", "How many times have you played with this can?", [("0", "Just opened"), ("1", "Once or twice"), ("2", "3 to 5 times"), ("3", "More than 5")])}
{_bq("squeeze", "Squeeze the ball hard with one hand. How does it feel?", [("0", "Firm"), ("1", "A little soft"), ("3", "Squashes easily")])}
{_bq("drop", "Drop it from shoulder height next to a new ball. How does it bounce?", [("0", "About the same"), ("1", "A bit lower"), ("3", "Much lower"), ("x", "No new ball to compare")])}
{_bq("glass", "In play, what happens when it hits the back glass?", [("0", "Comes back well"), ("1", "Comes back a little short"), ("3", "Dies in the corner")])}
{_bq("felt", "How does the felt look?", [("0", "Fluffy and bright"), ("1", "Flat in places"), ("2", "Bald, dirty or wet and heavy")])}
{_bq("sound", "What does it sound like off the racket?", [("0", "A clear pop"), ("1", "Duller than a new ball")])}
<button class="btn sm" type="button" id="b-reset">Start again</button>
</div>
<aside class="result" id="b-out" aria-live="polite"><h2>Check your ball</h2><p>Answer the questions and the verdict appears here.</p></aside>
</div></div></section>
{AD.format("balls-mid")}
<section><div class="wrap"><div class="sh"><h2>How long do padel balls last?</h2></div><div class="grid">
<div class="card"><h3>Social play: a few sessions</h3><p>For relaxed games, a can usually stays playable for about three to five sessions. After that the bounce gets lower and rallies off the glass get harder.</p></div>
<div class="card"><h3>Serious matches: open a new can</h3><p>Balls lose their best bounce quickly when you hit hard. For a match that matters, most players open a fresh can and keep the older balls for practice.</p></div>
<div class="card"><h3>Pressure leaks from day one</h3><p>Padel balls are filled with air under pressure. Once the can is open, the pressure slowly leaks out, even if you don't play.</p></div>
<div class="card"><h3>Courts wear the felt</h3><p>Sand on artificial grass courts rubs the felt and makes it heavy. Wet or dirty balls slow down a lot.</p></div>
<div class="card"><h3>Heat and cold change the feel</h3><p>On a cold day even new balls feel flat. Keep opened cans away from hot cars and cold garages; a cool, dry cupboard is best. Rain, cold, wind or heat today? Try the <a href="{href("padel-weather.html")}">padel weather checker</a>.</p></div>
<div class="card"><h3>Pressurisers help a little</h3><p>A ball saver tube keeps air in for longer, but it can't fix worn felt or bring a dead ball back to life.</p></div>
</div></div></section>
<section style="padding-top:0" id="ball-compare"><div class="wrap"><div class="sh"><h2>Padel ball vs tennis ball vs pickleball ball: what is the difference?</h2><p class="muted">Quick answer: a padel ball is a felt ball almost the same size and weight as a tennis ball, but with less pressure inside (about 11 psi against 14 psi), so it bounces lower. A pickleball ball is a different thing: a bigger, much lighter hollow plastic ball with 26 to 40 holes.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col"></th><th scope="col">Padel ball</th><th scope="col">Tennis ball</th><th scope="col">Pickleball ball</th></tr></thead><tbody>
<tr><td>Diameter</td><td>6.35 to 6.77 cm</td><td>6.54 to 6.86 cm</td><td>7.29 to 7.54 cm</td></tr>
<tr><td>Weight</td><td>56.0 to 59.4 g</td><td>56.0 to 59.4 g</td><td>22.1 to 26.5 g</td></tr>
<tr><td>Made of</td><td>Rubber core with felt cover</td><td>Rubber core with felt cover</td><td>Hard plastic, no felt</td></tr>
<tr><td>Pressure inside (new)</td><td>About 11 psi</td><td>About 14 psi</td><td>None: it has 26 to 40 holes</td></tr>
<tr><td>Rule bounce test</td><td>135 to 145 cm when dropped from 2.54 m</td><td>Bounces higher</td><td>76 to 86 cm when dropped from 1.98 m</td></tr>
<tr><td>How it plays</td><td>Slower, softer, made to come off the glass</td><td>Faster and bouncier</td><td>Slow and low; indoor balls (about 26 big holes) are softer than outdoor balls (about 40 small holes)</td></tr>
</tbody></table></div>
<div class="card" style="margin-top:14px;text-align:center"><svg viewBox="0 0 360 130" role="img" aria-label="The three balls drawn to scale: padel ball 6.6 cm, tennis ball 6.7 cm, pickleball ball 7.4 cm." style="max-width:520px;width:100%;height:auto">
<g font-family="Onest, sans-serif" font-size="11" text-anchor="middle" fill="currentColor">
<circle cx="60" cy="58" r="33" fill="#e8f84a" stroke="#0b1530" stroke-width="1.5"/><path d="M33 40q27 18 0 36M87 40q-27 18 0 36" fill="none" stroke="#fff" stroke-width="2"/><text x="60" y="114">Padel 6.6 cm, 57 g</text>
<circle cx="180" cy="58" r="33.5" fill="#d7ef3a" stroke="#0b1530" stroke-width="1.5"/><path d="M152 40q28 18 0 36M208 40q-28 18 0 36" fill="none" stroke="#fff" stroke-width="2"/><text x="180" y="114">Tennis 6.7 cm, 57 g</text>
<circle cx="300" cy="58" r="37" fill="#ffb347" stroke="#0b1530" stroke-width="1.5"/><g fill="#0b1530" opacity=".55"><circle cx="300" cy="58" r="4"/><circle cx="285" cy="44" r="4"/><circle cx="315" cy="44" r="4"/><circle cx="285" cy="72" r="4"/><circle cx="315" cy="72" r="4"/><circle cx="279" cy="58" r="4"/><circle cx="321" cy="58" r="4"/><circle cx="300" cy="35" r="4"/><circle cx="300" cy="81" r="4"/></g><text x="300" y="114">Pickleball 7.4 cm, 24 g</text>
</g></svg><p class="muted" style="margin:4px 0 0;font-size:.9rem">Drawn to scale using the middle of each official size range.</p></div>
<p class="muted" style="margin-top:14px">Padel and tennis balls look almost the same, but the lower pressure is what makes padel feel like padel. Tennis balls bounce too high off the floor and walls, so use real padel balls. A pickleball ball will not work for padel at all: it is too light and barely bounces off glass. Padel and tennis sizes and pressure from LTA Padel; padel bounce test from the padel rules; pickleball ball limits from the USA Pickleball Equipment Standards Manual, with hole counts confirmed by pickleball.com (checked 30 Nov 2026). Comparing the sports too? See <a href="{href("padel-vs-tennis-vs-pickleball.html")}">padel vs tennis vs pickleball</a>.</p>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do I make padel balls last longer?</h2></div><div class="grid">
<div class="card"><h3>Close the can</h3><p>Put the lid back on tightly after every game, or use a ball saver.</p></div>
<div class="card"><h3>Keep them dry</h3><p>Don't play with wet balls if you can avoid it, and let them dry at room temperature, not on a heater.</p></div>
<div class="card"><h3>Mark your cans</h3><p>Write the date or a tally on the lid each time you play. Then you know which can is fresh and which is for drills.</p></div>
<div class="card"><h3>Use old balls well</h3><p>Old balls are fine for <a href="{href("warm-up.html")}">warming up</a>, drills and practice serves. Just not for your next match. Check if a <a href="{href("serve-rules.html")}">serve is legal</a> while you practise.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Check your racket too</h3><p>Dead balls and a dead racket feel alike. Run the <a href="{href("racket-care.html")}">racket health check</a>.</p></div>
<div class="card"><h3>Use old balls for drills</h3><p>Plan a short practice with the <a href="{href("drills.html")}">padel drills planner</a>.</p></div>
<div class="card"><h3>Buying for a padel player?</h3><p>Balls are the safest present. See more <a href="{href("padel-gifts.html")}">padel gift ideas</a> by budget.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Need fresh balls?</h3><p>Browse padel balls, plus overgrips and bags to keep your kit match-ready.</p><ul class="aff-links"><li><a href="{go("padel-balls")}" {AFF_ATTR}>Padel balls</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li><li><a href="{go("padel-bags")}" {AFF_ATTR}>Bags</a></li><li><a href="{go("padel-rackets")}" {AFF_ATTR}>Rackets</a></li></ul>{AFF_NOTE}</div></div></section>'''
balls_faq = [
    ("How long do padel balls last?", "For social games, a can usually lasts about three to five sessions. Players who hit hard or play important matches often open a new can each match, because the best bounce goes after one or two uses."),
    ("How do I know if a padel ball is dead?", "Squeeze it, drop it next to a new ball and watch it off the back glass. A dead ball feels soft, bounces lower, sounds dull and dies in the corner instead of coming back."),
    ("Can you use tennis balls for padel?", "It's better not to. Tennis balls have more pressure inside, so they bounce higher and faster. Padel balls are made to play off the glass at the right speed."),
    ("What is the pressure of a padel ball?", "LTA Padel gives about 11 psi for a new padel ball, compared with about 14 psi for a new tennis ball."),
    ("Are padel balls smaller than tennis balls?", "Only very slightly. A padel ball is 6.35 to 6.77 cm across and a tennis ball 6.54 to 6.86 cm, and both weigh 56.0 to 59.4 g."),
    ("Is a padel ball the same as a pickleball ball?", "No. A padel ball is a pressurised felt ball of about 6.6 cm and 57 g. A pickleball ball is a hollow plastic ball with 26 to 40 holes, about 7.3 to 7.5 cm across and only 22 to 26.5 g, so it is bigger but less than half the weight."),
    ("Can you use a pickleball ball for padel?", "No. It is far too light, has no felt and bounces only about 76 to 86 cm from a 1.98 m drop, so it dies off the glass. Use padel balls, or tennis balls only as a last resort for a casual hit."),
    ("Do ball pressurisers work?", "They can slow down the loss of pressure, but they can't repair worn felt or make a dead ball lively again."),
    ("How many balls come in a can of padel balls?", "Most cans or tubes hold 3 padel balls. Shops also sell multi-packs of several cans, which work out cheaper if you play every week."),
    ("Can I play padel with old balls?", "Yes, for warm-ups, drills and relaxed practice. For a match, open a fresh can: old balls bounce low and die off the glass, which changes how the game plays."),
]
page("padel-balls.html", "When to Change Padel Balls: Free Dead Ball Checker | Padel Glass Box",
     "How long do padel balls last? About 3 to 5 social sessions per can. Free 6-step dead ball checker, plus padel vs tennis vs pickleball balls.", balls, balls_faq, "Padel balls")

# ---------------- ABOUT / PRIVACY / 404 ----------------
# ---------------- WALL AND FENCE RULES ----------------
# Outcome keys: verdict class (good = your shot is good / play on, win = you win the point, lose = you lose the point), heading, why, FIP rule, ball path (side view).
WR = {
    "a_ret": ("good", "Good shot, play on", "Your ball bounced on their side first, so it was a good shot. They returned it before a second bounce, so the rally carries on.", "FIP rule 12.3", [[70,110],[210,30],[300,140],[345,96],[250,60],[120,140]]),
    "a_two": ("win", "You win the point", "Your shot bounced on their side and then bounced again before they hit it. A second bounce ends the rally in your favour.", "FIP rules 12.3 and 13.1", [[70,110],[210,30],[290,140],[325,112],[355,140]]),
    "a_wall": ("good", "Good shot, play on", "After a bounce on their ground the ball may hit their glass or their metal fence. It stays in play, and they can return it off the wall before it bounces again.", "FIP rules 12.3 and 14.1", [[70,110],[220,30],[315,140],[380,100],[320,84],[240,40],[120,140]]),
    "a_out": ("win", "Your shot was good", "The ball bounced on their side first, so it was a good shot. If the club allows out-of-court play, they may run out through the door and return it before it bounces twice. If they can't, or out-of-court play isn't allowed there, you win the point.", "FIP rules 13.1 and 16", [[70,110],[200,40],[300,140],[372,56],[396,30]]),
    "a_stuck": ("win", "You win the point", "If your ball bounces on their side and then gets stuck in the fence, goes out through a hole in it, or stays on the flat top of a wall, you win the point.", "FIP rule 15.1", [[70,110],[230,36],[312,140],[378,78]]),
    "b": ("lose", "You lose the point", "Your shot hit their glass or fence before touching their ground. In padel the ball must bounce on the other side before it touches any wall there.", "FIP rule 13.1", [[70,110],[240,52],[380,98],[330,140]]),
    "c_good": ("good", "Good shot, play on", "You may hit the ball into your own glass so that it bounces back over the net. As long as it then lands on their ground first, it is a good shot.", "FIP rule 14.1", [[70,110],[20,96],[200,26],[300,140],[350,110]]),
    "c_wall": ("lose", "You lose the point", "Playing off your own glass is fine, but the ball must still bounce on their ground before touching their walls. It went straight into their glass or fence.", "FIP rule 13.1", [[70,110],[20,96],[230,36],[380,102]]),
    "c_short": ("lose", "You lose the point", "After hitting your own glass, the ball must still cross the net. It fell back on your side, so the point goes to them.", "FIP rule 13.1", [[70,110],[20,96],[110,90],[160,140]]),
    "d": ("lose", "You lose the point", "You may play off your own glass, but not off your own metal fence. If your shot hits the mesh on your side, you lose the point.", "FIP rule 13.1", [[70,110],[20,78],[95,140]]),
    "e_good": ("good", "Good shot, play on", "During a rally a ball that clips the net and then lands on their side is a good shot. It is only on the serve that a net touch means a let.", "FIP rule 14.1", [[70,118],[200,123],[236,140],[262,124]]),
    "e_short": ("lose", "You lose the point", "The ball hit the net and dropped back on your side, so it never crossed. The point goes to them.", "FIP rule 13.1", [[70,118],[199,124],[186,140]]),
    "e_wall": ("lose", "You lose the point", "The ball touched the net and then flew straight into their glass or fence without bouncing on their ground first.", "FIP rule 13.1", [[70,118],[199,123],[290,70],[380,98]]),
    "f": ("lose", "You lose the point", "On indoor courts, a shot that hits the ceiling, a light or anything above the court before bouncing on their side loses the point.", "FIP rule 13.1", [[70,110],[170,12],[240,70],[290,140]]),
    "h": ("win", "You win the point", "If your shot hits an opponent's body or clothes before it bounces, their team loses the point, even if they were standing outside the court.", "FIP rule 13.1", [[70,110],[180,60],[296,92]]),
    "g": ("lose", "You lose the point", "If the ball you hit touches you or your partner, your team loses the point.", "FIP rule 13.1", [[70,110],[100,70],[118,100]]),
}
def _wq(qid, label, opts, off=False):
    return f'<div class="q sv-q wr-q{" off" if off else ""}" data-q="{qid}"><h3>{label}</h3><div class="opts">' + "".join(f'<button class="opt" type="button" data-v="{v}" aria-pressed="false">{t}</button>' for v, t in opts) + '</div></div>'
WR_SVG = '''<svg viewBox="0 0 400 160" class="wr-court" role="img" aria-label="Side view of a padel court. The ball path for the chosen situation is drawn on it.">
<rect x="0" y="0" width="400" height="160" rx="14" fill="#0e2468"/>
<path d="M14 12h372" stroke="#7a8ba8" stroke-width="2" stroke-dasharray="4 6" opacity=".7"/><text x="24" y="26" font-size="9" fill="#9fb0e0" font-family="Onest, sans-serif">Ceiling or lights (indoor)</text>
<rect x="20" y="140" width="360" height="6" fill="#1e46c8"/>
<rect x="14" y="86" width="6" height="54" fill="#9cc4ea" opacity=".75"/><rect x="380" y="86" width="6" height="54" fill="#9cc4ea" opacity=".75"/>
<path d="M17 68v18M383 68v18" stroke="#7a8ba8" stroke-width="6" stroke-dasharray="2 2"/>
<rect x="198" y="124" width="4" height="16" fill="#e4eef6"/>
<text x="110" y="156" text-anchor="middle" font-size="9" fill="#9fb0e0" font-family="Onest, sans-serif">Your side</text><text x="290" y="156" text-anchor="middle" font-size="9" fill="#9fb0e0" font-family="Onest, sans-serif">Their side</text>
<text x="26" y="82" font-size="8" fill="#9fb0e0" font-family="Onest, sans-serif">fence</text><text x="26" y="100" font-size="8" fill="#9fb0e0" font-family="Onest, sans-serif">glass</text>
<g fill="#e8f84a"><circle cx="70" cy="104" r="5"/><path d="M70 110v22M70 132l-6 8M70 132l6 8" stroke="#e8f84a" stroke-width="3"/></g>
<g fill="#ffffff"><circle cx="300" cy="84" r="5"/><path d="M300 90v22M300 112l-6 28M300 112l6 28" stroke="#fff" stroke-width="3" opacity=".9"/></g>
<polyline id="wr-path" points="" fill="none" stroke="#e8f84a" stroke-width="2.5" stroke-dasharray="5 5"/>
<g id="wr-marks"></g>
<circle id="wr-ball" cx="70" cy="110" r="6" fill="#e8f84a" stroke="#0b1530" stroke-width="1.5"/>
</svg>'''
# 9 Dec 2026 striking distance: tap-a-wall tool data (FIP Rules of Padel 2026: 6.5, 7.1, 12.3, 13.1, 14.1, 15.1, 16)
_SVN = ("info", "No separate serve rule", "The FIP serve rules name two wall faults: the metal fence after the bounce in the box (7.1e), and a serve that goes straight out through the door on a court with no space outside (7.1f). This case is not covered on its own, so agree the call before you play.", "FIP 7.1")
WZ = {
    "glass": {"af": ("good", "In play", "Their ball bounced on their ground first, so it may hit their glass, back or side. They can play it off the glass before it bounces a second time.", "FIP 12.3 and 14.1c"),
              "bf": ("lose", "You lose the point", "Your shot hit their glass before bouncing on their ground. The ball must touch their ground first.", "FIP 13.1g"),
              "own": ("good", "Allowed", "You may hit the ball into your own glass so it rebounds over the net. It must then bounce on their ground before it touches their walls.", "FIP 14.1b and 13.1g"),
              "sv": ("good", "Good serve", "A serve that bounces in the box and then hits the glass is good. The receiver can play it off the glass before a second bounce.", "FIP 7.1 (glass is not a fault)")},
    "mesh": {"af": ("good", "In play", "After a bounce on their ground the ball may hit their metal fence. The rebound is often low or odd, but they must still play it before a second bounce.", "FIP 12.3 and 14.1c"),
             "bf": ("lose", "You lose the point", "Your shot hit their metal fence before bouncing on their ground.", "FIP 13.1g"),
             "own": ("lose", "You lose the point", "Your shot touched the metal fence on your own side. Only your glass may be used to play the ball back. (If their ball bounces and then hits your fence, that is fine: return it.)", "FIP 13.1l"),
             "sv": ("lose", "Fault", "A serve that bounces in the box and then touches the metal fence before its second bounce is a fault. In a rally it would be fine.", "FIP 7.1e")},
    "corner": {"af": ("good", "Good shot", "A ball that bounces in the corner where their wall meets the ground counts as a bounce on their side. It is good, though it often comes out low and hard to play.", "FIP 14.1i"),
               "bf": ("good", "Good shot", "Landing in the corner means it touched their ground and wall together. The rules count a bounce in the corner as a correct return.", "FIP 14.1i"),
               "own": ("info", "Their shot is good", "If their ball lands in the corner on your side, it is a good shot. You must still return it before a second bounce.", "FIP 14.1i"),
               "sv": _SVN},
    "stuck": {"af": ("win", "You win the point", "If your shot bounced on their side and then sticks in the fence, goes out through a hole in it, or stays on the flat top of a wall, you win the point.", "FIP 15.1"),
              "bf": ("lose", "You lose the point", "It touched their fence or wall before their ground, so the shot was already out.", "FIP 13.1g"),
              "own": ("lose", "You lose the point", "If your own shot sticks in your fence or on top of your wall, it never reached their side.", "FIP 13.1l"),
              "sv": _SVN},
    "out": {"af": ("win", "Good shot", "It bounced on their side first, so your shot was good. Where out-of-court play is allowed, they may run out and return it before a second bounce. If it is not allowed, you win the point.", "FIP 13.1d, 13.1e and 16"),
            "bf": ("lose", "You lose the point", "The ball left the court without bouncing on their ground first: it was out.", "FIP 13.1g"),
            "own": ("lose", "You lose the point", "Your shot left the court on your own side, so it never crossed the net to their ground.", "FIP 13.1"),
            "sv": ("lose", "Fault (no space outside)", "On a court without a safety area, a serve that bounces in the box and goes straight out through the door is a fault. Where out-of-court play is allowed, the receiver may chase it.", "FIP 7.1f")},
    "ceil": {"af": ("good", "Good shot", "It bounced on their side first, then hit the ceiling, a light or something outside the court. That counts as a correct return, and they will rarely get it back.", "FIP 14.1d"),
             "bf": ("lose", "You lose the point", "Your shot hit the ceiling or a light before bouncing on their ground.", "FIP 13.1g"),
             "own": ("lose", "You lose the point", "A lob that clips the ceiling or a light above your own side touched something that is not their ground.", "FIP 13.1g"),
             "sv": ("lose", "Fault", "A serve must bounce in the receiver's box first. One that hits the ceiling or a light before that did not.", "FIP 6.5")},
}
WZ_SVG = """<svg viewBox="0 0 700 215" id="wz-svg" role="img" aria-label="Two flat views of one half of a padel court: the back wall, and the side wall from the back wall to the net. Glass, metal fence, corner, top of the wall and ceiling can be tapped." style="width:100%;height:auto;display:block">
<rect width="700" height="215" rx="14" fill="#0e2468"/>
<g font-family="Onest, sans-serif" font-size="11" fill="#9fb0e0">
<path d="M20 22h660" stroke="#7a8ba8" stroke-width="2" stroke-dasharray="4 6"/>
<rect class="wz-z" data-z="ceil" x="20" y="6" width="660" height="26" fill="#fff" fill-opacity="0"/>
<text x="26" y="18" pointer-events="none">Ceiling or lights (indoor courts, at least 6 m up)</text>
<text x="20" y="48" pointer-events="none">Back wall (10 m wide)</text><text x="370" y="48" pointer-events="none">Side wall, from the back wall to the net</text>
<rect class="wz-z" data-z="mesh" x="20" y="54" width="300" height="30" fill="url(#wzmesh)"/>
<rect class="wz-z" data-z="glass" x="20" y="84" width="300" height="90" fill="#9cc4ea" fill-opacity=".45"/>
<rect class="wz-z" data-z="stuck" x="20" y="50" width="300" height="5" fill="#e4eef6" fill-opacity=".7"/>
<rect class="wz-z" data-z="mesh" x="370" y="54" width="300" height="30" fill="url(#wzmesh)"/>
<rect class="wz-z" data-z="mesh" x="430" y="84" width="60" height="30" fill="url(#wzmesh)"/>
<rect class="wz-z" data-z="mesh" x="490" y="84" width="180" height="90" fill="url(#wzmesh)"/>
<rect class="wz-z" data-z="glass" x="370" y="84" width="60" height="90" fill="#9cc4ea" fill-opacity=".45"/>
<rect class="wz-z" data-z="glass" x="430" y="114" width="60" height="60" fill="#9cc4ea" fill-opacity=".45"/>
<rect class="wz-z" data-z="out" x="590" y="124" width="40" height="50" fill="#0b1530" stroke="#e8f84a" stroke-dasharray="3 3"/>
<text x="610" y="153" text-anchor="middle" font-size="10" fill="#e8f84a" pointer-events="none">door</text>
<rect x="666" y="148" width="5" height="26" fill="#e4eef6"/><text x="668" y="198" text-anchor="middle" pointer-events="none">net</text>
<rect x="14" y="174" width="662" height="6" fill="#1e46c8"/>
<path class="wz-z" data-z="corner" d="M20 156v18h18z" fill="#e8f84a" fill-opacity=".85"/><path class="wz-z" data-z="corner" d="M370 156v18h18z" fill="#e8f84a" fill-opacity=".85"/>
<g pointer-events="none" fill="#e4eef6"><text x="170" y="134" text-anchor="middle">glass, 3 m</text><text x="170" y="73" text-anchor="middle">metal fence, 1 m</text><text x="400" y="134" text-anchor="middle">3 m</text><text x="460" y="150" text-anchor="middle">2 m</text><text x="560" y="110" text-anchor="middle">metal fence</text></g>
<text x="20" y="198" pointer-events="none">yellow corner = where wall meets floor</text><text x="400" y="198" text-anchor="middle" pointer-events="none">2 m</text><text x="460" y="198" text-anchor="middle" pointer-events="none">2 m</text>
</g>
<defs><pattern id="wzmesh" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#13307e"/><path d="M0 0v8" stroke="#7a8ba8" stroke-width="1.2"/></pattern></defs>
</svg>"""
wall = f'''<header class="hero"><div class="wrap"><h1>Padel wall rules: glass and fence calls explained</h1>
<p class="lead">Can you hit the wall in padel? Yes, but only in the right order. Tap what your shot touched and see the call with the ball path, or tap any wall on the court diagram to see its rule for the rally and the serve.</p>
{quick("In padel your shot must bounce on the other team's ground before it touches their glass or metal fence; after that bounce it may hit any wall and stays in play. On your own side you may hit the ball into your own glass to send it back, but never into your own metal fence (FIP rules 13.1 and 14.1). The metal frame around the mesh counts as fence, not glass (12.4).", "25 Dec 2026")}
<p class="muted" style="margin-top:10px">Jump to: <a href="#tap-a-wall">tap a wall</a> · <a href="#wall-path">check a whole rally, touch by touch</a> · <a href="#glass-or-fence">frame, joints and edges</a> · <a href="#at-a-glance">all wall calls with FIP rule numbers</a> · <a href="#before-the-wall">hit it before the wall?</a> · <a href="#touch-the-glass">can you touch the glass?</a> · <a href="#serve-walls">walls on the serve</a> · <a href="#hits-player">ball hits a player: leave it or play it?</a> · <a href="#wall-height">wall heights</a></p></div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="wr">
<div>
{_wq("first", "1. After you hit it, what did the ball touch first?", [("a", "Their ground (it bounced on their side)"), ("b", "Their glass or fence"), ("c", "My own glass"), ("d", "My own metal fence"), ("e", "The net"), ("f", "The ceiling or a light"), ("h", "An opponent"), ("g", "Me or my partner")])}
{_wq("a", "2. Then what happened?", [("ret", "They hit it back before a second bounce"), ("wall", "It hit their glass or fence"), ("two", "It bounced a second time"), ("out", "It left the court over a wall or through a door"), ("stuck", "It got stuck in the fence or on top of a wall")], True)}
{_wq("c", "2. Then what happened?", [("good", "It crossed the net and bounced on their side"), ("wall", "It crossed the net and hit their glass or fence first"), ("short", "It didn't make it over the net")], True)}
{_wq("e", "2. Then what happened?", [("good", "It went over and bounced on their side"), ("short", "It dropped back on my side"), ("wall", "It went over and hit their glass or fence first")], True)}
<button class="btn sm" type="button" id="wr-reset">Start again</button>
</div>
<aside class="result" id="wr-out" aria-live="polite"><div class="wr-svg">{WR_SVG}</div><div id="wr-txt"><h2>Make the call</h2><p>Tap what the ball touched and the verdict appears here. These are rally rules; for the serve, use the <a href="{href("serve-rules.html")}" style="color:#e8f84a">serve checker</a>.</p></div></aside>
</div></div></section>
{AD.format("wall-mid")}
<section id="tap-a-wall" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which walls can you hit in padel? Tap a wall</h2><p class="muted">Pick the moment, then tap a part of the court (or use the buttons). Last checked 17 Dec 2026 against the FIP Rules of Padel in force from 1 January 2026.</p></div>
<div class="card" id="wz">
<div class="seg" role="group" aria-label="When did the ball touch it?" style="margin-bottom:14px"><button type="button" data-m="af" aria-pressed="true">Their side, after the bounce</button><button type="button" data-m="bf" aria-pressed="false">Their side, before the bounce</button><button type="button" data-m="own" aria-pressed="false">My own shot, on my side</button><button type="button" data-m="sv" aria-pressed="false">A serve, after it bounced in the box</button></div>
{WZ_SVG}
<div class="opts" style="margin-top:12px" role="group" aria-label="Part of the court"><button class="opt" type="button" data-z="glass" aria-pressed="false">Glass (back or side)</button><button class="opt" type="button" data-z="mesh" aria-pressed="false">Metal fence (mesh)</button><button class="opt" type="button" data-z="corner" aria-pressed="false">Corner where wall meets floor</button><button class="opt" type="button" data-z="stuck" aria-pressed="false">Stuck in the fence or on top</button><button class="opt" type="button" data-z="out" aria-pressed="false">Over the wall or out the door</button><button class="opt" type="button" data-z="ceil" aria-pressed="false">Ceiling or lights</button></div>
<div id="wz-out" class="result" aria-live="polite" style="margin-top:14px"><h3>Tap a wall</h3><p>The call for that wall at that moment appears here, with the FIP rule number.</p></div>
</div></div></section>
<section><div class="wrap"><div class="sh"><h2>What are the wall rules in padel?</h2></div><div class="grid">
<div class="card"><span class="pill b">The golden rule</span><h3 style="margin-top:10px">Ground first, then walls</h3><p>Your shot must cross the net and bounce on their ground before it touches anything else on their side. After that bounce, the glass and the fence are both part of the game.</p></div>
<div class="card"><span class="pill b">Your side</span><h3 style="margin-top:10px">Your glass is a tool</h3><p>You can hit the ball into your own glass to send it back over the net. This is a normal shot in padel, often used when the ball gets past you into the corner.</p></div>
<div class="card"><span class="pill b">Your side</span><h3 style="margin-top:10px">Your fence is not</h3><p>Hitting the ball into the metal mesh on your own side loses the point. Only the glass may be used to play the ball back.</p></div>
<div class="card"><span class="pill b">Their side</span><h3 style="margin-top:10px">One bounce, then anything</h3><p>After one bounce on their side, the ball may hit their glass, their fence or both, as many times as it likes. They must hit it before it touches the ground a second time.</p></div>
<div class="card"><span class="pill b">Net</span><h3 style="margin-top:10px">Net cord is fine in a rally</h3><p>In a rally, a ball that clips the net and lands on their side is good. On the serve it is a let. Touching the net or the posts with your body or racket loses the point. More in the <a href="{href("net-rules.html")}">net rules checker</a>.</p></div>
<div class="card"><span class="pill b">Outside</span><h3 style="margin-top:10px">Out of the court</h3><p>A ball that bounces on their side and then flies out of the court was a good shot. At clubs that allow it, they may run out and play it back. If not, you win the point.</p></div>
</div></div></section>
<section id="wall-path" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Glass, then fence, then out? Check a whole shot touch by touch</h2><p class="muted">Tap everything the ball touched, in order. The call changes after each touch, so you can see the moment the point was won or lost.</p></div>
<div class="card" id="wp">
<div class="seg wp-seg" role="group" aria-label="Type of shot" style="margin-bottom:14px"><button type="button" data-k="rally" aria-pressed="true">My shot in a rally</button><button type="button" data-k="serve" aria-pressed="false">My serve</button></div>
<h3>What did the ball touch next?</h3>
<div class="opts" id="wp-btns"></div>
<p class="wp-path" id="wp-path" aria-live="polite">Touches so far: none</p>
<div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn sm" type="button" id="wp-undo">Undo last touch</button><button class="btn sm" type="button" id="wp-reset">Start again</button></div>
<div id="wp-out" class="result" aria-live="polite" style="margin-top:14px"><h3>Tap the first touch</h3><p>Start with the first thing the ball touched after your racket.</p></div>
<p style="margin:16px 0 8px"><b>Or try a common argument:</b></p>
<div class="opts" id="wp-pre"><button class="opt" type="button" data-p="rally:tg,tw,tf">Smash: ground, glass, fence</button><button class="opt" type="button" data-p="rally:mw,tg">Off my own glass and over</button><button class="opt" type="button" data-p="rally:net,tf">Net cord, then their fence</button><button class="opt" type="button" data-p="rally:tg,tw,side">Ground, glass, out over the side</button><button class="opt" type="button" data-p="serve:box,tw,tf">Serve: box, glass, fence</button><button class="opt" type="button" data-p="serve:net,box,tw,tg">Serve: net, box, glass</button></div>
</div></div></section>
<section id="glass-or-fence" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Does the metal frame count as glass or fence?</h2><p class="muted">As fence. FIP rule 12.4 says the mesh and its whole frame are part of the fence. That matters in two cases: your own shot, and the serve.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">What the ball hit</th><th scope="col">Counts as</th><th scope="col">Their side, after the bounce</th><th scope="col">My own shot, my side</th><th scope="col">Serve, after the bounce</th></tr></thead><tbody>
<tr><td>Glass or solid wall</td><td>Wall</td><td>In play</td><td>Allowed</td><td>Good</td></tr>
<tr><td>Wire mesh</td><td>Fence</td><td>In play</td><td>You lose the point</td><td>Fault</td></tr>
<tr><td>Metal frame that holds the mesh</td><td>Fence (12.4)</td><td>In play</td><td>You lose the point</td><td>Fault</td></tr>
<tr><td>Corner where the wall meets the ground</td><td>Their ground (14.1i)</td><td>Good shot</td><td>Not a return: it has to land on their side</td><td>Not named in the serve rules</td></tr>
<tr><td>Flat top of the wall, and it stays there</td><td>Stuck ball (15.1b)</td><td>You win the point</td><td>You lose the point</td><td>Not named in the serve rules</td></tr>
<tr><td>Joint or clip between two glass panels</td><td>Not named in the rules</td><td>In play either way</td><td>Agree before you start</td><td>Agree before you start</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">You may read online that a ball off the frame above the glass is out. The FIP text does not say that: after a good bounce on the ground, the frame is part of the court and the ball is still in play.</p></div></section>
<section id="at-a-glance" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Is it in if the ball hits the glass or the fence?</h2><p class="muted">Every common wall call in a rally, with the FIP rule it comes from.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Your shot</th><th scope="col">The call</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>Bounces on their side, then hits their glass</td><td>In play</td><td style="white-space:nowrap">12.3, 14.1c</td></tr>
<tr><td>Bounces on their side, then hits their metal fence</td><td>In play</td><td style="white-space:nowrap">12.3, 14.1c</td></tr>
<tr><td>Bounces on their side, then hits glass and fence several times</td><td>In play until it bounces on the ground again</td><td style="white-space:nowrap">12.3, 13.1c</td></tr>
<tr><td>Hits their glass or fence before bouncing</td><td>You lose the point</td><td style="white-space:nowrap">13.1g</td></tr>
<tr><td>Lands in the corner where their wall meets the ground</td><td>Good shot</td><td style="white-space:nowrap">14.1i</td></tr>
<tr><td>Hits your own glass, then bounces on their side</td><td>In play</td><td style="white-space:nowrap">14.1b</td></tr>
<tr><td>Hits your own glass, then goes straight into their glass</td><td>You lose the point</td><td style="white-space:nowrap">13.1g</td></tr>
<tr><td>Hits your own metal fence</td><td>You lose the point</td><td style="white-space:nowrap">13.1l</td></tr>
<tr><td>Their shot bounces on your side, then hits your fence or glass</td><td>In play: return it before a second bounce</td><td style="white-space:nowrap">12.3</td></tr>
<tr><td>Clips the net, then bounces on their side (rally)</td><td>In play</td><td style="white-space:nowrap">14.1e</td></tr>
<tr><td>Clips the net, then goes straight into their glass or fence</td><td>You lose the point</td><td style="white-space:nowrap">13.1h</td></tr>
<tr><td>Hits the ceiling or a light before bouncing on their side</td><td>You lose the point</td><td style="white-space:nowrap">13.1g</td></tr>
<tr><td>Bounces on their side, then hits the ceiling, lights or something outside</td><td>Good shot</td><td style="white-space:nowrap">14.1d</td></tr>
<tr><td>Bounces on their side, then sticks in the fence, goes through a hole or stays on top of a wall</td><td>You win the point</td><td style="white-space:nowrap">15.1</td></tr>
<tr><td>Bounces on their side, then leaves the court</td><td>Good shot: they play it outside (if allowed) or lose the point</td><td style="white-space:nowrap">13.1d, 13.1e, 16</td></tr>
<tr><td>Hits an opponent before bouncing</td><td>You win the point</td><td style="white-space:nowrap">14.1a</td></tr>
<tr><td>You touch the net or a post during the rally</td><td>You lose the point</td><td style="white-space:nowrap">13.1a</td></tr>
<tr><td>You hit the ball before it crosses to your side</td><td>You lose the point</td><td style="white-space:nowrap">13.1f</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">These calls follow the International Padel Federation (FIP) rules in force from January 2026. Club and league formats can add local rules, for example about out-of-court play. See the rest of the game on our <a href="{href("rules.html")}">interactive rules court</a>.</p>
</div></section>
<section id="before-the-wall" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Can you hit the ball before it hits the wall?</h2></div><div class="grid">
<div class="card"><h3>Yes, you choose</h3><p>No rule makes you wait for the glass. You can volley the ball before it bounces, hit it after the bounce before it reaches the wall, or let it come off the glass first. The only limit: play it before it bounces on the ground a second time (FIP 13.1c).</p></div>
<div class="card"><h3>As many walls as it likes</h3><p>After one bounce on your side, the ball may hit the back glass, the side glass and the fence, one after another. The rules set no limit on wall touches. Only the second bounce on the ground ends the rally.</p></div>
<div class="card"><h3>When to wait for the glass</h3><p>Deep, fast balls are often easier after the glass, because they slow down and come back towards you. Learn the timing in our guide to <a href="{href("padel-back-glass.html")}">playing off the back glass</a>, and practise it with the <a href="{href("drills.html")}">drills planner</a>.</p></div>
<div class="card"><h3>Fence balls are harder</h3><p>Glass gives a fairly true bounce. The metal fence often kills the ball or sends it out at an odd angle, so after a fence ball move in early and keep the swing short. It is still in play.</p></div>
</div></div></section>
<section id="touch-the-glass" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Can you touch the glass or fence in padel?</h2></div><div class="grid">
<div class="card"><h3>With your body, on your side: yes</h3><p>You can bump into your own glass or push off it. The list of ways to lose a point (FIP 13.1) covers the net, the net posts and the other team's side, not your own walls.</p></div>
<div class="card"><h3>With your racket: not on purpose</h3><p>We found no FIP rule that ends the point when your racket scrapes your own glass by accident as you play a ball. Hitting the glass or fence on purpose, in anger, is racket abuse under the conduct rules and can be punished.</p></div>
<div class="card"><h3>Their side: never</h3><p>Touching any part of the opponents' court with your body, clothes or racket while the ball is in play loses the point (13.1a). Their walls are part of their court.</p></div>
<div class="card"><h3>The door post is neutral</h3><p>Where out-of-court play is allowed, any player may touch or hold the upright post in the doorway above the height of the net post, 0.92 m (13.1b).</p></div>
</div></div></section>
<section id="back-over-the-net" style="padding-top:0"><div class="wrap"><div class="sh"><h2>What if the ball hits the wall and comes back over the net?</h2></div>
<p>A hard smash can bounce once, hit the back glass and fly back to the hitter's side. The shot was good, and the point is still alive for one moment:</p>
<ol class="b-why"><li><b>The team it was hit to</b> must still play it before it bounces a second time, on either side of the net.</li><li><b>They may reach over the net</b> to do it. It is a good return only if no body, clothes or racket touch the net, the posts or the other court (FIP 14.1g).</li><li><b>If nobody reaches it</b>, the second bounce ends the rally and the hitter wins the point (13.1c).</li><li><b>The hitters should leave it alone.</b> It is not their turn: the two pairs must hit the ball alternately (12.1).</li></ol>
<p class="muted" style="margin-top:12px">Every reach-over call is on the <a href="{href("net-rules.html")}">padel net rules checker</a>, and the shot itself is in our <a href="{href("padel-smash.html")}">padel smash guide</a>.</p></div></section>
<section id="hits-player" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Leave it or play it? When the ball hits a player in padel</h2><p class="muted">Their shot is flying at you without a bounce. If it would hit your glass or fence first, it is their mistake. If it touches you first, it is yours.</p></div>
<div class="card" id="lp">
<h3>1. Where is their shot going?</h3>
<div class="opts" id="lp-go"><button class="opt" type="button" data-v="out" aria-pressed="true">Straight into my glass or fence, no bounce</button><button class="opt" type="button" data-v="in" aria-pressed="false">It will bounce on my side first</button><button class="opt" type="button" data-v="serve" aria-pressed="false">It is a serve, not bounced yet</button></div>
<h3 style="margin-top:16px">2. What happens next?</h3>
<div class="opts" id="lp-do"><button class="opt" type="button" data-v="leave" aria-pressed="true">I leave it or move out of the way</button><button class="opt" type="button" data-v="body" aria-pressed="false">It hits my body or clothes (or my partner's)</button><button class="opt" type="button" data-v="racket" aria-pressed="false">I play it with my racket</button></div>
<div id="lp-out" class="result" aria-live="polite" style="margin-top:14px"><h3>Point to you</h3><p>Their shot touched your glass or fence before it bounced on your ground, so they lose the point (FIP 13.1g).</p></div>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><thead><tr><th scope="col">What happened</th><th scope="col">Who wins the point</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>Their shot hits you or your partner (body or clothes), before or after the bounce</td><td>They do, even if the ball was flying out</td><td>13.1k, 14.1a</td></tr>
<tr><td>Their shot hits your glass or fence before bouncing on your ground</td><td>You do</td><td>13.1g</td></tr>
<tr><td>Your own shot touches you or your partner</td><td>They do</td><td>13.1j</td></tr>
<tr><td>Their serve hits the receiver or partner, or a racket, before it bounces</td><td>The server does</td><td>8.5</td></tr>
<tr><td>Your serve hits you or your partner</td><td>Service fault</td><td>7.1d</td></tr>
<tr><td>You and your partner both hit the ball, one after the other or together</td><td>They do</td><td>13.1o</td></tr>
<tr><td>You hit the ball twice in two separate movements</td><td>They do (one movement is fine)</td><td>13.1i, 14.1h</td></tr>
<tr><td>You throw your racket at the ball</td><td>They do</td><td>13.1m</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>The ball is live until it touches something</h3><p>A ball flying at your back glass is not "out" yet. It is in play until it hits a wall, the ground, a player or a racket (FIP 12.2). That is why a ball that hits your leg on its way to the glass is your point lost.</p></div>
<div class="card"><h3>Touch it with the racket and it is your shot</h3><p>Once you play the ball, normal rules apply to your return: it must cross the net and bounce in their court first. The FIP text does not deal with a ball that just clips a racket you did not swing, so treat any racket touch as your shot.</p></div>
<div class="card"><h3>What good players do</h3><p>At the net, a fast drive at chest height is often going long. If you can tell it will hit your glass on the full, duck or step aside and call "out" to your partner early. If you are not sure, play it: <a href="{href("padel-volley.html")}">how to volley</a> and <a href="{href("padel-communication.html")}">partner calls</a>.</p></div>
</div>
<p class="muted" style="margin-top:12px">Rules from the FIP Rules of Padel in force from 1 Jan 2026 (padelfip.com), checked 25 Dec 2026. Our table and tool are our own summary of rules 7, 8, 12, 13 and 14; at a tournament the referee's call stands.</p>
</div></section>
<section id="wall-height" style="padding-top:0"><div class="wrap"><div class="sh"><h2>How high are the walls on a padel court?</h2><p class="muted">From the FIP court rules. All sizes are measured from inside the court.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Part of the court</th><th scope="col">Size</th></tr></thead><tbody>
<tr><td>Back wall</td><td>4 m high in total: 3 m of glass (or solid wall) with 1 m of metal fence on top</td></tr>
<tr><td>Side glass, stepped court</td><td>3 m high for the first 2 m from each back wall, then 2 m high for the next 2 m</td></tr>
<tr><td>Side glass, "crystal" court</td><td>3 m high for 4 m from each back wall, no step</td></tr>
<tr><td>Rest of the side</td><td>Metal fence closes the court, with a door gap on each side</td></tr>
<tr><td>Fence mesh holes</td><td>5 to 7.08 cm across (diagonal)</td></tr>
<tr><td>Free height above the court</td><td>At least 6 m with nothing in the way; 8 m suggested for new courts</td></tr>
<tr><td>Space outside for out-of-court play</td><td>At least 3 m wide (4 m suggested) and 4 m long on each side</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Every measurement of the court, net and lines is on our <a href="{href("court-dimensions.html")}">padel court dimensions</a> diagram.</p>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Can you play the ball outside the court in padel?</h2></div><div class="grid">
<div class="card"><h3>What it is</h3><p>Sometimes a strong smash bounces on your side and flies out over the wall or through the door. At some courts you are allowed to run out of the court and hit the ball back before it bounces a second time. In Spanish this is called a salida de pista.</p></div>
<div class="card"><h3>When it is allowed</h3><p>Only where the court is built for it: open door gaps and enough clear space outside. If the space isn't there, the club does not allow it, and a ball that bounces and leaves the court simply wins the point for the hitter.</p></div>
<div class="card"><h3>How to play it</h3><p>Run out through the door, let the ball drop, and hit it back over the wall into the opponents' court. Your feet can be outside the court only when out-of-court play is allowed. Agree on the local rule before you start. Every out-of-court call is on our <a href="{href("out-of-court-play.html")}">out-of-court play checker</a>.</p></div>
</div></div></section>
<section id="serve-walls" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Are the wall rules different on the serve?</h2></div><div class="grid">
<div class="card"><h3>Glass after the bounce: fine</h3><p>A serve that bounces in the correct service box and then hits the glass is a good serve, just like in a rally.</p></div>
<div class="card"><h3>Fence after the bounce: fault</h3><p>A serve that bounces in the box and then hits the metal fence before a second bounce is a fault (FIP 7.1e). In a rally the fence would be fine, so this catches many new players out. It is still a fault if the ball touches the glass first and the fence second. On a court with no space outside, a serve that bounces in and goes straight out through the door is also a fault (7.1f).</p></div>
<div class="card"><h3>Net, then in: let</h3><p>A serve that clips the net and lands in the right box is a let and is played again, unless it then hits the fence. All serve calls are on the <a href="{href("serve-rules.html")}">serve rules checker</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Learn to play off the glass</h3><p>Letting the ball come off the back glass is the big new skill. Practise it with the <a href="{href("drills.html")}">drills planner</a>.</p></div>
<div class="card"><h3>Other calls</h3><p>Net touches and reaching over: the <a href="{href("net-rules.html")}">net rules checker</a>. Who serves and when: the <a href="{href("serve-rules.html")}">serve rules</a>.</p></div>
<div class="card"><h3>Keep the score</h3><p>Settle the call, then track the match with the <a href="{href("score.html")}">score keeper</a>, including golden point.</p></div>
</div></div></section>'''
wall_faq = [
    ("Can you hit the ball off your own wall in padel?", "Yes, off your own glass. You can hit the ball into your glass so it rebounds over the net, as long as it then bounces on the other side before touching their walls. Hitting your own metal fence loses the point."),
    ("Is it in if the ball hits the fence in padel?", "If the ball bounced on the ground first, yes: it stays in play. If it hit the fence before bouncing on the other side, the player who hit it loses the point."),
    ("What happens if the ball goes out of the court in padel?", "If it bounced on the opponents' side first, the shot was good. Where out-of-court play is allowed, the opponents may run out and return it before a second bounce, unless it left over the back wall. Otherwise the hitter wins the point."),
    ("Is a net cord a let in padel?", "Only on the serve. During a rally, a ball that touches the net and lands on the other side is in play, and players carry on."),
    ("What if the ball gets stuck in the fence in padel?", "If it bounced on the opponents' side and then gets stuck in the mesh, goes out through a hole, or stays on top of the wall, the player who hit it wins the point."),
    ("Can you touch the net in padel?", "No. Touching the net, the posts or the opponents' court with your body, clothes or racket while the ball is in play loses the point."),
    ("What if the ball hits the ceiling in padel?", "If your shot hits the ceiling or a light before bouncing on the opponents' side, you lose the point."),
    ("Can the serve hit the fence in padel?", "No. If the serve bounces in the service box and then hits the metal fence before bouncing again, it is a fault. Hitting the glass after the bounce is fine."),
    ("Can you hit the ball before it hits the back wall in padel?", "Yes. No rule makes you wait for the glass. You can volley it, hit it after the bounce before it reaches the wall, or let it rebound off the glass first. You only have to play it before it bounces on the ground a second time."),
    ("Is it in if the ball lands in the corner in padel?", "Yes. FIP rule 14.1(i) says a ball that bounces in the corner where the opponents' wall meets their ground is a correct return, even though it often comes out low and is hard to play."),
    ("What if the ball hits the ceiling after it bounces in padel?", "If your shot bounced on the opponents' side first and then hits the ceiling, the lights or anything outside the court, it was a good shot (FIP rule 14.1(d)). If it hit the ceiling before bouncing on their side, you lose the point."),
    ("How high are the walls on a padel court?", "The back walls are 4 m high: 3 m of glass with 1 m of metal fence on top. The side glass is 3 m high for 2 m from each back wall, then 2 m high for the next 2 m; the rest of the side is metal fence."),
    ("Can the ball hit your own fence after the opponents' shot bounces?", "Yes. If their shot bounces on your side and then hits your fence or glass, it is still in play and you can return it before a second bounce. You only lose the point if your own shot hits your own fence."),
    ("Can the ball hit more than one wall in padel?", "Yes. After it bounces once on the opponents' side, it may hit the glass, the fence or both, as many times as it likes. They must play it before it touches the ground a second time."),
    ("Is the metal frame part of the glass or the fence in padel?", "The fence. FIP rule 12.4 says the mesh and its whole frame are part of the fence. After a bounce on the ground the ball is still in play off the frame, but your own shot into your own frame loses the point, and a serve that bounces in and then hits the frame is a fault."),
    ("Can you touch the glass with your racket or body in padel?", "Yes, on your own side. FIP rule 13.1 takes the point away for touching the net, the net posts or any part of the opponents' court, not your own walls. Hitting the glass on purpose with your racket is racket abuse and can be punished."),
    ("What happens if the ball hits the glass and goes back over the net in padel?", "The shot was good. The team it was hit to may still play it before the second bounce, even by reaching over the net, as long as they touch nothing (FIP rule 14.1(g)). If they can't, the team that hit it wins the point."),
    ("What happens if the ball hits a player in padel?", "The player it hits loses the point. If the other team's shot touches your body or clothes, or your partner's, before or after it bounces, the point goes to them (FIP rule 13.1(k)). If your own shot touches you or your partner, you lose it too (13.1(j))."),
    ("The ball was going straight into my back glass but hit me first. Whose point is it?", "Theirs. The ball stays in play until it touches something, and it touched you before the glass, so rule 13.1(k) applies. If you had stepped out of the way, it would have hit your glass without bouncing and you would have won the point (13.1(g))."),
    ("Can you volley a ball that is going out in padel?", "Yes. You do not have to wait to see if it hits your glass. But once your racket touches it, it is your shot: it has to go over the net and bounce in their court, or you lose the point. If you can clearly see it will hit your glass on the full, leaving it is the safer choice."),
    ("What if the serve hits the receiver before it bounces in padel?", "The point goes to the server. FIP rule 8.5 says a serve that hits either receiving player or their rackets before it bounces is a point for the server. The receiver must let the serve bounce in the box first."),
    ("Can a serve hit the glass and then the fence in padel?", "No, that is a fault. A serve may bounce in the box and hit the glass, but if it touches the metal fence at any time before its second bounce it is a fault (FIP rule 7.1(e))."),
]
page("wall-rules.html", "Padel Wall Rules: Glass and Fence Rules Explained (FIP 2026)",
     "Padel wall rules in plain English: the ball must bounce before it hits their glass or fence; use your own glass, never your fence. Check any shot by touch.", wall + f'<script>window.WR={json.dumps(WR)};window.WZ={json.dumps(WZ)};</script>', wall_faq, "Wall and fence rules")

# ---------------- PADEL VS TENNIS VS PICKLEBALL ----------------
# Courts drawn to scale, 10 px per metre, centred on the net.
def _rc(w, h): return 130 - w * 5, 65 - h * 5
_tx, _ty = _rc(23.77, 10.97); _sy = 65 - 8.23 * 5
_px, _py = _rc(20, 10); _kx, _ky = _rc(13.41, 6.10)
VS_SVG = f'''<svg viewBox="0 0 260 130" class="vs-court" role="img" aria-label="Tennis, padel and pickleball courts drawn to the same scale, one on top of the other, all centred on the net.">
<rect width="260" height="130" rx="8" fill="#0b1c55"/>
<g class="vs-g" data-s="t" fill="none" stroke="#ffffff" stroke-width=".8"><rect x="{_tx:.2f}" y="{_ty:.2f}" width="237.7" height="109.7" fill="#2e8a5a" fill-opacity=".28"/><path d="M{_tx:.2f} {_sy:.2f}h237.7M{_tx:.2f} {130-_sy:.2f}h237.7M66 {_sy:.2f}v82.3M194 {_sy:.2f}v82.3M66 65h128"/></g>
<g class="vs-g" data-s="p" fill="none" stroke="#ffffff" stroke-width=".8"><rect x="{_px}" y="{_py}" width="200" height="100" fill="#1d55e6" fill-opacity=".55"/><path d="M60.5 {_py}v100M199.5 {_py}v100M60.5 65h139"/><rect x="{_px}" y="{_py}" width="200" height="100" stroke="#9cc4ea" stroke-width="2.6" opacity=".8"/></g>
<g class="vs-g" data-s="k" fill="none" stroke="#e8f84a" stroke-width=".9"><rect x="{_kx:.2f}" y="{_ky:.2f}" width="134.1" height="61" fill="#e8f84a" fill-opacity=".14"/><rect x="108.7" y="{_ky:.2f}" width="42.6" height="61" fill="#e8f84a" fill-opacity=".22"/><path d="M{_kx:.2f} 65h45.75M151.3 65h45.75"/></g>
<path d="M130 6v118" stroke="#e4eef6" stroke-width="1.6"/>
</svg>'''
VS = {
    "t": {"name": "Tennis", "m": [23.77, 10.97], "ft": [78, 36], "note": "Doubles court. Singles uses 8.23 m (27 ft) of the width.", "net": "About 0.91 m (3 ft) in the middle, 1.07 m (3.5 ft) at the posts", "walls": "None. The lines decide in or out."},
    "p": {"name": "Padel", "m": [20, 10], "ft": [65.6, 32.8], "note": "The same court for every game, closed in by glass and metal fence.", "net": "88 cm (34.6 in) in the middle, 92 cm (36.2 in) at the posts", "walls": "Glass and fence all round, and you play off them."},
    "k": {"name": "Pickleball", "m": [13.41, 6.10], "ft": [44, 20], "note": "The same court for singles and doubles, with a 2.13 m (7 ft) non-volley zone, the kitchen, each side of the net.", "net": "86 cm (34 in) in the middle, 91 cm (36 in) at the sidelines", "walls": "None. The lines decide in or out."},
}
vs_q = lambda qid, label, opts: f'<div class="q vsq" data-q="{qid}"><h3>{label}</h3><div class="opts">' + "".join(f'<button class="opt" type="button" data-v="{v}" aria-pressed="false">{t}</button>' for v, t in opts) + '</div></div>'
# Points per answer: tennis, padel, pickleball.
VSQ = {
    "who": {"one": [2, 0, 1], "group": [1, 2, 2], "any": [1, 1, 1]},
    "fit": {"easy": [0, 1, 2], "mid": [1, 2, 1], "hard": [2, 1, 0]},
    "past": {"none": [0, 2, 2], "some": [1, 2, 1], "lots": [2, 1, 1]},
    "fun": {"walls": [0, 3, 0], "touch": [0, 1, 3], "power": [3, 1, 0]},
    "time": {"quick": [0, 1, 2], "hour": [1, 2, 1], "long": [2, 1, 0]},
}
VSWHY = {
    "t": "Tennis gives you the most space, the biggest serves and the most running. It is played singles or doubles, and it takes the longest to learn well, so it rewards players who enjoy practising technique.",
    "p": "Padel is almost always played as two against two on a small court with walls. The underhand serve and the glass keep the ball in play, so new players get real rallies early, and it is very social.",
    "k": "Pickleball has the smallest court, a light plastic ball and an underhand serve. Players often say it is the quickest of the three to pick up, and it is easy on the joints. Games are won with soft shots near the net as much as with power.",
}
vs = f'''<header class="hero"><div class="wrap"><h1>Padel vs tennis vs pickleball.</h1>
<p class="lead">Three racket sports, three very different games. See the courts drawn to the same scale, compare the rules side by side, then answer five quick questions to see which one suits you best.</p>
{quick("Padel is played almost always in doubles on a 20 × 10 m court closed in by glass walls you can play off, with a solid racket full of holes and a low-pressure felt ball. Tennis has the biggest court (23.77 × 10.97 m for doubles), no walls and an overhead serve. Pickleball has the smallest court (13.41 × 6.10 m, or 44 × 20 ft), a solid paddle, a plastic ball and a no-volley zone called the kitchen. Padel and pickleball are not the same sport.")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="vs-layout" id="vs">
<div class="court-art vs-art"><div class="vs-bar"><div class="seg" id="vs-show" role="group" aria-label="Show court"><button type="button" data-v="all" aria-pressed="true">All three</button><button type="button" data-v="t" aria-pressed="false">Tennis</button><button type="button" data-v="p" aria-pressed="false">Padel</button><button type="button" data-v="k" aria-pressed="false">Pickleball</button></div>
<div class="seg" id="vs-unit" role="group" aria-label="Units"><button type="button" data-v="m" aria-pressed="true">Metres</button><button type="button" data-v="ft" aria-pressed="false">Feet</button></div></div>
{VS_SVG}
<ul class="vs-key"><li><i class="k-t"></i>Tennis</li><li><i class="k-p"></i>Padel</li><li><i class="k-k"></i>Pickleball</li></ul></div>
<aside class="card zpanel" id="vs-info" aria-live="polite"></aside>
</div></div></section>
{AD.format("vs-mid")}
<section><div class="wrap"><div class="sh"><h2>What is the difference between padel, tennis and pickleball?</h2><p class="muted">The main rules of each sport, side by side.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt vs-t"><thead><tr><th scope="col"></th><th scope="col">Padel</th><th scope="col">Tennis</th><th scope="col">Pickleball</th></tr></thead><tbody>
<tr><th scope="row">Court</th><td>20 × 10 m</td><td>23.77 × 10.97 m (doubles)</td><td>13.41 × 6.10 m (44 × 20 ft)</td></tr>
<tr><th scope="row">Walls</th><td>Yes, glass and fence, part of the game</td><td>No</td><td>No</td></tr>
<tr><th scope="row">Net in the middle</th><td>88 cm</td><td>About 91 cm</td><td>86 cm (34 in)</td></tr>
<tr><th scope="row">Players</th><td>Almost always doubles</td><td>Singles or doubles</td><td>Singles or doubles</td></tr>
<tr><th scope="row">Serve</th><td>Underhand, after a bounce, hit at or below the waist, diagonally</td><td>Usually overhead, no bounce needed</td><td>Underhand, below the waist, diagonally</td></tr>
<tr><th scope="row">Special rule</th><td>Ball may hit the walls after one bounce</td><td>None like it</td><td>No volleys in the kitchen; the ball must bounce once on each side first</td></tr>
<tr><th scope="row">Scoring</th><td>15, 30, 40, game; sets to six; golden point or Star Point at 40-40 in many games</td><td>15, 30, 40, game; sets to six</td><td>Games to 11, win by 2; traditionally only the serving side scores</td></tr>
<tr><th scope="row">Racket</th><td>Solid, no strings, with holes</td><td>Strung racket</td><td>Solid paddle, no holes</td></tr>
<tr><th scope="row">Ball</th><td>Felt ball with lower pressure than tennis</td><td>Pressurised felt ball</td><td>Light plastic ball with holes</td></tr>
<tr><th scope="row">Learning curve</th><td>Moderate: rallies come quickly</td><td>Steepest</td><td>Quickest to pick up</td></tr>
<tr><th scope="row">Body</th><td>Quick reactions, short sprints, lots of bending</td><td>Most running and endurance</td><td>Lowest impact, balance and touch</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Padel figures from the FIP rules (see our <a href="{href("court-dimensions.html")}">padel court dimensions</a>). Pickleball court, net, kitchen and scoring from USA Pickleball. Tennis court and net from the ITF rules of tennis. Local leagues can use other formats. For all six racket sport courts in metres and feet, and an overlay of any two, see <a href="{href("court-sizes-compared.html")}">court sizes compared</a>.</p>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which sport suits you: padel, tennis or pickleball?</h2><p class="muted">Five questions, no right answers.</p></div>
<div class="quiz" id="vsq">
<div>
{vs_q("who", "1. Who will you usually play with?", [("one", "One friend"), ("group", "Three friends or a group"), ("any", "Either")])}
{vs_q("fit", "2. How hard do you want to work?", [("easy", "Gentle on my joints"), ("mid", "A good sweat"), ("hard", "Lots of running")])}
{vs_q("past", "3. Have you played a racket sport before?", [("none", "Never"), ("some", "A little"), ("lots", "Yes, quite a lot")])}
{vs_q("fun", "4. What sounds most fun?", [("walls", "Long rallies off the walls"), ("touch", "Soft, clever shots at the net"), ("power", "Big serves and an open court")])}
{vs_q("time", "5. How long until you want to enjoy real games?", [("quick", "The first session"), ("hour", "A few weeks is fine"), ("long", "Happy to learn for months")])}
<button class="btn sm" type="button" id="vsq-reset">Start again</button>
</div>
<aside class="result" id="vsq-out" aria-live="polite"><h2>Your match</h2><p>Answer the questions and your best fit appears here. You can change any answer.</p></aside>
</div></div></section>
<section><div class="wrap"><div class="sh"><h2>What makes padel different from tennis and pickleball?</h2></div><div class="grid">
<div class="card"><span class="pill b">Padel</span><h3 style="margin-top:10px">The walls change everything</h3><p>In padel the ball can bounce once and then hit the glass, and you can still play it. That gives you a second chance on many shots, so rallies last longer. Read the <a href="{href("wall-rules.html")}">wall and fence rules</a>.</p></div>
<div class="card"><span class="pill i">Tennis</span><h3 style="margin-top:10px">Space and the serve</h3><p>A tennis court is the biggest of the three, and the overhead serve is a weapon. You need more running and more technique before rallies feel easy.</p></div>
<div class="card"><span class="pill a">Pickleball</span><h3 style="margin-top:10px">The kitchen</h3><p>Pickleball has a 7 ft (2.13 m) zone each side of the net where you can't volley. It stops players smashing from the net, so soft drop shots, called dinks, matter a lot.</p></div>
<div class="card"><span class="pill b">Padel</span><h3 style="margin-top:10px">Scoring like tennis</h3><p>Padel uses the tennis count, but at 40-40 many games use a golden point or the newer Star Point. Keep track with our <a href="{href("score.html")}">score keeper</a> and see <a href="{href("golden-point-star-point.html")}">golden point vs Star Point</a>.</p></div>
<div class="card"><span class="pill a">Pickleball</span><h3 style="margin-top:10px">Only servers score</h3><p>In the traditional pickleball format, only the serving side can win points, and a game goes to 11, won by two. Some events now try rally scoring, where every rally counts.</p></div>
<div class="card"><span class="pill i">All three</span><h3 style="margin-top:10px">Different kit</h3><p>A tennis racket has strings. A padel racket is solid foam with holes. A pickleball paddle is solid and flat. Each sport also has its own ball, so you can't swap them.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Is padel or pickleball easier? Which is harder to master?</h2></div>
<p style="max-width:760px">Pickleball is usually easier on day one: the court is small, the ball is slow and light, and you can play a real game in your first hour. Padel takes a few more sessions, mostly because you must learn to let the ball come off the glass. Red Bull and the PPA Tour both say padel is harder at higher levels, because the walls add angles and the lob and overheads take time to learn.</p>
<div class="tbl"><table><thead><tr><th>Stage</th><th>Padel</th><th>Pickleball</th></tr></thead><tbody>
<tr><td>First session</td><td>Rallies come quickly, but the glass is confusing</td><td>Games in the first hour; the kitchen rule is the main thing to learn</td></tr>
<tr><td>First month</td><td>Learn to use the back glass, the lob and where to stand as a pair</td><td>Learn the dink, the third-shot drop and staying out of the kitchen</td></tr>
<tr><td>Hardest skills</td><td>Shots off two walls, the bandeja and víbora, defending smashes</td><td>Soft game at the net, fast hand battles, shot patience</td></tr>
<tr><td>On the body</td><td>More bending, short sprints and overheads</td><td>Lower impact, but lots of quick stops</td></tr>
<tr><td>Who to play with</td><td>Almost always doubles: you need four</td><td>Singles or doubles</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Sources, checked 29 Nov 2026: Red Bull "Padel vs pickleball vs tennis" (Jun 2024: pickleball easy to learn for beginners; padel challenging at advanced levels), PPA Tour blog "Padel vs pickleball" (2024: pickleball fairly easy to learn; padel wall play takes time) and Playtomic (2025: both easy to pick up). Note: one is a pickleball tour and one a padel booking app. The stage table is our own summary. Your own racket-sport background matters too. Check your padel level after a few weeks with the <a href="{href("level-calculator.html")}">level calculator</a>, or see the <a href="{href("pickleball-rules.html")}">pickleball rules</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Is padel easy to learn if you play tennis or pickleball?</h2></div><div class="grid">
<div class="card"><h3>From tennis</h3><p>Your volleys and footwork help a lot. The hard part is letting the ball pass you and come off the glass instead of hitting it early. Shorten your swing: big tennis swings send the ball into the back glass. Start with the <a href="{href("shots.html")}">shot library</a>.</p></div>
<div class="card"><h3>From pickleball</h3><p>You already know the underhand serve and how to win at the net. In padel the serve must bounce first, there is no kitchen, and lobs over the net players are a main weapon. Learn <a href="{href("positioning.html")}">where to stand</a> as a pair.</p></div>
<div class="card"><h3>Brand new</h3><p>Padel is a good first racket sport: the court is small and the walls keep the ball in. Read the <a href="{href("beginners.html")}">first match checklist</a> and find a <a href="{href("racket-finder.html")}">racket that suits you</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Ready to try padel?</h3><p>The <a href="{href("beginners.html")}">beginner's guide</a> has the rules for a first game, and the <a href="{href("padel-equipment.html")}">kit planner</a> shows what to bring.</p></div>
<div class="card"><h3>Which ball?</h3><p>The three balls are not the same: size, weight and bounce side by side in <a href="{href("padel-balls.html")}#ball-compare">padel ball vs tennis ball vs pickleball ball</a>. Never heard of paddleball? It is a wall game with no net: <a href="{href("padel-vs-racquetball.html")}#paddleball">padel vs paddleball</a>.</p></div>
<div class="card"><h3>Learn the walls</h3><p>The glass is the biggest change from tennis and pickleball. Try the <a href="{href("wall-rules.html")}">wall and fence rules</a> checker. Played racquetball or platform tennis? See <a href="{href("padel-vs-racquetball.html")}">how padel compares</a>.</p></div>
<div class="card"><h3>Playing with your kids?</h3><p>Padel is easy for families to share. Find the right junior weight in the <a href="{href("padel-racket-for-kids.html")}">padel racket for kids</a> finder.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Trying padel for the first time?</h3><p>Most clubs rent rackets. If you want your own, start with a forgiving round racket and proper court shoes.</p><ul class="aff-links"><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-rackets")}" {AFF_ATTR}>All rackets</a></li><li><a href="{go("padel-shoes")}" {AFF_ATTR}>Padel shoes</a></li><li><a href="{go("padel-balls")}" {AFF_ATTR}>Padel balls</a></li></ul>{AFF_NOTE}</div></div></section>'''
vs_faq = [
    ("What is the difference between padel and pickleball?", "Padel is played on a 20 × 10 m court with glass walls you can use, with a solid holed racket and a felt ball, almost always in doubles. Pickleball is played on a smaller 44 × 20 ft court with no walls, a solid paddle and a plastic ball, and it has a non-volley zone called the kitchen."),
    ("Is padel easier than tennis?", "For most beginners, yes. The court is smaller, the serve is underhand and the walls keep the ball in play, so rallies come much sooner than in tennis."),
    ("Is padel or pickleball easier to learn?", "Pickleball is usually easier on the first day: the court is smaller and the ball is slower, so you can play a real game in your first hour. Padel takes a few more sessions because you must learn the walls. Many people play both."),
    ("Is padel harder than pickleball?", "To master, usually yes: Red Bull and the PPA Tour both say so. The glass walls add angles and second chances, and shots like the lob, bandeja and defending a smash take time. Pickleball's hardest part is the soft game at the kitchen line."),
    ("Which court is bigger, padel or pickleball?", "Padel. A padel court is 20 × 10 m (200 m²). A pickleball court is 13.41 × 6.10 m (about 82 m²), so it is less than half the size."),
    ("Is a padel court smaller than a tennis court?", "Yes. A padel court is 20 × 10 m. A tennis doubles court is 23.77 × 10.97 m, so padel covers about three quarters of the area, and the walls make it feel even smaller."),
    ("Is padel scored like tennis?", "Yes: 15, 30, 40 and game, with sets to six. Many padel games use a golden point at 40-40, and the pro tours use Star Point from 2026."),
    ("Are padel and pickleball the same thing?", "No. They are different sports. Padel has glass walls, a felt ball and a racket with holes, on a 20 × 10 m court. Pickleball has no walls, a plastic ball with holes and a solid paddle, on a 44 × 20 ft court with a kitchen zone."),
    ("Can you use a tennis racket or pickleball paddle for padel?", "No. Padel rackets are solid with holes and no strings, and the FIP rules set their size. Each sport has its own racket and ball."),
    ("Which is the best workout: padel, tennis or pickleball?", "Tennis usually means the most running. Padel is lots of short, quick movements and bending. Pickleball is the lowest impact of the three. Any of them is good exercise if you play regularly."),
]
page("padel-vs-tennis-vs-pickleball.html", "Padel vs Tennis vs Pickleball: Differences + Courts to Scale",
     "Padel vs tennis vs pickleball: court size, walls, serve, scoring and kit side by side, the three courts drawn to scale, and a quiz to pick your sport.",
     vs + f'<script>window.VS={json.dumps({"c": VS, "q": VSQ, "why": VSWHY})};</script>', vs_faq, "Padel vs tennis vs pickleball")

# ---------------- RACKET WEIGHT AND BALANCE ----------------
def _rbr(k):
    return f'''<div class="rb-r" data-r="{k}"><div class="rb-rh"><h3><i class="rb-dot rb-{k.lower()}"></i>Racket {k}</h3></div>
<label class="rb-l" for="rb-w-{k}">Weight <output id="rb-wo-{k}">360 g</output></label>
<div class="rb-in"><input type="range" id="rb-w-{k}" min="320" max="395" step="1" value="360" data-f="w"><input type="number" min="320" max="395" step="1" value="360" data-f="w" aria-label="Racket {k} weight in grams"><span>g</span></div>
<label class="rb-l" for="rb-b-{k}">Balance point <output id="rb-bo-{k}">265 mm</output></label>
<div class="rb-in"><input type="range" id="rb-b-{k}" min="240" max="295" step="1" value="265" data-f="b"><input type="number" min="240" max="295" step="1" value="265" data-f="b" aria-label="Racket {k} balance in millimetres from the butt"><span>mm</span></div>
<p class="rb-l">Shape</p><div class="opts rb-shape" role="group" aria-label="Racket {k} shape">{"".join(f'<button type="button" class="opt" data-v="{s}" aria-pressed="false">{n}</button>' for s, n in (("round", "Round"), ("teardrop", "Teardrop"), ("diamond", "Diamond")))}</div>
<p class="rb-l">Or fill with a typical racket</p><div class="rb-pre">{"".join(f'<button type="button" class="btn ghost sm" data-p="{s}">{n}</button>' for s, n in (("round", "Typical round"), ("teardrop", "Typical teardrop"), ("diamond", "Typical diamond")))}</div>
</div>'''

rb = f'''<header class="hero"><div class="wrap"><h1>Padel racket weight and balance, decoded.</h1>
<p class="lead">Type in the weight and balance from the spec sheet. See where the weight sits on a racket drawn to scale, what it means for power, speed and your arm, and how two rackets compare.</p>
{quick("Balance is the distance in mm from the bottom of the handle to the point where the racket balances. Under about 260 mm is low (head-light: control, quick hands, easier on the arm), about 260 to 270 mm is medium, and over about 270 mm is high (head-heavy: more power, more load on the elbow). Most adult rackets weigh about 345 to 385 g; most improving players do well at about 355 to 370 g.")}</div></header>
<section style="padding-top:10px"><div class="wrap rb-layout" id="rb">
<div class="card rb-form">{_rbr("A")}{_rbr("B")}
<p class="muted" style="margin:6px 0 0;font-size:.9rem">Balance is measured in millimetres from the bottom of the handle. No figure on the box? <a href="#measure">Find it at home</a> in a minute.</p></div>
<aside class="result rb-out" aria-live="polite">
<svg class="rb-svg" id="rb-svg" viewBox="0 0 600 520" role="img" aria-label="Racket A and racket B drawn to scale with their balance points marked"></svg>
<ul class="rb-key"><li><i class="rb-dot rb-a"></i>Racket A</li><li><i class="rb-dot rb-b"></i>Racket B</li><li><i class="rb-dash"></i>Middle of the racket (227.5 mm)</li></ul>
<div id="rb-txt"></div>
<button class="btn sm lime" type="button" id="rb-copy">Copy comparison</button>
</aside>
</div></section>
<section style="padding-top:0"><div class="wrap"><p class="muted" style="max-width:80ch">The bars are a rough guide worked out from weight and balance only. The core foam, face material, thickness and how stiff the racket is also change how it feels, so try a racket before you buy when you can.</p></div></section>
{AD.format("balance-mid")}
<section><div class="wrap"><div class="sh"><h2>What is a good balance for a padel racket?</h2><p class="muted">Every padel racket has more weight above its middle point.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Balance</th><th scope="col">Rough balance point</th><th scope="col">How it feels</th><th scope="col">Often found on</th></tr></thead><tbody>
<tr><td>Low (head-light)</td><td>Under about 260 mm</td><td>Quick to move, easy to control, gentler on the arm. Less free power.</td><td>Round rackets</td></tr>
<tr><td>Medium (even)</td><td>About 260 to 270 mm</td><td>A mix of control and power.</td><td>Teardrop rackets</td></tr>
<tr><td>High (head-heavy)</td><td>Over about 270 mm</td><td>More weight behind smashes and hard hits. Slower at the net and more load on the elbow and shoulder.</td><td>Diamond rackets</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Shops and brands draw these lines in slightly different places, so treat them as a guide. A racket is 45.5 cm long at most, so its middle is 227.5 mm from the bottom. Most rackets balance well above that, between about 250 and 285 mm.</p>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Shape is only a clue</h3><p>Round rackets are usually head-light and diamond rackets head-heavy, but not always. Some round rackets are quite head-heavy, and some diamonds are fairly even. The balance figure tells you more than the shape.</p></div>
<div class="card"><h3>Shape moves the sweet spot</h3><p>The sweet spot is the part of the face that gives the cleanest hit. On a round racket it is big and in the middle. On a teardrop it sits a little higher. On a diamond it is smaller and near the top. Compare all three: <a href="{href("padel-racket-shapes.html")}">racket shapes</a>.</p></div>
<div class="card"><h3>Balance changes the swing</h3><p>Two rackets with the same weight can feel very different. The one with the weight further up feels heavier when you swing it, because more of the weight is far from your hand.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How heavy should a padel racket be?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Weight</th><th scope="col">Range</th><th scope="col">Tends to suit</th></tr></thead><tbody>
<tr><td>Light</td><td>Under about 355 g</td><td>New players, juniors, players with sore elbows or shoulders, and anyone who wants fast hands at the net.</td></tr>
<tr><td>Medium</td><td>About 355 to 370 g</td><td>Most improving players. A good mix of feel and power.</td></tr>
<tr><td>Heavy</td><td>Over about 370 g</td><td>Strong, experienced players who hit hard and want more power and stability.</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Most adult rackets weigh between about 345 and 385 g. Weights on the box can be a few grams out, and many are given as a range, such as 360 to 375 g.</p></div></section>
<section style="padding-top:0" id="women"><div class="wrap"><div class="sh"><h2>What padel racket weight is best for women?</h2><p class="muted">Pick by strength, arm history and level, not by gender alone. Shop guides give these starting ranges.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Player</th><th scope="col">Starting range</th><th scope="col">Why</th></tr></thead><tbody>
<tr><td>New player, or sore elbow or shoulder</td><td>About 340 to 360 g</td><td>Easier to swing and to stop, so less load on the arm while technique is new.</td></tr>
<tr><td>Most women club players</td><td>About 345 to 360 g</td><td>The range most shop guides give as an average. A good mix of control and enough power.</td></tr>
<tr><td>Strong or experienced, hits hard</td><td>About 360 to 370 g</td><td>More stability on smashes and volleys against hard hitters.</td></tr>
<tr><td>Advanced attacking player</td><td>About 365 to 375 g</td><td>Close to what advanced players of any gender use. Only if your arm copes over a long match.</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Balance counts as much as grams: a 355 g head-heavy racket can feel heavier than a 365 g head-light one, so check both in the decoder above. An overgrip adds about 8 g at the handle. Rackets sold as "women's" are usually just lighter or a different colour; the rules are the same for all rackets. The simple test: you should still swing it fast in the last game of a long match. Sources, checked 27 Nov 2026: Justpadel "Which weight padel racket should you choose?" (17 Jun 2026: women average 345-360 g, beginners and injury-prone 345-365 g, advanced 370-380 g), Zona de Padel "How to choose the weight of a padel racket" (3 Aug 2023: ranges by body weight, light under 355 g, overgrip about 8 g), HEAD "How to choose a padel racquet" (beginners and intermediates 340-360 g). Our own words.</p></div></section>
<section id="measure"><div class="wrap"><div class="sh"><h2>How do you measure padel racket balance at home?</h2><p class="muted">You need a table, a pencil and a tape measure.</p></div>
<div class="grid">
<div class="card"><span class="pill b">Step 1</span><h3 style="margin-top:10px">Set it up as you play</h3><p>Leave the overgrip, frame protector and any tape on the racket. They all change the balance a little.</p></div>
<div class="card"><span class="pill b">Step 2</span><h3 style="margin-top:10px">Find the level point</h3><p>Lay a round pencil on a table. Put the racket across it, face flat, and slide it slowly until it rests level without tipping either way.</p></div>
<div class="card"><span class="pill b">Step 3</span><h3 style="margin-top:10px">Measure</h3><p>Mark the spot where the pencil touches. Measure from the very bottom of the handle to that mark in millimetres. That number is the balance point.</p></div>
<div class="card"><span class="pill i">Weight</span><h3 style="margin-top:10px">Weigh it too</h3><p>A kitchen scale works. Weigh the racket as you play with it, then put both numbers into the decoder above.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What changes the balance of a racket?</h2></div><div class="grid">
<div class="card"><h3>Adding an overgrip</h3><p>An overgrip adds a few grams at the handle, so the balance moves a little towards your hand and the racket feels a touch lighter to swing. Two overgrips move it more. See our <a href="{href("racket-finder.html")}#grip">grip and overgrip tips</a>.</p></div>
<div class="card"><h3>Frame protector tape</h3><p>Tape around the top of the frame protects it from scrapes on the floor and walls, but it adds weight at the head. The balance moves up and the racket feels heavier to swing.</p></div>
<div class="card"><h3>Lead or weight tape</h3><p>Some players add thin weight tape to tune a racket. Put it near the top for more power, or near the handle for more control. The rules allow added weights if they are a sensible size and position.</p></div>
</div></div></section>
<section><div class="wrap"><div class="sh"><h2>Is there a weight or size limit for padel rackets?</h2><p class="muted">From the FIP Rules of Padel, in force from 1 January 2026.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Part</th><th scope="col">Limit</th></tr></thead><tbody>
<tr><td>Total length</td><td>45.5 cm at most</td></tr>
<tr><td>Handle</td><td>20 cm long at most, 50 mm wide and 50 mm thick at most</td></tr>
<tr><td>Head</td><td>26 cm wide and 38 mm thick at most (a small 2.5% allowance when measuring thickness)</td></tr>
<tr><td>Holes</td><td>Any number. In the main area each round hole is 9 to 13 mm across</td></tr>
<tr><td>Faces</td><td>Both must be flat. They can be smooth or rough</td></tr>
<tr><td>Wrist cord</td><td>Must be fixed to the handle, not stretchy, 35 cm long at most, and worn on your wrist</td></tr>
<tr><td>Weight and balance</td><td>No limit. You can choose any weight and balance</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">If your cord breaks or you drop the racket during a point, your pair loses that point. More in our <a href="{href("rules.html")}">padel rules guide</a>.</p></div></section>
<section style="padding-top:0" id="legal"><div class="wrap"><div class="sh"><h2>Is my padel racket legal for tournaments?</h2><p class="muted">Measure your racket and check it against the FIP size limits. Lengths in cm, thickness and holes in mm.</p></div>
<div class="quiz"><div>
<div class="gen-nums"><div class="q"><h3><label for="rz-len">Total length (cm)</label></h3><input class="search" id="rz-len" type="number" min="30" max="60" step="0.1" value="45.5" inputmode="decimal" style="margin:0"></div>
<div class="q"><h3><label for="rz-wid">Head width (cm)</label></h3><input class="search" id="rz-wid" type="number" min="15" max="35" step="0.1" value="26" inputmode="decimal" style="margin:0"></div></div>
<div class="gen-nums"><div class="q"><h3><label for="rz-thk">Head thickness (mm)</label></h3><input class="search" id="rz-thk" type="number" min="20" max="50" step="0.1" value="38" inputmode="decimal" style="margin:0"></div>
<div class="q"><h3><label for="rz-cord">Wrist cord length (cm)</label></h3><input class="search" id="rz-cord" type="number" min="0" max="60" step="0.5" value="30" inputmode="decimal" style="margin:0"></div></div>
<div class="gen-nums"><div class="q"><h3><label for="rz-hole">Hole size in the middle (mm)</label></h3><input class="search" id="rz-hole" type="number" min="0" max="30" step="0.5" value="12" inputmode="decimal" style="margin:0"></div><div></div></div>
<p class="muted" style="font-size:.9rem">Measure thickness across the frame at its thickest point with a ruler or calliper. Leave a box empty to skip it.</p>
</div><aside class="result" id="rz-out" aria-live="polite"><h2>Your check</h2><p>Enter your racket's sizes.</p></aside></div>
<div class="sh" style="margin-top:28px" id="thickness"><h2>36 mm or 38 mm: does racket thickness matter?</h2></div>
<div class="tbl"><table><thead><tr><th>Thickness</th><th>What you'll find</th><th>How it tends to play</th></tr></thead><tbody>
<tr><td>38 mm</td><td>The most common adult size and the most the rules allow</td><td>The standard feel most rackets are designed around; a little more power on full swings</td></tr>
<tr><td>36 to 37 mm</td><td>A thinner profile on some adult models</td><td>A bit easier and quicker to swing; often sold for control and fast hands at the net</td></tr>
<tr><td>Under 36 mm</td><td>Mostly junior rackets</td><td>Lighter and easier to handle for children</td></tr>
<tr><td>Over 38 mm (beyond the small allowance)</td><td>Not allowed</td><td>Can't be used in official competition</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:16px">
<div class="card"><h3>It matters less than weight and balance</h3><p>A 2 mm difference is small next to the shape, weight, balance and core. One buying guide calls 38 mm the standard and says it is not something most players need to think about. Choose by the specs in the <a href="{href("racket-finder.html")}">racket finder</a> first.</p></div>
<div class="card"><h3>When thinner can help</h3><p>If your racket feels slow at the net, or you are coming from tennis and like a quick, light swing, a 36 to 37 mm model of the same weight may feel a touch easier to move. Try one before you buy if you can.</p></div>
<div class="card"><h3>Don't file or sand a racket</h3><p>Changing the frame can crack it and voids the warranty. A frame protector adds only a fraction of a millimetre, and the rules allow a small 2.5% allowance on thickness (about 38.9 mm).</p></div>
</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 3 Dec 2026: FIP Rules of Padel (in force 1 January 2026: 45.5 cm length, 26 cm width, 38 mm thickness with 2.5% tolerance, handle limits, 9 to 13 mm holes in the central zone, non-elastic cord up to 35 cm); LTA Rules of Padel; Red Bull "How to choose a padel racket" (updated 2 Oct 2026: up to 38 mm, no weight limit); PriceSpy UK "How to choose the right padel racket" (20 May 2026: rackets are normally 36 or 38 mm, thinner easier to swing, thicker more power, over 38 mm not approved for competition). The feel column is general guidance, not a lab test. The checker covers size only; tournament organisers can also check racket approval lists.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Not sure what weight?</h3><p>Get a gram range for your level, strength and arm with the <a href="{href("padel-racket-weight.html")}">padel racket weight calculator</a>.</p></div>
<div class="card"><h3>Ready to upgrade?</h3><p>Moving on from your first racket? The <a href="{href("intermediate-padel-racket.html")}">intermediate racket upgrade check</a> shows which specs to keep and which to change.</p></div>
<div class="card"><h3>Take the racket finder</h3><p>Three quick questions give you the shape, weight, balance, core and face that suit your level and style. <a href="{href("racket-finder.html")}">Open the racket finder</a>.</p></div>
<div class="card"><h3>Choosing between two?</h3><p>Enter shape, weight, balance, core and face for both and see which fits you: <a href="{href("compare-padel-rackets.html")}">compare two padel rackets</a>.</p></div>
<div class="card"><h3>Know your level first</h3><p>Weight and balance advice depends a lot on how long you have played. <a href="{href("level-calculator.html")}">Check your padel level</a>.</p></div>
<div class="card"><h3>Sore elbow?</h3><p>Head-heavy and heavy rackets load the arm more. Check your racket and habits with the <a href="{href("padel-elbow.html")}">padel elbow arm-load check</a>, and see what helps in <a href="{href("padel-injuries.html")}">padel injuries</a>.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Shop rackets by shape</h3><p>Use the decoder on any racket you like the look of: most shops list the weight, and many list the balance.</p><ul class="aff-links"><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-teardrop-rackets")}" {AFF_ATTR}>Teardrop rackets</a></li><li><a href="{go("padel-diamond-rackets")}" {AFF_ATTR}>Diamond rackets</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li><li><a href="{go("padel-rackets")}" {AFF_ATTR}>All rackets</a></li></ul>{AFF_NOTE}</div></div></section>'''
rb_faq = [
    ("What is a good balance for a padel racket?", "For beginners and players who want control, a low balance of under about 260 mm from the bottom of the handle. For a mix of control and power, about 260 to 270 mm. Hard hitters who want power often choose over about 270 mm."),
    ("How is padel racket balance measured?", "It is the distance in millimetres from the bottom of the handle to the point where the racket balances level. Rest it across a pencil, slide it until it sits level, and measure to that point."),
    ("What does head-heavy mean on a padel racket?", "More of the weight sits towards the top of the head. That adds power to smashes and hard shots, but the racket is slower to move and puts more load on your elbow and shoulder."),
    ("How heavy should my padel racket be?", "Most adult rackets weigh about 345 to 385 g. New players and those with sore arms usually do best under about 360 g; strong, experienced players often choose 365 to 375 g or more."),
    ("Is a lighter padel racket better for tennis elbow?", "A lighter racket with a low balance usually puts less strain on the arm, and a soft core helps too. If the pain continues, see a doctor or physio."),
    ("Does an overgrip change the balance?", "A little. It adds weight at the handle, so the balance point moves towards your hand. Frame protector tape does the opposite and moves it towards the head."),
    ("What weight and balance suit an intermediate padel player?", "Most intermediate players do well at about 360 to 370 g with a medium balance of about 260 to 270 mm, usually on a teardrop racket. Go lighter and lower if your arm gets sore."),
    ("Is a head-heavy padel racket bad for your elbow?", "It puts more load on the elbow and shoulder than a head-light racket of the same weight. If you have elbow pain, choose a low balance and a lighter, softer racket, and see a doctor or physio if it continues."),
    ("What weight padel racket should a woman use?", "Most women club players start at about 345 to 360 g. Go lighter, about 340 to 355 g, if you are new or have a sore arm, and heavier, 360 to 370 g or more, if you are strong and hit hard. Choose by strength and arm health, not by gender alone."),
    ("Are women's padel rackets different?", "Usually only lighter or a different colour. The rules are the same for every racket. A light men's or unisex racket can suit a woman just as well, so compare the weight and balance, not the label."),
    ("Is there a weight limit for padel rackets?", "No. The FIP rules limit the size of the racket, 45.5 cm long, 26 cm wide and 38 mm thick at most, but not its weight or balance."),
    ("What is the maximum thickness of a padel racket?", "38 mm. The FIP rules allow a small 2.5% tolerance when measuring, so about 38.9 mm at most. Most adult rackets are 38 mm; some are 36 or 37 mm."),
    ("Is a 36 mm or 38 mm padel racket better?", "Neither is better for everyone. 38 mm is the standard and gives a little more power on full swings; 36 mm can feel slightly quicker and easier to swing. Weight, balance and shape matter much more."),
    ("How do I know if my padel racket is legal?", "Check it is no longer than 45.5 cm, no wider than 26 cm, no thicker than 38 mm (plus 2.5% tolerance), that the holes in the middle are 9 to 13 mm across, and that the wrist cord is not stretchy and no longer than 35 cm. Use the checker on this page."),
]
RB_PRE = {"round": [355, 255, "round"], "teardrop": [362, 265, "teardrop"], "diamond": [368, 275, "diamond"]}
page("racket-balance.html", "Padel Racket Weight and Balance Explained: Free Spec Decoder | Padel Glass Box",
     "Padel racket weight and balance explained, plus a free spec decoder, a tournament size checker and whether a 36 mm or 38 mm racket suits you.",
     rb + f'<script>window.RB={json.dumps(RB_PRE)};</script>', rb_faq, "Racket weight and balance")

# ---------------- ROUND ROBIN (FIXED PAIRS) ----------------
def _rr_row(n):
    rounds = n - 1 if n % 2 == 0 else n
    per = n // 2
    return f"<tr><td>{n} pairs</td><td>{n * (n - 1) // 2}</td><td>{rounds}</td><td>{per}</td><td>{'None' if n % 2 == 0 else 'One pair each round'}</td></tr>"
rr = f'''<header class="hero"><div class="wrap"><h1>Padel round robin generator for fixed pairs.</h1>
<p class="lead">Every pair plays every other pair once. Type in your teams, pick your courts and get the full schedule, with a standings table that updates as you enter the games. Free, no sign-up, saved on this device.</p>
{quick("A round robin with 4 pairs is 6 matches over 3 rounds; 6 pairs is 15 matches over 5 rounds; 8 pairs is 28 matches over 7 rounds. With an even number of pairs you need one less round than pairs. With an odd number, every pair sits out one round.")}</div></header>
<section style="padding-top:10px"><div class="wrap gen">
<div class="gen-main">
<div class="card" id="rr-setup">
<h2 style="font-size:1.6rem">Set up your round robin</h2>
<div class="q"><h3><label for="rr-names">Pairs, one team per line (3 to 16)</label></h3><textarea class="search" id="rr-names" rows="7" placeholder="Sam &amp; Priya&#10;Omar &amp; Lucia&#10;Ben &amp; Aisha&#10;..."></textarea><p class="muted" id="rr-count" style="margin:-6px 0 0"></p></div>
<div class="q"><h3>How do you score each match?</h3><div class="opts" data-rr="fmt" role="group" aria-label="Match format"><button class="opt" type="button" data-v="set" aria-pressed="true">One set (games)</button><button class="opt" type="button" data-v="race" aria-pressed="false">Race to 4 games</button><button class="opt" type="button" data-v="free" aria-pressed="false">Timed or any score</button></div><p class="muted" id="rr-fmt-note" style="margin:10px 0 0"></p></div>
<div class="q"><h3>Points in the table</h3><div class="opts" data-rr="pts" role="group" aria-label="Table points"><button class="opt" type="button" data-v="w" aria-pressed="true">Rank by wins</button><button class="opt" type="button" data-v="3" aria-pressed="false">3 for a win, 1 for a draw</button></div></div>
<div class="gen-nums"><div class="q"><h3><label for="rr-courts">Courts</label></h3><input class="search" id="rr-courts" type="number" min="1" max="8" value="2" inputmode="numeric"></div>
<div class="q"><h3><label for="rr-legs">Play each pair</label></h3><select class="search" id="rr-legs"><option value="1">Once</option><option value="2">Twice</option></select></div></div>
<p class="msg" id="rr-err" role="alert" style="color:#a43c13;min-height:0"></p>
<div class="btns" style="margin-top:4px"><button class="btn lime" type="button" id="rr-start">Make the schedule</button><button class="btn ghost" type="button" id="rr-demo">Fill 6 sample pairs</button></div>
</div>
<div id="rr-live" hidden>
<div class="card gen-bar"><div><span class="pill b" id="rr-sum"></span></div><div class="btns" style="margin:0"><button class="btn ghost sm" type="button" id="rr-copy">Copy table</button><button class="btn ghost sm" type="button" id="rr-new">New round robin</button></div></div>
<div id="rr-list"></div>
</div>
</div>
<aside class="gen-side"><div class="lb" id="rr-board"><h2>Standings</h2><p>Make the schedule and enter the games to see the table.</p></div></aside>
</div></section>
{AD.format("rr-mid")}
<section><div class="wrap"><div class="sh"><h2>How many matches is a round robin?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Teams</th><th scope="col">Matches</th><th scope="col">Rounds</th><th scope="col">Matches per round</th><th scope="col">Who sits out</th></tr></thead><tbody>
{"".join(_rr_row(n) for n in (3, 4, 5, 6, 7, 8, 10, 12))}
</tbody></table></div>
<p class="muted" style="margin-top:14px">The maths: with N pairs there are N × (N − 1) ÷ 2 matches. With fewer courts than matches in a round, the tool splits each round into slots (slot 1, slot 2 and so on) that you play one after the other.</p>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How does a padel round robin work?</h2></div><div class="grid">
<div class="card"><h3>Fixed pairs, everyone meets</h3><p>You keep the same partner all event. Each pair plays each other pair once (or twice). There are no knock-outs, so every team gets the same number of matches.</p></div>
<div class="card"><h3>Round robin vs Americano</h3><p>In an <a href="{href("americano.html")}">Americano</a> you change partner every round and score as a single player. A round robin is for teams that want to stay together, like a club league or a box league.</p></div>
<div class="card"><h3>Odd number of pairs</h3><p>With 5, 7 or 9 pairs, one team rests each round. The tool shows who is resting, and every pair rests exactly once in each cycle.</p></div>
<div class="card"><h3>Pick a match length</h3><p>A full set gives a proper match. A race to 4 games (or a timed match) keeps a big group moving on one court booking. Agree on <a href="{href("golden-point-star-point.html")}">golden point or advantage</a> before you start.</p></div>
<div class="card"><h3>How the table is sorted</h3><p>By default: wins (or points), then game difference, then games won, then the result between the tied pairs. Your league can use other rules, so check them first.</p></div>
<div class="card"><h3>Turn it into a final</h3><p>Many groups finish with a final between the top two pairs. Use the <a href="{href("score.html")}">score keeper</a> on a phone at the net for that match.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Mixing partners instead?</h3><p>Use the <a href="{href("americano.html")}">Americano and Mexicano draw maker</a>.</p></div>
<div class="card"><h3>Pairs of similar level</h3><p>Ask everyone to run the <a href="{href("level-calculator.html")}">level calculator</a> so the teams are fair.</p></div>
<div class="card"><h3>Running it all season?</h3><p>Use the <a href="{href("padel-league.html")}">padel league generator</a> for divisions and promotion, or the <a href="{href("ladder.html")}">padel ladder tracker</a> and let pairs challenge each other.</p></div>
</div></div></section>'''
rr_faq = [
    ("How many matches are in a round robin with 4 teams?", "Six matches over three rounds. Each pair plays three matches, one against each other pair. With two courts, each round fits on court at the same time."),
    ("How many rounds does a round robin need?", "With an even number of pairs, one less than the number of pairs (6 pairs = 5 rounds). With an odd number, the same number as pairs (5 pairs = 5 rounds), because one pair rests each round."),
    ("What is the difference between a round robin and an Americano in padel?", "In a round robin you keep the same partner and play every other pair. In an Americano you change partner every round and collect points as a single player."),
    ("How is a padel round robin table sorted?", "Most leagues rank by matches won or league points first. Common tie-breaks are game difference, games won and then the head-to-head result. This tool uses that order; your league may use its own."),
    ("What if we have an odd number of pairs?", "One pair sits out each round. Every pair rests once, so everyone still plays the same number of matches."),
    ("Can we play everyone twice?", "Yes. Choose 'Twice' and the tool repeats the schedule, so each pair meets every other pair two times, like a home and away league."),
]
page("round-robin.html", "Padel Round Robin Generator for Fixed Pairs: Schedule, Table",
     "Free padel round robin generator for fixed pairs. Enter 3 to 16 teams and your courts to get every round, then enter the games for a live standings table.",
     rr, rr_faq, "Round robin generator")

# ---------------- PADEL SHOES ----------------
SOLE_SVG = {
    "herring": '<svg viewBox="0 0 120 220" class="sole-svg" role="img" aria-label="Herringbone sole: a zig-zag pattern from toe to heel"><defs><clipPath id="sc1"><path d="M60 6C92 6 108 40 108 80C108 120 98 140 96 170C94 200 80 214 60 214C40 214 26 200 24 170C22 140 12 120 12 80C12 40 28 6 60 6Z"/></clipPath></defs><path d="M60 6C92 6 108 40 108 80C108 120 98 140 96 170C94 200 80 214 60 214C40 214 26 200 24 170C22 140 12 120 12 80C12 40 28 6 60 6Z" fill="#0e2468"/><g clip-path="url(#sc1)" stroke="#d4f53c" stroke-width="5" fill="none">' + "".join(f'<path d="M0 {y}L30 {y-12}L60 {y}L90 {y-12}L120 {y}"/>' for y in range(20, 232, 14)) + '</g></svg>',
    "omni": '<svg viewBox="0 0 120 220" class="sole-svg" role="img" aria-label="Omni sole: many small rubber studs"><defs><clipPath id="sc2"><path d="M60 6C92 6 108 40 108 80C108 120 98 140 96 170C94 200 80 214 60 214C40 214 26 200 24 170C22 140 12 120 12 80C12 40 28 6 60 6Z"/></clipPath></defs><path d="M60 6C92 6 108 40 108 80C108 120 98 140 96 170C94 200 80 214 60 214C40 214 26 200 24 170C22 140 12 120 12 80C12 40 28 6 60 6Z" fill="#0e2468"/><g clip-path="url(#sc2)" fill="#d4f53c">' + "".join(f'<circle cx="{x + (7 if (y // 14) % 2 else 0)}" cy="{y}" r="3.6"/>' for y in range(14, 220, 14) for x in range(10, 120, 14)) + '</g></svg>',
    "hybrid": '<svg viewBox="0 0 120 220" class="sole-svg" role="img" aria-label="Hybrid sole: zig-zag on the outer edge, small studs in the middle"><defs><clipPath id="sc3"><path d="M60 6C92 6 108 40 108 80C108 120 98 140 96 170C94 200 80 214 60 214C40 214 26 200 24 170C22 140 12 120 12 80C12 40 28 6 60 6Z"/></clipPath><clipPath id="sc3i"><ellipse cx="60" cy="110" rx="26" ry="88"/></clipPath></defs><path d="M60 6C92 6 108 40 108 80C108 120 98 140 96 170C94 200 80 214 60 214C40 214 26 200 24 170C22 140 12 120 12 80C12 40 28 6 60 6Z" fill="#0e2468"/><g clip-path="url(#sc3)" stroke="#d4f53c" stroke-width="5" fill="none">' + "".join(f'<path d="M0 {y}L30 {y-12}L60 {y}L90 {y-12}L120 {y}"/>' for y in range(20, 232, 14)) + '</g><ellipse cx="60" cy="110" rx="28" ry="90" fill="#0e2468"/><g clip-path="url(#sc3i)" fill="#9cc4ea">' + "".join(f'<circle cx="{x + (6 if (y // 12) % 2 else 0)}" cy="{y}" r="3"/>' for y in range(24, 200, 12) for x in range(34, 90, 12)) + '</g></svg>',
}
def _sq(qid, label, opts):
    return f'<div class="q sh-q" data-q="{qid}"><h3>{label}</h3><div class="opts">' + "".join(f'<button class="opt" type="button" data-v="{v}" aria-pressed="false">{t}</button>' for v, t in opts) + '</div></div>'
shoes = f'''<header class="hero"><div class="wrap"><h1>Padel shoes: which sole do you need?</h1>
<p class="lead">Grip is the first thing to get right. Answer four questions about your courts and your game and see which sole pattern to look for, how much cushioning, and when to replace your shoes.</p>
{quick("For most padel courts (artificial grass with sand), look for a herringbone (zig-zag) sole. On low-sand or carpet-style courts, an omni or hybrid sole grips better. Don't play in running shoes. If you play every week, plan on new shoes about every 4 to 6 months.")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="shoe">
<div>
{_sq("court", "What are your usual courts like?", [("sand", "Grass with lots of loose sand"), ("low", "Little or no sand, or carpet-like"), ("mix", "It changes between clubs"), ("dk", "Not sure")])}
{_sq("often", "How often do you play?", [("1", "A few times a month"), ("2", "Once a week"), ("3", "Two or more times a week")])}
{_sq("now", "What do you wear now?", [("run", "Running or gym shoes"), ("ten", "Tennis shoes"), ("pad", "Padel shoes"), ("none", "Nothing yet")])}
{_sq("feel", "Anything you want more of?", [("grip", "More grip, I slip"), ("soft", "More cushioning, my legs ache"), ("stab", "More support, I roll my ankle"), ("ok", "Nothing in particular")])}
<button class="btn sm" type="button" id="shoe-reset">Start again</button>
</div>
<aside class="result" id="shoe-out" aria-live="polite"><h2>Your shoe match</h2><p>Answer the questions and your sole type and tips appear here.</p></aside>
</div></div></section>
{AD.format("shoes-mid")}
<section><div class="wrap"><div class="sh"><h2>What are the types of padel shoe sole?</h2></div><div class="grid sole-grid">
<div class="card">{SOLE_SVG["herring"]}<h3>Herringbone</h3><p>A zig-zag pattern from toe to heel. It is the classic padel sole: the grooves let sand pass through, so you can slide and stop on sandy artificial grass. It has the most grip of the three.</p><span class="pill b">Best for sandy courts</span></div>
<div class="card">{SOLE_SVG["omni"]}<h3>Omni</h3><p>Lots of small rubber studs. It grips well on courts with little sand, but on a very sandy court it can feel like you are on ice skates.</p><span class="pill i">Best for low-sand courts</span></div>
<div class="card">{SOLE_SVG["hybrid"]}<h3>Hybrid</h3><p>Zig-zag on the outside, where you push off when you change direction, and studs or a softer pattern in the middle. A good choice if you play at different clubs.</p><span class="pill">Good on most courts</span></div>
</div>
<p class="muted" style="margin-top:14px">Our own drawings. Real soles vary a lot; brands use their own names and patterns.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Padel shoes vs tennis shoes vs running shoes</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col"></th><th scope="col">Padel shoes</th><th scope="col">Tennis shoes</th><th scope="col">Running shoes</th></tr></thead><tbody>
<tr><td>Made for</td><td>Quick stops, turns and short sprints on grass with sand</td><td>Long side-to-side slides on hard or clay courts</td><td>Running forward</td></tr>
<tr><td>Sole</td><td>Herringbone, omni or hybrid</td><td>Flatter on hard-court models; herringbone on clay models</td><td>Soft, smooth tread</td></tr>
<tr><td>Grip on padel turf</td><td>Best</td><td>Usually OK, but can be too much or too little</td><td>Poor, you can slip</td></tr>
<tr><td>Support</td><td>Stable through the middle of the foot</td><td>Strong side support, firm heel</td><td>Little side support</td></tr>
<tr><td>Good for padel?</td><td>Yes</td><td>OK to start</td><td>No</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Guides disagree about clay-court tennis shoes: some say their herringbone sole works well for padel, others say they wear out fast on padel turf. They are fine to try padel in; if you play every week, padel shoes are worth it. Pickleball shoes are the same story: most have a hard-court or indoor gum sole, so they are fine for a first game but not made for turf (<a href="{href("best-pickleball-shoes.html")}">pickleball shoes compared</a>).</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Is it time for new padel shoes?</h2></div>
<div class="card"><ul class="check" id="shoe-wear">
<li><label><input type="checkbox" data-w="2"><span>The zig-zag or studs are worn smooth under the ball of your foot</span></label></li>
<li><label><input type="checkbox" data-w="2"><span>You slip on turns where you used to stop easily</span></label></li>
<li><label><input type="checkbox" data-w="1"><span>The cushioning feels hard and your knees or feet ache more after games</span></label></li>
<li><label><input type="checkbox" data-w="1"><span>The upper is torn or your foot slides around inside</span></label></li>
<li><label><input type="checkbox" data-w="1"><span>You have played in them weekly for more than about 6 months</span></label></li>
</ul><p class="shoe-wv" id="shoe-wv" aria-live="polite">Tick anything that sounds like your shoes.</p></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How should padel shoes fit?</h2></div><div class="grid">
<div class="card"><h3>Snug, not tight</h3><p>Your heel should not lift and your foot should not slide when you stop. Tight shoes give blisters.</p></div>
<div class="card"><h3>Room for your toes</h3><p>Your foot moves forward when you stop hard. Leave a little space, about a thumb's width, in front of your longest toe.</p></div>
<div class="card"><h3>Check the width too</h3><p>Some models are narrow. If the sides press on your foot, try a wider model, not just a bigger size.</p></div>
<div class="card"><h3>Try them with your padel socks</h3><p>Shop later in the day, when feet are a little bigger, and wear the socks you play in.</p></div>
<div class="card"><h3>Comfortable from day one</h3><p>Padel shoes should feel good the first time. Wear new shoes for a short session before a long match.</p></div>
<div class="card"><h3>Pain that stays</h3><p>Shoes help, but they don't fix injuries. If pain in your feet, knees or ankles doesn't go away, see a doctor or physio.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Rest of your kit</h3><p>Find a racket that suits you with the <a href="{href("racket-finder.html")}">racket finder</a>, and see <a href="{href("padel-equipment.html")}">what else to bring and wear</a>.</p></div>
<div class="card"><h3>Before you play</h3><p>Look after your legs with the <a href="{href("warm-up.html")}">10-minute warm-up timer</a>.</p></div>
<div class="card"><h3>Check your balls</h3><p>Flat balls make you lunge more. Run the <a href="{href("padel-balls.html")}">dead ball checker</a>.</p></div>
<div class="card"><h3>Know your court</h3><p>Lots of sand, little sand or concrete? Check yours with the <a href="{href("padel-court-surfaces.html")}">court surface checker</a>.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Shop padel shoes</h3><p>Check the sole type in the product details: herringbone for sandy courts, omni or hybrid for low-sand courts.</p><ul class="aff-links"><li><a href="{go("padel-shoes")}" {AFF_ATTR}>Padel shoes</a></li><li><a href="{go("padel-balls")}" {AFF_ATTR}>Padel balls</a></li><li><a href="{go("padel-bags")}" {AFF_ATTR}>Bags</a></li><li><a href="{go("padel-rackets")}" {AFF_ATTR}>Rackets</a></li></ul>{AFF_NOTE}</div></div></section>'''
shoes_faq = [
    ("Do you need special shoes for padel?", "You can try padel in tennis shoes, but padel shoes grip the sandy artificial grass better and support quick stops and turns. Don't play in running shoes: they slip and give little side support."),
    ("What sole is best for padel shoes?", "Herringbone (a zig-zag pattern) for courts with lots of sand. Omni (small studs) or a hybrid sole for courts with little or no sand."),
    ("Can I use tennis shoes for padel?", "Yes, to start. They grip less well on padel turf and are made for different movement, so if you play every week, padel shoes are a good buy."),
    ("Can I use pickleball shoes for padel?", "To try padel, yes. Most outdoor pickleball shoes have a hard-court sole, and indoor ones a soft gum sole for gym floors; neither is made for sandy artificial grass. If you play padel every week, get padel shoes with a herringbone, omni or hybrid sole."),
    ("Can I play padel in running shoes?", "It's best not to. Running shoes are made for moving forward, so they have a smooth sole and little side support. That makes it easier to slip or roll an ankle on court."),
    ("How long do padel shoes last?", "If you play every week, about 4 to 6 months. If you play now and then, often a year or more. Replace them when the sole is worn smooth or the cushioning feels hard."),
    ("Should padel shoes be tight?", "Snug but not tight. Your heel shouldn't lift and your foot shouldn't slide, but leave a little room in front of your toes because your foot moves forward when you stop."),
    ("What is the difference between omni and herringbone soles?", "Herringbone has zig-zag grooves that let sand pass, so it grips on sandy courts. Omni has many small studs and grips better on courts with little sand."),
]
page("padel-shoes.html", "Padel Shoes Guide: Which Sole Do You Need? Free Shoe Finder | Padel Glass Box",
     "Which padel shoes do you need? Answer four questions to get your sole type (herringbone, omni or hybrid), compare with tennis shoes and check the fit.",
     shoes + '<script>window.SOLES=' + json.dumps({k: v.replace('id="sc', 'id="sm').replace('url(#sc', 'url(#sm') for k, v in SOLE_SVG.items()}) + ';</script>', shoes_faq, "Padel shoes")

# ---------------- PADEL CALORIES CALCULATOR ----------------
# Padel has no entry in the 2024 Adult Compendium of Physical Activities; we use its tennis values as stand-ins (labelled on the page).
CAL_LV = [("easy", "Relaxed social game", 5.0, "Between the Compendium's two tennis doubles values (4.5 and 6.0)"),
          ("club", "Normal club match", 6.8, "Compendium: tennis, general, moderate effort"),
          ("hard", "Hard, competitive match", 8.0, "Compendium: tennis, general, competitive")]
def _kcal(met, kg, mins): return round(met * 3.5 * kg / 200 * mins)
# 8 Dec 2026 striking distance: padel vs other sports, from the 2024 Adult Compendium of Physical Activities (pacompendium.com/sports)
CAL_VS = [("Padel, relaxed social game", "None (our estimate)", 5.0, True), ("Padel, normal club match", "None (our estimate)", 6.8, True),
          ("Padel, hard competitive match", "None (our estimate)", 8.0, True), ("Tennis doubles", "15680", 6.0, False),
          ("Tennis singles", "15690", 8.0, False), ("Badminton, social", "15030", 5.5, False), ("Badminton, competitive", "15020", 7.0, False),
          ("Squash, general", "15652", 7.3, False), ("Racquetball, general", "15530", 7.0, False), ("Table tennis", "15660", 4.0, False)]
# 24 Dec 2026 striking distance 3rd pass: padel vs everyday exercise, 2024 Adult Compendium (pacompendium.com PDF, codes + METs verbatim)
CAL_EV = [("Yoga (hatha)", "02150", 2.3, "gym"), ("Weight training, 8-15 reps", "02054", 3.5, "gym"),
          ("Golf, walking and carrying clubs", "15265", 4.3, "sport"), ("Brisk walking, 3.5-3.9 mph (5.6-6.3 km/h)", "17200", 4.8, "cardio"),
          ("Elliptical trainer, moderate", "02048", 5.0, "gym"), ("Very brisk walking, 4.0-4.4 mph (6.4-7.0 km/h)", "17220", 5.5, "cardio"),
          ("Swimming laps, freestyle, slow", "18240", 5.8, "cardio"), ("Cycling, general", "01014", 7.0, "cardio"),
          ("Football (soccer), casual", "15610", 7.0, "sport"), ("Basketball, general", "15055", 7.5, "sport"),
          ("Jogging, own pace", "12020", 7.5, "cardio"), ("Circuit training, vigorous", "02040", 7.5, "gym"),
          ("Running, 6 mph (about 10 km/h)", "12050", 9.3, "cardio"), ("HIIT, vigorous (burpees, Tabata)", "02214", 11.0, "gym")]
def _ev_mins(met, pmet=6.8): return round(pmet / met * 60 / 5) * 5
def _fm(m): return (f"{m // 60} h" + (f" {m % 60} min" if m % 60 else "")) if m >= 60 else f"{m} min"
def _ev_row(name, code, met, _g):
    return f"<tr><td>{name}</td><td>{met:g}</td><td>{code}</td><td>{_kcal(met, 75, 60)}</td><td>{_fm(_ev_mins(met))}</td></tr>"
def _vs_row(name, code, met, ours):
    nm = f"<strong>{name}</strong>" if ours else name
    return f"<tr><td>{nm}</td><td>{met:g}</td><td>{code}</td>" + "".join(f"<td>{_kcal(met, kg, 60)}</td>" for kg in (60, 75, 90)) + "</tr>"
def _cal_row(kg):
    return f"<tr><td>{kg} kg ({round(kg * 2.20462)} lb)</td>" + "".join(f"<td>{_kcal(m, kg, 60)}</td>" for _, _, m, _ in CAL_LV) + f"<td>{_kcal(6.8, kg, 90)}</td><td>{_kcal(6.8, kg, 120)}</td></tr>"
cal = f'''<header class="hero"><div class="wrap"><h1>How many calories does padel burn?</h1>
<p class="lead">Use the padel calories calculator: enter your weight, how long you play and how hard, and get an estimate per session, per hour and per week, how it compares with tennis, squash and badminton, and how much of the weekly activity target it covers.</p>
{quick("An hour of padel burns roughly 390 to 630 kcal for a 75 kg (165 lb) adult: about 390 kcal for a relaxed social game, 535 kcal for a normal club match and 630 kcal for a hard, competitive match. A fitness watch's \"active calories\" leave out what your body burns at rest, so it shows about 75 kcal an hour less at 75 kg. A club match burns more than brisk walking and about the same as cycling, but less than running at 10 km/h. Heavier players burn more, lighter players less. These are estimates, not measurements (checked 24 Dec 2026).")}
<p class="muted" style="margin-top:12px">Jump to: <a href="#cal">calculator</a> · <a href="#cal-goal-tool">time to reach a goal</a> · <a href="#active-total">active vs total calories</a> · <a href="#vs-sports">padel vs tennis and squash</a> · <a href="#vs-everyday">padel vs running, walking and the gym</a> · <a href="#heart-rate">heart rate</a></p></div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="cal">
<div class="card">
<h2 style="font-size:1.6rem">Your game</h2>
<div class="q"><h3><label for="cal-w">Your body weight</label></h3><div class="gen-nums"><input class="search" id="cal-w" type="number" min="25" max="400" step="1" value="75" inputmode="decimal"><div class="opts" data-cal="unit" role="group" aria-label="Weight unit"><button class="opt" type="button" data-v="kg" aria-pressed="true">kg</button><button class="opt" type="button" data-v="lb" aria-pressed="false">lb</button></div></div></div>
<div class="q"><h3><label for="cal-t">How long you play: <b id="cal-tv">90 min</b></label></h3><input id="cal-t" class="cal-range" type="range" min="15" max="180" step="15" value="90"><p class="muted" style="margin:6px 0 0">Count the time you are actually playing or warming up, not the drive to the club.</p></div>
<div class="q"><h3>How hard do you play?</h3><div class="opts" data-cal="lv" role="group" aria-label="How hard you play">{"".join(f'<button class="opt" type="button" data-v="{k}" aria-pressed="{"true" if k == "club" else "false"}">{t}</button>' for k, t, _, _ in CAL_LV)}</div><p class="muted" id="cal-lv-note" style="margin:10px 0 0"></p></div>
<div class="q"><h3><label for="cal-s">Sessions a week: <b id="cal-sv">2</b></label></h3><input id="cal-s" class="cal-range" type="range" min="1" max="7" step="1" value="2"></div>
<details class="q" id="cal-more"><summary><b>Optional: add sex, age and height</b> for your active calories and how hard the game is for you</summary>
<div class="q" style="margin-top:12px"><h3>Sex (for the resting-rate formula)</h3><div class="opts" data-cal="sex" role="group" aria-label="Sex"><button class="opt" type="button" data-v="" aria-pressed="true">Skip</button><button class="opt" type="button" data-v="m" aria-pressed="false">Male</button><button class="opt" type="button" data-v="f" aria-pressed="false">Female</button></div></div>
<div class="gen-nums"><div class="q"><h3><label for="cal-age">Age (years)</label></h3><input class="search" id="cal-age" type="number" min="18" max="95" step="1" placeholder="40" inputmode="numeric"></div>
<div class="q"><h3><label for="cal-h">Height (cm)</label></h3><input class="search" id="cal-h" type="number" min="120" max="220" step="1" placeholder="175" inputmode="numeric"></div></div>
<p class="muted" style="margin:0">Used only on this device. We estimate your resting rate with the Harris-Benedict equation, the method the Compendium of Physical Activities uses for its "corrected METs".</p></details>
</div>
<div class="result" id="cal-out" aria-live="polite"><h2>Your estimate</h2><p>Enter your weight to see your numbers.</p></div>
</div></div></section>
<section style="padding-top:0" id="cal-goal-tool"><div class="wrap" style="max-width:860px"><div class="sh"><h2>How long do you need to play padel to burn 300, 500 or 1,000 calories?</h2></div>
<div class="tool card"><p class="muted" style="margin-top:0">Uses the weight you entered above. Pick a number or type your own.</p>
<div class="gen-nums"><div class="q"><h3><label for="cal-goal">Calories (kcal)</label></h3><input class="search" id="cal-goal" type="number" min="50" max="3000" step="50" value="500" inputmode="numeric"></div>
<div class="opts" id="cal-goal-q" role="group" aria-label="Common goals"><button class="opt" type="button" data-v="300">300</button><button class="opt" type="button" data-v="500">500</button><button class="opt" type="button" data-v="1000">1,000</button></div></div>
<div class="result" id="cal-goal-out" aria-live="polite"></div></div>
<p class="muted" style="margin-top:12px">Total calories, the same kind as the tables on this page. Your watch's active calories reach the same number later (see below). Long sessions include more rest between games, so add a little time.</p></div></section>
<script>window.CAL={json.dumps({k: [t, m, s] for k, t, m, s in CAL_LV})};window.CAL_VS=[["Tennis doubles",6.0],["Social badminton",5.5],["Squash",7.3]];window.CAL_EV={json.dumps([[n, m, g] for n, _, m, g in CAL_EV])};</script>
{AD.format("cal-mid")}
<section><div class="wrap"><div class="sh"><h2>How many calories does padel burn per hour?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Body weight</th><th scope="col">Relaxed, 60 min</th><th scope="col">Club match, 60 min</th><th scope="col">Competitive, 60 min</th><th scope="col">Club match, 90 min</th><th scope="col">Club match, 2 hours</th></tr></thead><tbody>
{"".join(_cal_row(kg) for kg in (55, 65, 75, 85, 95, 105))}
</tbody></table></div>
<p class="muted" style="margin-top:14px">All figures in kcal (the "calories" on food labels), rounded. Worked out as METs × 3.5 × body weight in kg ÷ 200 × minutes, the formula given by the Compendium of Physical Activities.</p>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Where do these numbers come from?</h2></div><div class="grid">
<div class="card"><h3>METs, in one line</h3><p>A MET compares an activity with sitting still. 1 MET is about 1 kcal per kg of body weight per hour, so a 6 MET activity burns about six times more than resting.</p></div>
<div class="card"><h3>Padel has no official value yet</h3><p>The 2024 Adult Compendium of Physical Activities, the standard research list of METs, has no padel entry. We use its tennis values as the closest match: doubles for relaxed games, general tennis for club and hard matches.</p></div>
<div class="card"><h3>Why it is only an estimate</h3><p>Fitness, age, sex, level and how long the rallies last all change the real number. Treat the result as a fair guide, accurate to maybe ± 20 to 30%, not a lab test.</p></div>
</div></div></section>
<section style="padding-top:0" id="active-total"><div class="wrap"><div class="sh"><h2>Why does my watch show fewer calories? Active vs total calories</h2><p class="muted">Last checked 15 Dec 2026.</p></div>
<div class="card"><p style="margin:0"><strong>Short answer:</strong> the numbers on this page are <strong>total</strong> calories: everything your body burns while you play, including what it would burn sitting still. Apple Watch and most fitness apps show <strong>active</strong> calories, which leave out that resting part. Take away about 1 kcal per kg of body weight per hour (about 75 kcal an hour at 75 kg) to compare.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:14px"><table class="mt"><thead><tr><th scope="col">60 minutes of padel</th><th scope="col">Total, 60 kg</th><th scope="col">Active, 60 kg</th><th scope="col">Total, 75 kg</th><th scope="col">Active, 75 kg</th><th scope="col">Total, 90 kg</th><th scope="col">Active, 90 kg</th></tr></thead><tbody>
{"".join(f"<tr><td>{t}</td>" + "".join(f"<td>{_kcal(m, kg, 60)}</td><td>{_kcal(m - 1, kg, 60)}</td>" for kg in (60, 75, 90)) + "</tr>" for _, t, m, _ in CAL_LV)}
</tbody></table></div>
<p class="muted" style="margin-top:12px">kcal, rounded. Active = total minus 1 MET (the resting rate the Compendium uses). Add your sex, age and height in the calculator for a personal resting rate instead.</p>
<div class="grid" style="margin-top:14px">
<div class="card"><h3>Total calories</h3><p>Active plus resting. This is what the Compendium of Physical Activities formula gives, and what most "calories burned" tables online show.</p></div>
<div class="card"><h3>Active calories</h3><p>Only the extra energy from moving. On Apple Watch these fill the Move ring. Compare them with the "active" column, not the total.</p></div>
<div class="card"><h3>Is padel harder for some people?</h3><p>The standard 1 MET assumes everyone rests at the same rate. The Compendium notes this gets intensity wrong more often for women, older, heavier and less fit people. Its "corrected MET" uses your own resting rate. Add your details in the calculator to see yours.</p></div>
</div></div></section>
<section style="padding-top:0" id="vs-sports"><div class="wrap"><div class="sh"><h2>Does padel burn more calories than tennis, squash or badminton?</h2><p class="muted">Last checked 8 Dec 2026.</p></div>
<div class="card"><p style="margin:0"><strong>Short answer:</strong> about the same as tennis doubles for a relaxed game and close to general tennis or competitive badminton for a hard match. Squash burns more per hour, table tennis less. Padel and pickleball have no official calorie value yet, so any exact "padel vs pickleball" number is a guess.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:14px"><table class="mt"><thead><tr><th scope="col">Sport (60 min)</th><th scope="col">METs</th><th scope="col">Compendium code</th><th scope="col">60 kg (132 lb)</th><th scope="col">75 kg (165 lb)</th><th scope="col">90 kg (198 lb)</th></tr></thead><tbody>
{"".join(_vs_row(*r) for r in CAL_VS)}
</tbody></table></div>
<p class="muted" style="margin-top:12px">kcal per hour, rounded. Sports values: 2024 Adult Compendium of Physical Activities, sports list (pacompendium.com). Padel rows (bold) are our estimates built from the tennis values, because the Compendium has no padel or pickleball entry. Your own numbers for any sport: use the calculator above, which also shows the same time of tennis doubles, badminton and squash.</p>
<div class="grid" style="margin-top:14px">
<div class="card"><h3>Padel vs tennis</h3><p>A 2025 study (Frontiers in Sports and Active Living) had 8 national-level men play both padel and tennis doubles. In padel they covered less ground (about 35 m a minute vs 44 m) and had a slightly lower average heart rate (124 vs 129 bpm). Rallies were longer in padel but rests were shorter. So padel at that level is a little easier on the body than tennis doubles, not harder.</p></div>
<div class="card"><h3>Padel vs squash</h3><p>Squash has the highest value in the list (7.3 METs for general play). You cover every ball alone and rallies rarely stop. Padel is doubles, so you share the court and get more short breaks. More on the two games: <a href="{href("padel-vs-squash.html")}">padel vs squash</a>.</p></div>
<div class="card"><h3>Padel vs pickleball</h3><p>Neither game has an official MET value. Both are mostly played as doubles on a small court. Padel rallies often last longer because the ball stays in play off the walls, but no study we trust has measured both side by side. See all the differences in <a href="{href("padel-vs-tennis-vs-pickleball.html")}">padel vs tennis vs pickleball</a>.</p></div>
</div></div></section>
<section style="padding-top:0" id="vs-everyday"><div class="wrap"><div class="sh"><h2>Is padel a better workout than running, walking or the gym?</h2><p class="muted">Last checked 24 Dec 2026.</p></div>
<div class="card"><p style="margin:0"><strong>Short answer:</strong> for calories, a normal club match (about 6.8 METs) beats brisk walking, an elliptical session or a weights workout, matches casual football or general cycling, and burns less than running at about 10 km/h or a hard HIIT class. To burn what one hour of club padel burns, you would need about <strong>{_fm(_ev_mins(4.8))} of brisk walking</strong>, <strong>{_fm(_ev_mins(9.3))} of running</strong> at 10 km/h or <strong>{_fm(_ev_mins(3.5))} of weight training</strong>.</p></div>
<div class="tool card" style="margin-top:14px" id="cal-swap-tool"><h3 style="margin-top:0">Swap your padel game: how long would other exercise take?</h3><p class="muted">Uses your weight, time and effort from the <a href="#cal">calculator</a> above. Pick a group to narrow the list.</p>
<div class="opts" id="cal-swap-g" role="group" aria-label="Exercise group"><button class="opt" type="button" data-v="all" aria-pressed="true">All</button><button class="opt" type="button" data-v="cardio" aria-pressed="false">Walking, running, cycling, swimming</button><button class="opt" type="button" data-v="gym" aria-pressed="false">Gym and classes</button><button class="opt" type="button" data-v="sport" aria-pressed="false">Other sports</button></div>
<div class="result" id="cal-swap-out" aria-live="polite" style="margin-top:14px"></div></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:14px"><table class="mt"><thead><tr><th scope="col">Activity</th><th scope="col">METs</th><th scope="col">Compendium code</th><th scope="col">kcal in 60 min at 75 kg</th><th scope="col">Time to match 1 hour of club padel</th></tr></thead><tbody>
<tr><td><strong>Padel, normal club match</strong></td><td>6.8</td><td>None (our estimate)</td><td>{_kcal(6.8, 75, 60)}</td><td>1 h</td></tr>
{"".join(_ev_row(*r) for r in CAL_EV)}
</tbody></table></div>
<p class="muted" style="margin-top:12px">kcal are total calories, rounded; times rounded to 5 minutes. The time column does not depend on your weight: it is the padel MET divided by the other activity's MET. Activity values: 2024 Adult Compendium of Physical Activities (pacompendium.com). The padel value is our estimate from the Compendium's tennis values, because the Compendium has no padel entry.</p>
<div class="grid" style="margin-top:14px">
<div class="card"><h3>Calories are not the whole story</h3><p>Running and cycling are steady work. Padel is stop-start: short sprints, quick changes of direction and many short rests. Studies found the ball is in play for well under half of a match (see <a href="#heart-rate">heart rate</a>).</p></div>
<div class="card"><h3>Padel does not replace strength work</h3><p>The NHS and WHO advise strength exercises on at least 2 days a week as well as aerobic activity. Padel counts toward the aerobic minutes, not the strength days. Build a short routine with the <a href="{href("padel-workout.html")}">padel workout builder</a>.</p></div>
<div class="card"><h3>The best one is the one you keep doing</h3><p>An hour a week you actually play is worth more than a running plan you drop. Padel is social and easy to book, which helps many people keep going. Find a game with the <a href="{href("padel-booking-apps.html")}">padel booking apps</a>.</p></div>
</div></div></section>
<section style="padding-top:0" id="heart-rate"><div class="wrap"><div class="sh"><h2>How hard is padel on your heart? What studies measured</h2></div>
<div class="card"><p style="margin:0"><strong>Short answer:</strong> in published studies, average heart rate during padel matches was roughly <strong>125 to 160 bpm</strong>, about <strong>70 to 77% of maximum</strong>, with short peaks near maximum. That is moderate to vigorous exercise, done in bursts: the ball is in play for well under half the match.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:14px"><table class="mt mt-plain"><thead><tr><th scope="col">Study</th><th scope="col">Who played</th><th scope="col">Average heart rate</th><th scope="col">Other findings</th></tr></thead><tbody>
<tr><td>IJERPH, 2021</td><td>Men and women, simulated competition</td><td>144 bpm, about 75% of max (from a lab test)</td><td>Peak 171 bpm. Matches lasted about 68 min, but the ball was in play only about 28 min.</td></tr>
<tr><td>Frontiers in Sports and Active Living, 2025</td><td>8 national-level men, padel vs tennis doubles</td><td>124 bpm (tennis doubles 129)</td><td>Peak 155 bpm. About 1.4 km covered in a 40-minute match. Rallies 6.5 s, rests 17 s.</td></tr>
<tr><td>Journal of Functional Morphology and Kinesiology, 2025</td><td>11 top-24 Finnish men, best of 3 sets</td><td>134 bpm for winners, 145 bpm for losers (about 70% and 76% of estimated max)</td><td>The losing pair's hearts worked harder all match.</td></tr>
<tr><td>Frontiers in Psychology, 2023 (review of racket sport studies)</td><td>Players of different levels</td><td>About 127 to 159 bpm across padel studies</td><td>Blood lactate stayed low (about 2 to 3 mmol/L): mostly aerobic work with short bursts.</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">These are small studies, mostly with good players. Beginners usually move less between points, so expect the lower end. A heart-rate watch gives you your own number; test your fitness for padel with the <a href="{href("padel-fitness-test.html")}">padel fitness test</a>.</p>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What changes how many calories you burn?</h2></div><div class="grid">
<div class="card"><h3>Your body weight</h3><p>Moving a heavier body costs more energy. At the same effort, a 90 kg player burns about 20% more than a 75 kg player.</p></div>
<div class="card"><h3>Rallies and rests</h3><p>Padel is stop-start. A 2025 study of national-level players (Frontiers in Sports and Active Living) measured rallies of about 6.5 seconds on average, with about 17 seconds between them. More waiting means fewer calories.</p></div>
<div class="card"><h3>How hard you move</h3><p>Getting your feet to the ball, moving up and back with your partner and chasing lobs all add up. Standing still and hitting does not.</p></div>
<div class="card"><h3>Your level</h3><p>Long rallies between good players keep everyone moving. In beginner games the ball is out of play more often, so the burn per hour is lower. See your level with the <a href="{href("level-calculator.html")}">level calculator</a>.</p></div>
<div class="card"><h3>Warm-up time</h3><p>A 10-minute warm-up counts too, at a lower rate. The <a href="{href("warm-up.html")}">warm-up timer</a> walks you through one.</p></div>
<div class="card"><h3>Watches and apps</h3><p>A fitness watch uses your heart rate, so its number can be closer for you, or quite different. Wrist sensors can struggle with fast racket movements.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Does padel count as exercise?</h2></div><div class="grid">
<div class="card"><h3>The weekly target</h3><p>The NHS and the World Health Organization advise adults to do at least 150 minutes of moderate activity a week, or 75 minutes of vigorous activity, or a mix of both, plus strength work on 2 days.</p></div>
<div class="card"><h3>Moderate or vigorous?</h3><p>The US CDC counts 3 to 5.9 METs as moderate and 6 METs or more as vigorous. A relaxed padel game sits in the moderate band; a normal or hard match is usually vigorous, so each minute counts double.</p></div>
<div class="card"><h3>Two games a week</h3><p>Two 90-minute club matches a week is 180 minutes of vigorous play. That is more than twice the 75-minute vigorous target on its own.</p></div><div class="card"><h3>More than calories</h3><p>Heart, agility, strength, mood and the risks: see the <a href="{href("padel-benefits.html")}">benefits of padel</a>, with a weekly guideline check.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Warm up first</h3><p>Use the 10 or 15 minute <a href="{href("warm-up.html")}">warm-up timer</a> before every game, and see how to avoid the most common <a href="{href("padel-injuries.html")}">padel injuries</a>.</p></div>
<div class="card"><h3>Play more often</h3><p>Run a social night with the <a href="{href("americano.html")}">Americano generator</a>, or start a <a href="{href("ladder.html")}">padel ladder</a> at your club.</p></div>
<div class="card"><h3>Shoes that grip</h3><p>More running around means more slips in the wrong shoes. Check the <a href="{href("padel-shoes.html")}">padel shoe finder</a>.</p></div>
</div></div></section>'''
cal_faq = [
    ("How many calories does 1 hour of padel burn?", "Roughly 390 to 630 kcal for a 75 kg adult: about 390 for a relaxed game, 535 for a normal club match and 630 for a hard match. Lighter players burn less, heavier players more."),
    ("How many calories does 90 minutes of padel burn?", "A normal 90-minute club match burns about 800 kcal for a 75 kg player, and about 640 kcal for a 60 kg player. A relaxed game burns about a quarter less."),
    ("Does padel burn more calories than tennis?", "There is no official calorie value for padel yet, so nobody can say for sure. Padel is almost always doubles with short rallies, so it is likely close to tennis doubles for relaxed games and close to general tennis for hard matches."),
    ("Is padel good for weight loss?", "Padel can help as part of regular activity, because it burns a fair amount of energy and is fun enough to keep doing. Weight loss also depends on diet and sleep; for personal advice, talk to your doctor."),
    ("Is padel moderate or vigorous exercise?", "A relaxed game is about 5 METs, which is moderate. A normal or hard match is about 7 to 8 METs, which counts as vigorous under the CDC definition (6 METs or more)."),
    ("How many calories does 2 hours of padel burn?", "About 1,070 kcal for a 75 kg (165 lb) player in a normal club match, about 860 kcal at 60 kg and about 1,290 kcal at 90 kg. Over two hours most people rest more between games, so the real figure is often a little lower."),
    ("Does padel burn more calories than pickleball?", "Nobody can say for sure: neither sport has an official MET value in the Compendium of Physical Activities, and no trusted study has measured both side by side. Both are mostly doubles on a small court. Padel rallies often last longer because the ball stays in play off the walls."),
    ("Does padel burn more calories than squash or badminton?", "Usually less than squash (7.3 METs for general play) and about the same as competitive badminton (7.0 METs) for a normal club match. Social badminton (5.5 METs) is close to a relaxed padel game."),
    ("What is a normal heart rate during padel?", "Studies of padel matches found average heart rates of roughly 125 to 160 bpm, about 70 to 77% of maximum, with short peaks close to maximum. Beginners and relaxed games are usually at the lower end."),
    ("How far do you run in a padel match?", "In a 2025 study, national-level men covered about 1.4 km in a 40-minute padel match (about 35 m a minute), less than the 1.7 km they covered in tennis doubles. A longer club match of 90 minutes would be around 2 to 3 km, but this depends a lot on level."),
    ("What is the difference between active and total calories in padel?", "Total calories include what your body burns at rest; active calories are only the extra from playing. Apple Watch and most apps show active calories. For a 75 kg player an hour of club padel is about 535 kcal total and about 460 kcal active."),
    ("How long do you need to play padel to burn 500 calories?", "For a 75 kg (165 lb) player, about 56 minutes of a normal club match, about 48 minutes of a hard match or about 76 minutes of a relaxed game (total calories). Lighter players need longer, heavier players less."),
    ("Why does my watch say I burned fewer calories playing padel?", "Most watches show active calories, which leave out your resting burn of roughly 1 kcal per kg of body weight per hour. Wrist heart-rate sensors can also miss beats during fast racket swings, so numbers vary."),
    ("Is padel harder work for older players or women?", "Calories per hour mainly depend on body weight and effort. But the standard MET assumes the same resting rate for everyone, and the Compendium of Physical Activities notes it gets intensity wrong more often for women, older, heavier and less fit people, so the same game can count as harder exercise for them. The calculator shows your corrected MET if you add sex, age and height."),
    ("Is padel better than running for burning calories?", f"Not per minute. Running at about 6 mph (10 km/h) is 9.3 METs in the 2024 Compendium of Physical Activities, against our estimate of about 6.8 for a normal padel club match. A 75 kg runner burns about {_kcal(9.3, 75, 60)} kcal an hour, a padel player about {_kcal(6.8, 75, 60)}. But a padel match usually lasts longer than a run, so a session can burn as much or more."),
    ("How long do you need to walk to burn the same calories as an hour of padel?", f"About {_fm(_ev_mins(4.8))} of brisk walking (3.5 to 3.9 mph, 4.8 METs) or about {_fm(_ev_mins(5.5))} of very brisk walking (4.0 to 4.4 mph, 5.5 METs) matches one hour of a normal club match. The time is the same at any body weight."),
    ("Is padel a better workout than the gym?", f"For calories, a club match beats a typical weights session (3.5 METs) or a moderate elliptical session (5.0 METs) and burns less than vigorous circuit training (7.5) or HIIT (11.0). Padel does not count as strength training, so the NHS and WHO still advise strength exercises on 2 days a week."),
    ("How accurate is this padel calorie calculator?", "It gives a fair estimate, not a measurement. It uses published METs for tennis because padel has no entry in the Compendium of Physical Activities. Your real number can be 20 to 30% higher or lower."),
]
page("padel-calories.html", "Padel Calories Calculator: How Many Calories Does It Burn?",
     "How many calories does padel burn? About 390-630 kcal an hour at 75 kg. Free calculator: active vs total calories, time to burn 500 kcal, padel vs tennis.",
     cal, cal_faq, "Padel calories calculator")

# ---------------- PADEL COURT COST (senior SEO pass 25 Nov 2026; KP: "padel court cost"/"price" 100-1k medium, "padel court" 10k-100k) ----------------
cc = f"""<section class="hero" style="padding-bottom:20px"><div class="wrap" style="max-width:860px"><h1>How Much Does a Padel Court Cost?</h1>
<p class="lede">A single outdoor padel court usually costs <strong>£45,000 to £80,000 in the UK</strong> and <strong>$25,000 to $65,000 in the US</strong> once it is installed. Ground work, lighting, panoramic glass and an indoor building push it higher. Below are the published ranges, what moves the price, and a free budget planner for one court or a whole club.</p></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:860px"><div class="sh"><h2>Padel court cost: published ranges</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Where</th><th scope="col">What it covers</th><th scope="col">Typical range</th><th scope="col">Source</th></tr></thead><tbody>
<tr><td>UK</td><td>Single court, installed</td><td>£45,000–£80,000</td><td>MyBuilder price guide; Padel Market UK guide</td></tr>
<tr><td>UK</td><td>Average court built (planning data)</td><td>about £71,000</td><td>Barbour ABI, 2026</td></tr>
<tr><td>UK</td><td>Projects incl. lighting, drainage, foundations, several courts</td><td>£60,000–£270,000</td><td>LTA Padel construction guidance</td></tr>
<tr><td>UK</td><td>Indoor court, before the building itself</td><td>£60,000–£80,000</td><td>Padel Market UK guide</td></tr>
<tr><td>US</td><td>Single outdoor court</td><td>$25,000–$60,000 (typical $35,000–$45,000)</td><td>PadelBrowser 2026 guide</td></tr>
<tr><td>US</td><td>Turnkey outdoor court (structure, glass, turf, lights, basic ground work)</td><td>$24,000–$65,000</td><td>Dojo Business</td></tr>
<tr><td>US</td><td>LED court lighting</td><td>adds $2,800–$10,000</td><td>Dojo Business</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Ranges are what the sources publish, rounded. They are planning numbers, not quotes. Always get at least three quotes from installers who build to the federation's court rules.</p></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:860px"><div class="sh"><h2>Padel court budget planner</h2></div>
<div class="tool card" id="cc-tool"><p class="muted">Pick a price per court from the table (or your own quote), set the extras, and see the total with a safety margin.</p>
<div class="q"><h3><label for="cc-cur">Currency</label></h3><select id="cc-cur"><option value="£">£ (UK)</option><option value="$">$ (US)</option><option value="€">€</option><option value="AED ">AED</option></select></div>
<div class="q"><h3><label for="cc-n">Number of courts</label></h3><input id="cc-n" type="number" min="1" max="30" value="1"></div>
<div class="q"><h3><label for="cc-p">Price per court, installed</label></h3><input id="cc-p" type="number" min="0" step="1000" value="60000"></div>
<div class="q"><h3><label for="cc-g">Ground work per court (base, drainage)</label></h3><input id="cc-g" type="number" min="0" step="1000" value="0"><p class="muted" style="margin:6px 0 0">0 if you are building on an existing tennis court or tarmac.</p></div>
<div class="q"><h3><label for="cc-l">Lighting per court</label></h3><input id="cc-l" type="number" min="0" step="500" value="0"></div>
<div class="q"><h3><label for="cc-c">Safety margin (contingency)</label></h3><select id="cc-c"><option value="0.1">10%</option><option value="0.15" selected>15%</option><option value="0.2">20%</option></select></div>
<div class="result" id="cc-out" aria-live="polite"></div></div>
<script>(function(){{var $=function(i){{return document.getElementById(i)}};function f(c,v){{return c+Math.round(v).toLocaleString()}}function r(){{var c=$('cc-cur').value,n=Math.max(1,+$('cc-n').value||1),per=(+$('cc-p').value||0)+(+$('cc-g').value||0)+(+$('cc-l').value||0),sub=per*n,m=+$('cc-c').value;$('cc-out').innerHTML='<h2>Your budget</h2><p><strong>'+f(c,sub*(1+m))+'</strong> in total for '+n+' court'+(n>1?'s':'')+' (including a '+Math.round(m*100)+'% margin).</p><p class="muted">'+f(c,per)+' per court before the margin, '+f(c,sub)+' for all courts. Add planning fees, a building if you play indoors, and turf replacement every 5 to 10 years.</p>'}}['cc-cur','cc-n','cc-p','cc-g','cc-l','cc-c'].forEach(function(i){{$(i).addEventListener('input',r)}});r()}})();</script>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What changes the price of a padel court?</h2></div><div class="grid">
<div class="card"><h3>Standard or panoramic</h3><p>A standard court has glass at the back and mesh on the sides. A panoramic court uses full glass sides with no side posts, which needs more tempered glass and heavier engineering, so it costs more.</p></div>
<div class="card"><h3>The ground under it</h3><p>The court kit costs about the same anywhere. Grading, drainage and a new concrete or asphalt base can change the total by tens of thousands, so a flat existing base (like an old tennis court) saves the most.</p></div>
<div class="card"><h3>Indoor or outdoor</h3><p>Outdoor courts are cheapest. Indoors you also pay for a building or canopy with enough clear height above the court, plus heating, ventilation and planning permission.</p></div>
<div class="card"><h3>Lighting</h3><p>LED floodlights let you sell evening slots, which is when most clubs are busiest. Budget them per court. Want to see what players pay per hour? See <a href="{href("padel-cost.html")}">how much padel costs to play</a>.</p></div>
<div class="card"><h3>Turf and upkeep</h3><p>Sand-filled artificial turf is the standard surface. Plan to brush and top up sand regularly; LTA Padel guidance says to budget for new turf about every 5 years on a busy court. More on turf types: <a href="{href("padel-court-surfaces.html")}">padel court surfaces</a>.</p></div>
<div class="card"><h3>Shipping and install crew</h3><p>Many court systems are made in Europe. Outside Europe, freight, import duty and a specialist install crew add to the bill.</p></div>
</div></div></section>
<section style="padding-top:0" id="build-time"><div class="wrap" style="max-width:860px"><div class="sh"><h2>How long does it take to build a padel court?</h2><p class="muted">Last checked 30 Nov 2026.</p></div>
<div class="card"><p style="margin:0"><strong>Quick answer:</strong> putting up the court itself (frame, glass, mesh, turf, net) takes an install crew about <strong>3 to 5 working days</strong> once the base is ready. The whole project takes much longer: planning consent, ground work and the concrete base come first, and no official body gives a fixed time for those because they depend on your council and your site.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:14px"><table class="mt mt-plain"><thead><tr><th scope="col">Step</th><th scope="col">What happens</th><th scope="col">How long</th></tr></thead><tbody>
<tr><td>1. Planning consent</td><td>In the UK the LTA says outdoor courts need formal planning consent from the local authority. Homes within 50 m usually mean noise and light surveys too.</td><td>Set by your council, not the installer: ask your planning office early</td></tr>
<tr><td>2. Design</td><td>A structural engineer designs the ring beam (the concrete edge the posts bolt to) and the drainage.</td><td>Varies</td></tr>
<tr><td>3. Ground work and base</td><td>Dig, level, lay drainage, pour the concrete ring beam, then a free-draining stone sub-base and porous asphalt in two layers (LTA spec: about 250 mm stone + 65 mm asphalt, fall no steeper than 1:100).</td><td>Depends on the site and weather; let the concrete set as your engineer says before the frame goes on</td></tr>
<tr><td>4. Court assembly</td><td>Steel frame, toughened glass, mesh panels and doors.</td><td>About 3 to 3.5 days (Sportsfield Specialties)</td></tr>
<tr><td>5. Turf, net and lights</td><td>Lay the turf, fit the net and accessories. Lighting is often done alongside or just after.</td><td>About 1.5 days for turf and accessories; total install 4 to 5 days (Padel Addict)</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Sources: LTA Padel construction page and LTA Padel court construction guidance note 2025; Sportsfield Specialties install timeline (Nov 2026); Padel Addict (Jul 2024, installer-supplied figures). The assembly days are installer figures; the full project takes far longer because planning and ground work come first.</p>
<div class="tool card" id="bt-tool" style="margin-top:14px"><h3 style="margin-top:0">How much space do your courts need?</h3><p class="muted">LTA 2025 guidance: one court needs an enclosure of at least 20.8 m × 10.8 m, and each extra court side by side adds 11.5 m of width. Converting a tennis court? See <a href="{href("court-sizes-compared.html")}#on-tennis">how many padel courts fit on a tennis court</a>.</p>
<div class="q"><h3><label for="bt-n">Courts side by side</label></h3><input id="bt-n" type="number" min="1" max="12" value="2"></div>
<div class="result" id="bt-out" aria-live="polite"></div></div>
<script>(function(){{var n=document.getElementById('bt-n'),o=document.getElementById('bt-out');function r(){{var c=Math.min(12,Math.max(1,Math.round(+n.value||1))),w=10.8+11.5*(c-1),a=w*20.8;o.innerHTML='<h2>Minimum footprint</h2><p><strong>'+w.toFixed(1)+' m wide × 20.8 m long</strong> (about '+Math.round(a).toLocaleString()+' m², '+Math.round(a*10.764).toLocaleString()+' sq ft) for '+c+' court'+(c>1?'s':'')+'.</p><p class="muted">This is the court enclosure only. Add room for paths, lights, fencing, seating and a run-off for drainage. Indoors you also need at least 6 m of clear height over the court for lights (LTA).</p>'}}n.addEventListener('input',r);r()}})();</script>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:14px"><h3>LTA 2025 indicative costs (delivered, before VAT and fees)</h3><table class="mt mt-plain"><thead><tr><th scope="col">Outdoor courts with lights</th><th scope="col">Indicative cost</th></tr></thead><tbody>
<tr><td>1 court</td><td>£71,000</td></tr><tr><td>2 courts</td><td>£148,000</td></tr><tr><td>3 courts</td><td>£210,000</td></tr><tr><td>4 courts</td><td>£268,000</td></tr>
</tbody></table><p class="muted">The same LTA note suggests a sinking fund of about £1,500 per court per year for resurfacing (about every 5 years), and 300 lux of light for club play or 500 lux for national events.</p></div>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Before you build</h2></div><div class="grid">
<div class="card"><h3>Check the footprint</h3><p>A doubles court is 20 m × 10 m inside the walls. See every measurement on the <a href="{href("court-dimensions.html")}">padel court dimensions diagram</a>.</p></div>
<div class="card"><h3>Will it pay back?</h3><p>Turn your build cost, prices and expected bookings into yearly profit and payback time with the <a href="{href("padel-court-revenue-calculator.html")}">padel court revenue calculator</a>.</p></div>
<div class="card"><h3>Fill it from day one</h3><p>Run launch nights with the <a href="{href("americano.html")}">Americano generator</a> and keep members coming back with a <a href="{href("ladder.html")}">padel ladder</a>.</p></div>
<div class="card"><h3>Teach new players</h3><p>Most new members have never played. Share <a href="{href("rules.html")}">padel rules explained simply</a> and the <a href="{href("beginners.html")}">beginner checklist</a>.</p></div>
</div></div></section>"""
cc_faq = [
    ("How much does a padel court cost in the UK?", "Usually £45,000 to £80,000 for a single installed court, with Barbour ABI planning data putting the 2026 average at about £71,000. Projects with lighting, drainage, foundations or several courts can reach £270,000 (LTA)."),
    ("How much does a padel court cost in the US?", "Most 2026 estimates for a single outdoor court fall between about $25,000 and $65,000, with a typical mid-range build around $35,000 to $45,000. Site work and lighting can add a lot."),
    ("Is a panoramic padel court more expensive?", "Yes. Full glass side walls need more tempered glass and stronger engineering than a standard court with mesh sides, so panoramic courts sit at the top of the price range."),
    ("Can you build a padel court on a tennis court?", "Often, yes, if the old base is flat, sound and drains well. Reusing it can save most of the ground work cost; ask an installer to check it first."),
    ("How long does padel court turf last?", "Plan to replace sand-filled artificial turf every 5 to 10 years, depending on how much the court is used and how well it is brushed and topped up."),
    ("How long does it take to build a padel court?", "Once the concrete base is ready, an install crew puts up the frame, glass, turf and net in about 3 to 5 working days. Planning consent, design and ground work come first and take much longer; the time depends on your council and site."),
    ("How much space do you need for a padel court?", "The LTA's 2025 guidance gives a minimum enclosure of 20.8 m x 10.8 m for one court, and each extra court side by side adds 11.5 m of width (two courts: 22.3 m x 20.8 m). Add space for paths, lights and fencing."),
    ("Do you need planning permission for a padel court?", "In the UK, yes: the LTA says outdoor courts need formal planning consent from the local authority, and a canopy or indoor building needs approval too. Homes within 50 m usually mean noise and light surveys."),
]
page("padel-court-cost.html", "How Much Does a Padel Court Cost? UK and US Prices",
     "A padel court costs about £45,000–£80,000 in the UK and $25,000–$65,000 in the US. Price ranges, build time (3-5 days), space needed and a free budget planner.",
     cc, cc_faq, "Padel court cost")

# ---------------- PADEL LADDER TRACKER ----------------
lad = f'''<header class="hero"><div class="wrap"><h1>Padel ladder tracker.</h1>
<p class="lead">Run a challenge ladder for your club or group. Add your pairs or players, record each challenge and the ladder reorders itself, with win and loss records, movement arrows and a full match history. Free, no sign-up, saved on this device.</p>
{quick("In a padel ladder, everyone is ranked in a list. You challenge someone a few places above you (often up to 2 or 3). If you win, you take their place; if you lose, nothing changes. Agree the challenge range, the match format and how long people have to accept a challenge before you start.")}</div></header>
<section style="padding-top:10px"><div class="wrap gen">
<div class="gen-main">
<div class="card" id="ld-setup">
<h2 style="font-size:1.6rem">Set up your ladder</h2>
<div class="q"><h3>Who is on the ladder?</h3><div class="opts" data-ld="who" role="group" aria-label="Ladder type"><button class="opt" type="button" data-v="pairs" aria-pressed="true">Fixed pairs</button><button class="opt" type="button" data-v="players" aria-pressed="false">Single players</button></div></div>
<div class="q"><h3><label for="ld-names">Names in starting order, top first (4 to 40)</label></h3><textarea class="search" id="ld-names" rows="7" placeholder="Sam &amp; Priya&#10;Omar &amp; Lucia&#10;Ben &amp; Aisha&#10;..."></textarea><p class="muted" id="ld-count" style="margin:-6px 0 0"></p></div>
<div class="q"><h3>How far up can you challenge?</h3><div class="opts" data-ld="range" role="group" aria-label="Challenge range"><button class="opt" type="button" data-v="2" aria-pressed="false">Up to 2 places</button><button class="opt" type="button" data-v="3" aria-pressed="true">Up to 3 places</button><button class="opt" type="button" data-v="5" aria-pressed="false">Up to 5 places</button><button class="opt" type="button" data-v="99" aria-pressed="false">Anyone above</button></div></div>
<div class="q"><h3>When the challenger wins</h3><div class="opts" data-ld="move" role="group" aria-label="Movement rule"><button class="opt" type="button" data-v="swap" aria-pressed="true">Swap places</button><button class="opt" type="button" data-v="jump" aria-pressed="false">Take the spot, others move down one</button></div><p class="muted" id="ld-move-note" style="margin:10px 0 0"></p></div>
<p class="msg" id="ld-err" role="alert" style="color:#a43c13;min-height:0"></p>
<div class="btns" style="margin-top:4px"><button class="btn lime" type="button" id="ld-start">Start the ladder</button><button class="btn ghost" type="button" id="ld-demo">Fill 8 sample pairs</button></div>
</div>
<div id="ld-live" hidden>
<div class="card gen-bar"><div><span class="pill b" id="ld-sum"></span></div><div class="btns" style="margin:0"><button class="btn ghost sm" type="button" id="ld-copy">Copy ladder</button><button class="btn ghost sm" type="button" id="ld-new">New ladder</button></div></div>
<div class="card" id="ld-rec">
<h2 style="font-size:1.4rem">Record a challenge</h2>
<div class="gen-nums"><div class="q"><h3><label for="ld-ch">Challenger</label></h3><select class="search" id="ld-ch"></select></div>
<div class="q"><h3><label for="ld-df">Challenged</label></h3><select class="search" id="ld-df"></select></div></div>
<div class="q"><h3>Who won?</h3><div class="opts" id="ld-win" role="group" aria-label="Winner"><button class="opt" type="button" data-v="c" aria-pressed="false">Challenger won</button><button class="opt" type="button" data-v="d" aria-pressed="false">Challenged won</button></div></div>
<div class="q"><h3><label for="ld-sc">Score (optional)</label></h3><input class="search" id="ld-sc" type="text" maxlength="40" placeholder="6-4 3-6 7-5"></div>
<p class="msg" id="ld-rerr" role="alert" style="color:#a43c13;min-height:0"></p>
<div class="btns" style="margin-top:0"><button class="btn lime" type="button" id="ld-save">Save result</button><button class="btn ghost sm" type="button" id="ld-undo">Undo last result</button></div>
</div>
<div class="card"><h2 style="font-size:1.4rem">Add a late entry</h2><div class="gen-nums"><input class="search" id="ld-add" type="text" maxlength="60" placeholder="New pair or player"><button class="btn ghost" type="button" id="ld-addb">Add to the bottom</button></div></div>
<div class="card"><h2 style="font-size:1.4rem">Match history</h2><ol class="ld-hist" id="ld-hist"></ol></div>
</div>
</div>
<aside class="gen-side"><div class="lb" id="ld-board"><h2>The ladder</h2><p>Start the ladder to see the rankings here.</p></div></aside>
</div></section>
{AD.format("ld-mid")}
<section><div class="wrap"><div class="sh"><h2>How does a padel ladder work?</h2></div><div class="grid">
<div class="card"><h3>A ranked list</h3><p>Every pair (or player) has a place on the ladder. The starting order can be by level, by last season, or simply random. Use the <a href="{href("level-calculator.html")}">level calculator</a> if you want a fair first order.</p></div>
<div class="card"><h3>Challenge upwards</h3><p>You can only challenge someone above you, and usually only a few places above. That keeps matches close and stops the bottom team taking on the top team every week.</p></div>
<div class="card"><h3>Win and climb</h3><p>Beat a higher team and you move up. The two common ways: swap places with them, or take their spot and push everyone in between down one. Lose and the ladder stays the same.</p></div>
<div class="card"><h3>No fixed end</h3><p>A ladder runs all season. Players arrange their own matches when it suits them, which makes it a good fit for busy clubs.</p></div>
<div class="card"><h3>Pairs or singles</h3><p>Padel is a doubles game, so most ladders are for fixed pairs. A single-player ladder works if each match is two ladder players against two others, or if you mix partners.</p></div>
<div class="card"><h3>Keep score properly</h3><p>Agree <a href="{href("golden-point-star-point.html")}">golden point or advantage</a> first, and keep score on a phone with the <a href="{href("score.html")}">score keeper</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Ladder rules to agree before you start</h2></div><div class="grid">
<div class="card"><h3>Challenge range</h3><p>How many places up can you challenge? 2 or 3 is common. A bigger range lets new strong pairs climb faster.</p></div>
<div class="card"><h3>Time to accept</h3><p>Set a limit, for example 7 to 14 days to play a challenge. If the challenged pair won't play in time, the challenger can be given the match.</p></div>
<div class="card"><h3>Match format</h3><p>Best of three sets, one long set, or a timed match on one court booking. Keep it the same for everyone.</p></div>
<div class="card"><h3>Rematches</h3><p>Many ladders say you can't challenge the same pair again straight away. You must play someone else first.</p></div>
<div class="card"><h3>Staying active</h3><p>Some ladders move a pair down if they don't play for a few weeks, so the ladder stays live.</p></div>
<div class="card"><h3>Who books and pays</h3><p>Usually the challenger books the court and the cost is shared. Write it down so there are no arguments.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Ladder, box league, round robin or Americano?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Format</th><th scope="col">Partners</th><th scope="col">How long</th><th scope="col">Best for</th></tr></thead><tbody>
<tr><td>Ladder</td><td>Fixed pairs or players</td><td>All season, open-ended</td><td>Clubs where people book their own matches</td></tr>
<tr><td>Box league</td><td>Fixed pairs</td><td>Rounds of a few weeks, then promotion and relegation</td><td>Larger clubs with many levels</td></tr>
<tr><td><a href="{href("round-robin.html")}">Round robin</a></td><td>Fixed pairs</td><td>One event or a short league</td><td>Everyone plays everyone once</td></tr><tr><td><a href="{href("padel-tournament-bracket.html")}">Knockout</a></td><td>Fixed pairs</td><td>One-day cup</td><td>Lose once and you are out</td></tr>
<tr><td><a href="{href("americano.html")}">Americano</a></td><td>Change every round</td><td>One evening</td><td>Social nights and meeting new players</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>One-night event?</h3><p>Use the <a href="{href("round-robin.html")}">round robin generator</a> for fixed pairs, or the <a href="{href("americano.html")}">Americano draw maker</a> to mix partners.</p></div>
<div class="card"><h3>Score the match</h3><p>Keep score at the net with the free <a href="{href("score.html")}">score keeper</a>.</p></div>
<div class="card"><h3>Know the rules</h3><p>Settle arguments fast with the <a href="{href("wall-rules.html")}">wall rules checker</a> and the <a href="{href("serve-rules.html")}">serve checker</a>.</p></div>
</div></div></section>'''
lad_faq = [
    ("What is a padel ladder?", "A ranked list of pairs or players. You challenge someone above you, and if you win you move up. It runs all season and players arrange their own matches."),
    ("How many places can you challenge in a ladder?", "Each ladder sets its own rule. Up to 2 or 3 places above you is common. This tracker lets you pick 2, 3, 5 or anyone above."),
    ("What happens when a challenger wins?", "Either the two swap places, or the winner takes the higher spot and everyone in between moves down one place. Agree which rule you use before you start."),
    ("What happens if the challenger loses?", "In most ladders nothing changes: the challenged pair keeps its place. Some ladders stop the loser challenging the same pair again straight away."),
    ("What is the difference between a ladder and a box league?", "In a ladder you challenge people above you whenever you like. In a box league you play everyone in a small group over a few weeks, then the top moves up a box and the bottom moves down."),
    ("Where is the ladder saved?", "On this device, in your browser. Use 'Copy ladder' to share the rankings in a group chat, and keep updating it on the same phone or computer."),
]
page("ladder.html", "Padel Ladder Tracker: Free Challenge Ladder for Pairs",
     "Free padel ladder tracker: add pairs or players, record challenges and the ladder updates itself, with records, movement, history and ladder rules.",
     lad, lad_faq, "Padel ladder tracker")

# ---------------- NET RULES CHECKER ----------------
# Calls follow the FIP Rules of Padel PDF (in force 01.01.2026). Ball positions are x,y on the 400x160 side view.
NET = {
    "rk": ("lose", "You lose the point", "If your racket touches the net, a net post or the net cable while the ball is in play, your team loses the point. It doesn't matter if your shot was a winner.", "FIP rule 13.1(a)", [186, 100]),
    "bd": ("lose", "You lose the point", "Your body, clothes and anything you carry count too. A shirt, a cap or a hand on the net while the ball is in play loses the point.", "FIP rule 13.1(a)", [190, 118]),
    "cr": ("lose", "You lose the point", "Touching the opponents' court while the ball is in play also loses the point, for example a foot that slides under the net onto their side.", "FIP rule 13.1(a)", [214, 138]),
    "af": ("on", "No net fault", "The net rule applies while the ball is in play. Once the point has ended (for example the ball bounced twice), touching the net does not change the result. Make sure the point really is over first, and treat the net with care.", "FIP rule 13.1(a), which covers touches \"while the ball is in play\"", [190, 112]),
    "ov": ("lose", "You lose the point", "You must wait until the ball has crossed the net to your side. Hitting it while it is still over their court loses the point.", "FIP rule 13.1(f)", [222, 86]),
    "ft": ("on", "Play on", "If you hit the ball on your side, your swing may carry on over the net. What matters is where you hit the ball and that you don't touch the net or their court.", "FIP rules 13.1(a) and 13.1(f)", [194, 84]),
    "sb": ("on", "Play on: they may reach over", "If your shot bounces on their side and then spins or blows back over the net, they may hit it, even by reaching over the net. They lose the point if they touch the net, the posts or your court, or if it bounces a second time first.", "FIP rule 14.1(g)", [180, 120]),
    "nc": ("on", "Play on", "In a rally, a ball that clips the net or a post and then lands on their side is a good shot. Keep playing.", "FIP rule 14.1(e)", [200, 96]),
    "np": ("on", "Play on", "The net posts count like the net. If your shot hits a post and then lands in their court, the rally goes on.", "FIP rule 14.1(e)", [204, 92]),
    "ns": ("let", "Let: serve again", "On the serve it is different. A serve that touches the net or a post and then lands in the correct service box is a net serve, so you serve that serve again. Two exceptions: if it lands anywhere else, or if it then hits the metal fence before its second bounce, it is a fault.", "FIP rules 7.1(e), 9.1(a) and 9.2", [200, 96]),
    "nf": ("lose", "Fault", "A serve that clips the net, lands in the box and then hits the metal fence before its second bounce is not replayed. It is a fault. On a first serve you still have your second; on a second serve you lose the point. If it hits the glass instead, it is an ordinary net serve and you play it again.", "FIP rules 7.1(e) and 9.1(a)", [330, 96]),
    "nh": ("let", "Serve again", "If your serve touches the net or a post and then hits one of the receivers, or something they wear or carry, the serve is replayed.", "FIP rule 9.1(b)", [270, 100]),
    "hb": ("lose", "You lose the point", "If the other team's shot hits you or your clothes before it bounces, your team loses the point. This is true even if the ball looked like it was going out.", "FIP rule 13.1(k)", [176, 100]),
    "jp": ("lose", "You lose the point", "Jumping over the net while the point is being played loses the point. Stay on your side until the rally is over.", "FIP rule 13.1(n)", [200, 66]),
    "nw": ("lose", "You lose the point", "A rally shot that clips the net or a post is only good if it then bounces on their ground. If it clips the net and flies straight into their glass or fence without bouncing, you lose the point.", "FIP rules 13.1(h) and 14.1(e)", [246, 92]),
    "th": ("let", "Replay the point", "The FIP rules say the net mesh must be fine enough that the ball cannot pass through it, and the net must fill the space down to the ground. They have no rule for a ball that still gets through a hole or under a loose net. The closest rule treats an interruption that the players did not cause as a let, so replay the point and fix the net before you go on.", "FIP net rules 6 and 7 and rule 10.1(c) (our reading: the FIP text has no rule for this exact case)", [200, 132]),
    "ob": ("let", "Let: replay the point", "A ball or anything else from outside the game that comes onto the court is a let. Stop and call it straight away: if you play on, you lose the right to the let.", "FIP rules 10.1(b) and 10.1(e)", [250, 134]),
    "ol": ("on", "Play on", "A ball lying on their side is not part of the court. If your shot hits it, your shot still counts. Only if that ball then moves in a way that could get in the way or hurt someone is the point replayed.", "FIP rules 14.1(f) and 10.1(d)", [300, 134]),
    "sp": ("let", "Let: replay the point", "If the ball splits during the point, the point is replayed. Take a new ball.", "FIP rule 10.1(a)", [200, 60]),
}
def _nq(label, opts):
    return f'<div class="q nt-q"><h3>{label}</h3><div class="opts">' + "".join(f'<button class="opt" type="button" data-v="{v}" aria-pressed="false">{t}</button>' for v, t in opts) + '</div></div>'
NT_SVG = '''<svg viewBox="0 0 400 160" class="wr-court" role="img" aria-label="Side view of the net. The ball shows where the situation happens.">
<rect x="0" y="0" width="400" height="160" rx="14" fill="#0e2468"/>
<rect x="20" y="140" width="360" height="6" fill="#1e46c8"/>
<defs><pattern id="ntm" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 0H6M0 0V6" stroke="#e4eef6" stroke-width=".8" opacity=".55"/></pattern></defs>
<rect x="197" y="102" width="6" height="38" fill="url(#ntm)"/><path d="M196 100h8" stroke="#fff" stroke-width="4"/>
<rect x="198" y="96" width="4" height="44" fill="#e4eef6" opacity=".35"/>
<text x="110" y="156" text-anchor="middle" font-size="9" fill="#9fb0e0" font-family="Onest, sans-serif">Your side</text><text x="290" y="156" text-anchor="middle" font-size="9" fill="#9fb0e0" font-family="Onest, sans-serif">Their side</text>
<text x="210" y="98" font-size="8" fill="#9fb0e0" font-family="Onest, sans-serif">net 0.88 m</text>
<g fill="#e8f84a"><circle cx="150" cy="84" r="5"/><path d="M150 90v22M150 112l-6 28M150 112l6 28" stroke="#e8f84a" stroke-width="3"/><path d="M150 96l20 -6" stroke="#e8f84a" stroke-width="3"/></g>
<g fill="#ffffff"><circle cx="270" cy="84" r="5"/><path d="M270 90v22M270 112l-6 28M270 112l6 28" stroke="#fff" stroke-width="3" opacity=".9"/></g>
<circle id="nt-ring" cx="200" cy="100" r="13" fill="none" stroke="#fff" stroke-width="1.5" stroke-dasharray="3 3" opacity="0"/>
<circle id="nt-ball" cx="110" cy="132" r="6" fill="#e8f84a" stroke="#0b1530" stroke-width="1.5"/>
</svg>'''
net = f'''<header class="hero"><div class="wrap"><h1>Padel net rules: can your racket go over the net?</h1>
<p class="lead">Racket over the net, touching the net, a ball that spins back, a net cord on the serve: tap what happened and get the call with the FIP rule number.</p>
{quick("Yes, your racket may go over the net in padel, as long as you hit the ball on your own side first and touch nothing. You lose the point if you hit the ball before it has crossed the net, or if your racket, body or clothes touch the net, the posts or the other team's court while the ball is in play (FIP rules 13.1(a) and 13.1(f)). The one time you may reach over to hit the ball is when it bounced on your side and spun back over the net (14.1(g)).", "2026-12-23")}
<p class="muted" style="margin-top:10px">Jump to: <a href="#reach">reach-over checker</a> · <a href="#over-the-net">racket over the net</a> · <a href="#at-a-glance">all net rules in one table</a> · <a href="#net-serve">serve hits the net</a> · <a href="#vs-tennis">vs tennis and pickleball</a> · <a href="#net-height">net height</a> · <a href="#odd-net">ball through the net and other odd calls</a> · <a href="#dansk">på dansk</a></p></div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="nt">
<div>
{_nq("Touching the net", [("rk", "My racket touched the net"), ("bd", "My body or clothes touched the net or a post"), ("cr", "My foot went under the net onto their side"), ("af", "I touched the net after the point was over"), ("jp", "I jumped over the net during the rally")])}
{_nq("Hitting over the net", [("ov", "I hit the ball before it crossed to my side"), ("ft", "I hit it on my side and my swing went over the net"), ("sb", "My shot bounced on their side and spun back over")])}
{_nq("The ball and the net", [("nc", "My rally shot clipped the net and landed over"), ("np", "My shot hit the net post and landed in their court"), ("ns", "My serve clipped the net and landed in the box"), ("nf", "My serve clipped the net, landed in, then hit the fence"), ("nh", "My serve clipped the net and hit the receiver"), ("nw", "My shot clipped the net, then hit their glass first"), ("hb", "Their shot hit me at the net before it bounced")])}
{_nq("Odd situations", [("th", "The ball went through a hole or under the net"), ("ob", "Another ball rolled onto our court"), ("ol", "My shot hit a ball lying on their side"), ("sp", "The ball split during the point")])}
<button class="btn sm" type="button" id="nt-reset">Start again</button>
</div>
<aside class="result" id="nt-out" aria-live="polite"><div class="wr-svg">{NT_SVG}</div><div id="nt-txt"><h2>Make the call</h2><p>Tap a situation and the verdict appears here.</p></div></aside>
</div></div></section>
{AD.format("net-mid")}
<section id="reach"><div class="wrap"><div class="sh"><h2>Was that reach over the net legal? Check your shot</h2><p class="muted">Slide the ball to the place where your racket met it, then answer two questions.</p></div>
<div class="quiz" id="ro">
<div>
<div class="q"><h3><label for="ro-x">Where you hit the ball: <b id="ro-xv">30 cm on your side</b></label></h3><input id="ro-x" class="cal-range" type="range" min="-80" max="80" step="5" value="-30"><p class="muted" style="margin:6px 0 0">Left = your side, right = past the net. Think of where the ball was, not where your racket finished.</p></div>
<div class="q"><h3>What the ball did before you hit it</h3><div class="opts" data-ro="b" role="group" aria-label="What the ball did"><button class="opt" type="button" data-v="d" aria-pressed="true">Came straight from their racket</button><button class="opt" type="button" data-v="s" aria-pressed="false">Bounced on my side first</button></div></div>
<div class="q"><h3>Did you touch the net, a post or their court?</h3><div class="opts" data-ro="t" role="group" aria-label="Touching the net"><button class="opt" type="button" data-v="n" aria-pressed="true">No</button><button class="opt" type="button" data-v="y" aria-pressed="false">Yes, during the point</button><button class="opt" type="button" data-v="a" aria-pressed="false">Yes, after the point had ended</button></div></div>
</div>
<aside class="result" id="ro-out" aria-live="polite"><div class="wr-svg"><svg viewBox="0 0 400 150" class="wr-court" role="img" aria-label="Side view of the net showing where you hit the ball. Not to scale."><rect width="400" height="150" rx="14" fill="#0e2468"/><rect x="20" y="130" width="360" height="5" fill="#1e46c8"/><rect x="198" y="88" width="4" height="42" fill="#e4eef6" opacity=".6"/><path d="M195 86h10" stroke="#fff" stroke-width="4"/><path d="M200 84V22" stroke="#9fb0e0" stroke-width="1.5" stroke-dasharray="4 4"/><g font-family="Onest, sans-serif" font-size="11" fill="#9fb0e0" text-anchor="middle"><text x="70" y="146">Your side</text><text x="330" y="146">Their side</text></g><path id="ro-arm" d="M95 88L170 62" stroke="#e8f84a" stroke-width="3"/><circle cx="90" cy="70" r="6" fill="#e8f84a"/><path d="M90 77v26M90 103l-8 27M90 103l8 27" stroke="#e8f84a" stroke-width="3" fill="none"/><circle id="ro-ball" cx="170" cy="62" r="7" fill="#e8f84a" stroke="#fff" stroke-width="2"/></svg></div><div id="ro-txt"><h2>Legal shot</h2><p>You hit the ball on your own side, so your swing may carry on over the net.</p></div></aside>
</div></div></section>
<section style="padding-top:0" id="over-the-net"><div class="wrap"><div class="sh"><h2>Can your racket go over the net in padel?</h2><p class="muted">Last checked 23 Dec 2026 against the FIP Rules of Padel in force from 1 January 2026.</p></div>
<div class="card" style="padding:14px;overflow-x:auto"><svg viewBox="0 0 900 230" role="img" aria-label="Three side views of the net. Left: ball hit on your side, racket follows through over the net: allowed. Middle: ball hit while it is still over their court: point lost. Right: ball bounced on their side and spun back, they reach over to play it without touching the net: allowed." style="width:100%;min-width:640px;height:auto;display:block">
<rect width="900" height="230" rx="16" fill="#0e2468"/>
<g font-family="Onest, sans-serif" font-size="13" fill="#e4eef6">
<g transform="translate(0,0)"><rect x="20" y="186" width="260" height="5" fill="#1e46c8"/><rect x="148" y="132" width="5" height="54" fill="#e4eef6" opacity=".6"/><path d="M146 130h9" stroke="#fff" stroke-width="4"/>
<circle cx="120" cy="120" r="7" fill="#e8f84a"/><path d="M100 150q40 -50 80 -40" fill="none" stroke="#e8f84a" stroke-width="3" stroke-dasharray="6 5"/><path d="M180 110l-10 -2 4 9z" fill="#e8f84a"/>
<text x="150" y="40" text-anchor="middle" font-weight="700" fill="#7be0a0">Allowed</text><text x="150" y="60" text-anchor="middle">Hit on your side,</text><text x="150" y="78" text-anchor="middle">swing carries over</text><text x="85" y="210" text-anchor="middle" font-size="11" fill="#9fb0e0">your side</text><text x="215" y="210" text-anchor="middle" font-size="11" fill="#9fb0e0">their side</text></g>
<g transform="translate(300,0)"><rect x="20" y="186" width="260" height="5" fill="#1e46c8"/><rect x="148" y="132" width="5" height="54" fill="#e4eef6" opacity=".6"/><path d="M146 130h9" stroke="#fff" stroke-width="4"/>
<circle cx="185" cy="118" r="7" fill="#e8f84a"/><path d="M110 150q40 -40 70 -32" fill="none" stroke="#ff8a7a" stroke-width="3" stroke-dasharray="6 5"/>
<text x="150" y="40" text-anchor="middle" font-weight="700" fill="#ff8a7a">Point lost</text><text x="150" y="60" text-anchor="middle">Ball hit while still</text><text x="150" y="78" text-anchor="middle">over their court</text><text x="85" y="210" text-anchor="middle" font-size="11" fill="#9fb0e0">your side</text><text x="215" y="210" text-anchor="middle" font-size="11" fill="#9fb0e0">their side</text></g>
<g transform="translate(600,0)"><rect x="20" y="186" width="260" height="5" fill="#1e46c8"/><rect x="148" y="132" width="5" height="54" fill="#e4eef6" opacity=".6"/><path d="M146 130h9" stroke="#fff" stroke-width="4"/>
<path d="M50 110q90 -50 130 74q-20 -40 -62 -44" fill="none" stroke="#9fb0e0" stroke-width="2" stroke-dasharray="4 4"/><circle cx="118" cy="140" r="7" fill="#e8f84a"/><path d="M215 150q-40 -40 -88 -12" fill="none" stroke="#e8f84a" stroke-width="3" stroke-dasharray="6 5"/>
<text x="150" y="40" text-anchor="middle" font-weight="700" fill="#7be0a0">Allowed</text><text x="150" y="60" text-anchor="middle">Ball spun back over:</text><text x="150" y="78" text-anchor="middle">reach over, no touching</text><text x="85" y="210" text-anchor="middle" font-size="11" fill="#9fb0e0">hitter's side</text><text x="215" y="210" text-anchor="middle" font-size="11" fill="#9fb0e0">your side</text></g>
</g></svg></div>
<div class="grid" style="margin-top:16px">
<div class="card"><span class="pill b">Yes</span><h3 style="margin-top:10px">After you hit it on your side</h3><p>Where you hit the ball is what counts. If the ball is on your side when it meets your racket, your follow-through may carry over the net. No FIP rule bans a racket crossing the net; the rules only ban touching it (13.1(a)).</p></div>
<div class="card"><span class="pill a">No</span><h3 style="margin-top:10px">To reach the ball early</h3><p>If you hit the ball before it has come over the net, you lose the point (13.1(f)). This is the usual mistake on fast volleys close to the net.</p></div>
<div class="card"><span class="pill b">Yes</span><h3 style="margin-top:10px">When the ball comes back</h3><p>If their ball bounces on your side and spins or blows back over the net, the FIP rules count your hit as a good return, as long as you touch nothing (14.1(g)). Reaching over is how you get to it, and you must hit it before it bounces again.</p></div>
<div class="card"><span class="pill a">Never</span><h3 style="margin-top:10px">Touching anything</h3><p>Net, posts, the net cable or their court, with your racket, body or clothes, while the ball is in play: point lost (13.1(a)). Jumping over the net in a rally also loses the point (13.1(n)).</p></div>
</div></div></section>
<section style="padding-top:0" id="at-a-glance"><div class="wrap"><div class="sh"><h2>What are the net rules in padel? All calls in one table</h2><p class="muted">Every net situation in one table, with the FIP 2026 rule it comes from.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Situation</th><th scope="col">Allowed?</th><th scope="col">Call</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>Racket follows through over the net after you hit the ball on your side</td><td>Yes</td><td>Play on, if nothing is touched</td><td>13.1(a), 13.1(f)</td></tr>
<tr><td>Hitting the ball before it has come over the net</td><td>No</td><td>Point lost</td><td>13.1(f)</td></tr>
<tr><td>Racket, body or clothes touch the net, a post or the net cable during the rally</td><td>No</td><td>Point lost</td><td>13.1(a)</td></tr>
<tr><td>Foot or racket touches the other team's court</td><td>No</td><td>Point lost</td><td>13.1(a)</td></tr>
<tr><td>Jumping over the net during the rally</td><td>No</td><td>Point lost</td><td>13.1(n)</td></tr>
<tr><td>Touching the net after the point has ended</td><td>Yes</td><td>No effect on the point</td><td>13.1(a) ("while the ball is in play")</td></tr>
<tr><td>Ball bounces on their side, spins back over, they reach over and hit it</td><td>Yes</td><td>Good return, if they touch nothing</td><td>14.1(g)</td></tr>
<tr><td>Rally shot clips the net or a post, then bounces in their court</td><td>Yes</td><td>Play on</td><td>14.1(e)</td></tr>
<tr><td>Rally shot clips the net, then hits their glass or fence before bouncing</td><td>No</td><td>Point lost by the hitter</td><td>13.1(h)</td></tr>
<tr><td>Serve clips the net or a post, then lands in the correct box</td><td>Yes</td><td>"Net": serve that serve again</td><td>9.1(a), 9.2</td></tr>
<tr><td>Same serve, but it then hits the metal fence before the second bounce</td><td>No</td><td>Fault</td><td>7.1(e), 9.1(a)</td></tr>
<tr><td>Holding the upright post in the side door above 0.92 m, where play outside the court is authorised</td><td>Yes</td><td>Neutral zone: play on</td><td>13.1(b)</td></tr>
<tr><td>Ball hits a player at the net before it bounces</td><td>No</td><td>That player's team loses the point</td><td>13.1(k)</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0" id="net-height"><div class="wrap"><div class="sh"><h2>How high is a padel net?</h2></div>
<div class="grid">
<div class="card"><div class="tbl"><table><thead><tr><th>Net part</th><th>FIP size</th></tr></thead><tbody>
<tr><td>Height in the middle</td><td>0.88 m (about 2 ft 11 in)</td></tr>
<tr><td>Height at the ends</td><td>0.92 m (about 3 ft), tolerance 0.5 cm</td></tr>
<tr><td>Length</td><td>10 m, the full width of the court</td></tr>
<tr><td>Net posts</td><td>1.05 m high at most</td></tr>
<tr><td>White band on top</td><td>5.0 to 6.3 cm deep</td></tr>
<tr><td>Net cable</td><td>Metal, 1 cm across at most</td></tr>
</tbody></table><p class="muted" style="margin-top:8px">Tennis: 0.914 m in the middle; pickleball: 0.864 m; badminton: 1.524 m. Compare all of them on <a href="{href("court-sizes-compared.html")}#measures">court sizes compared</a>.</p></div></div>
<div class="card"><h3>Why it matters for the rules</h3><p>The net is low and only 10 m long, so the net posts sit right at the side walls. The FIP rules treat the posts like the net: touching them loses the point, and a ball that clips a post and lands in their court is good. The mesh must be fine enough that the ball cannot pass through it.</p><p>Full court sizes, with the net drawn to scale: <a href="{href("court-dimensions.html")}">padel court dimensions</a>.</p></div>
</div></div></section>
<section style="padding-top:0" id="net-serve"><div class="wrap"><div class="sh"><h2>What happens if the serve hits the net in padel?</h2><p class="muted">It depends on what the ball does next. The FIP rules call a replayed one a "net" serve.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt" style="min-width:0"><thead><tr><th scope="col">After touching the net or a post, the serve...</th><th scope="col">FIP rule</th><th scope="col">Call</th></tr></thead><tbody>
<tr><td>Lands in the correct box and bounces again, or hits the glass</td><td>9.1(a)</td><td>Serve again</td></tr>
<tr><td>Lands in the correct box, then hits the metal fence before the second bounce</td><td>7.1(e), 9.1(a)</td><td>Fault</td></tr>
<tr><td>Hits a receiver, or something they wear or carry, before bouncing</td><td>9.1(b)</td><td>Serve again</td></tr>
<tr><td>Lands outside the correct box, or stays on your side</td><td>7.1(c)</td><td>Fault</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">If it was your first serve, you still have two. If it was your second serve, you only play the second one again (9.2). The rules set no limit on net serves in a row. Other serve faults: <a href="{href("serve-rules.html")}">padel serve checker</a>.</p></div></section>
<section style="padding-top:0" id="vs-tennis"><div class="wrap"><div class="sh"><h2>Padel net rules vs tennis and pickleball</h2><p class="muted">Padel and tennis are almost the same at the net. Pickleball is the odd one out on the serve and the posts.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt" style="min-width:640px"><thead><tr><th scope="col">Situation</th><th scope="col">Padel (FIP)</th><th scope="col">Tennis</th><th scope="col">Pickleball (USA Pickleball)</th></tr></thead><tbody>
<tr><td>Swing goes over the net after you hit the ball</td><td>Allowed</td><td>Allowed (25e)</td><td>Allowed (13.I.1)</td></tr>
<tr><td>Hitting the ball before it crosses</td><td>Point lost (13.1f)</td><td>Point lost (24h)</td><td>Fault (13.F)</td></tr>
<tr><td>Touching the net during the rally</td><td>Point lost (13.1a)</td><td>Point lost (24g)</td><td>Fault (13.G)</td></tr>
<tr><td>Reaching over for a ball that bounced and spun back</td><td>Allowed (14.1g)</td><td>Allowed (25b)</td><td>Allowed, once the ball has crossed back (13.I.2)</td></tr>
<tr><td>Rally ball clips the net and lands in</td><td>Play on (14.1e)</td><td>Play on (25a)</td><td>Play on (13.A)</td></tr>
<tr><td>Rally ball hits the net post and lands in</td><td>Play on (14.1e)</td><td>Play on (25a)</td><td>Fault (10.C.4)</td></tr>
<tr><td>Serve clips the net and lands in the box</td><td>Serve again, unless it then hits the fence (9.1)</td><td>Serve again (22a)</td><td>Play on (7.E)</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">From the FIP Rules of Padel 2026, the Rules of Tennis as published by Tennis Canada for 2026, and the 2026 USA Pickleball rulebook. More differences: <a href="{href("padel-vs-tennis-vs-pickleball.html")}">padel vs tennis vs pickleball</a>.</p></div></section>
<section style="padding-top:0" id="after-smash"><div class="wrap"><div class="sh"><h2>Can you touch the net after a smash?</h2></div><div class="grid">
<div class="card"><span class="pill a">Too early</span><h3 style="margin-top:10px">Ball still in play: no</h3><p>A smash that looks like a winner is still a live ball until it bounces twice or the point ends another way. Run into the net before that and you lose the point, even if nobody could reach the ball.</p></div>
<div class="card"><span class="pill b">Fine</span><h3 style="margin-top:10px">Point over: yes</h3><p>Rule 13.1(a) only covers touches "while the ball is in play". After the second bounce, a touch changes nothing.</p></div>
<div class="card"><span class="pill i">No umpire?</span><h3 style="margin-top:10px">If you can't agree</h3><p>Some coaches teach that you may touch the net once a smash has bounced and come back to your side. We can't find that in the FIP text. If nobody is sure who touched what and when, replaying the point is a fair way to settle a friendly game.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Other calls that happen near the net</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">What happened</th><th scope="col">The call</th></tr></thead><tbody>
<tr><td>You hit the ball twice</td><td>You lose the point (13.1(i))</td></tr>
<tr><td>You and your partner both hit the ball, at the same time or one after the other</td><td>You lose the point (13.1(o))</td></tr>
<tr><td>The ball bounces twice on your side</td><td>You lose the point (13.1(c))</td></tr>
<tr><td>You throw your racket at the ball</td><td>You lose the point (13.1(m))</td></tr>
<tr><td>You drop your racket or break the safety cord</td><td>You lose the point (13.1(r))</td></tr>
<tr><td>Your own shot touches you, your partner or your clothes</td><td>You lose the point (13.1(j))</td></tr>
<tr><td>Their shot touches your racket and goes over</td><td>Good return: play on (14.1(a))</td></tr>
<tr><td>Your shot hits an opponent before bouncing</td><td>You win the point (13.1(k))</td></tr>
<tr><td>Their volley at the net hits you before bouncing</td><td>You lose the point (13.1(k))</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">These calls follow the International Padel Federation (FIP) rules in force from January 2026. Rule numbers are from the FIP Rules of Padel. Local leagues can add their own rules.</p></div></section>
<section style="padding-top:0" id="odd-net"><div class="wrap"><div class="sh"><h2>What if the ball goes through or under the net?</h2><p class="muted">Rare calls that start arguments. Where the FIP rules say nothing, we tell you so and give a fair way to settle it.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt" style="min-width:0"><thead><tr><th scope="col">What happened</th><th scope="col">What the FIP rules say</th><th scope="col">Fair call</th></tr></thead><tbody>
<tr><td>The ball goes through a hole in the net</td><td>The mesh must stop the ball (net rule 7). No rule for a ball that still gets through.</td><td>Replay the point, then fix or report the net</td></tr>
<tr><td>The ball goes under a loose net</td><td>The net must fill the space down to the ground and be fully extended (net rule 6). No rule for a ball under it.</td><td>Replay the point and tighten the net</td></tr>
<tr><td>The ball gets stuck in the net</td><td>Not covered for the net. A ball stuck in the net has not reached their court, and only a ball that lands in their court is a good return (14.1(e)).</td><td>Point to the other team</td></tr>
<tr><td>Another ball rolls onto your court</td><td>Let (10.1(b)), but call it at once or you lose the right to it (10.1(e))</td><td>Stop and replay</td></tr>
<tr><td>Your shot hits a ball lying on their side</td><td>Your shot still counts (14.1(f)); replay only if that ball moves in a way that gets in the way (10.1(d))</td><td>Usually play on</td></tr>
<tr><td>The ball splits during the point</td><td>Let (10.1(a))</td><td>Replay with a new ball</td></tr>
<tr><td>The net is too low or too tight</td><td>0.88 m in the middle, 0.92 m at the ends; the net should not be tense (net rules 1 and 6)</td><td>Fix it between games, not mid-point</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:14px">
<div class="card"><h3>Who calls a net touch?</h3><p>The FIP rules give the calls to the umpire and say nothing about friendly games. The fair habit in social padel is simple: the player who touched the net says so straight away. If nobody saw it clearly, replay the point.</p></div>
<div class="card"><h3>Stop and call lets early</h3><p>A let for a ball rolling onto court only counts if you stop at once (10.1(e)). Playing on and asking for a let after you lose the rally is too late.</p></div>
<div class="card"><h3>Check the net before you play</h3><p>A padel racket is at most 45.5 cm long, so two rackets end to end (about 91 cm) come close to the 0.88 m net height in the middle. Step by step: <a href="{href("court-dimensions.html")}#no-tape">check a court without a tape measure</a>.</p></div>
</div>
<p class="muted" style="margin-top:14px">"Fair call" is our own suggestion where the FIP text has no rule. In a tournament, the umpire or referee decides.</p></div></section>
<section style="padding-top:0" id="dansk" lang="da"><div class="wrap"><div class="sh"><h2>Padel regler: må battet komme over nettet? (Dansk)</h2><p class="muted" lang="en">A short summary in Danish for our readers in Denmark.</p></div>
<div class="grid">
<div class="card"><h3>Ja, efter du har ramt bolden</h3><p>Rammer du bolden på din egen side af nettet, må battet gerne fortsætte over nettet i slaget. Battet, kroppen og tøjet må bare ikke røre nettet, stolperne eller modstandernes bane (FIP regel 13.1 a).</p></div>
<div class="card"><h3>Nej, før bolden er kommet over</h3><p>Du må ikke ramme bolden, før den er kommet over nettet til din side. Gør du det, taber dit hold bolden (FIP regel 13.1 f).</p></div>
<div class="card"><h3>Bolden spinner tilbage</h3><p>Hopper bolden på din side og spinner tilbage over nettet, må du godt ramme den, også ved at række over nettet, så længe du ikke rører nettet (FIP regel 14.1 g).</p></div>
<div class="card"><h3>Serven rammer nettet</h3><p>Rammer serven nettet og lander i det rigtige servefelt, skal den tages om. Rammer bolden derefter hegnet, før den hopper anden gang, er det en servefejl (FIP regel 7.1 e og 9.1 a).</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How to stay safe at the net</h2></div><div class="grid">
<div class="card"><h3>Stand a step back</h3><p>About a racket length or two from the net gives you time to react and keeps your racket clear of the net on fast volleys.</p></div>
<div class="card"><h3>Racket up, in front</h3><p>Keep the racket head up and in front of your body. Balls aimed at you are easier to block, and you are less likely to be hit.</p></div>
<div class="card"><h3>Stop before the net</h3><p>On a short ball, slow down early. Most net touches happen when a player runs in and can't stop.</p></div>
</div>
<p class="muted" style="margin-top:14px">See where to stand in every situation on our <a href="{href("positioning.html")}">positioning court</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Walls and fences</h3><p>Was that ball in? Check it with the <a href="{href("wall-rules.html")}">wall and fence checker</a>.</p></div>
<div class="card"><h3>The serve</h3><p>Fault, let or good serve? Use the <a href="{href("serve-rules.html")}">serve checker</a>.</p></div>
<div class="card"><h3>All the rules</h3><p>Tap any part of the <a href="{href("rules.html")}">interactive rules court</a>.</p></div>
</div></div></section>'''
net_faq = [
    ("Can you touch the net in padel?", "No. If you, your clothes or your racket touch the net, the posts or the net cable while the ball is in play, your team loses the point."),
    ("Can your racket go over the net in padel?", "Yes, if you hit the ball on your side and the racket carries over as you finish your swing, and you don't touch the net. Hitting the ball before it crosses to your side loses the point."),
    ("What happens if the ball spins back over the net in padel?", "If it bounces on one side and then comes back over the net, the team on that side may still hit it, even by reaching over the net, as long as they don't touch the net or the other court."),
    ("Is a net cord a let in padel?", "Only on the serve, when the ball touches the net and lands in the correct service box without then hitting the metal fence. In a rally, a ball that clips the net and lands in the other court is in play."),
    ("Can you volley the ball before it crosses the net in padel?", "No. You must wait until the ball is on your side of the net. Hitting it over the other court loses the point."),
    ("Is it a fault to touch the net after the point is over?", "The FIP net rule applies while the ball is in play, so a touch after the point has ended does not change the result. Make sure the point is really over first."),
    ("What if the ball hits you at the net before bouncing?", "Your team loses the point, even if you think the ball was going out."),
    ("How high is a padel net?", "0.88 m in the middle and 0.92 m at the ends, by FIP rules. The net is 10 m long and the posts are at most 1.05 m high."),
    ("Can you jump over the net in padel?", "Not while the point is being played. FIP rule 13.1(n) says a player who jumps over the net during the point loses it."),
    ("What if the ball hits the net and then the wall in padel?", "In a rally, a ball that clips the net is only good if it then bounces on the other team's ground. If it clips the net and goes straight into their glass or fence, the hitter loses the point (FIP rule 13.1(h))."),
    ("What happens if the serve hits the net and then the fence in padel?", "It is a fault. A net serve is only replayed if it lands in the correct box and does not touch the metal fence before the second bounce (FIP rules 7.1(e) and 9.1(a)). If it hits the glass, it is replayed."),
    ("Can you touch the net after a smash in padel?", "Only once the point is over, for example after the ball has bounced twice. If you touch the net while the ball is still in play, you lose the point, even if your smash was a clear winner."),
    ("Are padel net rules the same as tennis?", "Almost. In both sports you may follow through over the net, you may not touch it, and you may reach over for a ball that bounced on your side and spun back. The main difference is the serve: in padel, a net serve that lands in and then hits the metal fence is a fault."),
    ("What happens if the ball goes through the net in padel?", "The FIP rules say the net mesh must be fine enough to stop the ball, and they have no rule for a ball that gets through a hole or under a loose net. The fair call is to replay the point and fix the net first."),
    ("What if another ball rolls onto the court during a padel point?", "It is a let and the point is replayed (FIP rule 10.1(b)). You must stop and call it straight away; if you play on, you lose the right to the let (10.1(e))."),
    ("Who calls a net touch in padel without an umpire?", "The FIP rules do not say. In friendly games the fair habit is that the player who touched the net calls it at once. If nobody is sure, replay the point."),
    ("Hvad sker der, hvis serven rammer nettet i padel?", "Lander bolden i det rigtige servefelt, skal serven tages om. Rammer den hegnet før andet hop, eller lander den uden for feltet, er det en servefejl."),
    ("Må battet komme over nettet i padel?", "Ja, hvis du har ramt bolden på din egen side og ikke rører nettet, stolperne eller modstandernes bane. Du må ikke ramme bolden, før den er kommet over nettet til din side."),
]
page("net-rules.html", "Padel Net Rules: Can Your Racket Go Over the Net? (FIP 2026)",
     "Can your racket go over the net in padel? Yes, after you hit the ball on your side, if you touch nothing. Every net call with FIP rule numbers, plus a checker.",
     net + f'<script>window.NT={json.dumps(NET)};</script>', net_faq, "Net rules")

# ---------------- RACKET CARE ----------------
# Advice from Babolat help centre, Zona de Padel, PadelProShop and Padelshop care guides (see CONTENT-LOG). Checker verdicts are our own wording.
RC_ITEMS = [
    ("crack", 3, "I can see a crack in the frame"),
    ("crack", 3, "There is a crack, dent or hole in the hitting face"),
    ("in", 2, "Something rattles inside when I shake it"),
    ("in", 2, "It feels dead or soft in spots, or has less power than before"),
    ("in", 1, "Hits feel buzzy, with odd vibrations"),
    ("heat", 1, "It was left in a hot car or in the sun for hours"),
    ("tape", 0, "The protector tape on the top edge is worn through or peeling"),
    ("grip", 0, "The overgrip is slippery, shiny or torn"),
    ("cord", 0, "The wrist cord is frayed or the stopper is loose"),
]
rcare = f'''<header class="hero"><div class="wrap"><h1>Padel racket care: make your racket last</h1>
<p class="lead">Heat, cold, damp and knocks on the glass are what wear a padel racket out. Run the two-minute health check, then follow the simple care routine below.</p>
{quick("Keep your racket in a cover, in a dry place indoors, away from the sun and out of the car. Wipe off sand and sweat after every game and dry it before you put it away. Put protector tape on the top of the frame, change the overgrip when it gets slippery, and check for cracks every few weeks.")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="rc">
<div><div class="q"><h3>Racket health check: tick anything that is true</h3>
<ul class="check" id="rc-list">{"".join(f'<li><label><input type="checkbox" data-c="{c}" data-w="{w}"><span>{t}</span></label></li>' for c, w, t in RC_ITEMS)}</ul></div>
<button class="btn sm" type="button" id="rc-reset">Start again</button></div>
<aside class="result" id="rc-out" aria-live="polite"><h2>Your racket check</h2><p>Tick what you notice and the verdict and fixes appear here.</p></aside>
</div></div></section>
{AD.format("care-mid")}
<section><div class="wrap"><div class="sh"><h2>How do you look after a padel racket?</h2></div><div class="grid">
<div class="card"><span class="pill b">After every game</span><h3 style="margin-top:10px">Wipe and dry</h3><p>Wipe sand and dust off the faces and frame with a dry, soft cloth. If it is damp from sweat or rain, let it dry before it goes into its cover.</p></div>
<div class="card"><span class="pill b">After every game</span><h3 style="margin-top:10px">Cover it</h3><p>Put it straight into its cover or the racket pocket of your bag, away from keys and bottles.</p></div>
<div class="card"><span class="pill i">For stains</span><h3 style="margin-top:10px">A little soap</h3><p>Use a cloth that is only slightly damp, with a drop of mild soap. Dry it straight away. Never soak the racket or use strong cleaning products.</p></div>
<div class="card"><span class="pill i">Every few weeks</span><h3 style="margin-top:10px">Check for damage</h3><p>Look along the frame and both faces for cracks and chips, especially at the top edge, which hits the glass and the floor most.</p></div>
<div class="card"><span class="pill i">When worn</span><h3 style="margin-top:10px">New overgrip</h3><p>Change it when it feels slippery. Players who play a lot and sweat a lot may change it every few matches; others go a month or two.</p></div>
<div class="card"><span class="pill i">When worn</span><h3 style="margin-top:10px">New protector tape</h3><p>Replace the tape when it peels or wears through. Old tape can trap sand and grit under it.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Does heat or cold damage a padel racket?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Condition</th><th scope="col">What it does</th><th scope="col">What to do</th></tr></thead><tbody>
<tr><td>Heat (hot car, sun, near a heater)</td><td>The foam core softens and can lose its shape, so the racket can feel different or lose power for good</td><td>Never leave it in the car or in the sun. Take it inside with you.</td></tr>
<tr><td>Cold (garage, car boot in winter)</td><td>The foam core gets stiffer and harder, and cracks are more likely</td><td>Store it indoors. Let a cold racket warm up to room temperature before you play.</td></tr>
<tr><td>Damp and sweat</td><td>Water can get into small cracks and the core, adding weight and changing the feel</td><td>Dry it after play and before you cover it. Don't store it in a damp place.</td></tr>
<tr><td>Big temperature changes</td><td>Repeated hot and cold stresses the materials</td><td>Keep it somewhere with a steady temperature. A bag with a thermal pocket helps.</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Most padel rackets have a core of EVA foam or softer foam inside a carbon or fibreglass shell, which is why temperature matters more than with a tennis racket. Rackets are not all the same: follow your brand's care notes if they say something different.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you put on protector tape?</h2></div><div class="grid">
<div class="card"><h3>1. Clean and dry</h3><p>Remove the old tape, then wipe the top of the frame so it is clean and fully dry.</p></div>
<div class="card"><h3>2. Start in the middle</h3><p>Line the centre of the tape up with the very top of the frame and press it down there first.</p></div>
<div class="card"><h3>3. Work outwards</h3><p>Smooth the tape down one side, then the other, pulling it slightly tight so there are no bubbles or creases.</p></div>
<div class="card"><h3>4. Mind the balance</h3><p>Tape adds a little weight to the head, so the racket feels a bit more head-heavy. See how much it matters with the <a href="{href("racket-balance.html")}">balance decoder</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Does protector tape add weight? Is it worth it?</h2></div>
<div class="tbl"><table><thead><tr><th>Question</th><th>Short answer</th></tr></thead><tbody>
<tr><td>How much weight?</td><td>Usually a few grams up to about 10 g. Decathlon lists its strong frame tape at 10 g; Padel Browser lists one thin protector at 6 g.</td></tr>
<tr><td>Does it change the balance?</td><td>A little. Padel Browser works out that 6 g at the top of a 365 g racket moves the balance about 2 mm towards the head. Balance groups (low, medium, high) are about 1 cm apart, so most players barely feel it.</td></tr>
<tr><td>Which type?</td><td>Thin clear tape keeps the feel closest to new. Thicker "strong" tape and moulded bumpers protect more and weigh more.</td></tr>
<tr><td>How long does it last?</td><td>Padel Browser suggests every 2 to 3 months if you play regularly, or sooner once the frame shows through.</td></tr>
<tr><td>How do I remove it?</td><td>Warm it a little (Decathlon suggests this), then peel slowly from one end.</td></tr>
</tbody></table></div>
<p style="margin-top:12px">Our view: worth it for most players, especially beginners who scrape the floor and glass. If you are fussy about balance, put the tape on the day the racket arrives so you get used to the feel from the start.</p>
<p class="muted" style="margin-top:8px">Sources, checked 28 Nov 2026: Decathlon (Kuikma) "Padel racket frame protector tape strong" product page (10 g, TPU, warm to remove); Padel Browser "Best padel racket protectors 2026" (8 Sep 2026: 6 g example, about 2 mm balance shift, replace every 2 to 3 months).</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Habits that break rackets</h2></div><div class="grid">
<div class="card"><h3>Hitting the floor or walls</h3><p>Banging the racket on the ground or the glass in frustration is the quickest way to crack the frame.</p></div>
<div class="card"><h3>Scooping up balls</h3><p>Picking balls up by scraping the face along the turf wears the face and the edge. Use your hand or foot.</p></div>
<div class="card"><h3>Clashing with your partner</h3><p>Racket clashes in the middle crack frames. Call "mine" or "yours" early (in Spanish: mía and tuya).</p></div>
<div class="card"><h3>Leaving it in the car</h3><p>A car in the sun gets very hot, and in winter very cold. Both are bad for the foam inside.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How long does a padel racket last?</h2></div>
<div class="card"><p>There is no fixed number. It depends on how often and how hard you play, and how you store it. Instead of counting months, watch for the signs: a crack that grows, a rattle inside, dead or soft spots, or less power than when it was new. If you see them, ask the shop or the brand to look at it, and check whether it is still under warranty. Good care, protector tape and a cover all help a racket last longer. Estimate how many months yours has left with the <a href="{href("how-long-does-a-padel-racket-last.html")}">racket lifespan checker</a>.</p></div>
<p class="muted" style="margin-top:14px">Ready for a new one? Find the right shape and weight with the <a href="{href("racket-finder.html")}">racket finder</a>. Just slipping in your hand? It may only need a fresh overgrip: see <a href="{href("padel-overgrip.html")}">how often to change an overgrip</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Grip and overgrip</h3><p>How to wrap an overgrip and make a thin handle thicker, in the <a href="{href("racket-finder.html")}#grip">racket finder guide</a>.</p></div>
<div class="card"><h3>Your balls</h3><p>Flat balls are hard on your arm too. Run the <a href="{href("padel-balls.html")}">dead ball checker</a>.</p></div>
<div class="card"><h3>Your shoes</h3><p>Worn soles mean slips. Check the <a href="{href("padel-shoes.html")}">padel shoes guide</a>.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Kit to keep your racket in shape</h3><p>A thermal racket bag and fresh overgrips are the cheapest ways to protect your racket. If yours is done, browse rackets by shape.</p><ul class="aff-links"><li><a href="{go("padel-bags")}" {AFF_ATTR}>Padel bags</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-rackets")}" {AFF_ATTR}>All rackets</a></li></ul>{AFF_NOTE}</div></div></section>'''
rcare_faq = [
    ("How do you look after a padel racket?", "Wipe off sand and sweat after each game, dry it before you cover it, keep it in a cover in a dry place indoors, keep it out of the sun and the car, use protector tape on the frame and change the overgrip when it is slippery."),
    ("Can I leave my padel racket in the car?", "It's best not to. A car gets very hot in the sun and very cold in winter. Heat softens the foam core and cold makes it stiffer and easier to crack."),
    ("Does cold weather affect a padel racket?", "Yes. The foam core gets harder in the cold, so the racket feels stiffer and cracks are more likely. Let it warm up to room temperature before you play."),
    ("Is protector tape worth it on a padel racket?", "Yes for most players. It protects the top of the frame from knocks on the glass and the floor, which is where cracks often start. It adds a little weight to the head."),
    ("How much weight does protector tape add to a padel racket?", "Usually a few grams up to about 10 g. That moves the balance only a couple of millimetres towards the head, which most players barely feel."),
    ("How often should you replace padel protector tape?", "About every 2 to 3 months if you play regularly, or as soon as it is worn through or peeling."),
    ("How do you clean a padel racket?", "Use a dry, soft cloth after each game. For marks, use a cloth that is only slightly damp with a little mild soap, then dry it straight away. Never soak it or use strong cleaners."),
    ("How often should you change your padel overgrip?", "When it gets slippery, shiny or torn. That can be every few matches if you play a lot and sweat a lot, or every month or two if you play less."),
    ("How do I know if my padel racket is broken?", "Look for cracks in the frame or face, listen for a rattle inside, and notice dead spots, odd vibrations or a loss of power. If you find these, ask the shop or brand to check it."),
]
page("racket-care.html", "Padel Racket Care: Heat, Cold, Protector Tape, Health Check",
     "How to look after a padel racket: a 2-minute racket health check, cleaning, storage, heat and cold, protector tape, overgrips and the habits that crack frames.",
     rcare, rcare_faq, "Racket care")

# ---------------- PADEL DRILLS SESSION PLANNER ----------------
# Drills from LTA Padel "Padel training tips" and "Skills for beginners", and Padel Browser "Best padel drills, solo and partner" (Jun 2026). Own wording.
# who: player counts the drill works for. f: focus tags. g: what to count (empty = nothing to count).
DRILLS = [
    ("glass", "Back-glass rally on your own", [1], ["cons", "wall"], "Stand about two metres from the back glass. Hit the ball softly into the glass, let it come back and bounce once, then hit it again. Mix forehands and backhands.", "Best streak without a miss. Start by aiming for 20, then 50."),
    ("chase", "Corner rebound chase", [1], ["wall", "feet"], "From a back corner, hit the ball at an angle into the glass so it comes back across the court. Move to it, play it, and send it back to the same corner. Work for 90 seconds, then rest for 30.", "Balls played in 90 seconds."),
    ("taps", "Racket tap-ups", [1], ["cons"], "Tap the ball straight up off the racket, keeping it at about head height. To make it harder, turn the racket over and use the other face on every tap. You can do this at home.", "Best streak of taps."),
    ("wallv", "Volleys against a wall", [1], ["net"], "Find a solid wall outside the court. Stand two or three metres away and volley the ball against it without letting it bounce. Keep the racket up in front of you and use short punches, not big swings.", "Best streak of volleys."),
    ("serve", "Serve targets", [1, 2, 4], ["serve"], "Put four targets in the service box, such as cones, bottles or spare balls: two near the centre line and two near the side glass. Serve ten balls at each one, then serve from the other side. With a partner, they return each serve and you swap after 20.", "Serves that hit or land close to the target, out of 40."),
    ("feet", "Footwork and split step", [1, 2, 4], ["feet"], "No ball needed. Do short side steps along the baseline, quick in-and-out steps on a chalk grid or agility ladder, and a small hop (the split step) each time you imagine the opponent hitting. Stay on your toes.", ""),
    ("ladder", "Ladder rallies", [2, 4], ["cons"], "Rally on half the court. First keep the ball going for 2 shots, then 3, then 4, and so on. A miss sends you both back to 2. To make it harder, one player stays at the net and the other plays from the back.", "Highest rung you reach together."),
    ("feeds", "Back-glass feeds", [2, 4], ["wall"], "Stand on the same side of the net. The feeder throws the ball onto the floor just in front of the back glass. The player lets it come off the glass and plays it softly back into the feeder's hands. Swap after ten. Harder: feed into the corner so the ball hits two walls.", "Clean returns out of ten."),
    ("cross", "Cross-court rally", [2, 4], ["cons"], "Both players hit only diagonal, cross-court shots from the back of the court, at a steady pace. Count the rally as a team.", "Best team rally. Aim for 30, then 50."),
    ("volley", "Volley to volley", [2, 4], ["net"], "Both players stand at the net, two or three metres apart, and keep soft volleys going between you. No winners, just control.", "Best team streak of volleys."),
    ("netback", "One up, one back", [2, 4], ["net", "wall"], "One player at the net volleys calmly to a player at the back, who lets some balls come off the back glass before returning them. Swap roles halfway through.", "Longest rally."),
    ("lob", "Lob and overhead rotation", [2, 4], ["over"], "One player lobs from the back. The other moves back and plays a controlled bandeja, then a víbora or smash when the bandeja is reliable. After each overhead, step back in towards the net. Swap roles after 15 lobs.", "Overheads that land in, out of 15."),
    ("cards", "Yellow card, red card", [2, 4], ["cons", "game"], "Play normal games, one against one on half a court or two against two on the full court. Your first mistake in a game is a yellow card. A second mistake in the same game is a red card, and you lose that game.", "Games won."),
]
DR_FOCUS = [("mix", "A bit of everything"), ("cons", "Keeping the ball in play"), ("wall", "Playing off the glass"), ("net", "Volleys at the net"), ("over", "Lobs and overheads"), ("serve", "Serve and return")]
DR_JSON = json.dumps([{"id": a, "n": b, "who": c, "f": d, "d": x, "g": y} for a, b, c, d, x, y in DRILLS], ensure_ascii=False)
_WHO = {1: "On your own", 2: "With a partner", 4: "Four players"}
def _dcard(dr):
    i, n, who, f, d, g = dr
    pills = "".join(f'<span class="pill{" b" if w == 1 else " i"}">{_WHO[w]}</span>' for w in who)
    best = f'<label class="dr-pb">Your best <input type="number" min="0" max="9999" inputmode="numeric" data-pb="{i}" aria-label="Your best for {e(n)}"></label>' if g else ""
    return f'<div class="card dr-card" data-who="{" ".join(map(str, who))}"><h3>{e(n)}</h3><div class="dr-pills">{pills}</div><p>{e(d)}</p>{f"<p class=\"muted\"><b>Count:</b> {e(g)}</p>" if g else ""}{best}</div>'
drills = f'''<header class="hero"><div class="wrap"><h1>Padel drills session planner.</h1>
<p class="lead">Tell us who is practising, for how long and what you want to work on. You get a timed practice session built from simple padel drills, with a timer to run it on court and a place to log your records.</p>
{quick("Good padel drills for beginners are rallies with a target (keep the ball going for 10, then 20 shots), back-glass feeds, soft volleys at the net and serves at targets. Practise one skill at a time, warm up first, and count something in every drill so you can see progress. A 30-minute session can be a 5-minute warm-up, four 5-minute drills and a short game.")}</div></header>
<section style="padding-top:10px"><div class="wrap gen">
<div class="gen-main"><div class="card" id="dr-setup">
<h2 style="font-size:1.6rem">Build your session</h2>
<div class="q"><h3>Who is practising?</h3><div class="opts" data-dr="who" role="group" aria-label="Players"><button class="opt" type="button" data-v="1" aria-pressed="false">Just me</button><button class="opt" type="button" data-v="2" aria-pressed="true">Two players</button><button class="opt" type="button" data-v="4" aria-pressed="false">Four players</button></div></div>
<div class="q"><h3>How long?</h3><div class="opts" data-dr="len" role="group" aria-label="Session length"><button class="opt" type="button" data-v="20" aria-pressed="false">20 minutes</button><button class="opt" type="button" data-v="30" aria-pressed="true">30 minutes</button><button class="opt" type="button" data-v="45" aria-pressed="false">45 minutes</button><button class="opt" type="button" data-v="60" aria-pressed="false">60 minutes</button></div></div>
<div class="q"><h3>Your level</h3><div class="opts" data-dr="lv" role="group" aria-label="Level"><button class="opt" type="button" data-v="b" aria-pressed="true">New to padel</button><button class="opt" type="button" data-v="i" aria-pressed="false">Improving</button><button class="opt" type="button" data-v="a" aria-pressed="false">Experienced</button></div><p class="muted" style="margin:10px 0 0">Not sure? Try the <a href="{href("level-calculator.html")}">level calculator</a>.</p></div>
<div class="q"><h3>What do you want to work on?</h3><div class="opts" data-dr="focus" role="group" aria-label="Focus">{"".join(f'<button class="opt" type="button" data-v="{v}" aria-pressed="{"true" if v == "mix" else "false"}">{t}</button>' for v, t in DR_FOCUS)}</div></div>
<p class="muted" id="dr-sum" aria-live="polite"></p>
</div></div>
<aside class="gen-side"><div class="lb" id="dr-plan"><h2>Your session</h2><p>Pick your options to see the plan.</p></div></aside>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Run the session with the timer</h2><p class="muted">Press start. It beeps for the last 3 seconds and when it is time to change drill.</p></div>
<div class="wu" id="dr">
<div class="wu-stage">
<div class="wu-bar"><span class="pill" id="dr-tot"></span><div class="seg" id="dr-snd" role="group" aria-label="Sound"><button type="button" data-v="on" aria-pressed="true">Beeps on</button><button type="button" data-v="off" aria-pressed="false">Off</button></div></div>
<div class="wu-main">
<svg class="wu-ring" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="52" fill="none" stroke="rgba(255,255,255,0.12)" stroke-width="10"/><circle id="dr-arc" cx="60" cy="60" r="52" fill="none" stroke="#e8f84a" stroke-width="10" stroke-linecap="round" stroke-dasharray="326.7" stroke-dashoffset="0" transform="rotate(-90 60 60)"/></svg>
<div class="wu-time"><b id="dr-clock">5:00</b><span id="dr-of">Block 1</span></div>
</div>
<div class="wu-now" aria-live="polite"><span class="pill" id="dr-ph"></span><h2 id="dr-name"></h2><p id="dr-how"></p><p class="wu-next" id="dr-best"></p><p class="wu-next" id="dr-next"></p></div>
<div class="prog"><i id="dr-prog"></i></div>
<div class="wu-ctl"><button class="btn ghost sm" type="button" id="dr-back">Back</button><button class="btn lime" type="button" id="dr-go">Start</button><button class="btn ghost sm" type="button" id="dr-skip">Skip</button></div>
<p class="wu-left" id="dr-left"></p>
</div>
<ol class="wu-list" id="dr-list"></ol>
</div></div></section>
<script>window.DRL={DR_JSON};</script>
{AD.format("drills-mid")}
<section><div class="wrap"><div class="sh"><h2>All the drills</h2><div class="seg dr-filter" id="dr-filter" role="group" aria-label="Show drills for" style="background:#dfe8f7"><button type="button" data-v="all" aria-pressed="true">All</button><button type="button" data-v="1" aria-pressed="false">On your own</button><button type="button" data-v="2" aria-pressed="false">Two</button><button type="button" data-v="4" aria-pressed="false">Four</button></div></div>
<p class="muted">Type your best score into a drill and it is saved on this device, so you can try to beat it next time.</p>
<div class="grid" id="dr-lib">{"".join(_dcard(d) for d in DRILLS)}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you plan a padel practice session?</h2></div><div class="grid">
<div class="card"><h3>Warm up first</h3><p>Start with a few minutes of easy movement and soft hitting before any drill. Our <a href="{href("warm-up.html")}">warm-up timer</a> gives you a 10 or 15 minute routine.</p></div>
<div class="card"><h3>One skill at a time</h3><p>LTA Padel advises working on one skill per session instead of everything at once. Pick one focus above and most of the session goes to it.</p></div>
<div class="card"><h3>Control before power</h3><p>Hit at a steady pace and aim for the target. New players can aim for about 20 clean shots in a row before they add movement or speed.</p></div>
<div class="card"><h3>Count something</h3><p>A streak, a score out of 40 or a rung on the ladder. Numbers show you are getting better and make drills more fun. Log them in the drill list.</p></div>
<div class="card"><h3>Finish with a game</h3><p>End with a game that rewards fewer mistakes, like yellow card, red card. It puts the drill work under a bit of match pressure.</p></div>
<div class="card"><h3>Swap roles often</h3><p>In partner drills, change who feeds and who hits every few minutes, so both players practise and nobody gets cold.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How should drills change with your level?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Level</th><th scope="col">What to focus on</th><th scope="col">How to make it harder</th></tr></thead><tbody>
<tr><td>New to padel</td><td>Control and a steady rhythm. Learn to let the ball come off the back glass.</td><td>Raise the target streak</td></tr>
<tr><td>Improving</td><td>Add movement: get back to your spot after every shot. Start overheads.</td><td>Play from one up, one back; feed into the corners</td></tr>
<tr><td>Experienced</td><td>Decisions and accuracy when tired. Bandeja and víbora under pressure.</td><td>Smaller targets; do your hardest drill at the end</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Footwork first</h3><p>Split step and recovery drills with a reaction trainer: <a href="{href("padel-footwork.html")}">padel footwork</a>.</p></div>
<div class="card"><h3>Practise your serve</h3><p>Log 10 serves per target and see your serve percentage with the <a href="{href("how-to-serve-padel.html")}">serve practice tracker</a>.</p></div>
<div class="card"><h3>Fix one problem first</h3><p>Not sure what to drill? The <a href="{href("fix-my-padel.html")}">padel problem fixer</a> gives a drill with reps for your biggest leak.</p></div>
<div class="card"><h3>Learn the shots</h3><p>See how the bandeja, víbora and chiquita are played in the <a href="{href("shots.html")}">shot library</a>.</p></div>
<div class="card"><h3>No partner today?</h3><p>Wall, empty court or home: build a 10 to 30 minute session with the <a href="{href("padel-solo-practice.html")}">solo practice timer</a>.</p></div>
<div class="card"><h3>Know where to stand</h3><p>Drills work better when you recover to the right spot. See the <a href="{href("positioning.html")}">positioning guide</a>.</p></div>
<div class="card"><h3>Plan four weeks</h3><p>Turn these drills into a week-by-week plan with the <a href="{href("padel-training-plan.html")}">padel training plan generator</a>.</p></div>
<div class="card"><h3>Play a fun format</h3><p>Got eight or more players? Try <a href="{href("king-of-the-court.html")}">King of the Court</a> or an <a href="{href("americano.html")}">Americano</a>.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Practice kit</h3><p>Drills use a lot of balls. A bag of spare balls and a fresh overgrip make practice easier. Old balls are fine for drills, just not for matches.</p><ul class="aff-links"><li><a href="{go("padel-balls")}" {AFF_ATTR}>Padel balls</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li><li><a href="{go("padel-bags")}" {AFF_ATTR}>Padel bags</a></li><li><a href="{go("padel-rackets")}" {AFF_ATTR}>Rackets</a></li></ul>{AFF_NOTE}</div></div></section>'''
drills_faq = [
    ("What are good padel drills for beginners?", "Rallies with a target streak, back-glass feeds where a partner throws the ball at the glass for you, soft volleys at the net, serves at targets and racket tap-ups at home. Keep them slow and count your best streak."),
    ("How long should a padel practice session be?", "20 to 60 minutes works. Even 20 minutes a week on top of your matches helps. Spend a few minutes warming up, most of the time on one skill, and finish with a short game."),
    ("Can you practise padel on your own?", "Yes. You can rally against the back glass, chase rebounds from the corners, serve at targets, volley against a wall and tap the ball up on your racket at home."),
    ("What padel drills can two players do?", "Ladder rallies on half court, cross-court rallies, volley to volley at the net, back-glass feeds, one up one back, lobs and overheads, and the yellow card, red card game."),
    ("How do you practise playing off the back glass?", "Have a partner throw the ball onto the floor just in front of the back glass. Let it come off the glass, then play it softly back. When that is easy, feed into the corner so it hits two walls."),
    ("What is the yellow card, red card padel drill?", "A game where your first mistake in a game is a yellow card and your second is a red card, which loses you that game. It rewards keeping the ball in play."),
]
page("drills.html", "Padel Drills Session Planner: Free Practice Plan and Timer | Padel Glass Box",
     "Free padel drills planner: pick players, time, level and focus to get a timed practice session from 13 drills for one, two or four players.",
     drills, drills_faq, "Padel drills")

# ---------------- KING OF THE COURT ----------------
# Format: Padel Browser "Padel tournament formats: Americano and King of the Court" (winners up a court, losers down, partners rotate, most rounds on court 1)
# and Champion of the Court Padel rules (winners move up a court, losers down, top/bottom stay, partners change every round, final-round court 1 winners).
kotc = f'''<header class="hero"><div class="wrap"><h1>King of the Court padel generator.</h1>
<p class="lead">Run a King of the Court night on two or more courts. Enter your players, tap the winners on each court, and the next round is made for you: winners move up, losers move down, and partners change. Live table, round timer, saved on this device.</p>
{quick("In padel King of the Court, courts are ranked from court 1 (the king court) down. After each short round, the winning pair moves up one court and the losing pair moves down one; winners on court 1 stay, and losers on the bottom court stay. In most versions you change partner every round. The king is the player who spent the most rounds on court 1, or who won court 1 in the last round.")}</div></header>
<section style="padding-top:10px"><div class="wrap gen">
<div class="gen-main">
<div class="card" id="kc-setup">
<h2 style="font-size:1.6rem">Set up King of the Court</h2>
<div class="q"><h3>Partners</h3><div class="opts" data-kc="mode" role="group" aria-label="Partners"><button class="opt" type="button" data-v="split" aria-pressed="true">Change partner every round</button><button class="opt" type="button" data-v="fixed" aria-pressed="false">Fixed pairs</button></div><p class="muted" id="kc-mode-note" style="margin:10px 0 0"></p></div>
<div class="q"><h3><label for="kc-names">Players, one name per line (8, 12, 16, 20, 24 or 28)</label></h3><textarea class="search" id="kc-names" rows="8" placeholder="Sam&#10;Priya&#10;Omar&#10;Lucia&#10;..."></textarea><p class="muted" id="kc-count" style="margin:-6px 0 0"></p></div>
<div class="q"><h3>Who is king?</h3><div class="opts" data-kc="champ" role="group" aria-label="How the winner is decided"><button class="opt" type="button" data-v="top" aria-pressed="true">Most rounds on court 1</button><button class="opt" type="button" data-v="last" aria-pressed="false">Wins court 1 in the last round</button><button class="opt" type="button" data-v="wins" aria-pressed="false">Most wins</button></div></div>
<div class="q"><h3>Round length</h3><div class="opts" data-kc="len" role="group" aria-label="Round length"><button class="opt" type="button" data-v="8" aria-pressed="false">8 minutes</button><button class="opt" type="button" data-v="10" aria-pressed="true">10 minutes</button><button class="opt" type="button" data-v="12" aria-pressed="false">12 minutes</button><button class="opt" type="button" data-v="15" aria-pressed="false">15 minutes</button></div></div>
<div class="gen-nums"><div class="q"><h3><label for="kc-rounds">Rounds</label></h3><input class="search" id="kc-rounds" type="number" min="2" max="20" value="8" inputmode="numeric"></div><div class="q"><h3>Courts</h3><p class="muted" id="kc-courts" style="margin:0">Add players to see</p></div></div>
<p class="msg" id="kc-err" role="alert" style="color:#a43c13;min-height:0"></p>
<div class="btns" style="margin-top:4px"><button class="btn lime" type="button" id="kc-start">Make round 1</button><button class="btn ghost" type="button" id="kc-demo">Fill 12 sample names</button></div>
</div>
<div id="kc-live" hidden>
<div class="card gen-bar"><div><span class="pill b" id="kc-sum"></span></div><div class="btns" style="margin:0"><button class="btn ghost sm" type="button" id="kc-copy">Copy table</button><button class="btn ghost sm" type="button" id="kc-new">New event</button></div></div>
<div class="card kc-timer"><div><b id="kc-clock">10:00</b><span>Round timer</span></div><div class="btns" style="margin:0"><button class="btn lime sm" type="button" id="kc-tgo">Start timer</button><button class="btn ghost sm" type="button" id="kc-treset">Reset</button></div></div>
<div id="kc-round"></div>
<p class="msg" id="kc-rerr" role="alert" style="color:#a43c13;min-height:0"></p>
<div class="btns"><button class="btn" type="button" id="kc-next">Make next round</button><button class="btn ghost sm" type="button" id="kc-undo">Remove last round</button></div>
<div class="card"><h2 style="font-size:1.4rem">Earlier rounds</h2><div id="kc-hist"><p class="muted">Finished rounds appear here.</p></div></div>
</div>
</div>
<aside class="gen-side"><div class="lb" id="kc-board"><h2>The table</h2><p>Make round 1 and tap the winners to see who is king.</p></div></aside>
</div></section>
{AD.format("kotc-mid")}
<section><div class="wrap"><div class="sh"><h2>How does King of the Court work in padel?</h2></div><div class="grid">
<div class="card"><h3>Courts are ranked</h3><p>Court 1 is the king court. The other courts go down in order: court 2, court 3 and so on. Everyone wants to get to court 1 and stay there.</p></div>
<div class="card"><h3>Short rounds</h3><p>Each round is short, often a timed round of about 10 to 15 minutes, or a quick game to a set number of points. Everyone starts and stops at the same time.</p></div>
<div class="card"><h3>Winners up, losers down</h3><p>The winning pair on each court moves up one court. The losing pair moves down one. Winners on court 1 stay, and losers on the bottom court stay.</p></div>
<div class="card"><h3>New partners</h3><p>In the usual version, the two pairs that arrive on a court split up, so you play with someone new each round. With fixed pairs, the pair moves together.</p></div>
<div class="card"><h3>Who is king?</h3><p>Groups use different rules: most rounds played on court 1, the winners of court 1 in the final round, or simply most wins. Pick one before you start.</p></div>
<div class="card"><h3>A draw when time runs out?</h3><p>Agree a tie rule first. A simple one is to play one more deciding point, like a <a href="{href("golden-point-star-point.html")}">golden point</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How many players and courts do you need?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Players</th><th scope="col">Courts</th><th scope="col">8 rounds of 10 minutes</th></tr></thead><tbody>
<tr><td>8</td><td>2</td><td>About 1 hour 35 minutes</td></tr>
<tr><td>12</td><td>3</td><td>About 1 hour 35 minutes</td></tr>
<tr><td>16</td><td>4</td><td>About 1 hour 35 minutes</td></tr>
<tr><td>20 or more</td><td>5 or more</td><td>Same time: more courts, not more rounds</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Times assume about 2 minutes to change courts between rounds. You need four players per court, so the number of players must be a multiple of four. With other numbers, use the <a href="{href("americano.html")}">Americano draw maker</a>, which handles rests.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>King of the Court, Americano, Mexicano or round robin?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Format</th><th scope="col">Partners</th><th scope="col">How you win</th><th scope="col">Feels like</th></tr></thead><tbody>
<tr><td>King of the Court</td><td>Usually change every round</td><td>Time on court 1, or court 1 at the end</td><td>Fast and competitive, with movement every round</td></tr>
<tr><td><a href="{href("americano.html")}">Americano</a></td><td>Change every round, planned</td><td>Most points in total</td><td>Social: you play with everyone</td></tr>
<tr><td><a href="{href("americano.html")}">Mexicano</a></td><td>Change every round, by score</td><td>Most points in total</td><td>Social but levels sort themselves out</td></tr>
<tr><td><a href="{href("round-robin.html")}">Round robin</a></td><td>Fixed pairs</td><td>Best record in the table</td><td>A mini league</td></tr><tr><td><a href="{href("padel-tournament-bracket.html")}">Knockout</a></td><td>Fixed pairs</td><td>Last pair unbeaten</td><td>A one-day cup</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Keep score on court</h3><p>Put a phone by the net and use the free <a href="{href("score.html")}">score keeper</a>.</p></div>
<div class="card"><h3>Warm up together</h3><p>Start the night with the 10-minute <a href="{href("warm-up.html")}">warm-up timer</a>.</p></div>
<div class="card"><h3>Running a season?</h3><p>Keep a ranking going between nights with the <a href="{href("ladder.html")}">padel ladder tracker</a>.</p></div>
</div></div></section>'''
kotc_faq = [
    ("What is King of the Court in padel?", "A social format on several courts. Court 1 is the king court. After each short round, the winners move up one court and the losers move down one, so the best players end up fighting for court 1."),
    ("How many players do you need for King of the Court?", "At least eight players on two courts. You need four players per court, so 8, 12, 16 or 20 players fit best."),
    ("Do you change partners in King of the Court?", "In the usual version, yes: the pairs that arrive on each court split up, so you play with someone new each round. Some groups play with fixed pairs instead, and this generator supports both."),
    ("How long is a King of the Court round?", "Rounds are short, often 10 to 15 minutes, or a quick game to a set number of points. Pick one length and start and stop every court at the same time."),
    ("Who wins King of the Court?", "It depends on the rule you agree: the player with the most rounds on court 1, the pair that wins court 1 in the last round, or the most wins overall. The generator tracks all three."),
    ("What happens to the winners on court 1?", "They stay on court 1. Losers on the bottom court also stay where they are. Everyone else moves one court up or down."),
]
page("king-of-the-court.html", "King of the Court Padel Generator: Rounds, Courts, Table",
     "Free King of the Court padel generator for 8 to 28 players: tap the winners for the next round, winners up and losers down, with a timer and live table.",
     kotc, kotc_faq, "King of the Court")

# ---------------- TIE-BREAK ----------------
# Sources: FIP Rules of Padel PDF (in force 01.01.2026): Rule 1 tie-break 1.1-1.5, alternative score methods 1(b) and 1(c),
# 2.4 (20 s between points), 2.5 (90 s change of ends, no rest after game 1 or during a tie-break), 2.6 (120 s end of set),
# 2.10 (20 s change of ends in a tie-break), 5.1 (change ends after odd games), 5.2 (tie-break: change ends every 6 points).
# Cross-check: Bounce "Padel scoring" (Jul 2026), LTA Padel rules page (7 points, 2 clear).
# 5 Dec 2026 striking-distance refresh: Premier Padel Rulebook 2026/2 s.11.9(A) (best of three, all sets decided by a tie-break, Star Point),
# USPA Rules and Regulations (1 Jun 2026) 3.6.1-3.6.3 (Star Point; Div 1 main draws tie-break every set; others two sets + 10-point super tie-break, win by 2),
# FFT formats A-F via Padel Magazine (15 Aug 2025).
def _tb_win(a, b, T, p):
    """Chance to win a tie-break from a-b, first to T with 2 clear, if you win each point with chance p (simple model)."""
    q = 1 - p; D = p * p / (p * p + q * q); memo = {}
    def f(x, y):
        if x >= T and x - y >= 2: return 1.0
        if y >= T and y - x >= 2: return 0.0
        if x >= T - 1 and y >= T - 1:
            d = x - y
            return D if d == 0 else (p + q * D if d == 1 else p * D)
        if (x, y) not in memo: memo[(x, y)] = p * f(x + 1, y) + q * f(x, y + 1)
        return memo[(x, y)]
    return f(a, b)
def _tbw_row(a, b):
    return "<tr><td>" + f"{a}-{b}" + "</td>" + "".join(f"<td>{round(100 * _tb_win(a, b, 7, p))}%</td>" for p in (0.45, 0.5, 0.55, 0.6)) + "</tr>"
def _tb_row(n):
    srv = 0 if n == 0 else ((n + 1) // 2) % 4
    lab = ["Player 1 (team A)", "Player 2 (team B)", "Player 3 (team A)", "Player 4 (team B)"][srv]
    side = "Right" if n % 2 == 0 else "Left"
    ends = "Change ends after this point" if (n + 1) % 6 == 0 else ""
    return f"<tr><td>{n + 1}</td><td>{lab}</td><td>{side}</td><td>{ends}</td></tr>"
TB_COURT = '''<svg viewBox="0 0 440 240" id="tb-court" role="img" aria-label="Top view of a padel court showing who serves next, from which side, and into which box">
<rect x="10" y="10" width="420" height="220" rx="8" fill="#1d55e6"/>
<rect id="tb-box" x="220" y="20" width="139" height="100" fill="#e8f84a" opacity=".28"/>
<path d="M20 20h400v200H20z" fill="none" stroke="#fff" stroke-width="2.5"/>
<path d="M81 20v200M359 20v200M81 120h278" stroke="#fff" stroke-width="2"/>
<path d="M220 14v212" stroke="#e4eef6" stroke-width="5"/>
<rect x="10" y="10" width="420" height="220" rx="8" fill="none" stroke="#9cc4ea" stroke-width="8" opacity=".6"/>
<text id="tb-lname" x="50" y="126" text-anchor="middle" fill="#fff" font-family="sans-serif" font-weight="800" font-size="13" transform="rotate(-90 50 120)">Team A</text>
<text id="tb-rname" x="390" y="126" text-anchor="middle" fill="#fff" font-family="sans-serif" font-weight="800" font-size="13" transform="rotate(90 390 120)">Team B</text>
<path id="tb-arrow" d="M60 170 L290 70" fill="none" stroke="#e8f84a" stroke-width="2.5" stroke-dasharray="6 6"/>
<circle id="tb-srv" cx="60" cy="170" r="10" fill="#e8f84a" stroke="#0b1530" stroke-width="2"/>
</svg>'''
tb = f'''<header class="hero"><div class="wrap"><h1>Padel tie break rules: how a tie-break works, point by point.</h1>
<p class="lead">Not sure who serves next in a tie-break, or when to change ends? Enter the four players, tap who wins each point, and the tracker shows the next server, the side to serve from and when to swap ends.</p>
{quick("At 6-6 padel plays a tie-break: first to 7 points with a 2-point lead wins, and the set ends 7-6. The next server in the set's order serves point 1 from the right. After that each player serves two points in turn (first from the left, then the right), keeping the same order. Change ends after every 6 points. A match tie-break (super tie-break) at one set all is the same, but first to 10 with 2 clear; it follows the normal end-of-set rest of up to 120 seconds, and there is no golden point or Star Point in it. Served out of turn or forgot to swap ends? Fix it as soon as you notice: the points already played count.", "24 December 2026")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="score" id="tb">
<div class="score-top"><div class="seg" id="tb-type" role="group" aria-label="Tie-break type"><button type="button" data-v="7" aria-pressed="true">Set tie-break (to 7)</button><button type="button" data-v="10" aria-pressed="false">Match tie-break (to 10)</button></div>
<div class="btns" style="margin:0"><button class="btn sm" type="button" id="tb-undo">Undo</button><button class="btn sm" type="button" id="tb-reset">Start again</button></div></div>
<details class="tb-names"><summary>Player names and serve order</summary>
<p class="muted" style="color:#c9d6fb">Put the players in serving order. Player 1 is the player whose turn it is to serve after 6-6. Players 1 and 3 are team A; players 2 and 4 are team B.</p>
<div class="tb-grid">
<label>Player 1, serves first (team A)<input class="search" id="tb-n0" maxlength="18" placeholder="Player 1"></label>
<label>Player 2, serves next (team B)<input class="search" id="tb-n1" maxlength="18" placeholder="Player 2"></label>
<label>Player 3, partner of player 1<input class="search" id="tb-n2" maxlength="18" placeholder="Player 3"></label>
<label>Player 4, partner of player 2<input class="search" id="tb-n3" maxlength="18" placeholder="Player 4"></label>
</div></details>
<div class="tb-now" aria-live="polite"><div><span>Next serve</span><b id="tb-who">Player 1</b><i id="tb-side">from the right side</i></div><div class="tb-sc"><b id="tb-a">0</b><span>-</span><b id="tb-b">0</b></div></div>
<p class="tb-alert" id="tb-alert" role="status"></p>
<div class="court-art tb-art">{TB_COURT}</div>
<div class="teams tb-btns" style="margin-top:12px"><button class="btn lime" type="button" data-w="0" id="tb-wa">Team A wins the point</button><button class="btn lime" type="button" data-w="1" id="tb-wb">Team B wins the point</button></div>
<div class="tb-log" id="tb-log"></div>
<div class="btns" style="margin-top:10px"><button class="btn sm" type="button" id="tb-copy">Copy result</button><button class="btn sm" type="button" id="tb-rand">Play a random tie-break</button></div>
</div>
<p class="muted" style="margin-top:14px">Saved on this device, so you can close the page between points. Playing a full match? The <a href="{href("score.html")}">score keeper</a> counts points, games, sets and tie-breaks.</p>
</div></section>
{AD.format("tb-mid")}
<section><div class="wrap"><div class="sh"><h2>Who serves at this tie-break score?</h2><p>Lost track in the middle of a tie-break? Enter the score and see who serves the next point, from which side, and whether you should change ends.</p></div>
<div class="gen">
<div class="gen-main"><div class="card" id="tbc">
<div class="q"><h3>Type of tie-break</h3><div class="opts" id="tbc-t" role="group" aria-label="Type of tie-break"><button class="opt" type="button" data-v="7" aria-pressed="true">Set tie-break (to 7)</button><button class="opt" type="button" data-v="10" aria-pressed="false">Match tie-break (to 10)</button></div></div>
<div class="gen-nums"><div class="q"><h3><label for="tbc-a">Points: pair that served first</label></h3><input class="search" id="tbc-a" type="number" min="0" max="40" value="0" inputmode="numeric"></div>
<div class="q"><h3><label for="tbc-b">Points: the other pair</label></h3><input class="search" id="tbc-b" type="number" min="0" max="40" value="0" inputmode="numeric"></div></div>
<p class="muted" style="margin:6px 0 0">"Served first" means the pair whose player served point 1 of the tie-break. Player 1 is that server, player 2 served point 2, player 3 is player 1's partner and player 4 is player 2's partner.</p>
</div></div>
<div class="gen-side"><div class="result" id="tbc-out" aria-live="polite"><h2>Player 1 serves</h2><p>Point 1, from the right side.</p></div></div>
</div></div></section>
<section><div class="wrap"><div class="sh"><h2>How does a padel tie-break work?</h2></div><div class="grid">
<div class="card"><h3>When it starts</h3><p>When a set reaches 6-6. The tie-break is the last game of the set, and the pair that wins it wins the set 7-6.</p></div>
<div class="card"><h3>How you count</h3><p>Forget 15, 30, 40. In a tie-break you count 0, 1, 2, 3 and so on. The first pair to 7 points wins, but you must be 2 points ahead, so 7-6 is not enough: play on to 8-6, 9-7 and so on.</p></div>
<div class="card"><h3>The first serve</h3><p>The player whose turn it is to serve in the set serves the first point only, from the right side of the court.</p></div>
<div class="card"><h3>Then two serves each</h3><p>The other pair serves the next two points, then each player serves two points in a row, in the same order as the rest of the set. The first of each two is served from the left, the second from the right.</p></div>
<div class="card"><h3>Change ends every 6 points</h3><p>Swap ends after 6, 12, 18 points and so on. There is no long rest: play is meant to be continuous, and the FIP rules give 20 seconds for the change.</p></div>
<div class="card"><h3>The next set</h3><p>The next set starts with a serve from the pair that did not serve first in the tie-break.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Who serves each point of a padel tie-break?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Point</th><th scope="col">Server</th><th scope="col">Serves from</th><th scope="col">Ends</th></tr></thead><tbody>
{"".join(_tb_row(n) for n in range(12))}
</tbody></table></div>
<p class="muted" style="margin-top:12px">The pattern carries on the same way after point 12. "Right" and "left" are from the server's point of view, looking at the net. Player 1 is whoever is next to serve in the set; players 1 and 3 are partners.</p></div></section>
<section style="padding-top:0" id="mistakes"><div class="wrap"><div class="sh"><h2>Made a mistake in the tie-break? What the rules say</h2><p>Wrong server, wrong side, forgot to swap ends: it happens in most club tie-breaks. Pick what went wrong and see how to fix it. In every case the points already played stand. Most mistakes are fixed as soon as you notice; a wrong receiving order stays until the tie-break ends.</p></div>
<div class="gen">
<div class="gen-main"><div class="card" id="tbfix">
<div class="q"><h3>What went wrong?</h3><div class="opts" id="tbfix-m" role="group" aria-label="What went wrong"><button class="opt" type="button" data-v="server" aria-pressed="true">The wrong player served</button><button class="opt" type="button" data-v="side" aria-pressed="false">Served from the wrong side</button><button class="opt" type="button" data-v="ends" aria-pressed="false">We forgot to change ends</button><button class="opt" type="button" data-v="recv" aria-pressed="false">The wrong player received</button><button class="opt" type="button" data-v="score" aria-pressed="false">We can't agree on the score</button></div></div>
<div class="q" id="tbfix-fq"><h3>When you noticed, had the server already missed a first serve on this point?</h3><div class="opts" id="tbfix-f" role="group" aria-label="First serve already missed"><button class="opt" type="button" data-v="0" aria-pressed="true">No</button><button class="opt" type="button" data-v="1" aria-pressed="false">Yes, one fault</button></div></div>
</div></div>
<div class="gen-side"><div class="result" id="tbfix-out" aria-live="polite"><h2>Switch to the right server now</h2><p>The player who should have served takes over from the next serve. Every point already played stands.</p></div></div>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><thead><tr><th scope="col">Mistake</th><th scope="col">Points already played</th><th scope="col">How to fix it</th><th scope="col">A first-serve fault before you noticed</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>Wrong player served</td><td>Stand</td><td>The right player serves as soon as you notice</td><td>Not counted: the right server gets two serves</td><td>6.9</td></tr>
<tr><td>Served from the wrong side</td><td>Stand</td><td>Move to the correct side as soon as you notice</td><td>Counts: one serve left</td><td>6.7</td></tr>
<tr><td>Forgot to change ends</td><td>Stand</td><td>Change ends as soon as you notice, then keep the normal order</td><td>Counts: one serve left</td><td>5.3</td></tr>
<tr><td>Wrong player received</td><td>Stand</td><td>Keep the new receiving order until the tie-break ends. Go back to your chosen order at the start of the next set</td><td>No change</td><td>8.3, 8.4</td></tr>
<tr><td>Can't agree on the score</td><td colspan="3">Not covered by the FIP rules. See our suggestion in the tool above.</td><td>-</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">From the FIP Rules of Padel (in force 1 January 2026), rules 5.3, 6.7, 6.9, 8.3 and 8.4. The rules give no separate wording for these mistakes inside a tie-break, except rule 8.4 on the receiving order, which names the tie-break. Lost track of who should be serving? Use the <a href="#tbc">who serves checker</a> above.</p></div></section>
<section style="padding-top:0" id="change-ends-after"><div class="wrap"><div class="sh"><h2>Do you change ends after a tie-break?</h2><p>Inside the tie-break, yes: every 6 points. After a set that ends 7-6, the FIP rules do not say.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Moment</th><th scope="col">What the FIP rules say</th><th scope="col">Rule</th></tr></thead><tbody>
<tr><td>At 6, 12, 18 points in the tie-break</td><td>Change ends. Rule 2.5 says play is continuous with no rest; rule 2.10 allows 20 seconds for the change. Keep it quick.</td><td>5.2, 2.5, 2.10</td></tr>
<tr><td>Right after a set won 7-6</td><td>Not stated. Rule 5.1 only covers odd games inside a set. There is a rest of up to 120 seconds at the end of every set.</td><td>5.1, 2.6</td></tr>
<tr><td>First serve of the next set</td><td>A player from the pair that did not serve first in the tie-break</td><td>1 (tie-break, point 5)</td></tr>
<tr><td>Match tie-break or super tie-break</td><td>It replaces the last set. The rules list it as an option but don't restate who serves first or when to change ends, so most players use the normal tie-break order. See <a href="#super-tie-break">super tie-break rules</a>.</td><td>1(b), 1(c)</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Because the rules are silent on ends after a 7-6 set, agree it with the other pair during the set break, or ask the organiser.</p></div></section>
<section style="padding-top:0" id="win-chance"><div class="wrap"><div class="sh"><h2>Tie-break win chance calculator</h2><p>How safe is a 5-3 lead? How likely is a comeback from 2-5? Enter the score and how often you win points against this pair. The calculator works out your chance of taking the tie-break.</p></div>
<div class="gen">
<div class="gen-main"><div class="card" id="tbw">
<div class="q"><h3>Type of tie-break</h3><div class="opts" id="tbw-t" role="group" aria-label="Type of tie-break"><button class="opt" type="button" data-v="7" aria-pressed="true">Set tie-break (to 7)</button><button class="opt" type="button" data-v="10" aria-pressed="false">Match tie-break (to 10)</button></div></div>
<div class="gen-nums"><div class="q"><h3><label for="tbw-a">Your points</label></h3><input class="search" id="tbw-a" type="number" min="0" max="40" value="0" inputmode="numeric"></div>
<div class="q"><h3><label for="tbw-b">Their points</label></h3><input class="search" id="tbw-b" type="number" min="0" max="40" value="0" inputmode="numeric"></div></div>
<div class="q"><h3><label for="tbw-p">You win <span id="tbw-pv">50</span>% of points</label></h3><input id="tbw-p" type="range" min="30" max="70" step="1" value="50" style="width:100%;accent-color:#1d55e6"></div>
<p class="muted" style="margin:6px 0 0">Not sure of your %? Even pairs win about 50% of points. As a rough guide, a pair that usually beats you 6-3 or 6-4 wins around 55%, and one that beats you 6-1 wins 60% or more.</p>
</div></div>
<div class="gen-side"><div class="result" id="tbw-out" aria-live="polite"><h2>50% chance</h2><p>Level at 0-0 with even pairs: a coin flip.</p></div></div>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption style="text-align:left;padding:10px 0;font-weight:700">Chance of winning a 7-point tie-break, by the share of points you win</caption><thead><tr><th scope="col">Score</th><th scope="col">45%</th><th scope="col">50%</th><th scope="col">55%</th><th scope="col">60%</th></tr></thead><tbody>
{"".join(_tbw_row(a, b) for a, b in [(0, 0), (2, 0), (3, 1), (4, 2), (5, 3), (6, 4), (6, 6), (3, 5), (1, 4), (1, 6)])}
</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>A 2-point lead is big</h3><p>Between even pairs, 2-0 up already means about a 73% chance. One mini-break early matters, so start the tie-break focused.</p></div>
<div class="card"><h3>Comebacks still happen</h3><p>From 3-5 down, even pairs still win about 1 time in 5. From 1-6 down it is about 2%, but not zero: play one point at a time.</p></div>
<div class="card"><h3>Longer helps the better pair</h3><p>If you win 55% of points, you take a 7-point tie-break about 65% of the time and a 10-point super tie-break about 68% of the time. More points means less luck.</p></div>
</div>
<p class="muted" style="margin-top:12px">Our own maths, not an official statistic. It treats every point the same, so it ignores who is serving, nerves and tiredness. Use it as a guide, not a prediction.</p></div></section>
<section style="padding-top:0" id="where-tie-breaks"><div class="wrap"><div class="sh"><h2>Where can a tie-break happen in padel?</h2><p>The rules for serving and changing ends stay the same. Only the moment it starts and the points needed change.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Format</th><th scope="col">Tie-break starts</th><th scope="col">Points to win</th><th scope="col">Result written as</th></tr></thead><tbody>
<tr><td>Normal set</td><td>6-6 in games</td><td>7, 2 clear</td><td>7-6 to the winners</td></tr>
<tr><td>Mini set (short set to 4 games)</td><td>4-4 in games</td><td>A tie-break, 2 clear (check the event rules)</td><td>5-4 to the winners</td></tr>
<tr><td>Match tie-break instead of a third set</td><td>One set all</td><td>7 or 10, 2 clear, as the organiser chooses</td><td>The FIP sets no format. Write the points as the last score, for example 6-4 3-6 10-8</td></tr>
<tr><td>Final set with no tie-break</td><td>Never: play on until one pair leads by 2 games</td><td>-</td><td>For example 8-6</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Based on the FIP Rules of Padel (2026), rule 1 and its listed options (mini set, match tie-break, third set without a tie-break). Booking apps such as Playtomic record a set won on a tie-break as 7-6.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Tie-break or super tie-break: what is the difference?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col"></th><th scope="col">Set tie-break</th><th scope="col">Match tie-break (super tie-break)</th></tr></thead><tbody>
<tr><td>When</td><td>A set reaches 6-6</td><td>At one set all, instead of a third set</td></tr>
<tr><td>Points to win</td><td>7, with a 2-point lead</td><td>10, with a 2-point lead</td></tr>
<tr><td>Result</td><td>Set won 7-6</td><td>Wins the match</td></tr>
<tr><td>Serve order</td><td>1 point, then 2 each</td><td>1 point, then 2 each</td></tr>
<tr><td>Is it always used?</td><td>Yes, unless the event plays a final set with no tie-break</td><td>Only if the organiser chooses it</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">The FIP lists the 10-point match tie-break, and a 7-point one, as other ways to settle a match at one set all. The rules give "every 6 points" for changing ends in a tie-break; this tracker uses the same for the 10-point version. Check with your organiser. The full list of super tie-break rules is below.</p></div></section>
<section style="padding-top:0" id="super-tie-break"><div class="wrap"><div class="sh"><h2>Super tie-break rules: who serves, ends, rest and Star Point</h2><p>The super tie-break (the FIP calls it a match tie-break) is played at one set all instead of a third set. It is first to 10 points with a 2-point lead, and the winners take the match. The 2026 FIP rules give the points and the margin but leave a few details out, so the table shows what is written and what most players do.</p></div>
<div class="gen">
<div class="gen-main"><div class="card" id="stb">
<div class="q"><h3>How did set 2 end?</h3><div class="opts" id="stb-end" role="group" aria-label="How set 2 ended"><button class="opt" type="button" data-v="game" aria-pressed="true">In a normal game (6-4, 7-5...)</button><button class="opt" type="button" data-v="tb" aria-pressed="false">In a tie-break (7-6)</button></div></div>
<div class="q"><h3 id="stb-q2">Who served the last game of set 2?</h3><div class="opts" id="stb-who" role="group" aria-labelledby="stb-q2"><button class="opt" type="button" data-v="us" aria-pressed="true">We did</button><button class="opt" type="button" data-v="them" aria-pressed="false">They did</button></div></div>
<div class="q"><h3>Points to win</h3><div class="opts" id="stb-pts" role="group" aria-label="Points to win"><button class="opt" type="button" data-v="10" aria-pressed="true">10 (super tie-break)</button><button class="opt" type="button" data-v="7" aria-pressed="false">7</button></div></div>
</div></div>
<div class="gen-side"><div class="result" id="stb-out" aria-live="polite"><h2>They serve first</h2><p>Choose how set 2 ended.</p></div></div>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt"><caption style="text-align:left;padding:10px 0;font-weight:700">Super tie-break rules at a glance</caption><thead><tr><th scope="col">Question</th><th scope="col">Answer</th><th scope="col">Where it is written</th></tr></thead><tbody>
<tr><td>When is it played?</td><td>At one set all, only if the organiser chose this format before the match. It replaces the third set and decides the match.</td><td>FIP rule 1, other scoring methods 1(c)</td></tr>
<tr><td>How many points?</td><td>First to 10 with a 2-point lead: 10-8, 11-9, 12-10 and so on. There is no sudden-death point.</td><td>FIP 1(c); USPA 3.6.2.2 and 3.6.2.3; FIP Promises Tour 11.1.9</td></tr>
<tr><td>Is there a 7-point version?</td><td>Yes. The FIP also lists a 7-point match tie-break, 2 clear. Check which one your event uses.</td><td>FIP 1(b)</td></tr>
<tr><td>Rest before it</td><td>Up to 120 seconds, the normal rest at the end of a set. The FIP Promises Tour rulebook says there is no extra break before the match tie-break.</td><td>FIP 2.6; Promises Tour 12.7(e)</td></tr>
<tr><td>Golden point or Star Point?</td><td>No. You count points 1, 2, 3 and need 2 clear. Golden point and Star Point are only for 40-40 in a game. On the FIP Promises Tour, Star Point is used in sets 1 and 2 and the final set is a 10-point match tie-break.</td><td>FIP rule 1; Promises Tour 11.1.9</td></tr>
<tr><td>Who serves first?</td><td>Not written for the match tie-break. Most players follow the set order: the pair whose turn it is next. If set 2 ended 7-6, that is the pair that did not serve first in that tie-break.</td><td>Common practice; FIP rule 1, tie-break point 5</td></tr>
<tr><td>Can we change who serves or receives first?</td><td>Each pair may choose a new serving and receiving order at the start of every set. The match tie-break replaces the last set, so most organisers allow a new choice. Agree it before the first point.</td><td>FIP 6.8 and 8.3 (not stated for the match tie-break)</td></tr>
<tr><td>Serve pattern</td><td>Same as a set tie-break: 1 point from the right, then 2 each (left, then right).</td><td>FIP rule 1, tie-break point 3 (used the same way)</td></tr>
<tr><td>Change ends</td><td>After every 6 points: at 6, 12 and 18 points played. Play is continuous, with no rest at the change.</td><td>FIP 5.2 and 2.5 (written for tie-breaks)</td></tr>
<tr><td>How do we write the result?</td><td>The FIP sets no format. Write the points as the last score so it is clear, for example 6-4 3-6 10-8.</td><td>Not in the rules</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Agree it before the match</h3><p>Third set or super tie-break, 7 or 10 points, and who serves first if it comes: settle it at the warm-up. Most arguments come from rules nobody agreed.</p></div>
<div class="card"><h3>Track it point by point</h3><p>Choose "Match tie-break (to 10)" in the <a href="#tb">tie-break tracker</a> at the top of this page. It shows the next server, the side and when to change ends.</p></div>
<div class="card"><h3>Ten points feels long</h3><p>A 10-point tie-break gives the better pair more time to show it. From 5-7 down it is far from over: try the score in the <a href="#win-chance">win chance calculator</a>.</p></div>
</div>
<p class="muted" style="margin-top:12px">Sources (read 24 December 2026): FIP Rules of Padel, in force 1 January 2026 (rule 1 other scoring methods 1(b) and 1(c), tie-break points 3 and 5, rules 2.5, 2.6, 5.2, 6.8, 8.3); USPA Rules and Regulations, 1 June 2026 (3.6.2.2, 3.6.2.3); FIP Promises Tour Rulebook, October 2026 (11.1.9, 12.7(e)).</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>When do you change ends in padel?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Moment</th><th scope="col">What happens</th><th scope="col">Time allowed (FIP)</th></tr></thead><tbody>
<tr><td>Between points</td><td>No change</td><td>Up to 20 seconds</td></tr>
<tr><td>After games 1, 3, 5 and every odd game</td><td>Change ends</td><td>Up to 90 seconds, but no rest after game 1</td></tr>
<tr><td>In a tie-break, every 6 points</td><td>Change ends</td><td>20 seconds, play is continuous</td></tr>
<tr><td>End of a set</td><td>Rest</td><td>Up to 120 seconds</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Is there a tie-break in the third set? It depends on the event</h2><p>The tie-break itself works the same everywhere. What changes is where it is used: in every set, or as a 10-point super tie-break instead of a third set.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Event</th><th scope="col">Sets</th><th scope="col">Third set</th><th scope="col">At 40-40</th></tr></thead><tbody>
<tr><td>Premier Padel (pro tour)</td><td>Best of three, tie-break at 6-6 in every set</td><td>A full set with a tie-break</td><td>Star Point</td></tr>
<tr><td>USPA (US), Division 1 main draws of 2000, 1000, 750 and 500 events</td><td>Best of three, tie-break to 7 at 6-6 in every set</td><td>A full set with a tie-break</td><td>Star Point</td></tr>
<tr><td>USPA, other divisions, consolation draws, 250 and 100 events</td><td>Two sets with a tie-break at 6-6</td><td>Super tie-break to 10, win by 2</td><td>Star Point</td></tr>
<tr><td>France (FFT), format A</td><td>Three sets, tie-break at 6-6</td><td>A full set with a tie-break</td><td>Advantage (A1) or deciding point (A2)</td></tr>
<tr><td>France (FFT), format B</td><td>Two sets, tie-break at 6-6</td><td>Super tie-break to 10</td><td>Advantage (B1) or deciding point (B2)</td></tr>
<tr><td>France (FFT), format C</td><td>Two short sets to 4 games, tie-break at 4-4</td><td>Super tie-break to 10</td><td>Advantage (C1) or deciding point (C2)</td></tr>
<tr><td>Club matches and leagues</td><td colspan="3">The organiser decides. A super tie-break instead of a third set is common when court time is short. Agree it before the first serve.</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Sources: Premier Padel Rulebook 2026, section 11.9 ("all sets shall be decided by a Tie-Break"); USPA Rules and Regulations, 1 June 2026, rules 3.6.1 to 3.6.3; FFT formats as listed by Padel Magazine (August 2025). All USPA tie-breaks must be won by 2 points. Not sure how long each format takes? Try the <a href="{href("padel-match-length.html")}">match length calculator</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How to win a padel tie-break</h2><p>Simple habits that help when every point counts. These are general tips, not rules.</p></div><div class="grid">
<div class="card"><h3>Make first serves</h3><p>A missed first serve gives the receivers a softer second ball. In a tie-break, a safe first serve with good depth is worth more than a fast one that misses.</p></div>
<div class="card"><h3>Win the net</h3><p>Most padel points are won by the pair at the net. After a good lob, move up together. Don't stay back hoping for a mistake.</p></div>
<div class="card"><h3>Play the middle</h3><p>A ball down the middle makes both opponents hesitate and gives them no angle. When you are unsure, aim between them. <a href="{href("padel-communication.html")}">Who takes the middle ball?</a></p></div>
<div class="card"><h3>Count out loud</h3><p>Say the score before every point. It stops arguments, reminds everyone when to change ends and keeps your mind on the next point, not the last one.</p></div>
<div class="card"><h3>Use the change of ends</h3><p>At 6 and 12 points you swap ends. Use the few seconds to agree one simple plan with your partner, such as "lob their backhand" or "serve to the glass".</p></div>
<div class="card"><h3>Reset after every point</h3><p>Turn away, breathe out, look at your strings. A short routine stops one bad point from becoming three. Build yours in the <a href="{href("padel-mental-game.html")}">pressure plan</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Common tie-break mix-ups</h2></div><div class="grid">
<div class="card"><h3>"First to 7 wins"</h3><p>Only with a 2-point lead. At 6-6 in the tie-break, keep going until one pair is 2 points clear.</p></div>
<div class="card"><h3>"Golden point at 6-6 in the tie-break"</h3><p>Golden point and Star Point are for 40-40 in a normal game. A tie-break is counted in single points and needs 2 clear. <a href="{href("golden-point-star-point.html")}">How deuce formats work</a>.</p></div>
<div class="card"><h3>Serving from the wrong side</h3><p>Point 1 is served from the right. After that, each player serves their first point from the left and their second from the right.</p></div>
<div class="card"><h3>Forgetting to swap ends</h3><p>Use the total of both scores: when it reaches 6, 12 or 18, swap. At 4-2, 5-1 or 3-3 it's time to change.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Keep the whole score</h3><p>Points, games, sets and tie-breaks on one phone with the <a href="{href("score.html")}">score keeper</a>.</p></div>
<div class="card"><h3>Serve it right</h3><p>Check feet, height and bounce with the <a href="{href("serve-rules.html")}">serve rules checker</a>.</p></div>
<div class="card"><h3>All the rules</h3><p>Walls, net and scoring on a court you can tap: <a href="{href("rules.html")}">padel rules</a>.</p></div>
<div class="card"><h3>Test yourself</h3><p>Tie-breaks, walls and serves in 15 questions: the <a href="{href("padel-rules-quiz.html")}">padel rules quiz</a>.</p></div>
<div class="card"><h3>Playing an event?</h3><p>Formats, kit and a day planner in the <a href="{href("first-padel-tournament.html")}">first tournament guide</a>.</p></div>
<div class="card"><h3>Deuce at 40-40</h3><p>Advantage, golden point or Star Point: <a href="{href("golden-point-star-point.html")}">how each works</a>.</p></div>
</div></div></section>'''
tb_faq = [
    ("How many points is a padel tie-break?", "A set tie-break is first to 7 points with a 2-point lead, so it can go past 7, for example 8-6 or 10-8. A match tie-break (super tie-break) is first to 10, also with a 2-point lead."),
    ("Who serves first in a padel tie-break?", "The player whose turn it is to serve in the set. They serve only the first point, from the right. Then the other pair serves two points, and everyone serves two points in turn."),
    ("When do you change ends in a padel tie-break?", "After every 6 points: when the total score reaches 6, 12, 18 and so on. The change should be quick; the FIP rules allow 20 seconds."),
    ("What is a super tie-break in padel?", "A tie-break to 10 points, 2 clear, played at one set all instead of a full third set. It is an option the organiser can choose, often used in club leagues and some events."),
    ("Who serves first in the set after a tie-break?", "The pair that did not serve first in the tie-break starts the next set."),
    ("Is there a golden point or Star Point in a padel tie-break or super tie-break?", "No. Golden point and Star Point are ways to settle 40-40 in a normal game. In a tie-break and in a 10-point super tie-break you count single points and need to win by 2."),
    ("Who serves first in a padel super tie-break?", "The 2026 FIP rules don't say for the match tie-break, so most players keep the set order: the pair whose turn it is to serve next serves point 1 from the right. If set 2 ended 7-6, that is the pair that did not serve first in that tie-break. Then it goes 2 points each, as in a normal tie-break."),
    ("Can you change the serving order before a super tie-break?", "The FIP rules let each pair choose a new serving and receiving order at the start of every set (rules 6.8 and 8.3). The super tie-break replaces the third set, so most organisers allow it, but the rules don't say so directly. Agree it with the other pair before the first point."),
    ("Is there a break before the super tie-break in padel?", "Yes, the normal end-of-set rest of up to 120 seconds (FIP rule 2.6). The FIP Promises Tour rulebook adds that there is no extra break beyond that before the match tie-break."),
    ("What is the score of a set won on a tie-break?", "7-6. The tie-break counts as the deciding game of the set."),
    ("Is there a tie-break in the third set in padel?", "In most official events, yes. Premier Padel plays best of three and decides every set, including the third, with a tie-break at 6-6. Many club, league and lower-level events replace the third set with a 10-point super tie-break instead."),
    ("Does Premier Padel use a super tie-break?", "Not in normal matches. The Premier Padel rulebook says matches are best of three sets and all sets are decided by a tie-break, with Star Point at 40-40."),
    ("What are the chances of winning a tie-break from 3-5 down?", "Between two even pairs, about 19%, so roughly 1 time in 5. If you win 55% of points it rises to about 27%. Our win chance calculator on this page works it out for any score."),
    ("Is a 2-0 lead in a padel tie-break good?", "Yes. Between even pairs, 2-0 up gives about a 73% chance of winning the tie-break, because the other pair now needs to win more points than you from here."),
    ("Is there a tie-break at 4-4 in padel?", "Only in short sets. The FIP rules allow a mini set to 4 games, and that set is decided by a tie-break at 4-4. In a normal set the tie-break is at 6-6."),
    ("How is a tie-break set written in the result?", "The set is written 7-6 to the pair that won the tie-break. Booking apps such as Playtomic record it as 7-6."),
    ("What happens if the wrong player serves in a padel tie-break?", "The player who should have served takes over as soon as someone notices. All points already played stand, and a single first-serve fault made before you noticed is not counted (FIP rule 6.9)."),
 ("What if you forget to change ends in a padel tie-break?", "Change ends as soon as you notice and carry on in the normal order. The points already played stand. If the server had already missed a first serve on that point, they have one serve left (FIP rule 5.3)."),
 ("What if the wrong player receives in a padel tie-break?", "Keep that receiving order until the tie-break ends. The FIP rules (8.4) say a changed receiving order stays until the end of the game or tie-break where it happened. You can choose again at the start of the next set."),
 ("Do you change ends after a tie-break in padel?", "Inside the tie-break you change ends every 6 points. After a set that ends 7-6 the FIP rules do not say, so agree it with the other pair or ask the organiser. The next set starts with the pair that did not serve first in the tie-break."),
 ("How do I know who serves at 4-3 in a tie-break?", "Count the points played (4 + 3 = 7), so the next point is point 8. Point 1 is player 1, points 2-3 player 2, 4-5 player 3, 6-7 player 4, so point 8 goes back to player 1, from the left. Or enter the score in the checker on this page."),
]
page("tie-break.html", "Padel Tie Break Rules: How It Works, Who Serves + Tracker",
     "Padel tie break rules: first to 7, 2 clear, who serves each point, ends every 6 points, what to do if the wrong player serves, plus a win chance calculator.", tb, tb_faq, "Tie-break rules")

# ---------------- OUT-OF-COURT PLAY ----------------
# Calls follow the FIP Rules of Padel PDF (in force 01.01.2026): rule 16, 12.3, 13.1(b)(d)(e)(g)(p), 14.1(a)(j), 7.1(f), 10.1, 11, plus the Court section
# 9 Dec 2026: 13.1(e) re-read: ball over the END wall after a correct bounce = point lost even where out-of-court play is allowed; side wall/door = lost only on 2nd bounce outside.
# Openings: 2 per side, 0.72x2.00 min / 1.10x2.20 max (1 per side: 1.05x2.0 / 2.20x2.20).
# (safety area 3 m wide (4 m recommended) x 4 m long x 3 m high, 2 accesses per side, 2 cm padding, no light poles in the area). Ball x,y on the 400x260 top view.
OC = {
    "side": {"p": [150, 34], "y": ["good", "Play on: go and get it", "Their shot bounced in your court first, then left over the side wall. On this court you may run out through the door and hit it back before it bounces a second time outside.", "FIP rules 12.3, 13.1(e) and 16"], "n": ["lose", "You lose the point", "Their shot bounced in your court and then left over the side wall. Where out-of-court play is not allowed, that ends the point in their favour. It was a good shot.", "FIP rule 13.1(d)"]},
    "door": {"p": [186, 30], "y": ["good", "Play on: go and get it", "A ball that bounces in your court and then goes out through the door is still in play here. Follow it out and return it before its second bounce.", "FIP rules 13.1(e) and 16"], "n": ["lose", "You lose the point", "Without out-of-court play, a ball that bounces in your court and then goes out through the door wins the point for the team that hit it.", "FIP rule 13.1(d)"]},
    "end": {"p": [24, 130], "y": ["lose", "You lose the point", "The ball bounced in your court, then flew out over your back wall. Even on a court with out-of-court play, a ball that leaves over the end wall ends the point: you can't chase it. Players often call this smash an x4 (por cuatro).", "FIP rule 13.1(e)"], "n": ["lose", "You lose the point", "Without out-of-court play, a ball that bounces in your court and then goes out over the back wall wins the point for the other team.", "FIP rule 13.1(d)"]},
    "two": {"p": [140, 22], "y": ["lose", "You lose the point", "You may play the ball outside, but only before it bounces a second time. Once it bounces outside, the point is over.", "FIP rule 13.1(e)"], "n": ["lose", "You lose the point", "Here the point ended when the ball left the court. A second bounce outside doesn't change anything.", "FIP rule 13.1(d)"]},
    "obj": {"p": [120, 26], "y": ["lose", "You lose the point", "Outside the court, the ball must not touch anything that isn't part of the court: a bench, a light pole, a TV camera, the umpire's chair, another court's fence or a person. If it does before you hit it, you lose the point. That is why pro events keep chairs and cameras out of the clear area.", "FIP rule 13.1(e)"], "n": ["lose", "You lose the point", "The point already ended when the ball left the court, so what it hit outside doesn't matter.", "FIP rule 13.1(d)"]},
    "back": {"p": [300, 120], "y": ["good", "Good shot, play on", "A return hit from outside the court counts if it meets the normal rules: it crosses the net and bounces in their court before touching their walls or fence. It can come back over the wall or in through the door.", "FIP rule 14.1(j)"], "n": ["lose", "Not possible here", "On a court without out-of-court play you can't hit the ball from outside, so this situation can't happen. The point ended when the ball left.", "FIP rules 13.1(d) and 13.1(p)"]},
    "vol": {"p": [228, 110], "y": ["good", "Play on: they may volley it", "There is no special rule for balls coming back from outside. The other team may volley your return before it bounces, the same as any other ball.", "FIP rule 14.1(a)"], "n": ["lose", "Not possible here", "Without out-of-court play, the point ended when the ball left the court.", "FIP rule 13.1(d)"]},
    "glass": {"p": [342, 100], "y": ["lose", "You lose the point", "Your return from outside went straight into their glass or fence without bouncing on their ground first. As with any shot, that loses the point.", "FIP rule 13.1(g)"], "n": ["lose", "You lose the point", "Any shot that hits their walls or fence before bouncing on their ground loses the point.", "FIP rule 13.1(g)"]},
    "feet": {"p": [176, 52], "y": ["good", "Allowed here", "On a court with out-of-court play, your feet may be outside the court when you hit the ball.", "FIP rules 13.1(p) and 16"], "n": ["lose", "You lose the point", "On a court without out-of-court play, you lose the point if a foot or any part of your body is outside the court when you hit the ball.", "FIP rule 13.1(p)"]},
    "post": {"p": [200, 60], "y": ["good", "Allowed", "On courts with out-of-court play, the upright post in the doorway is a neutral zone above 0.92 m. Any of the four players may touch it or hold it to turn.", "FIP rule 13.1(b)"], "n": ["let", "Agree before you play", "FIP only names the door post a neutral zone on courts with out-of-court play. For other courts the rules say nothing about it, so agree with your opponents.", "FIP rule 13.1(b)"]},
    "serve": {"p": [210, 30], "y": ["good", "In play", "Your serve bounced in the box and then went out through the door. On a court with out-of-court play, it stays in play and the receiver may run out to return it.", "FIP rules 7.1(f) and 13.1(e)"], "n": ["lose", "Fault", "On a court without out-of-court play, a serve that bounces in the box and then goes straight out through the door is a fault.", "FIP rule 7.1(f)"]},
    "air": {"p": [96, 24], "y": ["good", "You win the point", "Their shot left the court without bouncing on your side first, so it was out. Let it go. If you or your clothes touch it before it lands, you lose the point, and if you hit it with your racket, play goes on.", "FIP rules 13.1(k) and 14.1"], "n": ["good", "You win the point", "Their shot left the court without bouncing on your side first, so it was out. Let it go. If you or your clothes touch it before it lands, you lose the point, and if you hit it with your racket, play goes on.", "FIP rules 13.1(k) and 14.1"]},
    "own": {"p": [150, 54], "y": ["lose", "You lose the point", "Your own shot may not touch the metal fence on your side. The rule makes no exception for a shot hit from outside, so lift the ball clear of the fence or play it through the door.", "FIP rule 13.1(l)"], "n": ["lose", "You lose the point", "Your own shot may not touch the metal fence on your side of the court.", "FIP rule 13.1(l)"]},
    "both": {"p": [160, 30], "y": ["good", "Allowed", "The rule says the players may leave the court to play the ball, and it does not limit that to one. Only one of you may hit it, and nobody is left to cover the court.", "FIP rules 16 and 13.1(o)"], "n": ["lose", "Nothing to chase", "On this court the point ended when the ball left, so running out does not help.", "FIP rule 13.1(d)"]},
    "low": {"p": [200, 60], "y": ["lose", "You lose the point", "The neutral zone starts 0.92 m above the ground. Lower down, you are touching the net post, and touching the net or its posts during the point loses it.", "FIP rules 13.1(a) and 13.1(b)"], "n": ["lose", "You lose the point", "Touching the net or its posts while the ball is in play loses the point.", "FIP rule 13.1(a)"]},
    "inv": {"p": [110, 150], "y": ["let", "Let: replay the point", "A ball from another court, or anything else that comes onto your court during the point, is a let. Call it straight away: if you keep playing, you lose the right to a let.", "FIP rule 10.1"], "n": ["let", "Let: replay the point", "A ball from another court, or anything else that comes onto your court during the point, is a let. Call it straight away: if you keep playing, you lose the right to a let.", "FIP rule 10.1"]},
}
def _oq(label, opts):
    return f'<div class="q oc-q"><h3>{label}</h3><div class="opts">' + "".join(f'<button class="opt" type="button" data-v="{v}" aria-pressed="false">{t}</button>' for v, t in opts) + '</div></div>'
OC_SVG = '''<svg viewBox="0 0 400 260" class="wr-court" role="img" aria-label="Top view of a padel court with the door openings and the clear area outside. The ball shows where the situation happens.">
<rect x="0" y="0" width="400" height="260" rx="14" fill="#0e2468"/>
<g class="oc-zone"><rect x="144" y="14" width="112" height="42" rx="4" fill="#e8f84a" opacity=".12" stroke="#e8f84a" stroke-dasharray="4 4" stroke-opacity=".6"/><rect x="144" y="204" width="112" height="42" rx="4" fill="#e8f84a" opacity=".12" stroke="#e8f84a" stroke-dasharray="4 4" stroke-opacity=".6"/>
<text x="200" y="38" text-anchor="middle" font-size="8.5" fill="#e8f84a" font-family="Onest, sans-serif">clear area</text><text x="200" y="228" text-anchor="middle" font-size="8.5" fill="#e8f84a" font-family="Onest, sans-serif">clear area</text></g>
<rect x="60" y="60" width="280" height="140" fill="#1e46c8"/>
<path d="M88 60v140M312 60v140M88 130h224" stroke="#fff" stroke-width="1.5" opacity=".8"/>
<path d="M200 56v148" stroke="#e4eef6" stroke-width="4"/>
<g stroke="#9cc4ea" stroke-width="5" fill="none" stroke-linecap="round"><path d="M60 60v140M340 60v140"/><path d="M60 60h112M228 60h112M60 200h112M228 200h112"/><path d="M190 60h8M202 60h8M190 200h8M202 200h8"/></g>
<text x="130" y="196" text-anchor="middle" font-size="9" fill="#cfe0ff" font-family="Onest, sans-serif">Your side</text><text x="270" y="196" text-anchor="middle" font-size="9" fill="#cfe0ff" font-family="Onest, sans-serif">Their side</text>
<text x="200" y="252" text-anchor="middle" font-size="8" fill="#9fb0e0" font-family="Onest, sans-serif">Gaps in the side walls are the doors</text>
<circle id="oc-ring" cx="130" cy="130" r="13" fill="none" stroke="#fff" stroke-width="1.5" stroke-dasharray="3 3" opacity="0"/>
<circle id="oc-ball" cx="130" cy="130" r="6" fill="#e8f84a" stroke="#0b1530" stroke-width="1.5"/>
</svg>'''
OC_COURT = [
    ("door", "There are two openings (doors) on each side of the court"),
    ("zone", "Outside each door there is a clear area with nothing in it: at least 3 m wide and 4 m long"),
    ("high", "There is at least 3 m of clear height above that area"),
    ("pad", "The door frames and net posts by the openings are padded"),
    ("pole", "No light poles, benches or fences stand inside that area"),
    ("club", "The club or organiser says out-of-court play is allowed"),
]
ocp = f'''<header class="hero"><div class="wrap"><h1>Padel out-of-court rules: can you play outside the court?</h1>
<p class="lead">The ball bounced and flew out through the door. Can you chase it? Choose the type of court, tap what happened, and get the call with the FIP rule number.</p>
{quick("Yes, you can play outside the court in padel, but only where out-of-court play is allowed: if the ball bounces in your court and leaves over the side wall or through the door, run out and hit it back before it bounces again. If it leaves over the back wall, or the court is not set up for out-of-court play, the team that hit it wins the point (FIP rules 13.1 and 16).", "2026-12-25")}
<p class="muted" style="margin-top:12px">Jump to: <a href="#exit">where the ball leaves</a> · <a href="#outside">what you can do outside</a> · <a href="#reach">can you reach it?</a> · <a href="#por3">por 3 and por 4</a> · <a href="#specs">court specs</a> · <a href="#pro">pro courts</a> · <a href="#changed">what changed in 2026</a></p></div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="oc">
<div>
<div class="q"><h3>What kind of court are you on?</h3><div class="seg" id="oc-mode" role="group" aria-label="Is out-of-court play allowed?"><button type="button" data-v="y" aria-pressed="true">Out-of-court play allowed</button><button type="button" data-v="n" aria-pressed="false">Not allowed</button></div>
<p class="muted" style="margin:10px 0 0">Not sure? Use the <a href="#court-check">court check</a> below, or ask the club.</p></div>
{_oq("The ball left the court", [("side", "It bounced on my side, then went over the side wall"), ("door", "It bounced on my side, then went out through the door"), ("end", "It bounced on my side, then went over my back wall"), ("two", "It bounced a second time outside before I hit it"), ("obj", "Outside, it hit a bench, pole, camera or person"), ("air", "It flew out without bouncing on my side")])}
{_oq("Hitting it back from outside", [("back", "I hit it back and it bounced in their court"), ("vol", "They volleyed my return before it bounced"), ("glass", "My return hit their glass before the ground"), ("own", "My return hit the fence on my own side"), ("feet", "My feet were outside the court when I hit it"), ("both", "My partner and I both ran out")])}
{_oq("Other calls by the door", [("post", "I held the door post above net height (0.92 m)"), ("low", "I touched the post lower down"), ("serve", "My serve bounced in the box, then went out the door"), ("inv", "A ball from another court came onto ours")])}
<button class="btn sm" type="button" id="oc-reset">Start again</button>
</div>
<aside class="result" id="oc-out" aria-live="polite"><div class="wr-svg">{OC_SVG}</div><div id="oc-txt"><h2>Make the call</h2><p>Pick the court type, then tap a situation. The verdict appears here.</p></div></aside>
</div></div></section>
{AD.format("oc-mid")}
<section><div class="wrap"><div class="sh"><h2>What is out-of-court play in padel?</h2></div><div class="grid">
<div class="card"><h3>The idea</h3><p>Your opponents hit a good shot: it bounces in your court and flies out over the side wall or through the door. On some courts you may follow it out and hit it back from outside. In Spanish this is called salida de pista (sa-LEE-da de PEES-ta, "leaving the court").</p></div>
<div class="card"><h3>Who allows it</h3><p>FIP rule 16 allows it whenever the court meets the safety conditions. In practice the club or organiser tells you if it's on. Many club courts don't have the space, so ask before the match.</p></div>
<div class="card"><h3>The one rule to remember</h3><p>You must hit the ball before it bounces a second time, and before it touches anything outside the court. Your return then follows the normal rules: over the net and onto their ground first.</p></div>
</div></div></section>
<section style="padding-top:0" id="exit"><div class="wrap"><div class="sh"><h2>Where the ball leaves the court decides the call</h2><p class="muted">On a court with out-of-court play, the exit point matters more than the shot.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">The ball bounced in your court, then left...</th><th scope="col">Out-of-court play allowed</th><th scope="col">Not allowed</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>over the side wall (3 m high part in the middle)</td><td>Chase it: hit it before the 2nd bounce outside</td><td>Point to the hitter</td><td>13.1(d), 13.1(e)</td></tr>
<tr><td>over the side wall near the back (4 m high part)</td><td>Chase it: it is still the side wall</td><td>Point to the hitter</td><td>13.1(d), 13.1(e)</td></tr>
<tr><td>through a door opening</td><td>Chase it</td><td>Point to the hitter</td><td>13.1(d), 13.1(e)</td></tr>
<tr><td>over the back (end) wall</td><td>Point to the hitter</td><td>Point to the hitter</td><td>13.1(d), 13.1(e)</td></tr>
<tr><td>and then bounced twice outside, or hit a bench, post or person</td><td>Point to the hitter</td><td>Point to the hitter</td><td>13.1(e)</td></tr>
<tr><td><b>Serve:</b> bounced in the box, then straight out through a door</td><td>In play: chase it</td><td>Fault</td><td>7.1(f)</td></tr>
<tr><td><b>No bounce</b> in your court before it flew out</td><td>Point to you</td><td>Point to you</td><td>14.1</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">"Point to the hitter" means the team that hit the shot wins the point. Wall heights from the FIP court rules: side walls up to 3 m in the middle 6 m and up to 4 m at the ends; back walls 4 m (3 m of wall plus 1 m of mesh).</p></div></section>
<section style="padding-top:0" id="outside"><div class="wrap"><div class="sh"><h2>What can you do once you are outside the court?</h2><p class="muted">For courts where out-of-court play is on. Some common questions have no answer in the FIP text, and we say so.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Question</th><th scope="col">Answer</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>Who may run out?</td><td>The players: the rule does not limit it to one. Only one of you may hit the ball.</td><td>16, 13.1(o)</td></tr>
<tr><td>Can I let it bounce outside?</td><td>No. It already bounced once in your court, so a bounce outside is the second one.</td><td>13.1(c), 13.1(e)</td></tr>
<tr><td>Must I hit it back over the wall?</td><td>No route is named. Over the side wall or back in through the door both count, if the ball then bounces in their court.</td><td>14.1(j)</td></tr>
<tr><td>Can my shot touch the fence on my side?</td><td>No. You lose the point.</td><td>13.1(l)</td></tr>
<tr><td>Can I hold the door post to turn?</td><td>Yes, above 0.92 m. Lower down it is the net post, and touching that loses the point.</td><td>13.1(a), 13.1(b)</td></tr>
<tr><td>Can I touch the other team's side of the court?</td><td>No, not while the ball is in play.</td><td>13.1(a)</td></tr>
<tr><td>Can they volley my return?</td><td>Yes, like any other ball.</td><td>14.1(a)</td></tr>
<tr><td>Can I run past the net line outside, or play the ball around the net post?</td><td>Not covered in the FIP text. Agree on it before the match, or ask the referee.</td><td>Not stated</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0" id="reach"><div class="wrap"><div class="sh"><h2>Can you reach it? Try the por 3 chase calculator</h2><p class="muted">A ball that peaks at 5 m gives you about 2 seconds from its bounce in your court. Move the sliders to see if you get there.</p></div>
<div class="quiz" id="rch"><div>
<div class="q"><h3><label for="rch-d">You start this far from the net: <b id="rch-dv">3 m</b></label></h3><input id="rch-d" class="cal-range" type="range" min="1" max="9" step="0.5" value="3"></div>
<div class="q"><h3><label for="rch-s">And this far from the side wall: <b id="rch-sv">4 m</b></label></h3><input id="rch-s" class="cal-range" type="range" min="1" max="7" step="0.5" value="4"></div>
<div class="q"><h3><label for="rch-p">Highest point of the ball: <b id="rch-pv">5 m</b></label></h3><input id="rch-p" class="cal-range" type="range" min="3.5" max="8" step="0.5" value="5"></div>
<div class="q"><h3><label for="rch-w">It lands this far outside the wall: <b id="rch-wv">3 m</b></label></h3><input id="rch-w" class="cal-range" type="range" min="1" max="5" step="0.5" value="3"></div>
<div class="q"><h3>You start running</h3><div class="seg" id="rch-t" role="group" aria-label="When you start running"><button type="button" data-v="0.4" aria-pressed="false">As they smash</button><button type="button" data-v="0" aria-pressed="true">When it bounces</button><button type="button" data-v="-0.5" aria-pressed="false">Half a second late</button></div></div>
<div class="q"><h3>Your speed</h3><div class="seg" id="rch-v" role="group" aria-label="Your running speed"><button type="button" data-v="3" aria-pressed="false">Steady</button><button type="button" data-v="4" aria-pressed="true">Quick</button><button type="button" data-v="5" aria-pressed="false">Sprint</button></div></div>
</div>
<aside class="result" id="rch-out" aria-live="polite"><div class="wr-svg"><svg viewBox="0 0 280 316" class="wr-court" role="img" aria-label="Top view of your half: your start point, the door by the net and the place where the ball lands outside">
<rect width="280" height="316" rx="14" fill="#0e2468"/><rect x="164" y="10" width="96" height="114" rx="4" fill="#e8f84a" opacity=".12"/>
<rect x="20" y="126" width="240" height="176" fill="#1e46c8"/><path d="M93 126v176M93 246h167" stroke="#fff" stroke-width="1.5" opacity=".8"/>
<path d="M20 302V126H232" fill="none" stroke="#9cc4ea" stroke-width="5"/><path d="M260 122v180" stroke="#e4eef6" stroke-width="4"/>
<text x="250" y="294" text-anchor="end" font-size="10" fill="#cfe0ff" font-family="Onest, sans-serif">net on this side</text><text x="30" y="24" font-size="10" fill="#cfe0ff" font-family="Onest, sans-serif">outside</text>
<path id="rch-path" d="" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="5 4"/><circle id="rch-ball" r="6" fill="#e8f84a" stroke="#0b1530" stroke-width="1.5"/><circle id="rch-me" r="8" fill="#fff" stroke="#0b1530" stroke-width="1.5"/></svg></div><div id="rch-txt"></div></aside></div>
<p class="muted" style="margin-top:14px">This is our own estimate, not a measurement. It uses gravity only (no air drag or spin), running speeds of 3, 4 or 5 m per second, 1 m of reach, contact 0.5 m above the ground, a door next to the net and a ball that lands 2 m behind the net line. Never sprint out if the space outside is not clear.</p></div></section>
<section style="padding-top:0" id="por3"><div class="wrap"><div class="sh"><h2>Por 3 and por 4: the smashes that leave the court</h2></div><div class="grid">
<div class="card"><span class="pill b">Can be chased</span><h3 style="margin-top:10px">Por 3 (x3)</h3><p>A smash that bounces hard and flies out over the side wall or through the door. Where out-of-court play is on, the defenders may run out and play it back. Where it is off, it is a winner.</p></div>
<div class="card"><span class="pill a">Can't be chased</span><h3 style="margin-top:10px">Por 4 (x4)</h3><p>Most often used for a smash that bounces and flies out over the back wall, about 4 m high. Under FIP rule 13.1(e) that ends the point on every court, so nobody runs after it.</p></div>
<div class="card"><span class="pill i">Slang</span><h3 style="margin-top:10px">Not rulebook words</h3><p>FIP never uses "por 3" or "por 4": the rules talk about side walls, doors and end walls. Some coaches use x4 for any ball over a 4 m part of the fence, so ask what your group means. The rules above always follow the exit point.</p></div>
</div>
<p class="muted" style="margin-top:14px">How to hit them, and when not to try: <a href="{href("padel-smash.html")}">how to smash in padel (x3, x4)</a>. How to stand against them: <a href="{href("padel-defence.html")}">padel defence</a>.</p></div></section>
<section style="padding-top:0" id="specs"><div class="wrap"><div class="sh"><h2>Court specs for out-of-court play (FIP)</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">What</th><th scope="col">FIP requirement</th></tr></thead><tbody>
<tr><td>Openings (doors)</td><td>2 per side of the court</td></tr>
<tr><td>Size of each opening (2 per side)</td><td>0.72 x 2.00 m minimum, 1.10 x 2.20 m maximum</td></tr>
<tr><td>Size if only 1 opening per side (normal court)</td><td>1.05 x 2.00 m minimum, 2.20 x 2.20 m maximum</td></tr>
<tr><td>Clear area outside, width</td><td>At least 3 m (4 m recommended)</td></tr>
<tr><td>Clear area outside, length</td><td>4 m "on either side" (FIP wording)</td></tr>
<tr><td>Clear area, height</td><td>At least 3 m</td></tr>
<tr><td>In the clear area</td><td>Nothing: no light poles, benches or fences</td></tr>
<tr><td>Door post</td><td>Neutral zone above 0.92 m: any player may touch or hold it</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">From the court section and rules 13.1(b) and 16 of the FIP Rules of Padel (in force from 1 January 2026). A single wide opening per side is not enough for out-of-court play: FIP asks for two. Club owners: see <a href="{href("court-dimensions.html")}">padel court dimensions</a> and <a href="{href("padel-court-cost.html")}">padel court cost</a>.</p></div></section>
<section style="padding-top:0" id="pro"><div class="wrap"><div class="sh"><h2>Do pro players play outside the court? Out-of-court play at Premier Padel</h2><p class="muted">Yes: Premier Padel main-draw courts must allow it, so a por 3 is not an automatic winner on the pro tour. Last checked 25 Dec 2026 against the FIP Rules of Padel (in force from 1 January 2026) and the Premier Padel men's rulebook (March 2025 edition).</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">What</th><th scope="col">Club court (FIP rules)</th><th scope="col">Premier Padel main-draw court</th></tr></thead><tbody>
<tr><td>Is out-of-court play on?</td><td>Allowed when the court meets the safety conditions (rule 16). Many club courts don't.</td><td>Required: main-draw courts must allow it (rulebook 11.6)</td></tr>
<tr><td>Clear width outside</td><td>At least 3 m, 4 m recommended</td><td>At least 2 m; at least 3 m on the two main courts</td></tr>
<tr><td>Clear length</td><td>4 m on either side</td><td>8 m (rulebook wording)</td></tr>
<tr><td>Clear height</td><td>At least 3 m</td><td>At least 3 m</td></tr>
<tr><td>What must stay out of the area</td><td>Light poles: if one stands in it, out-of-court play is not allowed</td><td>Benches, the umpire's chair, cameras, microphones and cables</td></tr>
<tr><td>Floor outside</td><td>Not stated</td><td>Steps levelled so players don't trip</td></tr>
<tr><td>Who says the court is safe</td><td>The club or the organiser</td><td>The Referee checks each court; the Supervisor can stop play on it</td></tr>
<tr><td>Ball touches something outside</td><td>The team chasing it loses the point (13.1(e))</td><td>The same: the FIP rules apply in full unless the rulebook says otherwise (11.9)</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Why you see pros sprint through the door</h3><p>On a tour court the space outside is kept clear, so the defenders can chase a smash that bounces out over the side wall. A ball over the back wall still ends the point, as on any court.</p></div>
<div class="card"><h3>Ball hits a camera or the chair?</h3><p>Outside the court, the ball must not touch anything that is not part of the court before you hit it. If it hits a camera, a chair or a person, the team chasing it loses the point. The tour avoids this by keeping that equipment out of the clear area.</p></div>
<div class="card"><h3>The numbers don't match: why?</h3><p>The tour rulebook we read dates from March 2025. In January 2026 the FIP rules raised the club minimum from 2 m to 3 m wide. The tour may have updated its own text since, so check the current rulebook if you build a court for an event.</p></div>
</div>
<p class="muted" style="margin-top:12px">Sources: FIP Rules of Padel, court section and rules 13.1(e) and 16; Premier Padel Rulebook (men's, 15 March 2025), sections 11.6, 11.8 and 11.9 (padelfip.com). The table is our own summary; at an event, the referee's call stands. Watch it live: <a href="{href("how-to-watch-premier-padel.html")}">how to watch Premier Padel</a>.</p></div></section>
<section style="padding-top:0" id="changed"><div class="wrap"><div class="sh"><h2>Did the out-of-court rules change in 2026?</h2><p class="muted">The play stayed the same. The space around the court got bigger.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Rule</th><th scope="col">Older text</th><th scope="col">From 1 January 2026</th></tr></thead><tbody>
<tr><td>Clear width outside</td><td>At least 2 m</td><td>At least 3 m (4 m recommended)</td></tr>
<tr><td>Clear length and height</td><td>4 m on either side, 3 m high</td><td>No change</td></tr>
<tr><td>Doors</td><td>2 openings on each side</td><td>No change</td></tr>
<tr><td>Ball over the back wall</td><td>Point to the hitter</td><td>No change</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Many guides online still give the old 2 m. We compared the 2017 rules on the LTA website with the FIP text in force now. We found nothing in the new text about older courts with only 2 m of space, so ask the club or the organiser if yours still counts.</p></div></section>
<section style="padding-top:0" id="court-check"><div class="wrap"><div class="sh"><h2>Is your court built for out-of-court play?</h2></div>
<div class="quiz" id="occ"><div><div class="q"><h3>Tick what is true at your court</h3><ul class="check" id="occ-list">{"".join(f'<li><label><input type="checkbox" data-k="{k}"><span>{t}</span></label></li>' for k, t in OC_COURT)}</ul></div>
<button class="btn sm" type="button" id="occ-reset">Clear</button></div>
<aside class="result" id="occ-out" aria-live="polite"><h2>Court check</h2><p>Tick what you can see at your court and the answer appears here.</p></aside></div>
<p class="muted" style="margin-top:14px">These points come from the court section of the FIP rules: two openings per side, a clear area at least 3 m wide (4 m is recommended), 4 m long and 3 m high outside, padding at least 2 cm thick around the openings, and light poles kept out of that area. Your ticks are saved on this device.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you play a ball outside the court?</h2></div><div class="grid">
<div class="card"><h3>1. Read it early</h3><p>If you see a big smash coming, step forward before they hit it. The doors are beside the net, so every metre forward is a shorter run.</p></div>
<div class="card"><h3>2. Go through the nearest door</h3><p>Use the opening on the side where the ball is going. Face forward as you go through, then turn. Call to your partner so they know you are out.</p></div>
<div class="card"><h3>3. Hit it before the second bounce</h3><p>Let it drop, then hit it before it lands. With time, lift it high over the side wall so you can run back in. If it drops near the door, play it through the opening.</p></div>
<div class="card"><h3>4. Partner covers the court</h3><p>While you are out, your partner holds the middle. Get back in as fast as you can: the other team will aim for the empty side.</p></div>
</div>
<p class="muted" style="margin-top:14px">Stay safe: only run out where the area is clear, and watch for people walking by. If the space isn't there, let the ball go. Some tournaments only allow out-of-court play from a certain round, so read the rules of the event first.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>When is a point replayed in padel?</h2></div><div class="grid">
<div class="card"><span class="pill i">Let</span><h3 style="margin-top:10px">Something comes onto the court</h3><p>A ball from the next court or any other object comes onto your court during the point (FIP 10.1).</p></div>
<div class="card"><span class="pill i">Let</span><h3 style="margin-top:10px">The ball breaks</h3><p>The ball splits during the point, or play is stopped by something unexpected that has nothing to do with the players (FIP 10.1).</p></div>
<div class="card"><span class="pill i">Let</span><h3 style="margin-top:10px">Someone puts you off by accident</h3><p>A player disturbs an opponent's shot without meaning to. Done on purpose, it loses the point (FIP 11).</p></div>
<div class="card"><span class="pill a">Call it fast</span><h3 style="margin-top:10px">Stop play straight away</h3><p>Ask for the let at once. If you keep playing, you lose the right to it (FIP 10.1).</p></div>
</div>
<p class="muted" style="margin-top:14px">Net cords on the serve are covered on the <a href="{href("serve-rules.html")}">serve rules page</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Other ball calls</h3><p>Glass, fence, ceiling and stuck balls: use the <a href="{href("wall-rules.html")}">wall and fence checker</a>.</p></div>
<div class="card"><h3>At the net</h3><p>Touching the net and reaching over: try the <a href="{href("net-rules.html")}">net rules checker</a>.</p></div>
<div class="card"><h3>The court itself</h3><p>Every size and line, in metres and feet, on the <a href="{href("court-dimensions.html")}">court dimensions diagram</a>.</p></div>
</div></div></section>'''
ocp_faq = [
    ("Can you play outside the court in padel?", "Yes, but only on courts built for it, with door openings and a clear area outside, and when the club allows it. If the ball bounces in your court and goes out over the side wall or through the door, you may run out and hit it back before its second bounce. A ball over the back wall can't be chased."),
    ("What happens if the ball goes out of the court in padel?", "If it bounced in your court first, it was a good shot by the other team. Where out-of-court play is allowed you may chase it if it left over the side wall or through the door, but not over the back wall. Where it isn't allowed, the other team wins the point."),
    ("How much space do you need for out-of-court play?", "The FIP rules ask for two openings per side and a clear area outside of at least 3 m wide (4 m recommended), 4 m long and 3 m high, with nothing standing in it."),
    ("Does the return have to come back over the wall?", "The FIP rules don't say so. A return from outside counts if it crosses the net and bounces in the other team's court before touching their walls or fence. It can come back over the wall or in through the door."),
    ("Can the other team volley a ball hit from outside the court?", "Yes. There is no special rule for these returns, so the other team may volley it like any other ball."),
    ("What is salida de pista in padel?", "Salida de pista is Spanish for leaving the court. It means running out of the court through the door to play a ball that has bounced and gone out, on courts where this is allowed."),
    ("Is it a point if the ball goes over the back wall in padel?", "Yes. If the ball bounces correctly in your court and then flies out over your back (end) wall, the team that hit it wins the point. This is true even on courts with out-of-court play (FIP rule 13.1(e))."),
    ("Can both players run out of the court in padel?", "Yes, where out-of-court play is allowed. FIP rule 16 says the players may leave the court and does not limit it to one. Only one of them may hit the ball, and the other usually stays in to cover the court."),
    ("What if the ball goes out without bouncing in your court?", "You win the point, because the shot was out. Don't touch the ball before it lands: if it hits you or your clothes, you lose the point."),
    ("How long do you have to reach a por 3?", "About 2 seconds from the bounce in your court if the ball peaks at 5 m, and about 1.7 seconds if it peaks at 4 m. These are our own estimates from gravity alone, so treat them as a guide."),
    ("Did the out-of-court rules change in 2026?", "The clear space outside grew from at least 2 m to at least 3 m wide, with 4 m recommended. The main calls did not change: you may chase a ball over the side wall or through the door, but not over the back wall."),
    ("Can you play outside the court in the UK?", "Yes, at courts set up for it. The LTA's beginner guide says you can use the doors to run outside and return a ball that bounced and went out. Ask the venue first, because the court needs two doors per side and clear space."),
    ("What is a por 3 in padel?", "A por 3 (x3) is a smash that bounces and leaves the court over the side wall or through the door. On courts with out-of-court play the other team may run out and hit it back before its second bounce."),
    ("What is a por 4 in padel?", "A por 4 (x4) is usually a smash that bounces and leaves over the back wall, which is about 4 m high. It wins the point on every court, because FIP does not allow chasing a ball over the end wall."),
    ("How big must the doors be for out-of-court play?", "FIP asks for 2 openings on each side, each at least 0.72 x 2.00 m and at most 1.10 x 2.20 m, plus a clear area outside at least 3 m wide (4 m recommended), 4 m long and 3 m high."),
    ("Do professional padel players play outside the court?", "Yes. The Premier Padel rulebook says main-draw courts must allow out-of-court play, with a clear safety area outside. So on the pro tour a smash that bounces out over the side wall or through the door can be chased and played back. A ball over the back wall still ends the point."),
    ("How much space does a Premier Padel court need for out-of-court play?", "The March 2025 Premier Padel rulebook asks for a safety area free of obstacles at least 2 m wide, 8 m long and 3 m high, and at least 3 m wide on the two main courts. Benches, the umpire's chair, cameras and cables must stay out of it. Club courts follow the FIP rules: at least 3 m wide (4 m recommended), 4 m long and 3 m high."),
    ("What happens if the ball hits a camera or the umpire's chair outside the court?", "The team chasing the ball loses the point. Under FIP rule 13.1(e), a ball played outside the court must not touch anything that is not part of the court before it is hit back. Pro events keep chairs and cameras out of the clear area so this does not happen."),
    ("Can you play outside the court if there is a light pole by the door?", "No. The FIP court rules say light poles must be outside the clear area, and if one stands inside it, out-of-court play is not allowed on that court. Treat a ball that leaves over the side wall or through the door as the other team's point."),
    ("Is it a let if a ball from another court rolls onto ours?", "Yes. If an object such as another ball comes onto your court during the point, it's a let and you replay the point. Call it straight away, or you lose the right to the let."),
]
page("out-of-court-play.html", "Padel Out of Court Rules: Can You Play Outside? (FIP 2026)",
     "Padel out of court rules: when you can run outside to play the ball, who wins the point if it leaves over the wall or door, and a por 3 chase calculator.",
     ocp + f'<script>window.OC={json.dumps(OC)};</script>', ocp_faq, "Out-of-court play")

# ---------------- PADEL INJURIES ----------------
# Sources: Dahmen et al. 2023, "Incidence, prevalence and nature of injuries in padel: a systematic review" (BMJ Open Sport & Exercise Medicine 9:e001607);
# NHS "Tennis elbow"; NI Direct "Sports injuries". General information in our own words, not medical advice. See CONTENT-LOG.
# Each zone: id, label, svg x, svg y, how it shows up in padel studies, padel moves that load it, habits that help, red flags.
INJ = [
    ("elbow", "Elbow (outside)", 156, 108,
     "The most often reported injury area in padel studies. Pain on the outer elbow is often called tennis elbow or padel elbow (lateral epicondylitis).",
     "Lots of gripping and wrist movement on every shot: volleys, bandejas and backhands off the glass.",
     ["Don't squeeze the handle: hold it firmly but relaxed, and change a slippery overgrip.", "Build up your playing hours slowly after a break.", "Get a coach to check your technique, especially volleys and the bandeja.", "Rest when it hurts: playing through it can slow recovery."],
     "Pain on the outside of the elbow that is worse when you grip, lift or turn your wrist. Tenderness, or trouble straightening the arm."),
    ("shoulder", "Shoulder", 132, 64,
     "Reported often in padel studies, after the elbow and the knee.",
     "Overheads: bandejas, víboras and smashes, plus reaching for high balls off the glass.",
     ["Warm up your shoulders with arm circles and easy overheads before any full smash.", "Build up overhead pace slowly in the warm-up.", "Mix bandejas with lobs and volleys in practice, not 50 smashes in a row."],
     "Pain lifting the arm above your head, or a shoulder that feels weak or unstable."),
    ("wrist", "Wrist and hand", 166, 148,
     "Reported less often than the elbow, but common in studies that looked only at the upper body.",
     "Flicked shots like the víbora and chiquita, blocked volleys, and catching the ball late.",
     ["Keep the wrist cord on and the grip dry.", "Hit through the ball with your arm and body, not just a flick of the wrist.", "Ease back in after a break."],
     "Swelling, pain on gripping, or numbness or tingling in the fingers."),
    ("back", "Lower back", 110, 126,
     "One of the four most reported areas in padel studies, with the elbow, knee and shoulder.",
     "Twisting to play balls off the glass, bending low for chiquitas, and reaching back for overheads.",
     ["Use your legs: bend your knees for low balls instead of bending your back.", "Turn your hips and shoulders together on glass shots.", "Include hip and trunk moves in your warm-up."],
     "Back pain with numbness, tingling or weakness in the legs needs a doctor quickly."),
    ("knee", "Knee", 126, 204,
     "The second most reported area in padel studies. Knee sprains show up among the common injuries.",
     "Quick stops, lunges to the side glass and turning on a planted foot.",
     ["Wear padel or court shoes with the right sole: running shoes grip badly and slide.", "Split step and take small steps, so you don't lunge on one leg.", "Squats and lunges in the warm-up."],
     "A pop at the moment of injury, quick swelling, or the knee giving way."),
    ("calf", "Calf", 130, 236,
     "Calf strains appear among the common padel injuries in the studies.",
     "Sudden sprints forward to drop shots and pushing off from the back of the court.",
     ["Warm up properly: a jog, then short sprints.", "Take extra time to warm up when it's cold.", "Stop at the first sharp pain instead of playing on."],
     "Sudden sharp pain in the back of the lower leg, or you can't stand on your toes."),
    ("ankle", "Ankle and foot", 133, 268,
     "Ankle sprains and foot pain are reported in padel studies, but less often than the elbow.",
     "Changes of direction, landing on a ball on the turf, and worn or wrong shoes.",
     ["Shoes with grip for your court surface. Replace worn soles.", "Clear loose balls off your side of the court between points.", "Footwork in your warm-up: side steps and quick feet."],
     "You can't put weight on it, it looks out of shape, or there is a lot of swelling."),
]
INJ_HABITS = [
    ("wu", "I warm up for 10 to 15 minutes before I play", "warm-up.html", "warm-up timer"),
    ("build", "After a break, I build my playing time back up slowly", "", ""),
    ("shoes", "I wear padel or court shoes, not running shoes", "padel-shoes.html", "shoe finder"),
    ("grip", "My overgrip is fresh and I don't squeeze the handle", "racket-care.html", "racket care guide"),
    ("rack", "My racket weight suits me (not too heavy for my arm)", "racket-balance.html", "weight and balance decoder"),
    ("coach", "I've had a lesson or coaching on my technique", "", ""),
    ("rest", "I take rest days between hard sessions", "", ""),
    ("stop", "I stop when I feel pain instead of playing through it", "", ""),
    ("cool", "I cool down and stretch gently after playing", "", ""),
]
def _inj_fig():
    dots = "".join(f'<g class="inj-dot" data-z="{z}"><circle cx="{x}" cy="{y}" r="15" fill="#e8f84a" opacity=".18"/><circle cx="{x}" cy="{y}" r="6" fill="#e8f84a" stroke="#0b1530" stroke-width="1.5"/></g>' for z, _, x, y, *_ in INJ)
    return f'''<svg viewBox="0 0 220 300" class="wr-court inj-fig" role="img" aria-label="Simple drawing of a padel player. The dots show the body areas you can choose.">
<rect width="220" height="300" rx="14" fill="#0e2468"/>
<g fill="#1e46c8" stroke="#9cc4ea" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">
<circle cx="110" cy="30" r="16"/>
<path d="M88 56 Q110 50 132 56 L130 140 Q110 146 90 140 Z"/>
<path d="M132 64 L156 108 L166 148" fill="none" stroke-width="12"/>
<path d="M88 64 L70 108 L64 148" fill="none" stroke-width="12"/>
<path d="M100 140 L96 204 L90 268" fill="none" stroke-width="14" opacity=".85"/>
<path d="M120 140 L126 204 L133 268" fill="none" stroke-width="14"/>
</g>
<g transform="rotate(-25 172 162)" opacity=".9"><rect x="168" y="152" width="8" height="26" rx="4" fill="#e8f84a"/><ellipse cx="172" cy="200" rx="16" ry="22" fill="#e8f84a"/></g>
{dots}
</svg>'''
inj = f'''<header class="hero"><div class="wrap"><h1>Padel injuries: where it hurts and how to prevent it</h1>
<p class="lead">Tap the part of the body that worries you to see how often it shows up in padel, which moves load it and the habits that help. Then run the two-minute prevention check.</p>
{quick("The elbow is the most often reported padel injury, followed by the knee, shoulder and lower back, and most padel injuries are tendon or muscle problems, not broken bones. The habits that help most: a 10 to 15 minute warm-up, building up playing time slowly, court shoes, a relaxed grip, coaching on technique and stopping when something hurts. This page is general information, not medical advice.")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="inj">
<div>
<div class="q"><h3>Where does it hurt, or what do you want to protect?</h3><div class="opts" id="inj-zones">{"".join(f'<button class="opt" type="button" data-z="{z}" aria-pressed="false">{t}</button>' for z, t, *_ in INJ)}</div></div>
<p class="muted">You can also tap a dot on the drawing. Your choice is only kept in this browser.</p>
</div>
<aside class="result" id="inj-out" aria-live="polite"><div class="wr-svg">{_inj_fig()}</div><div id="inj-txt"><h2>Pick an area</h2><p>Choose a body area to see what padel studies report and what helps.</p></div></aside>
</div></div></section>
<script>window.INJ={json.dumps({z: {"t": t, "s": s, "m": m, "h": h, "r": r} for z, t, _, _, s, m, h, r in INJ}, ensure_ascii=False)};</script>
{AD.format("inj-mid")}
<section><div class="wrap"><div class="sh"><h2>How common are padel injuries?</h2></div><div class="grid">
<div class="card"><h3>About 3 per 1,000 hours</h3><p>A 2023 review of 8 studies with 2,022 padel players (BMJ Open Sport &amp; Exercise Medicine) found about 3 injuries per 1,000 hours of training and about 8 per 1,000 matches.</p></div>
<div class="card"><h3>Most players get one</h3><p>Between 40% and 95% of the players in those studies said they had been injured at some point. Most of the studies asked players to remember, so treat these as rough numbers.</p></div>
<div class="card"><h3>Tendons and muscles</h3><p>Most reported injuries were to tendons (like tennis elbow) or muscles (like calf strains), not bones. These are often overuse injuries that build up over time.</p></div>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:18px"><table class="mt mt-plain"><thead><tr><th scope="col">Rank</th><th scope="col">Body area</th><th scope="col">Typical problem</th></tr></thead><tbody>
<tr><td>1</td><td>Elbow</td><td>Tennis elbow (pain on the outer elbow)</td></tr>
<tr><td>2</td><td>Knee</td><td>Sprains and pain from twisting (<a href="{href("padel-knee-pain.html")}">knee pain checker</a>)</td></tr>
<tr><td>3</td><td>Shoulder</td><td>Pain from overheads (<a href="{href("padel-shoulder-pain.html")}">shoulder pain checker</a>)</td></tr>
<tr><td>4</td><td>Lower back</td><td>Back pain from twisting and bending</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Order from the 2023 review. Most players in the studies were adult club players in Spain, and study quality was low to moderate, so the review's authors call the evidence limited.</p></div></section>
<section style="padding-top:0" id="check"><div class="wrap"><div class="sh"><h2>Injury prevention check: how well do you protect yourself?</h2></div>
<div class="quiz" id="injc">
<div><div class="q"><h3>Tick every habit you already have</h3>
<ul class="check" id="injc-list">{"".join(f'<li><label><input type="checkbox" data-h="{k}"><span>{t}</span></label></li>' for k, t, _, _ in INJ_HABITS)}</ul></div>
<button class="btn sm" type="button" id="injc-reset">Start again</button></div>
<aside class="result" id="injc-out" aria-live="polite"><h2>Your habits</h2><p>Tick what you already do. Your score and the habits to add appear here.</p></aside>
</div>
<script>window.INJH={json.dumps({k: [t, href(f) if f else "", n] for k, t, f, n in INJ_HABITS}, ensure_ascii=False)};</script>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What is padel elbow, and what can you do about it?</h2></div><div class="grid">
<div class="card"><h3>What it feels like</h3><p>Pain on the outside of the elbow. It can be mild or constant, and it gets worse when you grip, lift or turn your wrist. The NHS lists tenderness and trouble fully straightening the arm as other signs.</p></div>
<div class="card"><h3>Why it happens</h3><p>The NHS describes tennis elbow as a problem with the tendons of the forearm after lots of gripping and twisting. In padel you grip and use your wrist on almost every shot.</p></div>
<div class="card"><h3>Looking after it at home</h3><p>NHS advice: rest from what makes it worse, use painkillers such as paracetamol or an anti-inflammatory gel, and use a hot or cold pack wrapped in a towel for up to 20 minutes every 2 to 3 hours. A forearm strap or brace from a pharmacy may help.</p></div>
<div class="card"><h3>When to see a GP</h3><p>If the pain has not got better after 2 weeks of rest and self-care. A GP may suggest physiotherapy if home treatment has not helped after about 6 weeks.</p></div>
<div class="card"><h3>How long it lasts</h3><p>It often gets better within a few weeks of rest, but the NHS says it can last more than a year. Coming back too fast is a common reason it returns.</p></div>
<div class="card"><h3>Does the racket matter?</h3><p>Many coaches and shops suggest a lighter, less head-heavy racket and a thicker, fresh grip for sore elbows. This makes sense but has not been proven in studies. Compare specs with the <a href="{href("racket-balance.html")}">weight and balance decoder</a>, or run the <a href="{href("padel-elbow.html")}">padel elbow arm-load check</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you prevent padel injuries?</h2></div><div class="grid">
<div class="card"><h3>1. Warm up every time</h3><p>A short jog, moving stretches, leg exercises and easy rallies. Not warming up properly is one of the common causes of sports injuries listed by NI Direct. Use the <a href="{href("warm-up.html")}">warm-up timer</a>.</p></div>
<div class="card"><h3>2. Build up slowly</h3><p>Don't go from one game a week to five. Pushing your body past your current fitness is another common cause of sports injuries.</p></div>
<div class="card"><h3>3. The right shoes</h3><p>Padel or court shoes with a sole that suits your court. Running shoes are made for straight lines, not side steps. See the <a href="{href("padel-shoes.html")}">padel shoes guide</a>.</p></div>
<div class="card"><h3>4. Learn the technique</h3><p>Coaching on the bandeja, volleys and glass shots takes load off your elbow, shoulder and back. Plan practice with the <a href="{href("drills.html")}">drills planner</a>.</p></div>
<div class="card"><h3>5. Fresh balls and grip</h3><p>Flat balls need more effort to hit and a slippery grip makes you squeeze. Check with the <a href="{href("padel-balls.html")}">dead ball checker</a>.</p></div>
<div class="card"><h3>6. Stop when it hurts</h3><p>Playing on with pain can cause more damage and slow your recovery. Rest, and get advice if it doesn't settle.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Can a padel ball hurt your eye? Should you wear glasses?</h2></div>
<p>Yes. Eye injuries are not the most common padel injury, but they can be serious, and eye doctors in Sweden and the Netherlands have warned about them. The ball weighs about 50 g, fits into the eye socket and can travel at over 100 km/h on a smash, and the bounce off the glass makes it hard to judge. Most injuries are mild, but some need surgery and a few cause lasting vision loss.</p>
<div class="tbl" style="margin-top:12px"><table><thead><tr><th>What eye doctors found</th><th>Source</th></tr></thead><tbody>
<tr><td>Padel was 20% of 255 sports eye injuries treated in a Swedish region in 2017 to 2021, and the leading cause by 2021. About 4% of the padel cases had severe, possibly long-term effects.</td><td>Swedish study, reported by NL Times (1 Oct 2026)</td></tr>
<tr><td>Three moderate padel eye injuries that all needed surgery; smashes up to 130 km/h.</td><td>University of Gothenburg, Läkartidningen (2021)</td></tr>
<tr><td>A clear rise in serious padel eye injuries in Dutch hospitals; one hospital went from about 2 a month to 2 or 3 a week.</td><td>Dutch Ophthalmological Society (NOG), Oct 2026</td></tr>
<tr><td>Goggles or a visor, worn correctly, can cut the risk of eye injury by up to 90%.</td><td>University of Gothenburg</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:14px"><div class="card"><h3>Wear sports glasses if you can</h3><p>The Dutch Ophthalmological Society now recommends sports glasses for padel, and says they matter most if you only see well with one eye. Normal glasses are not made for impact.</p></div><div class="card"><h3>Turn away from close smashes</h3><p>At the net, protect your face with the racket and turn your head when a ball is smashed at you from close range. Never stare at a ball coming straight at you.</p></div><div class="card"><h3>Careful with balls off the back glass</h3><p>Balls that come back off the wall are hard to judge. Give them space and watch them onto the racket.</p></div><div class="card"><h3>Get help fast</h3><p>Pain, blurred or lost vision, blood in the eye, flashes or a dark curtain after a hit: go to an eye emergency service the same day.</p></div></div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 28 Nov 2026: University of Gothenburg news "Major risk of eye injuries from padel, research ophthalmologists say" (22 Jun 2021, Läkartidningen case report); News-Medical (23 Jun 2021); NL Times "Dutch ophthalmologists warn of sharp rise in serious eye injuries from padel" (1 Oct 2026, Dutch Ophthalmological Society, Swedish regional study of 255 sports eye injuries 2017 to 2021). Not medical advice.</p></div></section>
<section style="padding-top:0" id="calf-strain"><div class="wrap"><div class="sh"><h2>What is a calf strain (tennis leg) in padel, and how long does it take to heal?</h2><p class="muted">A calf strain, often called "tennis leg", is a tear in the big calf muscle (the gastrocnemius), usually on the inner side of the upper calf. It is one of the most common muscle injuries in padel.</p></div>
<div class="grid">
<div class="card"><h3>Who gets it</h3><p>Mostly players in their late 30s to 50s. The ITF says calf strains often happen in the 35 to 50 age group, and Harvard Health says older, "mature" athletes are prone to it. Tight, tired or cold calves raise the risk.</p></div>
<div class="card"><h3>How it happens</h3><p>A sudden push-off: sprinting forward for a drop shot, planting the foot to change direction, or stepping back fast for a lob. The muscle contracts hard while it is being stretched.</p></div>
<div class="card"><h3>What it feels like</h3><p>Sudden sharp or burning pain in the upper calf, sometimes with a pop or snap. You usually can't play on, it hurts to stand on tiptoe, and swelling or bruising can follow.</p></div>
<div class="card"><h3>First 2 to 3 days</h3><p>Stop playing. Rest it, ice wrapped in a towel for 10 to 20 minutes several times a day, a compression bandage or sock, and keep the leg raised. Walk as pain allows. Avoid heat, alcohol, running and massage for the first 2 to 3 days.</p></div>
</div>
<div class="tbl" style="margin-top:14px"><table><thead><tr><th>How bad</th><th>Typical recovery</th><th>Source</th></tr></thead><tbody>
<tr><td>Mild (grade 1)</td><td>About 10 to 12 days; 2 to 4 weeks for a mild strain</td><td>Sports Medicine Australia; Harvard Health</td></tr>
<tr><td>Moderate (grade 2)</td><td>About 16 to 21 days; up to 12 weeks for moderate to severe</td><td>Sports Medicine Australia; Harvard Health</td></tr>
<tr><td>Complete tear (grade 3)</td><td>About 6 months if surgery is needed</td><td>Sports Medicine Australia</td></tr>
<tr><td>Calf strains overall in racket players</td><td>A few days to 6 weeks</td><td>ITF</td></tr>
</tbody></table></div>
<div class="tbl" style="margin-top:14px"><table><thead><tr><th>Step back to padel</th><th>What you do</th><th>Move on when</th></tr></thead><tbody>
<tr><td>1. Walk</td><td>Walk normally; a heel lift in your shoe can help for 1 to 2 weeks. Cycling or swimming for fitness. Gentle calf stretches, 15 to 20 seconds, 3 times</td><td>Walking is pain-free</td></tr>
<tr><td>2. Strength</td><td>Calf raises on both legs, then on one leg, then with weight</td><td>Single-leg calf raises without pain</td></tr>
<tr><td>3. Move</td><td>Quick steps, jogging, then short sprints and jumps</td><td>Sprints and side steps feel normal</td></tr>
<tr><td>4. Hit</td><td>Easy rallies, then volleys, overheads and practice points</td><td>No pain during or the next day</td></tr>
<tr><td>5. Play</td><td>The ITF suggests about 2 weeks of practice games without problems before real matches</td><td>Keep calf raises going</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">See a doctor if you can't walk on the leg, heard a pop, it isn't easing after a few days, or the pain is low down near the heel (the Achilles tendon). Harvard Health says 20% to 30% of calf strains come back without proper rehab, so finish the strength steps. Prevent it with a 10 to 15 minute <a href="{href("warm-up.html")}">warm-up</a> that ends with short sprints, regular calf raises (see the <a href="{href("padel-workout.html")}">workout builder</a>), good <a href="{href("padel-shoes.html")}">court shoes</a> and extra care on cold days.</p>
<p class="muted" style="margin-top:10px;font-size:.9rem">Sources, checked 4 Dec 2026: ITF "Calf muscle strain" injury sheet (Nov 2019: 35-50 age group, sudden contraction on a sprint, sharp or burning pain, a few days to 6 weeks, rest-ice-compression-elevation, heel lift, staged return, 2 weeks of practice matches); Harvard Health "What to do if you get tennis leg" (1 Sep 2025: planting, pivoting, pop or snap, 2-4 weeks mild, up to 12 weeks moderate to severe, 20-30% re-strain); Sports Medicine Australia "Gastrocnemius (calf) strain" fact sheet (2025: grades 10-12 days, 16-21 days, about 6 months with surgery; first aid for 48-72 hours, no heat, alcohol, running or massage). Not medical advice.</p></div></section>
<section style="padding-top:0" id="heel-pain"><div class="wrap"><div class="sh"><h2>Why does my heel hurt after padel? (plantar fasciitis)</h2><p class="muted">Pain under the heel that is worst with your first steps in the morning, or when you stand up after sitting, is most often plantar fasciitis: irritation of the thick band of tissue (the plantar fascia) that runs from the heel to the toes. A 2023 padel review in the Aspetar Sports Medicine Journal calls it a very common padel injury.</p></div>
<div class="grid">
<div class="card"><h3>Why padel causes it</h3><p>Lots of short sprints, stops and push-offs on the forefoot, often on hard courts. The Aspetar review names three main causes: too much play, too little recovery, and wrong or newly changed shoes. Padel Addict adds poor foot strike.</p></div>
<div class="card"><h3>What it feels like</h3><p>A sharp or bruised pain under the heel, worse with the first steps after rest and often easing as you warm up, then aching again after play. It usually builds up slowly rather than starting on one shot.</p></div>
<div class="card"><h3>What helps at home</h3><p>The NHS advises rest and raising the foot, an ice pack wrapped in a towel for up to 20 minutes every 2 to 3 hours, regular calf and foot stretches, cushioned shoes with good arch support, and painkillers such as ibuprofen if needed. Avoid walking barefoot on hard floors.</p></div>
<div class="card"><h3>Back on court</h3><p>Cut your padel back rather than playing through it, and build up slowly. Check your shoes are padel shoes with a cushioned, supportive sole, and replace worn ones. Padel Addict notes it heals more slowly than many injuries, so a physio is worth it if it lingers.</p></div>
</div>
<div class="tbl" style="margin-top:14px"><table><thead><tr><th>Heel pain sign</th><th>What to do (UK)</th></tr></thead><tbody>
<tr><td>Worst first thing in the morning, eases as you move</td><td>Self-care above: stretches, ice, cushioned shoes, less padel for a while</td></tr>
<tr><td>Not better after 2 weeks of self-care, or it stops daily activities</td><td>See a GP or physiotherapist</td></tr>
<tr><td>Severe pain, swelling or a pop at the back of the heel, or tingling or numbness in the foot</td><td>Get an urgent GP appointment or call <strong>NHS 111</strong>. A pop at the back of the heel can be an Achilles tendon tear: go to A&amp;E</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Simple daily stretches: a wall calf stretch (back knee straight, then bent) and rolling the sole of the foot over a cold bottle or ball. Find more in the <a href="{href("padel-cool-down.html")}">cool-down stretch timer</a>. Rolled your ankle instead? Use the <a href="{href("padel-ankle-sprain.html")}">padel ankle sprain checker</a>.</p>
<p class="muted" style="margin-top:10px;font-size:.9rem">Sources, checked 4 Dec 2026: Eirale and de Gasperis "Injuries in padel", Aspetar Sports Medicine Journal vol 12 (Mar 2023: plantar fasciitis very common in padel; overuse, poor recovery, wrong or changed footwear); Padel Addict "Fascitis plantar" (May 2021: heel pain, footwear, foot strike, stretching, slow recovery, physio); NHS "Heel pain" (rest and raise, ice up to 20 minutes every 2 to 3 hours, stretches, cushioned shoes, painkillers, see a GP after 2 weeks; urgent help for severe pain, swelling, numbness or tingling). Not medical advice.</p></div></section>
<section style="padding-top:0" id="hamstring"><div class="wrap"><div class="sh"><h2>Pulled hamstring in padel: what to do and how long it takes</h2><p class="muted">A hamstring strain is a pull or tear in the muscles at the back of the thigh. In padel it usually happens on a sudden burst: sprinting forward for a drop shot, a long lunge for a low ball, or sliding to stop.</p></div>
<div class="grid">
<div class="card"><h3>How it happens</h3><p>The ITF says the muscle is usually hurt while it lengthens under load, as in sprinting, sliding and lunging. Sports Medicine Australia lists sudden changes of direction, older age and a previous hamstring injury as proven risks.</p></div>
<div class="card"><h3>What it feels like</h3><p>Sudden pain at the back of the thigh, sometimes with a "pop". It hurts to run, jump or bend the knee against resistance. Bruising can appear within 1 to 2 days and may spread down towards the knee.</p></div>
<div class="card"><h3>First 2 to 3 days</h3><p>Stop playing. Rest with the leg raised, ice wrapped in a towel for up to 20 minutes every 2 hours, and a compression bandage. No heat, alcohol, running or massage (Sports Medicine Australia). Use crutches if walking hurts.</p></div>
<div class="card"><h3>Stop it coming back</h3><p>Going back too early is the main reason it tears again. Warm up properly, build sprint work slowly, keep the hamstrings strong and flexible, and stop when you are very tired. The ITF suggests taping the thigh for the first few games back.</p></div>
</div>
<div class="tbl" style="margin-top:14px"><table><thead><tr><th>How bad</th><th>What you notice</th><th>Time out of sport</th></tr></thead><tbody>
<tr><td>Mild (grade 1)</td><td>Tight or sore, may only show after playing; you can walk normally</td><td>About 3 weeks</td></tr>
<tr><td>Moderate (grade 2)</td><td>Sharper pain straight away, weaker, likely to limp</td><td>At least 4 to 8 weeks</td></tr>
<tr><td>Severe (grade 3)</td><td>Can't walk without pain, big bruise, may feel a gap in the muscle</td><td>Around 3 months of rehab; may need surgery</td></tr>
</tbody></table><p class="muted" style="padding:0 12px">Times from Sports Medicine Australia. Grades 1 and 2 are the most common (ITF).</p></div>
<div class="tbl" style="margin-top:14px"><table><thead><tr><th>Step back to padel</th><th>What you do</th><th>Move on when</th></tr></thead><tbody>
<tr><td>1. Settle</td><td>After the worst pain and swelling (several days to a week): walk as pain allows, cycle, gentle hamstring stretch 20 to 30 seconds, 3 times, single-leg balance</td><td>Walking is pain-free</td></tr>
<tr><td>2. Strength</td><td>Lunges, step-ups and good mornings, 2 to 3 sets of 10</td><td>No pain during or the next day</td></tr>
<tr><td>3. Speed</td><td>Slow running, then faster, turning, short sprints, then bounding and side jumps</td><td>Full-speed sprints and changes of direction feel normal</td></tr>
<tr><td>4. Hit</td><td>Easy rallies, volleys and corner-to-corner drills, then low volleys and smashes</td><td>Full drills without pain</td></tr>
<tr><td>5. Play</td><td>Practice matches; real matches after about 2 weeks of trouble-free practice (ITF)</td><td>Keep strength work going</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">See a sports doctor or physio if you can't walk without pain, heard a pop with a big bruise, or it isn't clearly better after a few days: a bad tear may need a scan. Back-of-thigh pain with tingling down the leg can come from the lower back instead; check the <a href="{href("padel-back-pain.html")}">padel back pain checker</a>. Build the base with the <a href="{href("warm-up.html")}">warm-up timer</a>, the <a href="{href("padel-workout.html")}">workout builder</a> and the <a href="{href("padel-cool-down.html")}">cool-down stretches</a>.</p>
<p class="muted" style="margin-top:10px;font-size:.9rem">Sources, checked 5 Dec 2026: ITF "Hamstring muscle strain" injury sheet (Nov 2019: sprinting, sliding and lunging; grades; first aid within 48 hours; 3-stage return with lunges, step-ups and good mornings; 2 weeks of practice matches; taping; warm-up and cool-down); Sports Medicine Australia "Hamstring strain" fact sheet (2025: risk factors, grade symptoms, about 3 weeks, 4-8 weeks and about 3 months; RICER for 48-72 hours; no heat, alcohol, running or massage; early return raises re-injury risk); HCA Healthcare UK "Hamstring injury" (sudden pain, bruising down the leg, MRI or ultrasound, surgery for severe tears). Not medical advice.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>When should you get medical help?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">What you notice</th><th scope="col">What to do</th></tr></thead><tbody>
<tr><td>You think a bone is broken, a joint looks out of place, or someone hit their head hard</td><td>Go to an emergency department straight away</td></tr>
<tr><td>Pain that has not improved after 2 weeks of rest and self-care</td><td>See a GP or doctor</td></tr>
<tr><td>Pain that comes back every time you play</td><td>See a GP or physiotherapist before it gets worse</td></tr>
<tr><td>A minor strain or knock</td><td>Stop playing, rest it, and ease back in when it feels normal</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:14px">Based on NHS and NI Direct advice for UK readers. Outside the UK, follow your local health service. This page is general information and does not replace advice from a doctor or physiotherapist.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Warm up properly</h3><p>Follow the 10 or 15 minute <a href="{href("warm-up.html")}">warm-up timer</a> before your next game.</p></div>
<div class="card"><h3>Check your racket</h3><p>Too heavy for your arm? Try the <a href="{href("padel-racket-weight.html")}">racket weight calculator</a> or the <a href="{href("racket-finder.html")}">racket finder</a>.</p></div>
<div class="card"><h3>Cool down after</h3><p>Held stretches for legs, hips, back, shoulder and forearm: the <a href="{href("padel-cool-down.html")}">cool-down stretch timer</a>.</p></div>
<div class="card"><h3>Know your load</h3><p>See how hard your games really are with the <a href="{href("padel-calories.html")}">padel calories calculator</a>.</p></div>
<div class="card"><h3>Build strength</h3><p>Legs, core, shoulder and forearm, at home or in the gym: the <a href="{href("padel-workout.html")}">padel workout builder</a>. Measure progress with the <a href="{href("padel-fitness-test.html")}">padel fitness test</a>.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Kit that takes the strain off</h3><p>Shoes with grip for your court and a fresh overgrip are the cheapest ways to look after your body. If your racket feels heavy on your arm, browse round rackets, which often have a lower balance.</p><ul class="aff-links"><li><a href="{go("padel-shoes")}" {AFF_ATTR}>Padel shoes</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li><li><a href="{go("padel-balls")}" {AFF_ATTR}>Padel balls</a></li><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li></ul>{AFF_NOTE}</div></div></section>'''
inj_faq = [
    ("What is the most common injury in padel?", "The elbow. In a 2023 review of padel studies, the elbow was the most often reported injury area, mostly tennis elbow (pain on the outer elbow), followed by the knee, shoulder and lower back."),
    ("What is padel elbow?", "Padel elbow is the name players use for tennis elbow (lateral epicondylitis): pain on the outside of the elbow from the forearm tendons, made worse by gripping and turning the wrist."),
    ("Can I keep playing padel with tennis elbow?", "It is better to rest from what makes it worse. The NHS advises rest, painkillers or gel and a hot or cold pack, and seeing a GP if it hasn't improved after 2 weeks. Playing through pain can slow recovery."),
    ("How long does padel elbow take to heal?", "It often improves within a few weeks of rest, but the NHS says tennis elbow can last more than a year. Build back up slowly when it feels better."),
    ("Is padel bad for your knees?", "Not by itself, but quick stops and turns load the knee, and knee injuries are the second most reported in padel studies. Court shoes, a proper warm-up and good footwork help."),
    ("How can I prevent padel injuries?", "Warm up for 10 to 15 minutes, build up playing time slowly, wear court shoes, keep a fresh grip and relaxed hold, get coaching on technique, take rest days and stop when you feel pain."),
    ("Can a padel ball damage your eye?", "Yes. The ball can travel over 100 km/h and fits into the eye socket. Swedish and Dutch eye doctors have reported rising padel eye injuries, some needing surgery. Sports glasses greatly cut the risk."),
    ("Should you wear glasses or goggles for padel?", "Eye doctors in the Netherlands and Sweden recommend sports glasses or goggles for padel, especially for players who only see well with one eye. University of Gothenburg doctors say correct use can cut eye-injury risk by up to 90%."),
    ("What is tennis leg in padel?", "Tennis leg is a tear in the big calf muscle, usually the inner upper calf. It happens on a sudden push-off, such as sprinting for a drop shot, and feels like a sudden sharp pain, sometimes with a pop. It is most common in players aged about 35 to 50."),
    ("How long does a calf strain from padel take to heal?", "A mild calf strain takes about 10 days to 4 weeks, a moderate one about 3 weeks to 3 months, and a complete tear that needs surgery about 6 months. Follow a staged return: walking, calf raises, jogging and sprints, then easy hitting."),
    ("Is padel bad for your lower back?", "Lower back pain is one of the four most reported problem areas in padel studies, mostly from twisting, bending low and arching for smashes. Bending your knees, turning your hips and core work help. Use the padel back pain checker for what to do."),
    ("Why does my heel hurt after padel?", "Pain under the heel that is worst with your first steps in the morning is most often plantar fasciitis, a common padel overuse injury linked to too much play, too little recovery and wrong or worn shoes. Rest, ice wrapped in a towel, calf and foot stretches and cushioned shoes help; see a GP if it isn't better after 2 weeks."),
    ("What should I do if I sprain my ankle playing padel?", "Stop playing, put on a compression bandage, use ice wrapped in a towel and keep the ankle raised for 2 to 3 days. Get it checked the same day if you can't take 4 steps, heard a crack or it looks out of shape. Use the padel ankle sprain checker for the rehab and return steps."),
    ("How long does a pulled hamstring take to heal?", "Sports Medicine Australia gives about 3 weeks out of sport for a mild strain, at least 4 to 8 weeks for a moderate one and around 3 months of rehab for a severe tear, which may need surgery. Go back in steps and play about 2 weeks of practice matches first."),
    ("Can I play padel with a pulled hamstring?", "No. Stop as soon as it happens, then rest, ice, compress and raise the leg for 2 to 3 days. Playing on or going back too early is the main reason hamstrings tear again. Return only when sprints and quick changes of direction are pain-free."),
    ("Is padel more dangerous than tennis?", "There is not enough research to say. The 2023 review found about 3 injuries per 1,000 hours of padel training, but its authors say comparisons with other racket sports should be made carefully."),
]
page("padel-injuries.html", "Padel Injuries: Elbow, Knee, Back and How to Prevent Them",
     "The most common padel injuries, from padel elbow to knee, back, calf, hamstring, ankle and heel pain: tap a body area to see what helps and how to prevent it.",
     inj, inj_faq, "Padel injuries")

# ---------------- PADEL GRIP: HOW TO HOLD A PADEL RACKET ----------------
# Sources: The Padel School "Find your padel grip" (continental base grip; change grip only at the back; use the free hand to reset),
# Padel Browser "Padel grip guide" (continental for most shots incl. volley, serve, bandeja, víbora, smash; handshake/hammer; V on top edge;
# eastern variants one bevel round for some back-court shots; too tight = forearm fatigue; tennis forehand grip mistake; wrist strap),
# Padelshop "How to hold a padel racket" (hammer, not too tight), Padel Browser grip size guide (finger-gap test, small handle -> squeeze harder,
# overgrip adds thickness), HEAD "How to place an overgrip" (overlap changes thickness, worn grip -> squeeze harder, replace at least every 2 months),
# TotalPadel "How to overgrip a padel racket" (wrap from butt cap upwards, parallel turns, 2-3 sessions for club players). Own wording.
# shot id, name, grip key, note
GRIP_SHOTS = [
    ("serve", "Serve", "c", "Use the continental grip. It lets you hit the underhand serve with a little slice and control."),
    ("ret", "Return of serve", "c", "Stay in the continental grip. The ball comes quickly and there is no time to change."),
    ("vol", "Volley (forehand or backhand)", "c", "Always continental at the net. The same grip works on both sides, so you never have to change it in a fast exchange."),
    ("band", "Bandeja", "c", "Continental. The racket face stays a little open to put slice on the ball and keep it deep."),
    ("vib", "Víbora", "c", "Continental. The grip lets the wrist and forearm add side spin as you hit across the ball."),
    ("smash", "Smash", "c", "Continental for most smashes. Keep your hand relaxed until just before contact."),
    ("glass", "Ball off the back glass", "c", "Continental. Ball after ball comes off the glass at different heights, and one grip makes every one easier."),
    ("chiq", "Chiquita and lob", "c", "Continental. Both are touch shots that need an open, steady racket face."),
    ("fh", "Forehand drive from the back", "e", "Continental is fine. Some coaches let improving players turn the hand one bevel towards the eastern forehand grip for a stronger drive from the back of the court, but only there, never at the net."),
    ("bh", "High backhand from the back", "eb", "Continental is fine. Some coaches use an eastern backhand grip (one bevel the other way) for attacking high backhands from the back. Learn the continental first."),
]
GRIP_JSON = json.dumps({s: [n, g, t] for s, n, g, t in GRIP_SHOTS}, ensure_ascii=False)
GC_ITEMS = [
    ("tight", "My forearm or hand is tired or sore after playing"),
    ("white", "I squeeze the handle hard all through the rally"),
    ("switch", "I change grip for every forehand and backhand volley"),
    ("tennis", "I hold it like a tennis forehand, with the palm under the handle"),
    ("reset", "My grip has slowly turned by the end of a long rally"),
    ("slip", "The handle feels slippery or wet"),
    ("thin", "My fingers dig into my palm and there is no gap at all"),
    ("thick", "There is a big gap between my fingers and my palm"),
    ("strap", "I don't always wear the wrist strap"),
]
GC_FIX = {
    "tight": "Relax your hold. Keep a loose hand between shots and squeeze a little more only as you hit. A tight grip tires the forearm and is linked to elbow trouble.",
    "white": "Relax your hold. Keep a loose hand between shots and squeeze a little more only as you hit. A tight grip tires the forearm and is linked to elbow trouble.",
    "switch": "Stay in the continental grip at the net. It works for forehand and backhand volleys, so you never need to change.",
    "tennis": "Move to the continental grip: a handshake on the handle with the frame edge pointing up and down. A tennis forehand grip makes volleys and balls off the glass harder.",
    "reset": "Use your free hand on the throat of the racket between shots to set the grip back to continental.",
    "slip": "Fit a new overgrip. A slippery handle makes you squeeze harder without noticing.",
    "thin": "Your handle may be too thin. Add an overgrip, or wrap the one you have with more overlap.",
    "thick": "Your handle may be too thick. Wrap the overgrip with less overlap, or take off an extra layer.",
    "strap": "Always wear the wrist strap. It stops the racket flying if it slips, and dropping it during a point loses the point.",
}
GC_JSON = json.dumps(GC_FIX, ensure_ascii=False)
HANDLE_SVG = '''<svg id="gp-svg" viewBox="0 0 220 220" role="img" aria-label="Handle seen from the bottom, with eight numbered bevels and a marker for where the V of your hand sits">
<polygon points="78,20 142,20 188,66 188,154 142,200 78,200 32,154 32,66" fill="#1e46c8" stroke="#e4eef6" stroke-width="3"/>
<polygon points="92,52 128,52 156,80 156,140 128,168 92,168 64,140 64,80" fill="#132e80" stroke="rgba(255,255,255,.25)" stroke-width="1.5"/>
<rect x="104" y="58" width="12" height="104" rx="4" fill="#9cc4ea" opacity=".55"/>
<g font-family="Onest, sans-serif" font-size="15" font-weight="700" fill="#e4eef6" text-anchor="middle">
<text x="110" y="42" id="gb1">1</text><text x="160" y="58" id="gb2">2</text><text x="176" y="115">3</text><text x="160" y="172">4</text>
<text x="110" y="190">5</text><text x="60" y="172">6</text><text x="44" y="115">7</text><text x="60" y="58" id="gb8">8</text></g>
<g id="gp-mark" transform="translate(110 110) translate(0 -97)"><path d="M0 10 L-11 -10 L11 -10 Z" fill="#e8f84a" stroke="#0b1530" stroke-width="2"/></g>
</svg>'''
grip = f'''<header class="hero"><div class="wrap"><h1>How to hold a padel racket.</h1>
<p class="lead">One grip does almost everything in padel. Find it with the steps below, tap a shot to see which grip it uses, set your grip pressure, and run the grip check to fix what is making your hand tired or the ball fly.</p>
{quick("Hold a padel racket with the continental grip: stand the racket on its edge and shake hands with the handle, like holding a hammer, so the V between your thumb and first finger sits on the top edge. Use that one grip for forehands, backhands, volleys, the serve and overheads. Put the wrist strap on first (slide the stopper down so it sits snug), hold at about half strength between shots and squeeze a little more only as you hit. If the handle feels thin, add an overgrip: one to three is normal.", "2026-12-27")}
<p class="muted" style="margin-top:12px">Jump to: <a href="#gp">shot grip finder</a> · <a href="#gw">what grip am I using?</a> · <a href="#continental">continental grip in 6 steps</a> · <a href="#grip-types">grip types</a> · <a href="#vs-tennis">padel vs tennis grip</a> · <a href="#pressure">grip pressure</a> · <a href="#size">grip size</a> · <a href="#fit">handle fit planner</a> · <a href="#strap">wrist strap</a> · <a href="#nederlands">Nederlands</a></p></div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="gp">
<div class="card">
<div class="q"><h3>Which hand do you play with?</h3><div class="seg" id="gp-hand" role="group" aria-label="Playing hand" style="background:#dfe8f7"><button type="button" data-v="r" aria-pressed="true">Right hand</button><button type="button" data-v="l" aria-pressed="false">Left hand</button></div></div>
<div class="q"><h3>Pick a shot</h3><div class="opts" id="gp-shots" role="group" aria-label="Shot">{"".join(f'<button class="opt" type="button" data-v="{s}" aria-pressed="{"true" if s == "vol" else "false"}">{e(n)}</button>' for s, n, g, t in GRIP_SHOTS)}</div></div>
<p class="muted" style="margin:0;font-size:.92rem">The drawing shows the handle from the bottom, with the racket frame standing straight up. Your choice is saved on this device.</p>
</div>
<aside class="result" id="gp-out" aria-live="polite"><h2 id="gp-h">Continental grip</h2><div class="gp-art">{HANDLE_SVG}</div><p id="gp-p"></p><p class="wr-src" id="gp-src"></p></aside>
</div></div></section>
<script>window.GRIPS={GRIP_JSON};window.GCFIX={GC_JSON};</script>
{AD.format("grip-mid")}
<section style="padding-top:10px" id="gw"><div class="wrap"><div class="sh"><h2>What grip am I using? Grip checker</h2><p class="muted">Hold your racket the way you normally do, with the frame standing straight up. Look down at your hand and find the V between your thumb and first finger. Tap the bevel it sits on, then the shot you are about to play.</p></div>
<div class="quiz"><div class="card">
<div class="q"><h3>Which hand do you play with?</h3><div class="seg" id="gw-hand" role="group" aria-label="Playing hand" style="background:#dfe8f7"><button type="button" data-v="r" aria-pressed="true">Right hand</button><button type="button" data-v="l" aria-pressed="false">Left hand</button></div></div>
<div class="q"><h3>1. Where does the V of your hand sit?</h3><div class="opts" id="gw-bev" role="group" aria-label="Bevel under the V of your hand">{"".join(f'<button class="opt" type="button" data-v="{i}" aria-pressed="{"true" if i == 1 else "false"}">{"Bevel 1 (top edge)" if i == 1 else f"Bevel {i}"}</button>' for i in range(1, 9))}</div></div>
<div class="q"><h3>2. Which shot are you playing?</h3><div class="opts" id="gw-shot" role="group" aria-label="Shot">{"".join(f'<button class="opt" type="button" data-v="{v}" aria-pressed="{"true" if v == "net" else "false"}">{e(n)}</button>' for v, n in [("net", "Volley at the net"), ("serve", "Serve or return"), ("over", "Bandeja, víbora or smash"), ("glass", "Ball off the glass"), ("fh", "Forehand drive from the back"), ("bh", "Backhand from the back")])}</div></div>
<p class="muted" style="margin:0;font-size:.92rem">Bevels are counted round from the top edge, as in the drawing: bevel 2 is the next flat side towards your palm for a right-hander. General coaching advice, not a rule. Saved on this device.</p>
</div>
<aside class="result" id="gw-out" aria-live="polite"><h2 id="gw-h">Continental grip</h2><div class="gp-art">{HANDLE_SVG.replace('id="gp-svg"', 'id="gw-svg"').replace('id="gp-mark"', 'id="gw-mark"').replace('id="gb1"', '').replace('id="gb2"', '').replace('id="gb8"', '')}</div><p id="gw-v" style="font-weight:700"></p><p id="gw-p"></p><p class="wr-src" id="gw-next"></p></aside>
</div></div></section>
<section id="continental"><div class="wrap"><div class="sh"><h2>How do you find the continental grip?</h2></div><div class="grid">
<div class="card"><span class="pill b">Step 1</span><h3 style="margin-top:10px">Stand the racket on its edge</h3><p>Hold the racket by the throat with your free hand, so the frame points straight up and down and the faces point left and right.</p></div>
<div class="card"><span class="pill b">Step 2</span><h3 style="margin-top:10px">Shake hands with it</h3><p>Put your playing hand on the handle as if you were shaking someone's hand, or holding a hammer to knock in a nail.</p></div>
<div class="card"><span class="pill b">Step 3</span><h3 style="margin-top:10px">Check the V</h3><p>Look down at your hand. The V shape between your thumb and first finger should sit on the top edge of the handle (bevel 1 in the drawing).</p></div>
<div class="card"><span class="pill b">Step 4</span><h3 style="margin-top:10px">Leave a small gap</h3><p>Wrap your fingers round. Spread them a little and keep a small gap between your palm and the handle. Don't press your palm flat on it.</p></div>
<div class="card"><span class="pill i">Step 5</span><h3 style="margin-top:10px">Strap on first</h3><p>Put the wrist strap on before you take your grip. Every padel racket has one, and many clubs ask you to wear it.</p></div>
<div class="card"><span class="pill i">Step 6</span><h3 style="margin-top:10px">Reset between shots</h3><p>After each shot, let your free hand touch the throat of the racket and turn the grip back to continental if it has moved.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Is your grip holding you back? Run the grip check</h2></div>
<div class="quiz" id="gc"><div><div class="q"><h3>Tick anything that is true for you</h3>
<ul class="check" id="gc-list">{"".join(f'<li><label><input type="checkbox" data-g="{c}"><span>{e(t)}</span></label></li>' for c, t in GC_ITEMS)}</ul></div>
<button class="btn sm" type="button" id="gc-reset">Start again</button></div>
<aside class="result" id="gc-out" aria-live="polite"><h2>Your grip check</h2><p>Tick what you notice and your fixes appear here.</p></aside>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which grip for which padel shot?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Shot</th><th scope="col">Grip</th><th scope="col">Why</th></tr></thead><tbody>
<tr><td>Serve and return</td><td>Continental</td><td>Control and a little slice</td></tr>
<tr><td>Volleys, both sides</td><td>Continental</td><td>No time to change grip at the net</td></tr>
<tr><td>Bandeja, víbora, smash</td><td>Continental</td><td>Lets you slice and spin overheads</td></tr>
<tr><td>Balls off the glass, lobs, chiquitas</td><td>Continental</td><td>Steady, open racket face</td></tr>
<tr><td>Forehand drive from the back</td><td>Continental (some coaches: eastern forehand)</td><td>Only at the back, once the basics are solid</td></tr>
<tr><td>Attacking high backhand from the back</td><td>Continental (some coaches: eastern backhand)</td><td>Only at the back, once the basics are solid</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Coaches agree the continental grip is the base. The eastern options are extras for improving players and are never used at the net. If you are in your first months of padel, keep one grip for everything.</p></div></section>
<section style="padding-top:0" id="grip-types"><div class="wrap"><div class="sh"><h2>What are the grip types in padel?</h2><p class="muted">Three grips cover padel. Bevels are the flat sides of the handle, numbered round from the top edge (bevel 1), as in the drawing above.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Grip</th><th scope="col">Where the V sits</th><th scope="col">Use it for</th></tr></thead><tbody>
<tr><td><b>Continental</b> (hammer grip)</td><td>Top edge, bevel 1</td><td>Almost every shot. Beginners use only this one</td></tr>
<tr><td><b>Eastern forehand</b></td><td>One bevel round: bevel 2 (left-handers: 8)</td><td>Forehand drives from the back, for improving players</td></tr>
<tr><td><b>Eastern backhand</b></td><td>One bevel the other way: bevel 8 (left-handers: 2)</td><td>Attacking backhands from the back, for improving players</td></tr>
<tr><td>Semi-western (tennis forehand)</td><td>Two bevels or more: bevel 3 (left-handers: 7)</td><td>Not recommended: it closes the face for volleys and balls off the glass</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Not sure which one you hold now? Use the <a href="#gw">grip checker</a> above. The Padel School tells players to change between the continental and a second grip only at the back of the court, and to use the free hand on the throat to set the grip. Padel Browser's grip guide puts the continental at about 80% of shots and advises tennis players to resist the semi-western. Never change grip at the net: there is no time.</p></div></section>
<section style="padding-top:0" id="vs-tennis"><div class="wrap"><div class="sh"><h2>Is the padel grip the same as a tennis grip?</h2><p class="muted">Partly. The continental grip is the same one tennis players use to serve and volley. The big difference is that padel uses it for almost everything.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col"></th><th scope="col">Padel</th><th scope="col">Tennis</th></tr></thead><tbody>
<tr><td>Grips in one rally</td><td>One grip for most shots (continental, about 80% of shots in one guide)</td><td>Players often change between 4 or 5 grips</td></tr>
<tr><td>Usual forehand grip</td><td>Continental. Eastern forehand only at the back, for improving players</td><td>Eastern or semi-western</td></tr>
<tr><td>Volleys and serve</td><td>Continental</td><td>Continental</td></tr>
<tr><td>Change grip at the net?</td><td>No: there is no time</td><td>Usually continental at the net too</td></tr>
<tr><td>Handle size</td><td>Most rackets come in one size; change the feel with overgrips</td><td>Numbered sizes: L0 to L5 = 4 to 4⅝ inches round</td></tr>
<tr><td>Handle limits (FIP)</td><td>20 cm long, 50 mm wide and 50 mm thick at most</td><td>Not limited in the same way</td></tr>
<tr><td>Wrist strap</td><td>Compulsory: not stretchy, 35 cm at most, worn on the wrist</td><td>None</td></tr>
<tr><td>What an overgrip adds</td><td>A little thickness, the same idea as tennis</td><td>About 1/16 inch round the handle</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Tennis players moving to padel: keep your serve and volley grip, drop the semi-western forehand, and turn the handle back to continental with your free hand after every shot. More in <a href="{href("padel-racket-for-tennis-players.html")}">padel rackets for tennis players</a> and <a href="{href("padel-vs-tennis-vs-pickleball.html")}">padel vs tennis vs pickleball</a>. Sources: FIP Rules of Padel 2026 (handle and cord limits); Padel Browser grip guide (one grip, about 80%); Pro:Direct Sport and Tennis Warehouse grip size charts (L0 to L5, overgrip about 1/16 inch).</p></div></section>
<section style="padding-top:0" id="pressure"><div class="wrap"><div class="sh"><h2>How tight should you hold a padel racket? Grip pressure meter</h2><p class="muted">Slide to how hard you hold the racket right now, on a scale where 10 is as hard as you can squeeze.</p></div>
<div class="card gpm"><label for="gpm-r"><b>My grip pressure: <span id="gpm-v">5</span> out of 10</b></label>
<input type="range" id="gpm-r" class="cal-range" min="1" max="10" step="1" value="5">
<div class="gpm-bar" aria-hidden="true"><span>Loose</span><span>Waiting</span><span>Contact</span><span>Too tight</span></div>
<p id="gpm-out" aria-live="polite"></p>
<p class="muted" style="margin:6px 0 0;font-size:.92rem">A coaching guide, not a rule. One grip guide suggests about 5 out of 10 during rallies and about 7 just at contact, then relax again. A worn overgrip and a handle that is too thin both make you squeeze harder without noticing. Gripping hard all the time locks the wrist, tires the forearm and is linked to elbow pain: see <a href="{href("padel-elbow.html")}">padel elbow</a>.</p></div></div></section>
<section style="padding-top:0" id="ready"><div class="wrap"><div class="sh"><h2>How do you hold the racket while you wait for the ball?</h2></div><div class="grid">
<div class="card"><h3>Racket up, in front</h3><p>At the net, hold the racket in front of your chest with the head up, a little above your hands. A high racket is ready for a volley on either side without a big swing.</p></div>
<div class="card"><h3>Free hand on the throat</h3><p>Rest your free hand lightly on the throat of the racket. It holds the racket steady, lets your playing hand stay loose, and resets the continental grip after every shot.</p></div>
<div class="card"><h3>At the back</h3><p>Same grip, racket a little lower and to the side the ball is coming. Turn your shoulders early. If you play an eastern grip here, the free hand turns it back to continental as you move forward.</p></div>
</div></div></section>
<section style="padding-top:0" id="size"><div class="wrap"><div class="sh"><h2>Is my padel grip too small or too big?</h2></div><div class="grid">
<div class="card"><h3>The finger test</h3><p>Take the continental grip. There should be a small gap between your fingertips and the base of your thumb, about the width of one finger of your other hand. No gap means the handle is thin; a big gap means it is thick.</p></div>
<div class="card"><h3>Too small</h3><p>If the handle is too thin, you tend to squeeze harder as the match goes on. Add an overgrip, or wrap with more overlap.</p></div>
<div class="card"><h3>Too big</h3><p>A handle that is too thick is hard to turn and hold relaxed. Wrap the overgrip with less overlap, or remove an extra layer.</p></div>
<div class="card"><h3>Overgrips change the size</h3><p>Many padel rackets come in one handle size, so players change the feel with overgrips. Each extra layer, or more overlap as you wrap, makes the handle a little thicker.</p></div>
<div class="card"><h3>Large hands or small hands?</h3><p>Players with large hands often like a thicker handle that fills the palm: add one extra overgrip. With small hands, start with the bare handle plus one thin overgrip, and wrap with little overlap. Kids should use a junior racket with a shorter, thinner handle (see <a href="{href("padel-racket-for-kids.html")}">padel rackets for kids</a>).</p></div>
</div>
<p class="muted" style="margin-top:12px">Padel rackets are not sold in numbered grip sizes like tennis rackets (L0 to L5). Red Bull's racket guide notes that most padel rackets come in one standard handle size that fits most players; Decathlon's method checks for a gap of about 0.5 cm, roughly one finger, between your fingertips and the base of your thumb.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you put on an overgrip?</h2><p class="muted">How often to change it: use the <a href="{href("padel-overgrip.html")}">overgrip change calculator</a>.</p></div>
<div class="card"><ol class="gp-steps">
<li>Pull off the old overgrip and its finishing tape.</li>
<li>Put the wrist strap on its holder so it doesn't get in the way.</li>
<li>Start at the bottom of the handle, by the butt cap. Peel the backing and stick the thin end there.</li>
<li>Turn the racket slowly and wrap up the handle, keeping each turn parallel and overlapping the last one by the same amount.</li>
<li>Stop at the top of the handle. Cut the end straight across and fix it with the finishing tape.</li>
</ol>
<p class="muted" style="margin:10px 0 0">How often to change it: brand guides range from every two or three sessions for club players to at least every two months. Change it sooner if it looks dirty, changes colour or stops feeling sticky. More on this in <a href="{href("racket-care.html")}">racket care</a>.</p></div></div></section>
<section style="padding-top:0" id="fit"><div class="wrap"><div class="sh"><h2>How many overgrips should you put on a padel racket? Handle fit planner</h2><p class="muted">Most padel rackets come in one handle size, so overgrips are how you make the handle fit your hand. Do the finger test above, then answer three questions.</p></div>
<div class="quiz"><div class="card">
<div class="q"><h3>1. Finger test: the gap between your fingertips and the base of your thumb</h3><div class="opts" id="fit-gap" role="group" aria-label="Finger gap"><button class="opt" type="button" data-v="none" aria-pressed="false">No gap, fingers dig in</button><button class="opt" type="button" data-v="ok" aria-pressed="true">About one finger wide</button><button class="opt" type="button" data-v="big" aria-pressed="false">Wider than one finger</button></div></div>
<div class="q"><h3>2. Overgrips on the handle now</h3><div class="opts" id="fit-n" role="group" aria-label="Overgrips now"><button class="opt" type="button" data-v="0" aria-pressed="false">None (base grip only)</button><button class="opt" type="button" data-v="1" aria-pressed="true">1</button><button class="opt" type="button" data-v="2" aria-pressed="false">2</button><button class="opt" type="button" data-v="3" aria-pressed="false">3 or more</button></div></div>
<div class="q"><h3>3. Anything else? (tick any)</h3><ul class="check pick" id="fit-x"><li><label><input type="checkbox" data-f="old"><span>The overgrip on top is worn, shiny or slippery</span></label></li><li><label><input type="checkbox" data-f="sq"><span>I squeeze harder as the match goes on</span></label></li><li><label><input type="checkbox" data-f="arm"><span>My forearm, wrist or elbow gets sore</span></label></li><li><label><input type="checkbox" data-f="turn"><span>The racket feels hard to turn at the net</span></label></li></ul></div>
<p class="muted" style="margin:0;font-size:.92rem">General kit advice, not a medical check. Saved on this device.</p>
</div>
<aside class="result" id="fit-out" aria-live="polite"><h2 id="fit-h">Keep your set-up</h2><p id="fit-p"></p><p class="wr-src" id="fit-s"></p></aside>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:16px"><table class="mt mt-plain"><thead><tr><th scope="col">What you notice</th><th scope="col">What to change</th><th scope="col">Typical result</th></tr></thead><tbody>
<tr><td>No gap, fingers dig into the palm</td><td>Add one overgrip, or wrap the top one with more overlap</td><td>2 overgrips is common for larger hands</td></tr>
<tr><td>About one finger of gap</td><td>Nothing. Just replace the top overgrip when it wears</td><td>1 overgrip over the base grip</td></tr>
<tr><td>Wider than one finger, hard to turn</td><td>Take one layer off, or wrap with less overlap</td><td>1 thin overgrip, little overlap</td></tr>
<tr><td>Still thin with 3 overgrips</td><td>A thicker base grip, or a racket with a thicker handle</td><td>Fewer, fresher layers</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Sources: PadelUSA (one standard handle size; start with one overgrip and add more if the handle feels thin; a handle that is too small makes you squeeze harder); PadelPoint guide to thin, medium and thick handles (one to three overgrips is most common; check for a small gap between fingertips and the base of the thumb); Padel Browser grip size guide (a standard overgrip is about 0.6 mm thick, which adds roughly 2 to 4 mm round the handle; brands set their own handle sizes, as no federation does); Decathlon (a gap of about 0.5 cm). Under the FIP rules the handle may be at most 50 mm wide and 50 mm thick.</p></div></section>
<section style="padding-top:0" id="strap"><div class="wrap"><div class="sh"><h2>How do you wear the padel wrist strap?</h2><p class="muted">Put your playing hand through the loop first, slide the stopper down until the cord sits snug round your wrist, then take the continental grip. Under the FIP Rules of Padel every racket must have a cord that is not stretchy, is 35 cm long at most and is worn on the wrist.</p></div>
<div class="grid">
<div class="card"><span class="pill b">Step 1</span><h3 style="margin-top:10px">Hand through the loop</h3><p>Hold the racket by the throat with your free hand and slide your playing hand through the loop, from the side away from the handle.</p></div>
<div class="card"><span class="pill b">Step 2</span><h3 style="margin-top:10px">Slide the stopper down</h3><p>Pull the stopper (the small ring or slider on the cord) towards your wrist until the loop sits just above the wrist bone. It should not slip over your hand.</p></div>
<div class="card"><span class="pill b">Step 3</span><h3 style="margin-top:10px">Then take your grip</h3><p>Let the cord hang behind your wrist, not wrapped round the handle, and take the continental grip. The cord should not pull on your hand when you hold the racket normally.</p></div>
<div class="card"><span class="pill i">Check</span><h3 style="margin-top:10px">Snug, not tight</h3><p>You should be able to turn your wrist freely and the cord should not leave a mark. Tingling fingers mean it is too tight.</p></div>
</div>
<div class="quiz" id="sc" style="margin-top:16px"><div class="card"><div class="q"><h3>Strap check: tick anything that is true</h3><ul class="check pick" id="sc-list"><li><label><input type="checkbox" data-s="off"><span>I don't always put the strap on</span></label></li><li><label><input type="checkbox" data-s="loose"><span>The loop can slide over my hand</span></label></li><li><label><input type="checkbox" data-s="tight"><span>It digs in or my fingers tingle</span></label></li><li><label><input type="checkbox" data-s="twist"><span>The cord twists round the handle when I take my grip</span></label></li><li><label><input type="checkbox" data-s="worn"><span>The cord is frayed, soaked or the knot is coming loose</span></label></li><li><label><input type="checkbox" data-s="long"><span>I fitted a longer or stretchy cord</span></label></li></ul></div><p class="muted" style="margin:0;font-size:.92rem">General safety and rules advice. Saved on this device.</p></div>
<aside class="result" id="sc-out" aria-live="polite"><h2 id="sc-h">Ready to play</h2><p id="sc-p"></p><p class="wr-src">Rules: FIP Rules of Padel 2026 (cord fixed to the handle, not stretchy, 35 cm at most, worn on the wrist; throwing the racket at the ball loses the point, rule 13.1(m)).</p></aside></div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:16px"><table class="mt mt-plain"><thead><tr><th scope="col">Situation</th><th scope="col">What to do</th></tr></thead><tbody>
<tr><td>You forgot to put the strap on</td><td>Put it on before the next point. Every racket must have one and the rules say it is worn on the wrist</td></tr>
<tr><td>The racket slips out and hits the ball</td><td>Throwing the racket at the ball loses the point (FIP rule 13.1(m)). The strap is there to stop this</td></tr>
<tr><td>The strap breaks during a point</td><td>Stop and tell the referee or your opponents. How it is scored can differ: at one FIP event a referee called a let the first time and a lost point after that, while some national rules give the point to the other pair. Agree it before you play</td></tr>
<tr><td>The cord is frayed, soaked or the knot is loose</td><td>Replace it. Several brands sell replacement cords, and some newer rackets have cords that clip off</td></tr>
<tr><td>You are changing the overgrip</td><td>Move the strap out of the way first and wrap the overgrip up to, not over, the cord</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Sources: FIP Rules of Padel 2026 (racket cord and rule 13.1(m)); The Padel School, "4 padel rules you probably didn't know about" (the cord is part of the equipment rules and should be worn); Padel Magazine, 16 Oct 2024 (broken strap at FIP Gold Lyon, referee comment on let vs lost point); NOX on replacing a worn safety cord; HEAD interchangeable wrist cord; Wilson detachable cords. Rules on a broken strap can vary by event, so check with the referee or organiser.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What grip mistakes do new players make?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Mistake</th><th scope="col">What happens</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Tennis forehand grip</td><td>Volleys and balls off the glass get awkward</td><td>Continental for everything</td></tr>
<tr><td>Squeezing all the time</td><td>Tired forearm, stiff wrist, sore elbow</td><td>Loose hand, firmer only at contact</td></tr>
<tr><td>Changing grip at the net</td><td>Late on fast volleys</td><td>One grip at the net</td></tr>
<tr><td>Never resetting</td><td>Grip slowly turns during a rally</td><td>Free hand on the throat after each shot</td></tr>
<tr><td>Worn or slippery overgrip</td><td>You squeeze harder without noticing</td><td>New overgrip</td></tr>
<tr><td>No wrist strap</td><td>Racket can fly, and dropping it loses the point</td><td>Strap on before you grip</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0" id="nederlands" lang="nl"><div class="wrap"><div class="sh"><h2>Hoe houd je een padel racket vast? (Nederlands)</h2><p class="muted">A short summary in Dutch for our readers in the Netherlands and Belgium.</p></div>
<div class="card"><p>Gebruik de <b>continentale grip</b>, ook wel de hamergreep genoemd. Zet het racket op de rand, zodat het blad recht omhoog staat, en geef het handvat een hand, alsof je een hamer vasthoudt. De V tussen duim en wijsvinger ligt dan op de bovenste rand van het handvat.</p>
<ul class="gp-nl"><li>Doe eerst het polskoord om je pols, en pak dan pas het handvat.</li><li>Gebruik dezelfde grip voor forehand, backhand, volley, service en smash.</li><li>Houd het racket los vast tussen de slagen (ongeveer 5 op 10) en knijp alleen bij het raken iets harder.</li><li>Leg tussen de slagen je vrije hand op de hals van het racket om de grip terug te zetten.</li><li>Te dun handvat? Wikkel er een overgrip om. Te dik? Minder overlap of een laag eraf.</li></ul></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Use the grip on court</h3><p>See the bandeja, víbora and chiquita drawn out in the <a href="{href("shots.html")}">shot library</a>, and pick the right overhead with the <a href="{href("bandeja-vs-vibora.html")}">bandeja vs víbora chooser</a>.</p></div>
<div class="card"><h3>Practise it</h3><p>Tap-ups and wall volleys build a relaxed grip. Plan a session with the <a href="{href("drills.html")}">drills planner</a>.</p></div>
<div class="card"><h3>Check your racket</h3><p>Heavy or head-heavy rackets make you squeeze more. Try the <a href="{href("racket-finder.html")}">racket finder</a> or the <a href="{href("racket-balance.html")}">balance decoder</a>.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Grip kit</h3><p>A fresh overgrip is the cheapest way to make any racket feel better in your hand. Keep a few spare in your bag.</p><ul class="aff-links"><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-rackets")}" {AFF_ATTR}>All rackets</a></li><li><a href="{go("padel-bags")}" {AFF_ATTR}>Padel bags</a></li></ul>{AFF_NOTE}</div></div></section>'''
grip_faq = [
    ("What grip do you use in padel?", "The continental grip. It is the base grip for almost every shot: serve, return, volleys on both sides, bandeja, víbora, smash and balls off the glass."),
    ("How do you find the continental grip in padel?", "Stand the racket on its edge and shake hands with the handle, like holding a hammer. The V between your thumb and first finger sits on the top edge of the handle."),
    ("Do you change grip in padel?", "Mostly no. Beginners should use the continental grip for everything. Some coaches let improving players turn the hand one bevel for some forehands or high backhands from the back of the court, but never at the net."),
    ("How do I know if my padel grip is too small?", "Take the continental grip. If your fingertips dig into your palm with no gap, or you find yourself squeezing harder as you play, the handle is probably too thin. Add an overgrip or overlap it more."),
    ("Do padel rackets come in different grip sizes?", "Usually not. Most padel rackets have one standard handle size, unlike tennis rackets sold in sizes L1 to L5. You change the thickness with overgrips: one more layer, or more overlap as you wrap, makes it thicker."),
    ("What grip size should I use for padel?", "Take the continental grip and look for a gap of about one finger (around 0.5 cm) between your fingertips and the base of your thumb. No gap: the handle is too thin, add an overgrip. A big gap: too thick, remove a layer or overlap less."),
    ("Is the padel grip the same as in tennis?", "Partly. The continental grip is the same one tennis players use to serve and volley. Tennis forehands are usually hit with an eastern or semi-western grip, but padel uses the continental for nearly everything, forehands included. Keep your tennis serve and volley grip for the whole rally."),
    ("Is the grip different for left-handed players?", "It is the same continental grip, just mirrored. If a coach tells you to turn one bevel for a forehand, a left-hander turns the other way."),
    ("What are the grip types in padel?", "Three: the continental grip (the base grip for almost every shot), the eastern forehand (one bevel round, for forehand drives from the back) and the eastern backhand (one bevel the other way, for attacking backhands from the back). The tennis semi-western grip is not recommended in padel."),
    ("How tight should I hold my padel racket?", "About half strength while you wait and move, around 5 out of 10, and a little firmer, around 7 out of 10, just as you hit. Then relax again. Squeezing at 8 or more all the time tires the forearm and is linked to elbow pain."),
    ("How should I hold the racket at the net?", "In the continental grip, in front of your chest with the racket head up, and your free hand resting lightly on the throat. From there you can volley on both sides without changing grip."),
    ("Can I use my tennis forehand grip in padel?", "It is better not to. A semi-western or western forehand grip closes the racket face, which makes volleys, low balls and balls off the glass hard. Tennis players do best switching to the continental grip for everything in their first months."),
    ("How do I know which grip I am using in padel?", "Hold the racket with the frame standing straight up and look at the V between your thumb and first finger. On the top edge (bevel 1) it is the continental grip. One bevel towards your palm is an eastern forehand grip, two is a semi-western (tennis forehand) grip, and one bevel the other way is an eastern backhand grip. The grip checker on this page names it for you."),
    ("How many overgrips should I put on a padel racket?", "Start with one over the base grip. If there is no gap between your fingertips and the base of your thumb, add a second one or wrap with more overlap. One to three overgrips is common; past that, look at a thicker base grip or a racket with a thicker handle."),
    ("How much thicker does an overgrip make a padel handle?", "A little. A standard overgrip is about 0.6 mm thick, so one more layer adds roughly 2 to 4 mm round the handle, depending on how much you overlap it. More overlap makes it thicker, less overlap thinner."),
    ("Should I take the old overgrip off before putting a new one on?", "Usually yes. Replace the worn top layer instead of wrapping over it, unless you want the handle thicker. Layers added over a slippery grip still feel slippery, and you squeeze harder without noticing."),
    ("Is there a rule about the padel racket handle?", "Yes. Under the FIP Rules of Padel the handle can be at most 20 cm long, 50 mm wide and 50 mm thick, and the racket must have a wrist cord that is not stretchy, is no longer than 35 cm and is worn on the wrist."),
    ("How do you wear a padel wrist strap?", "Put your playing hand through the loop first, slide the stopper down until the cord sits snug just above the wrist bone, then take your grip with the cord hanging behind your wrist. It should not slip over your hand or leave a mark."),
    ("Do you have to wear the wrist strap in padel?", "Yes. Under the FIP Rules of Padel every racket must have a cord fixed to the handle that is not stretchy and no longer than 35 cm, and it must be worn on the wrist. Many clubs ask for it too, because a racket that flies out can hurt someone."),
    ("What happens if your padel wrist strap breaks during a point?", "Stop and tell the referee or your opponents. Scoring can differ: a referee at an FIP event said it is a let the first time and a lost point after that, while some national rules give the point to the other pair. In a friendly match, agree it before you start."),
    ("Can you throw your racket at the ball in padel?", "No. If you throw the racket and it hits the ball, you lose the point (FIP rule 13.1(m)). That is one reason the wrist strap must be worn."),
    ("Hoe houd je een padel racket vast?", "Met de continentale grip (hamergreep): zet het racket op de rand en geef het handvat een hand, alsof je een hamer vasthoudt. De V tussen duim en wijsvinger ligt op de bovenste rand. Gebruik deze grip voor bijna elke slag, doe eerst het polskoord om en houd het racket los vast tussen de slagen."),
]
page("padel-grip.html", "How to Hold a Padel Racket: Padel Grip Guide + Grip Checker",
     "How to hold a padel racket: the continental grip in 6 steps, a grip checker, padel vs tennis grip, how tight to hold it and how many overgrips to use.",
     grip, grip_faq, "Padel grip")

# ---------------- OVERHEADS: BANDEJA vs VIBORA vs SMASH ----------------
OH_SHOTS = {
    "smash": {"h": "Flat smash", "what": "An easy, high ball close to the net is the one time to hit an overhead hard.",
              "how": ["Turn sideways and point your free hand at the ball.", "Hit it in front of you with your arm fully stretched, like a tennis serve.", "Aim down into the space between the two players or at their feet. Placement first, then pace."],
              "aim": "Down into the gap or at their feet", "after": "Stay at the net. If they get it back, it will usually be a weak ball."},
    "vibora": {"h": "Víbora", "what": "The attacking version of the bandeja. You are close enough and balanced enough to hurt them, but the ball is not easy enough to smash.",
               "how": ["Take the ball a little later and lower than a bandeja, as it starts to drop.", "Swing more firmly and add side spin, brushing round the side of the ball.", "Aim at the side glass or the corner, so the ball kicks sideways and stays low."],
               "aim": "Side glass or the corner", "after": "Move back to the net with your partner. A víbora that is too short or too hard out of position gives them the attack."},
    "bandeja": {"h": "Bandeja", "what": "The safe overhead that keeps your team at the net. It is about control and depth, not winning the point.",
                "how": ["Turn sideways with the racket up beside your head, like carrying a tray.", "Meet the ball at about eye height and swing forwards and across your body, not straight down. This puts slice on it.", "Keep the pace low and send it deep, past their service line, so it bounces low off their back glass."],
                "aim": "Deep, past their service line", "after": "Use the swing to walk forward and get level with your partner at the net again."},
    "glass": {"h": "Let it go to the glass", "what": "The ball will go over you, or you can't get behind it. Running backwards for an overhead is how most bad overheads happen.",
              "how": ["Call it early (\"mine\" or \"yours\") and turn to follow the ball to your back glass.", "Let it bounce on the ground, hit the glass and come back to you.", "Lob it back high and deep if they are at the net. If it comes off the glass high and you are a confident player, an attacking shot as it drops (a bajada) is an option."],
              "aim": "High and deep over them, if they are at the net", "after": "If your lob goes deep over them, move up together and take the net back."},
}
OH_JSON = json.dumps(OH_SHOTS, ensure_ascii=False)
def ohq(name, title, opts, on):
    b = "".join(f'<button type="button" class="opt" data-v="{val}" aria-pressed="{"true" if val == on else "false"}">{e(lab)}</button>' for val, lab in opts)
    return f'<div class="q"><h3>{e(title)}</h3><div class="opts" data-oh="{name}" role="group" aria-label="{e(title)}">{b}</div></div>'
OHQ = [
    ("pos", "1. Where are you when you hit it?", [("near", "Close to the net"), ("mid", "Around the service line"), ("deep", "Near my back glass")], "mid"),
    ("ball", "2. How is the ball coming?", [("easy", "High and slow, I'm under it"), ("hard", "I'm stretching or moving back"), ("over", "It will go over my head")], "easy"),
    ("opp", "3. Where are your opponents?", [("back", "At the back"), ("net", "At the net or coming in")], "back"),
    ("lvl", "4. How long have you played?", [("new", "Under a year"), ("imp", "A year or more"), ("conf", "I'm confident overhead")], "new"),
]
OH_SVG = '''<svg class="wr-court" id="oh-svg" viewBox="0 0 440 240" role="img" aria-label="Top view of a padel court. Your side is on the left. The dot shows where you are, the yellow area shows where to aim.">
<rect x="20" y="20" width="400" height="200" rx="6" fill="#1e46c8"/>
<rect x="20" y="20" width="400" height="200" rx="6" fill="none" stroke="#9cc4ea" stroke-width="6" opacity=".8"/>
<path d="M81 20v200M359 20v200M81 120h278" stroke="#fff" stroke-width="2" opacity=".85"/>
<path d="M220 14v212" stroke="#e4eef6" stroke-width="5"/>
<rect id="oh-zone" x="370" y="40" width="44" height="160" rx="8" fill="#e8f84a" opacity=".45"/>
<path id="oh-path" d="M90 130 Q250 20 392 120" fill="none" stroke="#e8f84a" stroke-width="2.5" stroke-dasharray="5 5"/>
<circle id="oh-me" cx="90" cy="130" r="9" fill="#e8f84a" stroke="#0b1530" stroke-width="2"/>
<circle id="oh-p" cx="90" cy="70" r="7" fill="#9fd8ff" stroke="#0b1530" stroke-width="1.5"/>
<circle class="oh-op" cx="390" cy="70" r="8" fill="#ff9b78" stroke="#0b1530" stroke-width="1.5"/>
<circle class="oh-op" cx="390" cy="170" r="8" fill="#ff9b78" stroke="#0b1530" stroke-width="1.5"/>
<g font-family="Onest, sans-serif" font-size="12" font-weight="700" fill="#e4eef6"><text x="30" y="236">Your side</text><text x="410" y="236" text-anchor="end">Their side</text></g>
</svg>'''
OHC = {
    "bandeja": {"y": 88, "x": 150, "fy": 150, "fx": 72, "ball": "The back and underneath of the ball, with an open face", "h": "Around eye height, beside and a little in front of you", "sw": "Forward and across the body, high to low. A short, calm swing.", "fin": "Low across your body, weight moving forward to the net", "sp": "Slice (backspin), so it stays low off their back glass"},
    "vibora": {"y": 78, "x": 154, "fy": 104, "fx": 78, "ball": "The outside of the ball (the right side for a right-hander), going round it", "h": "Between face height and the top of your head, a little in front", "sw": "Wider and more rotational: throw the racket head sideways through the ball", "fin": "Across to the other shoulder as your body turns", "sp": "Side spin plus slice, so it skids low and sideways after the bounce"},
    "smash": {"y": 28, "x": 140, "fy": 180, "fx": 86, "ball": "The back and top of the ball, face square to the target", "h": "As high as you can reach, arm fully stretched, in front of you", "sw": "Up and down, like a tennis serve", "fin": "Down past your opposite leg", "sp": "Little or none on a flat smash"},
}
OHC_JSON = json.dumps(OHC, ensure_ascii=False)
OHC_SVG = '''<svg id="ohc-svg" viewBox="0 0 240 200" role="img" aria-label="Side view of a right-handed player. The yellow ball shows the contact height for the chosen overhead, the dashed line shows the swing finish." style="width:100%;max-width:340px;display:block;margin:0 auto">
<rect x="0" y="0" width="240" height="200" rx="12" fill="#0b1530"/>
<path d="M0 190h240" stroke="#9cc4ea" stroke-width="2" opacity=".6"/>
<path d="M20 84h200" stroke="#e8f84a" stroke-width="1" stroke-dasharray="3 5" opacity=".35"/><text x="222" y="80" font-family="Onest, sans-serif" font-size="9" fill="#e4eef6" text-anchor="end" opacity=".7">eye height</text>
<g stroke="#e4eef6" stroke-width="6" stroke-linecap="round" fill="none"><path d="M100 110v40M100 150l-14 38M100 150l14 38M100 112l-22 26"/></g>
<circle cx="100" cy="86" r="13" fill="#e4eef6"/>
<path id="ohc-arm" d="M100 112L150 62" stroke="#e4eef6" stroke-width="6" stroke-linecap="round"/>
<path id="ohc-fin" d="M150 62Q150 130 70 150" fill="none" stroke="#9fd8ff" stroke-width="2.5" stroke-dasharray="5 5"/>
<circle id="ohc-ball" cx="156" cy="85" r="7" fill="#e8f84a" stroke="#0b1530" stroke-width="1.5"/>
</svg>'''
oh = f'''<header class="hero"><div class="wrap"><h1>Bandeja vs víbora: which padel overhead, and how to hit it</h1>
<p class="lead">A lob is coming. Do you smash it, play a bandeja, try a víbora or let it go to the glass? Answer four quick questions and see the shot, how to hit it and where to aim, drawn on the court.</p>
{quick("A bandeja is a slow, sliced padel overhead hit deep to keep your team at the net; a víbora is a faster overhead hit round the outside of the ball with side spin, to attack the corner. Play the bandeja when you are further back or off balance, the víbora when the lob is shorter and you are balanced, and smash only easy balls close to the net. If the lob will go over you, let it come off your back glass and lob back. The bandeja is the overhead pros use most: about 56% of men's and 69% of women's overheads in one study of pro finals.", "26 Dec 2026")}
<p class="muted" style="margin-top:12px">Jump to: <a href="#oh">overhead chooser</a> · <a href="#overhead-types">all 6 overheads</a> · <a href="#contact">contact point</a> · <a href="#middle">who takes the middle lob</a> · <a href="#how-to-hit-a-bandeja">how to hit a bandeja</a> · <a href="#how-to-hit-a-vibora">how to hit a víbora</a> · <a href="#rules">overhead rules</a></p></div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="oh">
<div class="card">
{"".join(ohq(*x) for x in OHQ)}
<p class="muted" style="margin:0;font-size:.92rem">General coaching advice, not a rule. Your answers are saved on this device.</p>
</div>
<aside class="result" id="oh-out" aria-live="polite"><div class="wr-svg">{OH_SVG}</div><h2 id="oh-h">Bandeja</h2><p id="oh-p1"></p><ul class="b-why" id="oh-how"></ul><p id="oh-aim"></p><p class="wr-src" id="oh-why"></p></aside>
</div></section>
<script>window.OHS={OH_JSON};</script>
{AD.format("overhead-mid")}
<section><div class="wrap"><div class="sh"><h2>What is the difference between a bandeja and a víbora?</h2></div><div class="grid">
<div class="card"><span class="pill b">Bandeja</span><h3 style="margin-top:10px">Control, to keep the net</h3><p>Bandeja means tray in Spanish. It started as the answer to the lob: a way to stay at the net when a smash is too risky. It is slow, sliced and deep. Coaches call it a defensive shot.</p></div>
<div class="card"><span class="pill a">Víbora</span><h3 style="margin-top:10px">Spin, to attack</h3><p>Víbora means viper. It grew out of the bandeja but is hit harder, with side spin, so the ball skids off the side glass. It can win points, but it is riskier.</p></div>
<div class="card"><span class="pill i">Smash</span><h3 style="margin-top:10px">Power, to finish</h3><p>The smash is close to a tennis serve. It is the shot new players reach for most, but in padel it only pays on easy balls near the net. A hard smash from deep often bounces off the glass into the other pair's hands.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Bandeja vs víbora vs smash at a glance</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col"></th><th scope="col">Bandeja</th><th scope="col">Víbora</th><th scope="col">Flat smash</th></tr></thead><tbody>
<tr><td>Main job</td><td>Keep the net</td><td>Attack, set up a winner</td><td>Win the point</td></tr>
<tr><td>Where you hit from</td><td>Further back, or off balance</td><td>Around the service line, balanced</td><td>Close to the net</td></tr>
<tr><td>Contact point</td><td>About eye height, beside you</td><td>A little later, as the ball drops</td><td>High and in front, arm stretched</td></tr>
<tr><td>Swing</td><td>Forward and across the body</td><td>Wider and firmer, with wrist</td><td>Up and down, like a serve</td></tr>
<tr><td>Spin</td><td>Slice (backspin)</td><td>Side spin and slice</td><td>Little or none</td></tr>
<tr><td>Pace</td><td>Low</td><td>Medium to high</td><td>High</td></tr>
<tr><td>Aim</td><td>Deep, past their service line</td><td>Side glass or the corner</td><td>Down into the gap or their feet</td></tr>
<tr><td>Risk</td><td>Low</td><td>Medium</td><td>High from deep, low from close</td></tr>
<tr><td>Grip</td><td colspan="3">Continental for all three (see <a href="{href("padel-grip.html")}">how to hold a padel racket</a>)</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Coaching guides describe the spin in slightly different words: some call bandeja spin backspin, others slice or underspin, and some say it can be flat. They all agree it is slower and more controlled than a víbora.</p></div></section>
<section style="padding-top:0" id="overhead-types"><div class="wrap"><div class="sh"><h2>What are the types of overhead in padel?</h2><p class="muted">The bandeja and víbora are two of six overheads you will hear about. Here is what each one is for, where you meet the ball and how often pros use it.</p></div>
<div class="tbl"><table><thead><tr><th scope="col">Overhead</th><th scope="col">When you play it</th><th scope="col">Contact and spin</th><th scope="col">Aim</th><th scope="col">Pro share (men / women)</th></tr></thead><tbody>
<tr><th scope="row">Bandeja</th><td>Lob you can reach but not smash; keep the net</td><td>About eye or shoulder height, beside you; slice</td><td>Deep, past their service line</td><td>56% / 69%</td></tr>
<tr><th scope="row">Víbora</th><td>Shorter lob, you are balanced</td><td>A little further in front, on the outside of the ball; side spin</td><td>Corner or side glass after the bounce</td><td>Not counted on its own</td></tr>
<tr><th scope="row">Gancho</th><td>Lob that drifts slightly behind you or over your non-hitting shoulder</td><td>Reach up and hook across the ball; little pace</td><td>Deep or at their feet (coaches differ)</td><td>Not counted on its own</td></tr>
<tr><th scope="row"><a href="{href("padel-smash.html")}">Flat smash</a></th><td>Easy, high ball close to the net</td><td>High and in front, arm stretched; little spin</td><td>Down into the gap or their feet</td><td>27% / 17%</td></tr>
<tr><th scope="row">Topspin smash (kick, rulo, x3, x4)</th><td>Short lob when you can hit hard; strong players</td><td>High, brushing up and over the ball; topspin</td><td>Bounce high off their glass, or out of the court</td><td>10% / 5%</td></tr>
<tr><th scope="row"><a href="{href("padel-back-glass.html")}">Bajada</a></th><td>Lob went past you; it comes off your back glass high</td><td>As the ball drops after the glass; drive through it</td><td>Deep or at the feet of the net player</td><td>8% / 9%</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:18px">
<div class="card"><h3>Start with two</h3><p>Over 1 in 2 pro overheads is a bandeja. Learn the bandeja and the easy flat smash first. Add the víbora once your bandeja lands deep most of the time.</p></div>
<div class="card"><h3>Names that differ</h3><p>Coaches use gancho and rulo in slightly different ways. Most agree the gancho is a soft overhead on a lob that has gone a little past you, and the rulo is a topspin overhead with a lot of wrist.</p></div>
<div class="card"><h3>Not sure which to play?</h3><p>Use the <a href="#oh">overhead chooser</a> above, or see every shot drawn on court in the <a href="{href("shots.html")}">shot library</a>.</p></div>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Shares: Sánchez-Alcaraz et al., <i>International Journal of Environmental Research and Public Health</i>, 2020, 17(19), 7027 (<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7579567/" rel="noopener">study</a>), professional finals, rounded; the study does not list the víbora or gancho on their own. Shot descriptions in our own words from Padel Browser "Complete guide to padel shots" (Jun 2026), Bounce "Padel shots" (Jul 2026), Minter Dial "The overhead in padel" (Mar 2026) and an LTA ClubSpark club article on the gancho (all read 26 Dec 2026). Full smash guide with x3 and x4: <a href="{href("padel-smash.html")}">how to smash in padel</a>.</p></div></section>
<section style="padding-top:0" id="contact"><div class="wrap"><div class="sh"><h2>Where do you hit the ball on a bandeja and a víbora?</h2><p class="muted">The biggest difference is the contact: under and behind the ball for a bandeja, round the outside of it for a víbora. Tap a shot to compare.</p></div>
<div class="quiz"><div class="card">
<div class="opts" data-ohc="shot" role="group" aria-label="Choose an overhead"><button type="button" class="opt" data-v="bandeja" aria-pressed="true">Bandeja</button><button type="button" class="opt" data-v="vibora" aria-pressed="false">Víbora</button><button type="button" class="opt" data-v="smash" aria-pressed="false">Flat smash</button></div>
<div style="margin-top:14px">{OHC_SVG}</div>
<p class="muted" style="margin:10px 0 0;font-size:.9rem">Right-handed player seen from the side, facing the net on the right. Yellow: where you meet the ball. Dashed blue: where the swing finishes.</p></div>
<aside class="result" id="ohc" aria-live="polite"><span class="pill b">Contact</span><h2 id="ohc-h" style="margin-top:10px">Bandeja</h2><dl class="b-why" id="ohc-dl" style="margin:0"></dl></aside></div>
<script>window.OHC={OHC_JSON};</script>
<p class="muted" style="margin-top:12px;font-size:.9rem">Coaches don't all give the same víbora contact height: some say face height, others the top of the head. Both agree it is lower than a smash and higher than a bandeja. Use the continental grip for all three.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>When should you smash in padel?</h2></div><div class="grid">
<div class="card"><h3>Yes: close and easy</h3><p>You are near the net, the ball is high and slow, and you are already under it. Hit down into the space between them.</p></div>
<div class="card"><h3>Careful: from the service line</h3><p>From here a flat smash often bounces off their back glass and comes back as an easy ball. A bandeja or víbora is usually the better pick.</p></div>
<div class="card"><h3>No: deep or moving back</h3><p>If you are near your own back glass, or running backwards, a smash is a guess. Play a bandeja, or let the ball go to the glass.</p></div>
<div class="card"><h3>Smashing out of the court</h3><p>Strong players sometimes smash so the ball bounces out over the side wall (often called por 3) or the back wall. That needs a lot of power and, on courts that allow it, the other pair may run out to play it. Read <a href="{href("out-of-court-play.html")}">out-of-court play rules</a> and <a href="{href("padel-smash.html")}">how to hit an x3 or x4 smash</a>.</p></div>
</div></div></section>
<section style="padding-top:0" id="middle"><div class="wrap"><div class="sh"><h2>Who takes the overhead down the middle?</h2><p class="muted">For two right-handers, a lob down the middle is usually the left-side player's ball, because the middle is on their forehand. Set up your pair and the lob to see whose ball it is and what to play.</p></div>
<div class="quiz"><div class="card">
<div class="q"><h3>1. Which side do you play?</h3><div class="opts" data-ohw="side" role="group" aria-label="1. Which side do you play?"><button type="button" class="opt" data-v="left" aria-pressed="true">Left side</button><button type="button" class="opt" data-v="right" aria-pressed="false">Right side</button></div></div><div class="q"><h3>2. Your hand</h3><div class="opts" data-ohw="me" role="group" aria-label="2. Your hand"><button type="button" class="opt" data-v="R" aria-pressed="true">Right-handed</button><button type="button" class="opt" data-v="L" aria-pressed="false">Left-handed</button></div></div><div class="q"><h3>3. Your partner's hand</h3><div class="opts" data-ohw="pt" role="group" aria-label="3. Your partner's hand"><button type="button" class="opt" data-v="R" aria-pressed="true">Right-handed</button><button type="button" class="opt" data-v="L" aria-pressed="false">Left-handed</button></div></div><div class="q"><h3>4. Where is the lob going?</h3><div class="opts" data-ohw="lob" role="group" aria-label="4. Where is the lob going?"><button type="button" class="opt" data-v="mine" aria-pressed="false">Over me, near my side wall</button><button type="button" class="opt" data-v="mid" aria-pressed="true">Down the middle</button><button type="button" class="opt" data-v="his" aria-pressed="false">Over my partner</button></div></div><div class="q"><h3>5. How are you placed?</h3><div class="opts" data-ohw="bal" role="group" aria-label="5. How are you placed?"><button type="button" class="opt" data-v="ok" aria-pressed="true">Balanced, I can get under it</button><button type="button" class="opt" data-v="back" aria-pressed="false">Moving back or stretched</button></div></div><p class="muted" style="margin:0;font-size:.92rem">General coaching advice, not a rule. Agree your calls with your partner before the match.</p>
</div>
<aside class="result" id="ohw" aria-live="polite"><span class="pill b">Whose ball?</span><h2 id="ohw-h" style="margin-top:10px"></h2><p id="ohw-p"></p><p id="ohw-c"></p></aside></div>
<div class="tbl" style="margin-top:18px"><table><thead><tr><th scope="col">Your pair (left side + right side)</th><th scope="col">Lob down the middle</th><th scope="col">Why</th></tr></thead><tbody>
<tr><td>Right-hander + right-hander</td><td>Left-side player</td><td>The middle is on their forehand; for the right-side player it is the backhand</td></tr>
<tr><td>Left-hander + left-hander</td><td>Right-side player</td><td>The same thing mirrored</td></tr>
<tr><td>Right-hander left + left-hander right</td><td>Either: decide before you play</td><td>Both have the forehand in the middle; usually the one further forward and balanced calls it</td></tr>
<tr><td>Left-hander left + right-hander right</td><td>The better placed player, often off the glass</td><td>Both have the backhand in the middle, so a safe bandeja or letting it reach the glass is common</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Based on Padel Browser "Left side vs right side in padel" (Sep 2026: a lob down the middle is the left-side player's ball, on the forehand) and Minter Dial "The overhead in padel" (Mar 2026: a mid-court lob over the right-side player's left shoulder "may well be a ball for your partner"), read 26 Dec 2026. Calls to use: <a href="{href("padel-communication.html")}">partner calls and the middle ball</a>. Which side suits you: <a href="{href("which-side-padel.html")}">left or right side quiz</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What overhead mistakes do new players make?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Mistake</th><th scope="col">What happens</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Smashing every lob</td><td>The ball comes back off the glass and they attack you</td><td>Smash only easy balls near the net</td></tr>
<tr><td>Bandeja hit too hard</td><td>You can't recover to the net in time</td><td>Slow it down, aim deep</td></tr>
<tr><td>Bandeja too short</td><td>It sits up for them to attack</td><td>Land it past their service line</td></tr>
<tr><td>Víbora when off balance</td><td>Errors, or a weak ball they can punish</td><td>Bandeja instead</td></tr>
<tr><td>Running backwards to hit</td><td>Late contact, ball into the net or out</td><td>Turn sideways early, or let it go to the glass</td></tr>
<tr><td>Staying back after the shot</td><td>A gap opens between you and your partner</td><td>Walk forward to the net together</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0" id="how-to-hit-a-bandeja"><div class="wrap"><div class="sh"><h2>How do you hit a bandeja, step by step?</h2><p class="muted">Think of it as half overhead, half forehand volley: controlled, sliced and deep.</p></div>
<div class="grid">
<div class="card"><span class="pill b">Step 1</span><h3 style="margin-top:10px">Turn side-on early</h3><p>The moment you see the lob, turn your body to face the side wall and move back with small side steps. Never run backwards facing the net.</p></div>
<div class="card"><span class="pill b">Step 2</span><h3 style="margin-top:10px">Racket up like a tray</h3><p>Lift the racket above your head with the face open, as if you were carrying a tray or plate. Use the continental grip. Point your free hand at the ball.</p></div>
<div class="card"><span class="pill b">Step 3</span><h3 style="margin-top:10px">Contact at eye height</h3><p>Let the ball drop to about eye height, in front of you and to the side. Higher than that is smash territory; lower and it goes into the net.</p></div>
<div class="card"><span class="pill b">Step 4</span><h3 style="margin-top:10px">Swing high to low, across</h3><p>Brush down and across the back of the ball so it gets slice (backspin). The racket finishes across your body, not straight down by your leg.</p></div>
<div class="card"><span class="pill b">Step 5</span><h3 style="margin-top:10px">Aim deep, not hard</h3><p>Use little power. Land the ball past their service line so it stays low off the back glass. Slow and deep beats fast and short.</p></div>
<div class="card"><span class="pill b">Step 6</span><h3 style="margin-top:10px">Walk back to the net</h3><p>Let the swing carry your weight forward and move back up, level with your partner. Keeping the net is the whole point of the shot.</p></div>
</div>
<div class="quiz" style="margin-top:18px"><div class="card"><h3>Bandeja fault fixer: what goes wrong?</h3><div class="opts" data-bjf="miss" role="group" aria-label="What goes wrong with your bandeja?">
<button type="button" class="opt" data-v="net" aria-pressed="true">Into the net</button><button type="button" class="opt" data-v="long" aria-pressed="false">Too long, too hard</button><button type="button" class="opt" data-v="short" aria-pressed="false">Sits up short</button><button type="button" class="opt" data-v="late" aria-pressed="false">Always late</button><button type="button" class="opt" data-v="stuck" aria-pressed="false">I stay back</button><button type="button" class="opt" data-v="arm" aria-pressed="false">It hurts my arm</button></div>
<p class="muted" style="margin-top:12px">Practise with the "defend the net" game: the pair at the back lobs, the net pair must land every bandeja past the service line. First to 10.</p></div>
<aside class="result" id="bjf" aria-live="polite"><span class="pill b">Fix</span><h2 id="bjf-h" style="margin-top:10px"></h2><p id="bjf-p"></p></aside></div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Technique points in our own words, based on LTA Padel "Overheads: the bandeja and the smash" (checked 27 Nov 2026: side-on turn, racket held like a plate, contact around eye height, high-to-low swing across the body for slice, low power, move back to the net, "defend the net" drill) and common coaching advice. More fixes for every shot: <a href="{href("fix-my-padel.html")}">fix my padel</a>. Sore arm: <a href="{href("padel-elbow.html")}">padel elbow</a>.</p></div></section>
<section style="padding-top:0" id="how-to-hit-a-vibora"><div class="wrap"><div class="sh"><h2>How do you hit a víbora, step by step?</h2><p class="muted">Learn it after your bandeja is reliable. It uses the same set-up, with a faster, rounder swing.</p></div>
<div class="grid">
<div class="card"><span class="pill a">Step 1</span><h3 style="margin-top:10px">Pick the right ball</h3><p>A lob that lands a little short, around the service line, when you are balanced and moving forward. If you are stretching or going back, play a bandeja instead.</p></div>
<div class="card"><span class="pill a">Step 2</span><h3 style="margin-top:10px">Same set-up as a bandeja</h3><p>Turn fully side-on with small side steps. Elbow at about shoulder height, racket up behind your head, continental grip.</p></div>
<div class="card"><span class="pill a">Step 3</span><h3 style="margin-top:10px">Let it drop a little</h3><p>Meet the ball slightly in front of you as it falls, lower than a smash: somewhere between face height and the top of your head.</p></div>
<div class="card"><span class="pill a">Step 4</span><h3 style="margin-top:10px">Go round the outside</h3><p>Hit the outside of the ball (the right side for a right-hander) and swing sideways through it. This gives the side spin that makes the ball skid low.</p></div>
<div class="card"><span class="pill a">Step 5</span><h3 style="margin-top:10px">Rotate and finish high</h3><p>Turn your body and let the racket finish across towards your other shoulder. If it finishes low by your stomach, you hit a smash.</p></div>
<div class="card"><span class="pill a">Step 6</span><h3 style="margin-top:10px">Aim for the corner, then close in</h3><p>Aim deep, into the corner or the side glass after the bounce, at about 70% pace. Then move back to the net with your partner.</p></div>
</div>
<div class="card" style="margin-top:18px;padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Víbora mistake</th><th scope="col">What happens</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Contact too high</td><td>It turns into a flat smash with no spin</td><td>Let the ball drop a little more</td></tr>
<tr><td>Contact too low</td><td>No pace, or into the net</td><td>Meet it in front, not beside your hip</td></tr>
<tr><td>Facing the net</td><td>The racket can't go round the ball</td><td>Turn fully side-on before you swing</td></tr>
<tr><td>Going for a winner every time</td><td>Errors into the glass or net</td><td>Hit at about 70% and aim for depth</td></tr>
<tr><td>Víbora from deep or off balance</td><td>A short ball they can attack</td><td>Bandeja, or let it go to the glass</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Technique points in our own words, based on Padel Browser "How to hit a víbora in padel" (6 May 2026), NOX "How to hit the víbora shot in padel", The Padel School "The víbora technique" and HEAD "Beginner's guide to padel shots" (all read 10 Dec 2026). Sources differ on whether the free hand should point at the ball; use whatever helps you turn side-on.</p></div></section>
<section style="padding-top:0" id="rules"><div class="wrap"><div class="sh"><h2>Bandeja and víbora rules: what is allowed?</h2><p class="muted">Aiming "at the side glass" only works after the bounce. The calls that come up most on overheads, from the FIP Rules of Padel (in force 1 Jan 2026).</p></div>
<div class="tbl"><table><thead><tr><th scope="col">What happens on your overhead</th><th scope="col">Call</th><th scope="col">FIP rule</th></tr></thead><tbody>
<tr><td>It bounces on their side, then hits their side or back glass</td><td>In play: they may return it off the wall before it bounces again</td><td>12.3, 14.1(c)</td></tr>
<tr><td>It hits their glass or fence before bouncing on their ground</td><td>Out: you lose the point</td><td>13.1(g)</td></tr>
<tr><td>It bounces and goes out over the back wall</td><td>Your point on every court</td><td>13.1(e)</td></tr>
<tr><td>It bounces and leaves over the side wall or through a door</td><td>Your point, unless out-of-court play is on and they reach it before its 2nd bounce outside</td><td>13.1(d), 13.1(e), 16</td></tr>
<tr><td>Your racket or body touches the net during the swing</td><td>You lose the point</td><td>13.1(a)</td></tr>
<tr><td>You hit the ball before it has crossed the net to your side</td><td>You lose the point</td><td>13.1(f)</td></tr>
<tr><td>It clips the net in the rally and drops over</td><td>In play</td><td>14.1(e)</td></tr>
<tr><td>It bounces, kicks off their glass and spins back over the net</td><td>In play: they may reach over the net to play it, if they touch nothing</td><td>14.1(g)</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Every wall call: <a href="{href("wall-rules.html")}">padel wall rules</a>. Net touches and reaching over: <a href="{href("net-rules.html")}">net rules</a>. All the rules: <a href="{href("rules.html")}">padel rules</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do you practise overheads?</h2></div><div class="grid">
<div class="card"><h3>Bandeja to a target</h3><p>A partner feeds lobs from the other side. Every bandeja must land past their service line. Count how many in a row you can make.</p></div>
<div class="card"><h3>Bandeja, then back to the net</h3><p>After each bandeja, touch the net area with your racket before the next feed. It builds the habit of moving forward.</p></div>
<div class="card"><h3>One shot per session</h3><p>Spend 10 to 15 minutes on one overhead before mixing them. Filming yourself on a phone shows if you are turning sideways early enough.</p></div>
</div>
<p class="muted" style="margin-top:12px">Plan a full session with a timer in the <a href="{href("drills.html")}">drills planner</a>. Short lob and want to finish it? Full technique, x3 and x4: <a href="{href("padel-smash.html")}">how to smash in padel</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>See the ball paths</h3><p>Bandeja, víbora, bajada and chiquita drawn out in the <a href="{href("shots.html")}">shot library</a>.</p></div>
<div class="card"><h3>Stand in the right place</h3><p>Where you and your partner go when you are lobbed at the net: <a href="{href("positioning.html")}">padel positioning</a>.</p></div>
<div class="card"><h3>Check your level</h3><p>Picking the right overhead is a big step up. See where you are with the <a href="{href("level-calculator.html")}">level calculator</a>.</p></div>
<div class="card"><h3>Watch the best</h3><p>See who plays these shots best right now in the <a href="{href("padel-rankings.html")}">padel world rankings</a>.</p></div>
</div></div></section>'''
oh_faq = [
    ("What is the difference between a bandeja and a víbora?", "A bandeja is a slow, sliced overhead hit deep to keep your place at the net. A víbora is firmer and hit with side spin into the side glass or corner to attack. The bandeja is safer; the víbora can win points but is riskier."),
    ("When should I use a bandeja in padel?", "When you are lobbed at the net and the ball is not easy enough to smash, especially if you are further back or a little off balance. Hit it slow and deep, then move back to the net."),
    ("When should I smash in padel?", "Only on an easy, high ball when you are close to the net. From the service line or deeper, a hard smash usually comes back off the glass and gives the other pair the attack."),
    ("Is the bandeja a defensive shot?", "Yes. Coaches describe it as a defensive overhead. Its job is to keep your team at the net, not to win the point."),
    ("Should beginners learn the bandeja or the víbora first?", "The bandeja. It is easier to learn, safer and used more often. Add the víbora once your bandeja is reliable."),
    ("How do you hit a bandeja in padel?", "Turn side-on early, hold the racket up like a tray, let the ball drop to about eye height in front of you, then swing high to low and across your body to slice it. Use little power, aim past their service line and walk back to the net."),
    ("Why does my bandeja go into the net?", "Usually because you let the ball drop too low or swing straight down like a smash. Hit it around eye height, in front of you, and swing forward and across."),
    ("What grip do you use for a bandeja?", "The continental grip, the same one you use for volleys and serves. The víbora and smash use it too."),
    ("What does bandeja mean in padel?", "Bandeja is Spanish for tray. The name comes from the racket position: held up beside your head with the face open, as if you were carrying a tray. Víbora means viper, after the snake-like side spin."),
    ("How do you hit a víbora in padel?", "Turn side-on with the racket up behind your head, let the ball drop to between face height and the top of your head, then hit round the outside of the ball and swing sideways through it so it gets side spin. Finish across your body, aim deep into the corner at about 70% pace and move back to the net."),
    ("Can a bandeja or víbora hit the side glass first?", "No. Under the FIP rules your shot must bounce on their ground before it touches their glass or fence (rule 13.1(g)). Aiming at the side glass means the ball bounces first and then kicks off the glass, which is legal and hard to return."),
    ("Where do you hit the ball on a víbora?", "On the outside of the ball (the right side for a right-hander), slightly in front of you and lower than a smash. A bandeja is hit more under and behind the ball, around eye height."),
    ("Is the víbora harder than the bandeja?", "Yes. Coaching guides call the víbora a technically complex shot for intermediate and advanced players. It is riskier, so most players should make the bandeja reliable first."),
    ("What are the types of overhead in padel?", "Six are common: the bandeja (sliced, to keep the net), the víbora (side spin, to attack), the gancho (soft hook on a lob slightly behind you), the flat smash (to finish an easy ball), the topspin smash (kick, rulo, x3 and x4) and the bajada (an overhead after the ball comes off your back glass)."),
    ("Which overhead do professional padel players use most?", "The bandeja. In a study of professional finals it made up about 56% of men's and 69% of women's overheads. The flat smash was next, at about 27% and 17%."),
    ("Who takes a lob down the middle in padel?", "For two right-handers, usually the left-side player, because the middle is on their forehand. If one of you is left-handed, agree it before the match; the player who is balanced and further forward calls it early."),
    ("What is a gancho in padel?", "Gancho means hook. It is a soft overhead on a lob that has drifted slightly behind you or over your non-hitting shoulder: you reach up and hook across the ball to keep it deep. Coaches differ on where to aim it, deep or at the feet."),
    ("What should I do if the lob goes over my head?", "Turn, follow the ball to your back glass, let it bounce and come off the glass, then lob it back deep. Running backwards to force an overhead is a common mistake."),
]
page("bandeja-vs-vibora.html", "Bandeja vs Víbora: How to Hit Each Padel Overhead",
     "Bandeja vs víbora in padel: what each one is, when to play it, how to hit both step by step, contact point compared, plus the overhead chooser and FIP rules.",
     oh, oh_faq, "Bandeja vs víbora")

# ---------------- INTERMEDIATE RACKET UPGRADE CHECK ----------------
def irq(name, title, opts, on):
    b = "".join(f'<button type="button" class="opt" data-v="{val}" aria-pressed="{"true" if val == on else "false"}">{e(lab)}</button>' for val, lab in opts)
    return f'<div class="q"><h3>{e(title)}</h3><div class="opts" data-ir="{name}" role="group" aria-label="{e(title)}">{b}</div></div>'
IRQ_NOW = [
    ("shape", "Shape", [("round", "Round"), ("teardrop", "Teardrop"), ("diamond", "Diamond"), ("x", "Not sure")], "round"),
    ("weight", "Weight", [("light", "Under 355 g"), ("mid", "355 to 370 g"), ("heavy", "Over 370 g"), ("x", "Not sure")], "x"),
    ("face", "Face", [("glass", "Fibreglass"), ("carbon", "Carbon"), ("x", "Not sure")], "glass"),
]
IRQ_GAME = [
    ("often", "How often do you play?", [("1", "Once a week or less"), ("2", "2 or 3 times a week"), ("4", "4 times or more")], "2"),
    ("style", "How do you like to play?", [("control", "Steady, few errors"), ("allround", "A bit of everything"), ("attack", "Attack and finish at the net")], "allround"),
    ("arm", "Do your elbow, wrist or shoulder get sore?", [("no", "No"), ("yes", "Sometimes")], "no"),
    ("feel", "What bothers you about your racket?", [("power", "Not enough power"), ("control", "Balls fly long"), ("heavy", "Arm tired late on"), ("worn", "It feels dead or damaged"), ("fine", "Nothing really")], "power"),
]
IR_GO = {"round": go("padel-round-rackets"), "teardrop": go("padel-teardrop-rackets"), "diamond": go("padel-diamond-rackets")}
ir = f'''<header class="hero"><div class="wrap"><h1>Padel racket for intermediate players: is it time to upgrade?</h1>
<p class="lead">You can rally, you play every week and your first racket is starting to feel basic. Tell us what you play with now and how you play, and see which specs to keep, which to change and why.</p>
{quick("Most intermediate players do well with a teardrop racket: medium balance, about 360 to 370 g, a soft or medium EVA core and a fibreglass or carbon face. Stay round and a little lighter if your arm gets sore or you play a steady game. Diamond rackets suit experienced attackers who play often and have no arm trouble. If your racket is not damaged and you play once a week or less, an upgrade will change less than lessons will.")}</div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="ir">
<div class="card">
<h2 style="font-size:1.3rem;margin-bottom:4px">1. Your racket now</h2>
<p class="muted" style="margin:0 0 6px;font-size:.92rem">Check the frame, the box or the shop page. Not sure? Pick "Not sure".</p>
{"".join(irq(*x) for x in IRQ_NOW)}
<h2 style="font-size:1.3rem;margin:18px 0 4px">2. Your game</h2>
{"".join(irq(*x) for x in IRQ_GAME)}
<p class="muted" style="margin:0;font-size:.92rem">General buying advice from racket guides, not a rule. Your answers are saved on this device.</p>
</div>
<aside class="result" id="ir-out" aria-live="polite"><h2 id="ir-h">Your upgrade check</h2><p id="ir-p"></p><dl class="spec" id="ir-spec"></dl><ul class="b-why" id="ir-why"></ul><p id="ir-shop"></p><p class="wr-src">Try the racket before you buy if you can: many clubs and shops lend demo rackets.</p></aside>
</div></section>
<script>window.IRGO={json.dumps(IR_GO)};</script>
{AD.format("intermediate-mid")}
<section><div class="wrap"><div class="sh"><h2>What changes from a beginner to an intermediate racket?</h2><p class="muted">Ranges are a guide. Racket guides draw the lines in slightly different places.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col"></th><th scope="col">Beginner</th><th scope="col">Intermediate</th><th scope="col">Advanced</th></tr></thead><tbody>
<tr><td>Shape</td><td>Round</td><td>Teardrop (round for control players)</td><td>Teardrop or diamond</td></tr>
<tr><td>Sweet spot</td><td>Large, in the middle</td><td>Medium, a little higher</td><td>Small and high on a diamond</td></tr>
<tr><td>Balance</td><td>Low (head-light)</td><td>Medium</td><td>Medium to high</td></tr>
<tr><td>Weight</td><td>About 355 to 365 g</td><td>About 360 to 370 g</td><td>About 365 to 375 g or more</td></tr>
<tr><td>Core feel</td><td>Soft</td><td>Soft or medium</td><td>Medium to firm</td></tr>
<tr><td>Face</td><td>Fibreglass</td><td>Fibreglass or carbon</td><td>Usually carbon</td></tr>
<tr><td>Who it suits</td><td>New, learning to rally</td><td>Plays 2 to 3 times a week, wants comfort and more options</td><td>Plays most days, leagues or tournaments</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Sources use different weight bands: some split light and heavy at 365 g, others at 370 g. Shop pages often give a range, such as 360 to 375 g. Check yours with the <a href="{href("racket-balance.html")}">weight and balance decoder</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Why is teardrop the usual intermediate shape?</h2></div><div class="grid">
<div class="card"><span class="pill i">Teardrop</span><h3 style="margin-top:10px">A step up, not a jump</h3><p>A teardrop sits between round and diamond. You get more punch on overheads than a round racket gives, while the sweet spot is still big enough to forgive a slightly late hit.</p></div>
<div class="card"><span class="pill b">Round</span><h3 style="margin-top:10px">Still a good choice</h3><p>Moving up a level does not mean you must leave round. If you win points with steady lobs and volleys, or your arm gets sore, a better round racket can be the right upgrade.</p></div>
<div class="card"><span class="pill a">Diamond</span><h3 style="margin-top:10px">Wait for it</h3><p>Most guides keep diamonds for advanced attacking players. The sweet spot is small and high, so mis-hits cost more, and the extra head weight puts more load on the elbow.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Soft or hard: which core and face?</h2></div><div class="grid">
<div class="card"><h3>Soft core</h3><p>Soft EVA or foam cushions the ball. It gives easier power at slow speeds, is kind to joints and is often suggested for intermediate players.</p></div>
<div class="card"><h3>Firm core</h3><p>Firm EVA feels stiff. It rewards fast, clean swings with control and power, but it forgives less when you miss the middle. Usually an advanced choice.</p></div>
<div class="card"><h3>Fibreglass face</h3><p>Softer and more flexible. Comfortable, forgiving and cheaper. Plenty of intermediate players stay with it.</p></div>
<div class="card"><h3>Carbon face</h3><p>Stiffer and more durable, with more precise feel, but more vibration reaches your arm. Rackets with carbon faces usually cost more.</p></div>
</div>
<p class="muted" style="margin-top:14px">You will see numbers like 3K, 12K or 18K on carbon rackets. They describe the carbon weave. Brands use them differently, so compare how a racket feels rather than the number alone. See <a href="{href("padel-racket-materials.html")}">what 3K, 12K and 18K mean</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>When is it worth buying a new padel racket?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">If this is you</th><th scope="col">What to do</th></tr></thead><tbody>
<tr><td>Your racket has a crack, a rattle or a dead spot</td><td>Run the <a href="{href("racket-care.html")}">racket health check</a>. If it fails, replace it.</td></tr>
<tr><td>You play 2 or more times a week and want more on your overheads</td><td>A teardrop with medium balance is the usual next step</td></tr>
<tr><td>Your arm hurts after playing</td><td>Stay light, low balance and soft. See <a href="{href("padel-elbow.html")}">padel elbow</a> and <a href="{href("padel-injuries.html")}">padel injuries</a></td></tr>
<tr><td>Balls fly long and you lack control</td><td>Do not go harder or heavier. A round or teardrop with a low to medium balance helps</td></tr>
<tr><td>The handle slips or feels thin</td><td>A new overgrip first. It is the cheapest upgrade: <a href="{href("padel-grip.html")}">grip guide</a></td></tr>
<tr><td>You play once a week or less and nothing is wrong</td><td>Keep it. Lessons and <a href="{href("drills.html")}">drills</a> will change more</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">General buying advice in our own words, not a rule.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How should I test a racket before I buy?</h2></div><div class="grid">
<div class="card"><span class="pill b">Step 1</span><h3 style="margin-top:10px">Borrow or demo</h3><p>Ask friends at your club, or ask the club or shop for a demo racket. Play at least a full match with it.</p></div>
<div class="card"><span class="pill b">Step 2</span><h3 style="margin-top:10px">Test at the net</h3><p>Fast volleys show if it is too heavy or head-heavy. If you are late at the net, go lighter or lower balance.</p></div>
<div class="card"><span class="pill b">Step 3</span><h3 style="margin-top:10px">Test off the glass</h3><p>Defend balls off the back glass and lob. If balls keep flying long, the racket may be too powerful for you right now.</p></div>
<div class="card"><span class="pill b">Step 4</span><h3 style="margin-top:10px">Check your arm next day</h3><p>Any new elbow or wrist ache means the racket is too heavy, too head-heavy or too stiff for you.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Compare two rackets</h3><p>Put the weight and balance of your racket and the new one into the <a href="{href("racket-balance.html")}">balance decoder</a>.</p></div>
<div class="card"><h3>2026 shortlist</h3><p>The intermediate rackets several 2026 reviews agree on: <a href="{href("best-padel-rackets-2026.html")}">best padel rackets 2026</a>.</p></div>
<div class="card"><h3>On a budget?</h3><p>See good value picks in <a href="{href("cheap-padel-rackets.html")}">cheap padel rackets</a> and what a <a href="{href("best-padel-racket-for-beginners.html")}">beginner racket</a> needs, and this week's <a href="{href("padel-black-friday.html")}">Black Friday deals</a>.</p></div>
<div class="card"><h3>Check your level</h3><p>Not sure you are intermediate yet? Try the <a href="{href("level-calculator.html")}">level calculator</a>.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Shop rackets by shape</h3><p>Filter by shape first, then check the weight and balance on the product page against your result above.</p><ul class="aff-links"><li><a href="{go("padel-teardrop-rackets")}" {AFF_ATTR}>Teardrop rackets</a></li><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-diamond-rackets")}" {AFF_ATTR}>Diamond rackets</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li><li><a href="{go("padel-bags")}" {AFF_ATTR}>Bags</a></li><li><a href="{go("padel-rackets")}" {AFF_ATTR}>All rackets</a></li></ul>{AFF_NOTE}</div></div></section>'''
ir_faq = [
    ("What padel racket should an intermediate player use?", "Usually a teardrop with medium balance, about 360 to 370 g, a soft or medium core and a fibreglass or carbon face. Steady players and anyone with a sore arm can stay with a round, lighter racket."),
    ("When should I upgrade my padel racket?", "When it is damaged or feels dead, when you play two or more times a week and have outgrown it, or when it causes arm pain. If you play once a week or less and it is fine, keep it."),
    ("Should an intermediate player use a diamond racket?", "Most racket guides keep diamond rackets for advanced attacking players. The small, high sweet spot forgives less, and the head weight loads the elbow. Try a teardrop first."),
    ("How heavy should an intermediate padel racket be?", "About 360 to 370 g suits most intermediate players. Go to the lower end if your arm gets tired or sore."),
    ("Is carbon better than fibreglass for intermediate players?", "Not always. Carbon is stiffer and more durable with a more precise feel, but sends more vibration to the arm. Fibreglass is softer and forgiving, and many intermediate players stay with it."),
    ("Soft or hard core for an intermediate padel racket?", "Soft or medium. A soft core gives easier power and comfort; a firm core suits fast, clean swings and is usually for advanced players."),
    ("Is a more expensive padel racket better?", "Not by itself. Higher prices often mean carbon and firmer cores, which suit advanced players. The right shape, weight and balance for your game matter more than the price."),
]
page("intermediate-padel-racket.html", "Padel Racket for Intermediate Players: Free Upgrade Check",
     "Which padel racket should an intermediate player use? Enter your racket and game to see which specs to keep or change: shape, weight, balance and core.",
     ir, ir_faq, "Intermediate padel racket")

# ---------------- PADEL GIFT FINDER (24 Nov 2026, DEMAND R1 "padel gifts") ----------------
def gfq(name, title, opts, on):
    b = "".join(f'<button type="button" class="opt" data-v="{val}" aria-pressed="{"true" if val == on else "false"}">{e(lab)}</button>' for val, lab in opts)
    return f'<div class="q"><h3>{e(title)}</h3><div class="opts" data-gf="{name}" role="group" aria-label="{e(title)}">{b}</div></div>'
GFQ = [
    ("who", "How much do they play?", [("new", "Just started"), ("reg", "About once a week"), ("keen", "2 or more times a week")], "reg"),
    ("budget", "Your budget (about, in £, $ or €)", [("s", "Under 20"), ("m", "20 to 60"), ("l", "60 to 150"), ("xl", "Over 150")], "m"),
    ("racket", "Do they have their own racket?", [("no", "No, they rent or borrow"), ("yes", "Yes")], "yes"),
    ("specs", "Do you know which racket suits them (shape, weight)?", [("no", "No idea"), ("yes", "Yes, I know their racket")], "no"),
    ("shoes", "Do they have padel shoes?", [("no", "No, or not sure"), ("yes", "Yes")], "no"),
    ("bag", "Do they have a padel bag?", [("no", "No, or not sure"), ("yes", "Yes")], "no"),
]
GF_LINKS = {k: go(k) for k in ("padel-balls", "padel-overgrips", "padel-bags", "padel-shoes", "padel-round-rackets", "padel-teardrop-rackets", "padel-rackets")}
GF_V = [("lesson", "A padel lesson"), ("court", "A court booking for four"), ("americano", "An Americano night with friends"), ("racket", "A new racket of your choice"), ("shoes", "New padel shoes, we'll choose together"), ("own", "Write my own")]
gf = f'''<header class="hero"><div class="wrap"><h1>Padel gifts: what to buy a padel player.</h1>
<p class="lead">Answer six quick questions about the person and your budget. You get a short list of padel gifts that suit them, what to check before you buy, and the gifts to avoid. Then print a free gift voucher for a lesson, a court or a night of padel.</p>
{quick("The safest padel gifts are things every player uses up: a pack of padel balls, overgrips and frame protector tape (small budget), a padel bag, a court booking or a lesson (medium budget), and padel shoes in their size (bigger budget). Only buy a racket if you know the shape and weight they like, or if they don't own one yet. Otherwise give a voucher and let them choose.")}</div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="gf">
<div class="card">
<h2 style="font-size:1.3rem;margin-bottom:4px">About the player</h2>
{"".join(gfq(*x) for x in GFQ)}
<p class="muted" style="margin:0;font-size:.92rem">General gift advice in our own words, not a rule. Your answers are saved on this device only.</p>
</div>
<aside class="result" id="gf-out" aria-live="polite"><h2 id="gf-h">Gift ideas</h2><p id="gf-p"></p><ol class="gf-list" id="gf-list"></ol><p id="gf-warn" class="wr-src"></p></aside>
</div></section>
<script>window.GFGO={json.dumps(GF_LINKS)};</script>
{AD.format("gifts-mid")}
<section><div class="wrap"><div class="sh"><h2>What are good padel gifts by budget?</h2><p class="muted">Rough price bands in £, $ or €. Prices change, so check the shop.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Budget</th><th scope="col">Gift ideas</th><th scope="col">Good for</th></tr></thead><tbody>
<tr><td>Under 20</td><td>A can of padel balls (most cans hold 3), a pack of overgrips, frame protector tape, sweatbands, sports socks</td><td>Anyone who plays, even once a month</td></tr>
<tr><td>20 to 60</td><td>A multi-pack of balls, a racket cover, a court booking, a ball saver tube, a small padel backpack</td><td>Weekly players</td></tr>
<tr><td>60 to 150</td><td>A padel bag, padel shoes, a lesson with a coach, a first racket for someone who has none</td><td>New players and regulars</td></tr>
<tr><td>Over 150</td><td>A block of lessons, a racket they have already tried, a padel weekend or camp, a voucher for their racket upgrade</td><td>Keen players who play several times a week</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Is a padel racket a good gift?</h2></div><div class="grid">
<div class="card"><span class="pill b">Yes</span><h3 style="margin-top:10px">For someone who has none</h3><p>A new player who rents rackets will use a simple first racket a lot. Pick a round shape, light weight, soft core and low balance. See <a href="{href("cheap-padel-rackets.html")}">cheap padel rackets</a> for what to look for. For a child, use the <a href="{href("padel-racket-for-kids.html")}">junior size finder</a>.</p></div>
<div class="card"><span class="pill i">Maybe</span><h3 style="margin-top:10px">If you know their racket</h3><p>If you know the shape, weight and balance they like, or they have already played with a model, a racket can be a great gift. Keep the receipt.</p></div>
<div class="card"><span class="pill a">Avoid</span><h3 style="margin-top:10px">A surprise upgrade</h3><p>Regular players are picky. A racket that is too heavy, too head-heavy or too stiff can feel wrong and even hurt their arm. Give a voucher and let them choose, or send them to the <a href="{href("intermediate-padel-racket.html")}">upgrade check</a>.</p></div>
</div>
<p class="muted" style="margin-top:12px">To find out what suits them without spoiling the surprise, ask what shape their racket is and how heavy it feels, or try our <a href="{href("racket-finder.html")}">racket finder</a> with what you know.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which small padel gifts do players really use?</h2></div><div class="grid">
<div class="card"><h3>Padel balls</h3><p>Balls lose their bounce after a few sessions, so players always need more. Buy padel balls, not tennis balls: padel balls have less pressure inside. More on <a href="{href("padel-balls.html")}">when balls are dead</a>.</p></div>
<div class="card"><h3>Overgrips</h3><p>A thin wrap that goes over the handle. It gets slippery and worn, and HEAD suggests changing it at least every two months. A pack of 3 is a cheap, useful gift. See <a href="{href("padel-grip.html")}">how to put one on</a>.</p></div>
<div class="card"><h3>Frame protector tape</h3><p>A strip that goes round the top of the frame and stops chips when the racket hits the glass or floor. Single protectors cost about $9 to $12 in the US (Padel Browser, Sep 2026). It adds a few grams at the top, so some players skip it. More in <a href="{href("racket-care.html")}">racket care</a>.</p></div>
<div class="card"><h3>Racket cover or ball saver</h3><p>A cover keeps sand, heat and knocks off the racket. A ball saver tube keeps opened balls lively a little longer.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What should I check before buying padel shoes as a gift?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Check</th><th scope="col">Why</th></tr></thead><tbody>
<tr><td>Their size in that brand</td><td>Sizes differ between brands. Look at a pair they already wear.</td></tr>
<tr><td>The sole</td><td>Most padel courts need a herringbone (zig-zag) sole. Running shoes are not safe on sand courts. See the <a href="{href("padel-shoes.html")}">padel shoes guide</a>.</td></tr>
<tr><td>Returns</td><td>Ask for a gift receipt and check the shop's exchange window over the holidays.</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Make a padel gift voucher</h2><p class="muted">Gift a lesson, a court or a night of padel. Fill it in, then print it or save it as a PDF.</p></div>
<div class="quiz" id="gv">
<div class="card">
<div class="q"><h3>What is the gift?</h3><div class="opts" data-gv="gift" role="group" aria-label="What is the gift?">{"".join(f'<button type="button" class="opt" data-v="{k}" aria-pressed="{"true" if k == "lesson" else "false"}">{e(t)}</button>' for k, t in GF_V)}</div></div>
<label class="gv-f">Your own gift text <input id="gv-own" type="text" maxlength="60" placeholder="For example: two hours of padel and lunch"></label>
<label class="gv-f">To <input id="gv-to" type="text" maxlength="40" placeholder="Their name"></label>
<label class="gv-f">From <input id="gv-from" type="text" maxlength="40" placeholder="Your name"></label>
<label class="gv-f">Message <input id="gv-msg" type="text" maxlength="90" placeholder="Happy Christmas! See you on court."></label>
<label class="gv-f">Use by <input id="gv-date" type="text" maxlength="30" placeholder="For example: 31 March 2027"></label>
<button class="btn lime sm" type="button" id="gv-print">Print or save as PDF</button>
<p class="muted" style="margin:10px 0 0;font-size:.92rem">Nothing is sent anywhere. The voucher is made on your device.</p>
</div>
<div class="gv-card" id="gv-card" aria-live="polite"><svg viewBox="0 0 120 120" aria-hidden="true" class="gv-art"><ellipse cx="50" cy="44" rx="34" ry="38" fill="#1e46c8"/><g fill="#e4eef6">{"".join(f'<circle cx="{50+x}" cy="{44+y}" r="2.4"/>' for y in range(-24, 25, 12) for x in range(-24, 25, 12) if x*x + y*y <= 700)}</g><rect x="44" y="80" width="12" height="34" rx="5" fill="#1e46c8"/><circle cx="95" cy="92" r="13" fill="#e8f84a" stroke="#0b1a46" stroke-width="2"/></svg>
<p class="gv-k">Padel gift voucher</p><h3 id="gv-gift">A padel lesson</h3><p class="gv-to">For <b id="gv-to-o">you</b></p><p id="gv-msg-o" class="gv-msg"></p><p class="gv-from">From <b id="gv-from-o">me</b><span id="gv-date-o"></span></p></div>
</div>
<p class="muted" style="margin-top:12px">Booking a lesson or court? Ask the club whether it sells its own gift vouchers or court credit. Running a padel night? Use our <a href="{href("americano.html")}">Americano draw maker</a> to set the games.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Buying a racket?</h3><p>Start with the <a href="{href("racket-finder.html")}">racket finder</a>, check any racket with the <a href="{href("best-padel-racket-for-beginners.html")}">beginner racket checker</a>, then compare budget picks in <a href="{href("cheap-padel-rackets.html")}">cheap padel rackets</a>.</p></div>
<div class="card"><h3>Buying for Christmas?</h3><p>The big November sales are over, but some shops still discount older models. Check a deal before you buy with the <a href="{href("cheap-padel-rackets.html")}#on-sale">racket sale checker</a>.</p></div>
<div class="card"><h3>New to padel yourself?</h3><p>The <a href="{href("beginners.html")}">beginner's guide</a> covers what to bring and the rules you need for a first game together.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Shop padel gifts</h3><p>The gifts players use most: balls, overgrips, bags and shoes, plus rackets by shape.</p><ul class="aff-links"><li><a href="{go("padel-balls")}" {AFF_ATTR}>Padel balls</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li><li><a href="{go("padel-bags")}" {AFF_ATTR}>Bags</a></li><li><a href="{go("padel-shoes")}" {AFF_ATTR}>Padel shoes</a></li><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-black-friday")}" {AFF_ATTR}>Black Friday deals</a></li></ul>{AFF_NOTE}</div></div></section>'''
gf_faq = [
    ("What is a good gift for a padel player?", "Things they use up: padel balls, overgrips and frame protector tape for a small budget; a bag, a court booking or a lesson for a medium budget; padel shoes in their size for a bigger budget."),
    ("Should I buy a padel racket as a gift?", "Only if they don't have one yet, or you know the shape, weight and balance they like. Regular players are picky about rackets, so a voucher is often the better gift."),
    ("What is a cheap padel gift?", "A can of padel balls, a pack of overgrips, frame protector tape, sweatbands or padel socks. All cost under about 20 in pounds, dollars or euros."),
    ("What padel gift can I give a beginner?", "A simple first racket (round, light, soft) if they rent one now, a lesson with a coach, padel balls, or padel shoes with a herringbone sole."),
    ("How many balls are in a can of padel balls?", "Most cans or tubes of padel balls hold 3 balls. Shops also sell multi-packs of several cans."),
    ("Can I give padel lessons as a gift?", "Yes. Ask the club or coach whether they sell gift vouchers, or print our free voucher and book the lesson together."),
    ("Are padel shoes a good gift?", "Yes, if you know their size in that brand and choose the right sole, usually herringbone. Keep the gift receipt in case they need another size."),
]
page("padel-gifts.html", "Padel Gifts: Free Gift Finder by Budget + Printable Voucher | Padel Glass Box",
     "What to buy a padel player: answer 6 questions for gift ideas that suit their level and your budget, what to check before buying, and a printable voucher.",
     gf, gf_faq, "Padel gifts")

# ---------------- PADEL EQUIPMENT + WHAT TO WEAR (24 Nov 2026, DEMAND R4 "padel equipment", 4 "padel outfits") ----------------
def kpq(name, title, opts, on):
    b = "".join(f'<button type="button" class="opt" data-v="{val}" aria-pressed="{"true" if val == on else "false"}">{e(lab)}</button>' for val, lab in opts)
    return f'<div class="q"><h3>{e(title)}</h3><div class="opts" data-kp="{name}" role="group" aria-label="{e(title)}">{b}</div></div>'
KPQ = [
    ("often", "How often do you play?", [("first", "First game"), ("some", "Now and then"), ("week", "Every week or more")], "first"),
    ("where", "Where is the court?", [("in", "Indoors"), ("out", "Outdoors")], "in"),
    ("wx", "What is the weather like?", [("warm", "Warm or hot"), ("mild", "Mild"), ("cold", "Cold")], "mild"),
    ("racket", "Do you have a padel racket?", [("no", "No"), ("yes", "Yes")], "no"),
    ("shoes", "Which shoes do you have?", [("padel", "Padel shoes"), ("tennis", "Tennis or clay court shoes"), ("run", "Only running shoes or trainers")], "run"),
]
KP_LINKS = {k: go(k) for k in ("padel-balls", "padel-overgrips", "padel-bags", "padel-shoes", "padel-round-rackets")}
eq = f'''<header class="hero"><div class="wrap"><h1>Padel equipment: what you need and what to wear.</h1>
<p class="lead">Tell us how often you play, where, and what you already own. You get a packing list split into must bring, good to have and skip for now, with tips for each item. Tick things off as you pack.</p>
{quick("To play padel you only need three things: a padel racket (many clubs rent them), padel balls (usually sold in cans of 3) and court shoes with grip, ideally padel shoes with a herringbone sole. Wear light sports clothes that wick sweat and let you move, with a pocket for the second ball. Most clubs have no strict dress code, but they expect sportswear and non-marking soles. A bag, overgrips and a protector can wait until you play every week.")}</div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="kp">
<div class="card">
<h2 style="font-size:1.3rem;margin-bottom:4px">Your game</h2>
{"".join(kpq(*x) for x in KPQ)}
<p class="muted" style="margin:0;font-size:.92rem">General kit advice in our own words. Your answers and ticks are saved on this device only.</p>
</div>
<aside class="result" id="kp-out" aria-live="polite"><h2 id="kp-h">Your packing list</h2><p id="kp-p"></p><div id="kp-list"></div>
<div class="btns" style="margin:14px 0 0"><button class="btn lime sm" type="button" id="kp-copy">Copy my list</button><button class="btn ghost sm" type="button" id="kp-clear" style="color:#fff;border-color:rgba(255,255,255,.4)">Clear ticks</button></div>
<p id="kp-next" class="wr-src" style="margin-top:12px"></p></aside>
</div></section>
<script>window.KPGO={json.dumps(KP_LINKS)};</script>
{AD.format("equipment-mid")}
<section><div class="wrap"><div class="sh"><h2>What equipment do you need for padel?</h2><p class="muted">Must have first, extras later.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Item</th><th scope="col">Do you need it?</th><th scope="col">Tip for new players</th></tr></thead><tbody>
<tr><td>Padel racket</td><td>Yes (rent one at first)</td><td>Solid face with holes, no strings. Start with a round, light, forgiving racket. See the <a href="{href("racket-finder.html")}">racket finder</a> or <a href="{href("cheap-padel-rackets.html")}">cheap padel rackets</a>.</td></tr>
<tr><td>Padel balls</td><td>Yes</td><td>Padel balls have a little less pressure than tennis balls. Most cans hold 3. Check <a href="{href("padel-balls.html")}">when balls are dead</a>.</td></tr>
<tr><td>Court shoes</td><td>Yes</td><td>Padel shoes with a herringbone (zig-zag) sole suit most sand-filled turf courts. Tennis or clay shoes are fine at first. Avoid running shoes. See the <a href="{href("padel-shoes.html")}">shoe guide</a>.</td></tr>
<tr><td>Sports clothes</td><td>Yes</td><td>Light, stretchy, sweat-wicking. Any tennis or gym kit works.</td></tr>
<tr><td>Water bottle</td><td>Yes</td><td>Bring plenty, especially outdoors in summer.</td></tr>
<tr><td>Overgrip</td><td>Later</td><td>A thin wrap over the handle for grip. Change it when it feels slippery. <a href="{href("padel-grip.html")}">How to fit one</a>.</td></tr>
<tr><td>Frame protector</td><td>Optional</td><td>Tape round the top of the frame that stops chips off the glass. Adds a few grams. More in <a href="{href("racket-care.html")}">racket care</a>.</td></tr>
<tr><td>Padel bag</td><td>Later</td><td>A normal sports bag is fine to start. A padel bag helps once you carry a racket, shoes and balls every week.</td></tr>
<tr><td>Wristband, cap, sunglasses</td><td>Optional</td><td>Wristbands stop sweat running to your hand. Cap and sports sunglasses help on sunny outdoor courts.</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What should you wear to play padel?</h2><p class="muted">There is no special padel uniform. Tennis clothes work almost the same.</p></div><div class="grid">
<div class="card"><h3>Top</h3><p>A light T-shirt, polo or tank in a technical fabric (polyester or similar) that dries fast. Avoid heavy cotton: it gets wet and stays wet.</p></div>
<div class="card"><h3>Bottoms</h3><p>Shorts, a sports skirt with shorts under it, or leggings. They should stretch for lunges and low volleys, and not be too loose or too tight.</p></div>
<div class="card"><h3>A pocket for the ball</h3><p>You hold the second serve ball, so a deep, secure pocket (or ball clip) saves trips to the back of the court.</p></div>
<div class="card"><h3>Socks</h3><p>Sports socks with some padding, not thin casual socks. They help stop blisters when you slide and stop a lot.</p></div>
<div class="card"><h3>Layers</h3><p>A light top for the warm-up and after the game. In winter outdoors: a base layer, full-length leggings or joggers and a windproof jacket you can take off.</p></div>
<div class="card"><h3>Sun and sweat</h3><p>Outdoors in summer, wear a cap or visor and sports sunglasses against glare. Wristbands and a small towel help in any heat.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Is there a dress code for padel?</h2></div>
<div class="card"><p style="margin:0">Most padel clubs have no strict dress code. They do expect sports clothes and shoes with <b>non-marking soles</b> that won't damage the turf. Some clubs and tournaments have their own rules, so check the club's website before your first booking.</p></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What should you not wear for padel?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Avoid</th><th scope="col">Why</th><th scope="col">Wear instead</th></tr></thead><tbody>
<tr><td>Running shoes</td><td>Little side support and the wrong grip for sand turf, so ankles roll more easily</td><td>Padel shoes (herringbone or omni sole), or tennis/clay shoes at first</td></tr>
<tr><td>Football boots with studs</td><td>Studs can damage the turf and catch on it</td><td>Court shoes</td></tr>
<tr><td>Jeans or chinos</td><td>No stretch for lunges and low shots</td><td>Shorts, a sports skirt or leggings</td></tr>
<tr><td>Heavy cotton tops and hoodies</td><td>Soak up sweat and get heavy</td><td>A light technical top, with a layer for the warm-up</td></tr>
<tr><td>Thin casual socks</td><td>Blisters from sliding and stopping</td><td>Padded sports socks</td></tr>
<tr><td>Shallow pockets</td><td>The spare ball falls out</td><td>Deep or zipped pockets, or a ball clip</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Can you rent padel equipment?</h2></div><div class="grid">
<div class="card"><h3>Rackets</h3><p>Many clubs rent rackets at reception or include them in beginner sessions. Ask when you book. Renting lets you try a few shapes before you buy.</p></div>
<div class="card"><h3>Balls</h3><p>Ask whether the club sells balls at the desk. Bringing your own fresh can is safer, because old balls bounce low.</p></div>
<div class="card"><h3>Shoes</h3><p>Ask the club whether it lends or rents shoes. For a first game, tennis or clay court shoes, or a borrowed pair of padel shoes, are fine.</p></div>
</div>
<p class="muted" style="margin-top:12px">Rental and prices differ from club to club. Check the club's own website or booking app.</p></div></section>
<section style="padding-top:0" id="rent-or-buy"><div class="wrap"><div class="sh"><h2>Should you rent or buy a padel racket?</h2><p class="muted">Last checked 30 Nov 2026.</p></div>
<div class="card"><p style="margin:0"><strong>Quick answer:</strong> rent for your first few games, then buy once you know you will play about every week. Club hire is often around <strong>£5 per player per session</strong> (for example Park Sports, London), so at one game a week a <strong>£60 to £100</strong> beginner racket pays for itself in about 3 to 5 months, and it is a racket you know and trust.</p></div>
<div class="grid" style="margin-top:14px">
<div class="card"><h3>Rent when</h3><p>It is your first game or two, you are not sure padel is for you, or you play only a few times a year. Renting costs nothing up front.</p></div>
<div class="card"><h3>Buy when</h3><p>You play every week or two. Club rental rackets are rarely the best ones, you can't choose the model, and you don't know how worn they are. Foam cores lose some of their feel and comfort with age.</p></div>
<div class="card"><h3>Try before you buy</h3><p>Some shops run test schemes: in parts of Europe you can try a racket for about €6 to €12 a week (Decathlon) or about €8 to €10 per racket for 14 days (Padel Point test), often with money off if you then buy.</p></div>
</div>
<div class="tool card" id="rb-tool" style="margin-top:14px"><h3 style="margin-top:0">Rent or buy calculator</h3><p class="muted">Enter what your club charges and the racket you are looking at.</p>
<div class="q"><h3><label for="rb-hire">Racket hire per session</label></h3><input id="rb-hire" type="number" min="0" step="0.5" value="5"></div>
<div class="q"><h3><label for="rb-n">Games per month</label></h3><input id="rb-n" type="number" min="0" max="40" value="4"></div>
<div class="q"><h3><label for="rb-price">Racket price</label></h3><input id="rb-price" type="number" min="0" step="5" value="80"></div>
<div class="result" id="rb-out" aria-live="polite"></div></div>
<script>(function(){{var $=function(i){{return document.getElementById(i)}};function r(){{var h=Math.max(0,+$('rb-hire').value||0),n=Math.max(0,+$('rb-n').value||0),p=Math.max(0,+$('rb-price').value||0),m=h*n,o=$('rb-out');if(!h||!n){{o.innerHTML='<h2>Keep renting for now</h2><p>With no hire cost or no games booked, there is nothing to save yet. Rent or borrow until you play regularly.</p>';return}}var g=Math.ceil(p/h),mo=p/m,y=m*12,v=mo<=6?'Buy a racket':(mo<=12?'Rent a little longer, then buy':'Keep renting');o.innerHTML='<h2>'+v+'</h2><p>Renting costs you about <strong>'+m.toFixed(0)+' a month</strong> and <strong>'+y.toFixed(0)+' a year</strong>. The racket pays for itself after <strong>'+g+' games</strong>, about <strong>'+(mo<1?'1':mo.toFixed(1))+' month'+(mo>1?'s':'')+'</strong> at your pace.</p><p class="muted">How long will it last? Check the <a href="{href("how-long-does-a-padel-racket-last.html")}">racket lifespan checker</a>. Not sure which one? Try the <a href="{href("racket-finder.html")}">racket finder</a> or <a href="{href("cheap-padel-rackets.html")}">cheap rackets that are good</a>.</p>'}}['rb-hire','rb-n','rb-price'].forEach(function(i){{$(i).addEventListener('input',r)}});r()}})();</script>
<p class="muted" style="margin-top:12px">Sources: Padel USA 'Should you rent padel rackets?'; LTA (some venues hire rackets and balls); Park Sports racket hire FAQ; padel.fyi racket test and rental programmes. Prices change, so check your club.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Ready for your first game?</h3><p>The <a href="{href("beginners.html")}">first match checklist</a> covers the four rules you need and how to book a court.</p></div>
<div class="card"><h3>Buying a racket?</h3><p>Answer three questions in the <a href="{href("racket-finder.html")}">racket finder</a>, then compare <a href="{href("cheap-padel-rackets.html")}">cheap padel rackets</a>.</p></div>
<div class="card"><h3>Need shoes?</h3><p>The <a href="{href("padel-shoes.html")}">padel shoe finder</a> tells you which sole suits your court. To carry it all, use the <a href="{href("padel-bags.html")}">padel bag picker</a>.</p></div>
<div class="card"><h3>What will it all cost?</h3><p>Add up court hire, kit, balls and lessons with the <a href="{href("padel-cost.html")}">padel cost calculator</a>.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Shop padel equipment</h3><p>The basics first: a forgiving racket, balls and shoes. Then overgrips and a bag.</p><ul class="aff-links"><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-balls")}" {AFF_ATTR}>Padel balls</a></li><li><a href="{go("padel-shoes")}" {AFF_ATTR}>Padel shoes</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li><li><a href="{go("padel-bags")}" {AFF_ATTR}>Bags</a></li></ul>{AFF_NOTE}</div></div></section>'''
eq_faq = [
    ("What equipment do you need for padel?", "A padel racket, padel balls and court shoes with grip, plus sports clothes and water. Overgrips, a frame protector and a padel bag are useful later but not needed to start."),
    ("What do you wear to play padel?", "Light sportswear that wicks sweat and stretches: a technical T-shirt or polo, shorts, a sports skirt or leggings, padded sports socks and court shoes. A pocket for the second ball helps."),
    ("Is there a dress code for padel?", "Most clubs have no strict dress code, but they expect sports clothes and non-marking court shoes. Some clubs and tournaments set their own rules, so check before you go."),
    ("Can I play padel in running shoes?", "It is better not to. Running shoes have little side support and the wrong grip for sand-filled turf. Use padel shoes, or tennis or clay court shoes for your first games."),
    ("Can I wear tennis clothes for padel?", "Yes. Tennis clothes and padel clothes are almost the same: light, breathable and easy to move in."),
    ("Do I need to buy a racket to start padel?", "No. Many clubs rent rackets. Rent or borrow for a few games, then buy a round, light, forgiving racket when you know you'll keep playing."),
    ("Should I rent or buy a padel racket?", "Rent for your first few games. Buy once you play about every week: at around £5 a session for hire, a £60 to £100 beginner racket pays for itself in 12 to 20 games, and you get a racket you know instead of a worn club one."),
    ("How much does it cost to rent a padel racket?", "Often about £5 per player per session at UK clubs (for example Park Sports in London), and some clubs include rackets in beginner sessions. Shop test schemes in Europe cost about €6 to €12 a week."),
    ("What should I wear for padel in winter?", "Outdoors in the cold: a base layer, a light top, full-length leggings or joggers and a windproof jacket for the warm-up, with cushioned sports socks. Take layers off as you warm up."),
]
page("padel-equipment.html", "Padel Equipment and What to Wear: Beginner Kit Checklist",
     "What do you need to play padel and what should you wear? A packing list for your game (must bring, nice to have, skip), plus a clothing and dress code guide.",
     eq, eq_faq, "Padel equipment")

page("about.html", f"About {SITE}: Free Padel Tools and Guides", f"About {SITE}, a free set of padel tools and plain-English guides to rackets, rules, scoring and shots, and how to get in touch with us.",
     f'<section><div class="wrap" style="max-width:760px"><h1>About {SITE}</h1><p>{SITE} makes free, simple padel tools: a racket finder, a score keeper, an interactive rules court and a shot library.</p><h2>Who runs {SITE}</h2><p>{SITE} is built and run by <a href="https://www.zawntechnologies.com/work-our-content-sites.html" rel="noopener">ZAWN Technologies</a>, a software company in Lahore, Pakistan, that has been building websites and apps for clients since 2014. The same team runs NeonCoast, DayOneDrop, Pitchside, Padel Glass Box and Purl &amp; Paper.</p><h2>How we check facts</h2><p>Rules follow the International Padel Federation (FIP). Equipment advice is general guidance checked against several trusted guides; we don\'t take payment to recommend gear.</p><h2 id="affiliate">Affiliate links and how we choose products</h2><p>Some shop links on Padel Glass Box are affiliate links (for example through Awin with Padel Market). If you buy through one, we may earn a small commission at no extra cost to you. Pages with affiliate links say so at the top, and the racket finder says so above its shop button. Commissions never decide what we recommend: the finder picks a racket shape, weight and balance from your answers before any shop is involved, and our guides name the features to look for rather than paid placements.</p><h2>Contact</h2><p>Email <a href="mailto:awaiskaramat@hotmail.com">awaiskaramat@hotmail.com</a>.</p></div></section>', crumb="About")

# ---- Buyer pages (23 Nov 2026, from Google Trends: "cheap padel racket" breakout US, "padel racket black friday" +110% UK) ----
_budget = [
    ("Adidas Match 2026", "Round", "Beginner", "about €60", "zonadepadel (Sep 2026)", "The cheapest sensible first racket: light and easy to move."),
    ("Siux Beat Hybrid 2026", "Hybrid", "Beginner to intermediate", "about €56", "zonadepadel (Sep 2026)", "Best value if you want one racket to grow into."),
    ("Head Bolt 2026", "Round", "Beginner", "about €70", "zonadepadel (Sep 2026)", "Easy handling for players coming from tennis."),
    ("Dunlop Megamax 2026", "Round", "Beginner", "about €70", "zonadepadel (Sep 2026)", "A forgiving frame with good ball output."),
    ("Babolat Air Origin", "Teardrop", "Beginner", "under £90", "Padelspeak (Nov 2026)", "Very forgiving at 345 g, a favourite first racket."),
    ("Wilson Optix V2 Power 2026", "Teardrop", "Beginner who likes to attack", "about £95", "Padelspeak (Nov 2026)", "Carbon-reinforced fibreglass with a rough face for spin."),
    ("Kuikma PR Comfort Soft", "Round", "Beginner", "under £100", "Padelspeed (Apr 2026)", "Soft and comfortable: a low-risk choice while you learn."),
    ("Dreampadel Match Carbon 2.0", "Round", "Beginner to intermediate", "about €100", "zonadepadel (Sep 2026)", "A firmer carbon feel at the top of the budget."),
]
_brows = "".join(f'<tr><th scope="row">{e(n)}</th><td>{s}</td><td>{e(l)}</td><td>{e(p)}</td><td>{e(w)}</td></tr>' for n, s, l, p, src, w in _budget)
def _bq2(attr, name, title, opts, on):
    b = "".join(f'<button type="button" class="opt" data-v="{val}" aria-pressed="{"true" if val == on else "false"}">{e(lab)}</button>' for val, lab in opts)
    return f'<div class="q"><h3>{e(title)}</h3><div class="opts" data-{attr}="{name}" role="group" aria-label="{e(title)}">{b}</div></div>'
cheap = f'''<header class="hero"><div class="wrap"><h1>Cheap padel rackets that are actually good.</h1>
<p class="lead">You don't need a $300 racket to start. Here is what a good budget racket looks like, eight that reviewers rate under $100 / £100 / €100, and what you give up by spending less.</p>
{quick("Yes, a cheap padel racket is fine for beginners. Look for a round shape, 355 to 370 g, a soft EVA core and a low (head-light) balance, which costs about £55 to £115. Good picks under €100 include the Adidas Match 2026, Siux Beat Hybrid 2026, Head Bolt 2026 and Babolat Air Origin.")}</div></header>
<section style="padding-top:10px"><div class="wrap">
<h2>What should a cheap padel racket have?</h2><div class="table-wrap"><table class="facts"><tbody>
<tr><th scope="row">Shape</th><td>Round. The sweet spot sits low and in the middle, so mis-hits still go over.</td></tr>
<tr><th scope="row">Weight</th><td>355 to 370 g. Lighter is kinder to your elbow while your technique is new.</td></tr>
<tr><th scope="row">Core</th><td>Soft EVA or foam. More comfort, and the ball comes off the face easily.</td></tr>
<tr><th scope="row">Balance</th><td>Low (head-light). Quicker at the net and easier to control.</td></tr>
<tr><th scope="row">Face</th><td>Fibreglass, or fibreglass with some carbon. Softer and more forgiving than full carbon.</td></tr>
</tbody></table></div>
<p class="muted">Source: Central Sports UK beginner buying guide (2026). Not sure which shape suits you? Answer three questions in our <a href="{href("racket-finder.html")}">racket finder</a>.</p>
<h2>Which cheap padel rackets are worth buying?</h2>
<div class="table-wrap"><table class="facts"><thead><tr><th>Racket</th><th>Shape</th><th>Level</th><th>Price seen</th><th>Why</th></tr></thead><tbody>{_brows}</tbody></table></div>
<p class="muted">Prices are what each reviewer or shop listed on the date shown, so check the current price before you buy. Picks come from Padelspeak, Padelspeed and zonadepadel budget lists; we haven't tested these rackets ourselves.</p>
<div class="aff-box"><h3>Shop budget rackets</h3><ul class="aff-links"><li><a href="/go/padel-round-rackets" {AFF_ATTR}>Round rackets</a></li><li><a href="/go/padel-rackets" {AFF_ATTR}>All rackets</a></li><li><a href="/go/padel-black-friday-rackets" {AFF_ATTR}>Black Friday rackets</a></li></ul>{AFF_NOTE}</div>
<h2>What do you give up with a cheap racket?</h2><ul>
<li><strong>Less power and spin</strong> on smashes and bandejas than carbon rackets. Beginners rarely notice.</li>
<li><strong>A shorter life.</strong> Soft budget cores lose their pop sooner if you play several times a week.</li>
<li><strong>Fewer weight options.</strong> Most come in one weight.</li></ul>
<p>When you play twice a week and hit the ball cleanly, that is the time to move up. See our <a href="{href("racket-balance.html")}">weight and balance guide</a> first.</p>
<h2 id="on-sale">Padel rackets on sale: is this deal worth it?</h2>
<p>Quick answer: a real padel racket deal is about 25% to 50% off a current or one-year-old model that suits your level. Bigger "up to 70% off" prices are mostly older stock. Type in the prices to check a racket you found on sale.</p>
<div class="quiz"><div class="card">
<div class="gen-nums" style="grid-template-columns:repeat(2,minmax(0,1fr))"><div class="q"><h3><label for="rs-was">Normal price</label></h3><input class="search" id="rs-was" type="number" min="1" max="2000" value="180" inputmode="decimal"></div>
<div class="q"><h3><label for="rs-now">Sale price</label></h3><input class="search" id="rs-now" type="number" min="1" max="2000" value="110" inputmode="decimal"></div></div>
{_bq2("rs", "yr", "Model year", [("26", "2026 or 2027"), ("25", "2025"), ("24", "2024 or older")], "25")}
{_bq2("rs", "sh", "Shape", [("r", "Round"), ("t", "Teardrop"), ("d", "Diamond")], "r")}
{_bq2("rs", "lv", "Your level", [("b", "Beginner"), ("i", "Improver"), ("a", "Advanced")], "b")}
</div>
<aside class="result" id="rs-out" aria-live="polite"><span class="pill b">Deal check</span><h2 id="rs-h" style="margin-top:10px">Good deal</h2><p id="rs-p"></p><dl class="spec" id="rs-spec"></dl><p id="rs-t" class="wr-src"></p>
<div class="btns" style="margin-top:10px"><button class="btn lime sm" type="button" id="rs-copy">Copy result</button></div></aside></div>
<p class="muted" style="margin-top:12px">Discount bands from Padel Browser's 2026 sale calendar and the Cyber Monday collections at Padel Market, All for Padel and Padelnuestro (checked 29 Nov 2026); shape advice from the Central Sports UK beginner guide. Use any currency.</p>
<div class="aff-box"><h3>Rackets on sale now</h3><ul class="aff-links"><li><a href="/go/padel-black-friday-rackets" {AFF_ATTR}>Sale rackets</a></li><li><a href="/go/padel-round-rackets" {AFF_ATTR}>Round rackets</a></li><li><a href="/go/padel-rackets" {AFF_ATTR}>All rackets</a></li></ul>{AFF_NOTE}</div>
<h2>Where can you find padel rackets for sale after Cyber Monday?</h2><ul>
<li><strong>Last season's models</strong> drop most when the new year's rackets arrive, usually from January.</li>
<li><strong>The January and summer sales</strong> are the next big chances after Black Friday (27 Nov) and Cyber Monday (30 Nov 2026).</li>
<li><strong>Club demo or used rackets</strong> are cheaper still, but check the face for cracks and the core for a dead feel first: see the <a href="{href("how-long-does-a-padel-racket-last.html")}">racket lifespan checker</a>.</li></ul>
<p>The full year calendar is in <a href="{href("padel-black-friday.html")}#after">when padel rackets are cheapest</a>.</p>
</div></section>'''
cheap_faq = [
    ("Is a cheap padel racket good enough for a beginner?", "Yes. A round, 355 to 370 g racket with a soft EVA core and a low balance forgives mis-hits and is easy on the arm. Most beginners don't benefit from a full-carbon racket."),
    ("How much should I spend on my first padel racket?", "About £55 to £115 (or $60 to $120) buys a good first racket. Put the rest toward court time and a lesson, which will improve your game faster than a more expensive racket."),
    ("What is the best padel racket under $100?", "Reviewers' budget favourites include the Adidas Match 2026, Siux Beat Hybrid 2026, Head Bolt 2026, Dunlop Megamax 2026 and Babolat Air Origin. Pick a round one if you are new."),
    ("Are cheap padel rackets bad for your elbow?", "Not if you choose a light racket with a soft core. Heavy, stiff, head-heavy rackets are the ones that strain the elbow."),
    ("Is a padel racket on sale a good deal?", "Usually yes if it is about 25% to 50% off, is a current or one-year-old model and suits your level (round for beginners). 'Up to 70% off' is mostly old stock, and a diamond racket is a poor buy for a beginner at any price."),
    ("When are padel rackets on sale?", "The biggest sales are Black Friday to Cyber Monday (27 to 30 Nov 2026), the January sales when new models land, and summer clearance. Last season's rackets get the biggest cuts."),
]
page("cheap-padel-rackets.html", "Cheap Padel Rackets: 8 Good Ones Under $100 / £100",
     "Best cheap padel rackets under $100 / £100: what a good budget racket looks like (round, 355-370 g, soft EVA), 8 picks reviewers rate, and what you give up.",
     cheap, cheap_faq, "Cheap padel rackets")

bf = f'''<header class="hero"><div class="wrap"><h1>Padel Black Friday and Cyber Monday 2026: what's worth buying.</h1>
<p class="lead">The 2026 Black Friday sales are over. Here is what is still worth buying in the December and January clearance, which gear is a real bargain, and a calculator to see what a discount actually saves you.</p>
{quick("Padel Black Friday 2026 (Friday 27 November) and Cyber Monday (Monday 30 November) are over, and codes such as Padel Market's BLACK15 were tied to that sale, so don't count on them now. The next chances are the December and January clearance sales, when shops cut last season's rackets to make room for 2027 models: big percentages but less choice of sizes and weights. Balls, grips and bags are often the easiest bargains then. The next Black Friday is Friday 26 November 2027.", "2026-12-03")}</div></header>
<section style="padding-top:10px"><div class="wrap">
<h2>When is padel Black Friday 2026?</h2><div class="table-wrap"><table class="facts"><tbody>
<tr><th scope="row">Black Friday</th><td>Friday 27 November 2026</td></tr>
<tr><th scope="row">Cyber Monday</th><td>Monday 30 November 2026</td></tr>
<tr><th scope="row">Early deals</th><td>Many padel shops add offers through November ahead of the day.</td></tr>
</tbody></table></div>
<h2>Which padel deals are live now?</h2>
<div class="card" id="bf-when" aria-live="polite"><p id="bf-when-out" style="margin:0"><strong>Cyber Monday is Monday 30 November 2026.</strong> Most padel shops treat 27 to 30 November as one sale window.</p></div>
<script>(function(){{var o=document.getElementById('bf-when-out');if(!o)return;var n=new Date(),d=Date.UTC(n.getUTCFullYear(),n.getUTCMonth(),n.getUTCDate()),bf=Date.UTC(2026,10,27),cm=Date.UTC(2026,10,30),day=864e5,t;if(d<bf)t='<strong>The sales start soon.</strong> Black Friday is in '+Math.round((bf-d)/day)+' day(s), on Friday 27 November 2026.';else if(d<cm)t='<strong>The Black Friday weekend is on now.</strong> Cyber Monday is in '+Math.round((cm-d)/day)+' day(s), on Monday 30 November. Popular sizes and weights sell out first.';else if(d===cm)t='<strong>Today is Cyber Monday.</strong> It is usually the last day of the main padel sale window, so codes like BLACK15 may end tonight.';else if(d<Date.UTC(2027,1,1))t='<strong>Black Friday and Cyber Monday are over.</strong> December and January clearance sales are next: good for balls, grips and bags, but less choice of rackets.';else t='<strong>The 2026 sales are over.</strong> Next Black Friday is late November 2027.';o.innerHTML=t;}})();</script>
<p><strong>Padel Market</strong> ran 15% off a selection of rackets, shoes, clothing, bags, backpacks, accessories and balls with code <strong>BLACK15</strong> during Black Friday 2026. It only worked on products in their Black Friday collection, so check the shop for current offers before you rely on it.</p>
<div class="aff-box"><h3>See the Black Friday padel deals</h3><ul class="aff-links"><li><a href="/go/padel-black-friday" {AFF_ATTR}>All Black Friday padel deals</a></li><li><a href="/go/padel-black-friday-rackets" {AFF_ATTR}>Black Friday rackets</a></li><li><a href="/go/padel-bags" {AFF_ATTR}>Bags</a></li><li><a href="/go/padel-balls" {AFF_ATTR}>Balls</a></li></ul>{AFF_NOTE}</div>
<h2>What is the discount really worth?</h2>
<div class="card" id="bf-calc"><label>Normal price <input id="bf-was" type="number" inputmode="decimal" min="0" step="0.01" value="120"></label>
<label>Sale price <input id="bf-now" type="number" inputmode="decimal" min="0" step="0.01" value="96"></label>
<label><input id="bf-code" type="checkbox"> Also apply a 15% code (like BLACK15)</label>
<p id="bf-out" aria-live="polite" style="font-size:1.1rem;margin:12px 0 0"></p></div>
<script>(function(){{function r(){{var w=+document.getElementById('bf-was').value||0,n=+document.getElementById('bf-now').value||0;if(document.getElementById('bf-code').checked)n=n*0.85;var s=w-n,p=w?100*s/w:0;document.getElementById('bf-out').innerHTML=w&&n?'You pay <strong>'+n.toFixed(2)+'</strong> and save <strong>'+s.toFixed(2)+' ('+p.toFixed(0)+'% off)</strong>.':'Enter both prices.';}}['bf-was','bf-now','bf-code'].forEach(function(i){{document.getElementById(i).addEventListener('input',r);}});r();}})();</script>
<h2>What is worth buying on Black Friday?</h2><ul>
<li><strong>Last season's racket.</strong> When shops clear old models to make room for the new year's stock, that is the deepest racket discount of the year. The 2026 version of a racket usually plays almost exactly like the 2027 one.</li>
<li><strong>Balls by the pack.</strong> You go through them fast, so a multi-pack discount adds up. See <a href="{href("padel-balls.html")}">when to change padel balls</a>.</li>
<li><strong>A bag or backpack</strong> if you carry more than one racket.</li>
<li><strong>Shoes, but buy early.</strong> A discount is no use if your size sells out on day one. Check which <a href="{href("padel-shoes.html")}">sole you need</a> first.</li></ul>
<h2 id="cyber-monday">Is Cyber Monday or Black Friday better for padel deals?</h2>
<p>For padel gear there is usually no big difference. Most padel shops run one sale from Black Friday (27 November) to Cyber Monday (30 November), and many start a few days earlier. In 2025, padel campaigns ran from about 22 November into early December. The real difference is stock: on Friday you get the most choice of sizes and weights, and on Monday you may find extra online codes but fewer sizes left.</p>
<div class="table-wrap"><table class="facts"><thead><tr><th scope="col">Buy on</th><th scope="col">Best for</th><th scope="col">Watch out for</th></tr></thead><tbody>
<tr><th scope="row">Black Friday (Fri 27 Nov)</th><td>Shoes in your size, a specific racket weight, last season's rackets</td><td>Popular sizes go in days</td></tr>
<tr><th scope="row">The weekend (28 to 29 Nov)</th><td>Comparing two or three shops before you pay</td><td>Some codes end on Sunday night</td></tr>
<tr><th scope="row">Cyber Monday (Mon 30 Nov)</th><td>Online-only codes, balls, grips, bags</td><td>Less choice of sizes and weights</td></tr>
</tbody></table></div>
<h2 id="after">Missed Cyber Monday? When are padel rackets cheapest?</h2>
<div class="table-wrap"><table class="facts"><thead><tr><th scope="col">Time of year</th><th scope="col">What to expect</th><th scope="col">Best buy</th></tr></thead><tbody>
<tr><th scope="row">Late November (Black Friday to Cyber Monday)</th><td>Almost every shop discounts at once</td><td>A first racket or a spare, shoes</td></tr>
<tr><th scope="row">New model year (Europe from about September, US later)</th><td>Shops clear last year's rackets for new stock</td><td>Last season's version of a racket you like</td></tr>
<tr><th scope="row">December to January clearance</th><td>Big percentages, small choice</td><td>Balls, overgrips, bags</td></tr>
<tr><th scope="row">March to June</th><td>Peak season, few discounts</td><td>Buy only what you need</td></tr>
</tbody></table></div>
<h2 id="how-much">How much off is a real padel deal?</h2>
<ul><li><strong>About 25% to 50% off</strong> is normal for a current or one-year-old racket from a big brand.</li>
<li><strong>"Up to 70% off"</strong> headlines are mostly old rackets that did not sell.</li>
<li><strong>A 15% code</strong> (like BLACK15) on top of a sale price is a fair extra saving. Use the calculator above to see the final price.</li>
<li>Buying from a shop in another country? Add shipping and any import duty before you compare.</li></ul>
<h2>How do I avoid a fake deal?</h2><ul>
<li>Some shops keep a permanent "sale" price, so a big percentage off is not always a real drop. Compare with the price a couple of weeks earlier.</li>
<li>Pick the racket for your level first, then look for it on sale, not the other way round. Our <a href="{href("racket-finder.html")}">racket finder</a> takes a minute.</li>
<li>Budget? These are the <a href="{href("cheap-padel-rackets.html")}">cheap padel rackets worth buying</a>.</li><li>First racket? Check its specs with the <a href="{href("best-padel-racket-for-beginners.html")}">beginner racket checker</a>.</li><li>Buying for someone else? Try the <a href="{href("padel-gifts.html")}">padel gift finder</a>.</li><li>Upgrading from your first racket? Run the <a href="{href("intermediate-padel-racket.html")}">intermediate upgrade check</a> first.</li><li>Want model names? See the <a href="{href("best-padel-rackets-2026.html")}">best padel rackets of 2026</a> that reviews agree on.</li></ul>
<p class="muted">Last updated 3 December 2026 (sale over; code wording changed to past tense). Sources: Padel Market Black Friday page (code and conditions, November 2026); Padel Browser "When to buy padel gear: Black Friday 2026 calendar" (15 Sep 2026: sale window, 2025 campaign dates, typical discounts, clearance months); Cyber Monday padel collections at All for Padel, Padelnuestro and Padel Market (checked 29 Nov 2026); zonadepadel Black Friday 2026 page. We update this page if offers change.</p>
</div></section>'''
bf_faq = [
    ("When is padel Black Friday 2026?", "Black Friday is Friday 27 November 2026 and Cyber Monday is Monday 30 November 2026. Many padel shops start adding offers earlier in November."),
    ("Is Black Friday a good time to buy a padel racket?", "Yes, especially last season's models, which usually get the biggest discounts. Choose the racket for your level first, then look for it on sale."),
    ("Is there a Padel Market discount code for Black Friday?", "For Black Friday 2026 Padel Market offered 15% off a selection of products with the code BLACK15, only on items in their Black Friday collection. The sale has ended, so check the shop for current offers."),
    ("When is padel Black Friday 2027?", "Black Friday 2027 is Friday 26 November 2027 and Cyber Monday is Monday 29 November 2027. Many padel shops start offers a week or so earlier."),
    ("Is Cyber Monday or Black Friday better for padel deals?", "Usually there is little difference: most padel shops run one sale from Black Friday (27 November 2026) to Cyber Monday (30 November 2026). Buy on Friday for the most choice of sizes and weights; Monday may add online codes but fewer sizes."),
    ("When are padel rackets cheapest?", "Late November (Black Friday to Cyber Monday) and when shops clear last year's models for the new season. December and January clearance sales have big percentages but little choice, so they suit balls, grips and bags more than rackets."),
    ("How much discount is normal on a padel racket?", "About 25% to 50% off is normal for a current or one-year-old racket from a big brand. 'Up to 70% off' offers are mostly old models that did not sell."),
    ("Should I buy padel shoes on Black Friday?", "If you know your size and the sole type you need, yes, but buy early: popular sizes sell out first."),
]
page("padel-black-friday.html", "Padel Black Friday & Cyber Monday 2026: Deals, BLACK15 Code",
     "Padel Black Friday 2026 is over (27-30 Nov). What is still worth buying in the December and January padel sales, a discount calculator and when to buy in 2027.",
     bf, bf_faq, "Padel Black Friday")

# ---------------- PADEL RACKET FOR KIDS (24 Nov 2026, DEMAND 4 "padel racket for kids") ----------------
def jrq(name, title, opts, on):
    b = "".join(f'<button type="button" class="opt" data-v="{val}" aria-pressed="{"true" if val == on else "false"}">{e(lab)}</button>' for val, lab in opts)
    return f'<div class="q"><h3>{e(title)}</h3><div class="opts" data-jr="{name}" role="group" aria-label="{e(title)}">{b}</div></div>'
JRQ = [
    ("age", "How old is the child?", [("0", "3 to 6"), ("1", "7 to 9"), ("2", "10 to 12"), ("3", "13 to 14"), ("4", "15 or older")], "1"),
    ("h", "How tall are they?", [("0", "Under 120 cm (4 ft)"), ("1", "120 to 140 cm"), ("2", "140 to 155 cm"), ("3", "Over 155 cm (5 ft 1)"), ("x", "Not sure")], "x"),
    ("build", "Compared with friends their age, they are", [("s", "Smaller or not so strong"), ("a", "About average"), ("b", "Bigger or stronger")], "a"),
    ("play", "How much do they play?", [("try", "Just trying it"), ("week", "About once a week"), ("lots", "Lessons or club squad, 2+ times a week")], "try"),
    ("sore", "Does their arm or shoulder hurt after playing?", [("no", "No"), ("yes", "Yes, sometimes")], "no"),
]
JR_GO = {k: go(k) for k in ("padel-round-rackets", "padel-teardrop-rackets", "padel-rackets", "padel-balls", "padel-overgrips")}
JR_SVG = '''<svg viewBox="0 0 320 70" class="jr-scale" role="img" aria-label="Racket weight scale from 200 to 400 grams. The suggested band for this child is highlighted. Most adult rackets are about 355 to 375 grams.">
<rect x="10" y="26" width="300" height="14" rx="7" fill="#1a3a9a"/>
<rect id="jr-adult" x="242.5" y="26" width="30" height="14" fill="#9cc4ea" opacity=".45"/>
<rect id="jr-band" x="10" y="22" width="40" height="22" rx="8" fill="#e8f84a"/>
<g fill="#9fb0e0" font-size="10" font-family="Onest, sans-serif" text-anchor="middle"><text x="10" y="60">200 g</text><text x="85" y="60">250</text><text x="160" y="60">300</text><text x="235" y="60">350</text><text x="310" y="60" text-anchor="end">400 g</text></g>
<text x="257.5" y="16" fill="#9cc4ea" font-size="10" font-family="Onest, sans-serif" text-anchor="middle">Most adults</text>
</svg>'''
jr = f'''<header class="hero"><div class="wrap"><h1>Padel racket for kids: which size and weight?</h1>
<p class="lead">Junior padel rackets differ mainly in weight, not length. Answer five quick questions about the child to see the weight band to look for, the right shape and core, and whether they are ready for an adult racket.</p>
{quick("Choose by weight. As a rough guide: about 210 to 260 g for ages 3 to 6, 260 to 300 g for 7 to 9, 300 to 330 g for 10 to 12, and 330 to 355 g for 13 to 14. Pick a round shape with a soft core and a fibreglass face, use the wrist cord, and move to a light adult racket (about 350 to 360 g) at around 12 to 14, when the child is strong enough.")}</div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="jr">
<div class="card">
<h2 style="font-size:1.3rem;margin-bottom:4px">About the child</h2>
{"".join(jrq(*x) for x in JRQ)}
<p class="muted" style="margin:0;font-size:.92rem">A rough guide in our own words, based on maker and retailer sizing advice. Answers are saved on this device only. Ages, sessions and junior competitions: <a href="{href("junior-padel.html")}">junior padel guide for parents</a>.</p>
</div>
<aside class="result" id="jr-out" aria-live="polite"><h2 id="jr-h">Junior racket</h2><p id="jr-p"></p>{JR_SVG}<dl class="spec" id="jr-spec"></dl><p id="jr-move"></p><p id="jr-warn" class="wr-src"></p><p id="jr-next" class="wr-src"></p></aside>
</div></section>
<script>window.JRGO={json.dumps(JR_GO)};</script>
{AD.format("kids-mid")}
<section><div class="wrap"><div class="sh"><h2>What size padel racket does a child need?</h2><p class="muted">Approximate bands. Makers split their ranges at different ages, so use the child's size and strength as well as their age.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Age</th><th scope="col">Height (about)</th><th scope="col">Racket weight</th><th scope="col">Type and shape</th></tr></thead><tbody>
<tr><td>3 to 6</td><td>Under 120 cm (4 ft)</td><td>210 to 260 g</td><td>Mini or foam racket, round</td></tr>
<tr><td>7 to 9</td><td>120 to 140 cm</td><td>260 to 300 g</td><td>Light junior racket, round, soft core</td></tr>
<tr><td>10 to 12</td><td>140 to 155 cm</td><td>300 to 330 g</td><td>Junior racket, round (teardrop for strong players later)</td></tr>
<tr><td>13 to 14</td><td>Over 155 cm (5 ft 1)</td><td>330 to 355 g</td><td>Older junior or light adult racket</td></tr>
<tr><td>Teen ready to move up</td><td>Adult size</td><td>About 350 to 360 g to start</td><td>Light round adult racket</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">For comparison, most adult rackets weigh about 355 to 375 g. Check the weight printed on the racket or the shop page: some rackets sold as "junior" still weigh 330 to 350 g, which is heavy for a young child.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Are junior padel rackets shorter?</h2></div><div class="grid">
<div class="card"><h3>A little, but weight matters more</h3><p>Unlike tennis, padel rackets don't come in many lengths. Older junior rackets are often only about a finger shorter than an adult racket. The big difference is weight, and a thinner handle for small hands.</p></div>
<div class="card"><h3>The adult limit</h3><p>The rules allow a racket up to 45.5 cm long and 38 mm thick. Junior rackets are smaller or thinner than that. See all the sizes on our <a href="{href("racket-balance.html")}">racket weight and balance</a> page.</p></div>
<div class="card"><h3>Don't cut down an adult racket</h3><p>A shortened adult racket is still heavy and stiff, so it tires a young arm. A racket made for juniors is lighter all over.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do I know if a padel racket is too heavy for my child?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Sign</th><th scope="col">What to do</th></tr></thead><tbody>
<tr><td>Their arm, elbow or shoulder is sore after playing</td><td>The most common sign the racket is too heavy or too stiff. Go lighter and softer, and rest. If pain lasts, see a doctor or physio. More in <a href="{href("padel-injuries.html")}">padel injuries</a>.</td></tr>
<tr><td>The racket head drops after a few shots</td><td>Their arm is tired. A lighter racket lets them keep good form for longer.</td></tr>
<tr><td>They are always late on the ball</td><td>A heavy racket is slow to swing and hard to get ready at the net.</td></tr>
<tr><td>They hold it with two hands for most shots</td><td>Often a sign it is too heavy. Try one band lighter.</td></tr>
<tr><td>It feels too light and they say it "flaps"</td><td>Too light is less of a problem than too heavy. Move up one band when they grow or get stronger.</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">General coaching advice in our own words. If in doubt, choose the lighter racket.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which shape, core and face suit a child?</h2></div><div class="grid">
<div class="card"><span class="pill b">Shape</span><h3 style="margin-top:10px">Round</h3><p>A round racket has its sweet spot low and in the middle, so off-centre hits still go over. Teardrop and diamond shapes move the sweet spot higher and are harder to control. Keep those for strong teenagers.</p></div>
<div class="card"><span class="pill b">Core</span><h3 style="margin-top:10px">Soft foam</h3><p>A soft EVA or foam core gives an easy, comfortable feel and helps a light swing send the ball deep. Hard cores are for strong adult players.</p></div>
<div class="card"><span class="pill b">Face</span><h3 style="margin-top:10px">Fibreglass</h3><p>Fibreglass faces are more flexible and cheaper. Stiff carbon faces are for older, stronger players. Learn more in <a href="{href("intermediate-padel-racket.html")}">racket specs explained</a>.</p></div>
<div class="card"><span class="pill i">Grip</span><h3 style="margin-top:10px">Thin handle</h3><p>Junior rackets have thinner handles. An overgrip can make a handle thicker as their hand grows, but nothing makes a thick handle thinner. See <a href="{href("padel-grip.html")}">how to hold a padel racket</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>At what age can kids start playing padel?</h2></div><div class="grid">
<div class="card"><h3>From about 3 years old</h3><p>HEAD says children can start hitting first shots from about age three, once they are strong enough to hold the racket. LTA Padel says padel lets children of all ages and abilities join in.</p></div>
<div class="card"><h3>Use the wrist cord</h3><p>The cord on the handle should go round the wrist every time. It stops the racket flying out of a small hand and hitting someone. The FIP rules say every player must wear it.</p></div>
<div class="card"><h3>Coaching and junior events</h3><p>In Great Britain, LTA Padel runs youth competitions for all ages and levels. They use a simple, fast format, usually last about half a day, and earn LTA ranking points. Ask your club about junior sessions with an accredited coach.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>When should a child move to an adult padel racket?</h2></div>
<div class="card"><p>There is no fixed age. HEAD suggests around 12 or 13; Padel Browser says usually 12 to 14. It depends on strength and technique more than birthdays. Signs they are ready:</p>
<ul style="margin:8px 0 12px;padding-left:20px;display:grid;gap:6px"><li>They are close to adult height and can swing a 330 to 355 g racket without tiring.</li><li>They play every week and their arm never hurts afterwards.</li><li>They hit with good form at the end of a session, not only at the start.</li></ul>
<p>Start with a light, round adult racket of about 350 to 360 g. Then use the <a href="{href("racket-finder.html")}">racket finder</a> to choose the next one.</p></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>First game as a family?</h3><p>The <a href="{href("beginners.html")}">beginner's guide</a> covers the basic rules, and the <a href="{href("padel-equipment.html")}">kit planner</a> shows what to bring.</p></div>
<div class="card"><h3>Buying it as a present?</h3><p>See more ideas, plus a printable voucher, in the <a href="{href("padel-gifts.html")}">padel gift finder</a>.</p></div>
<div class="card"><h3>Practice at home or the club</h3><p>Short, fun games work best for kids. Pick a few from the <a href="{href("drills.html")}">padel drills planner</a>.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Shop light rackets and kit</h3><p>Look for round rackets and check the weight in grams on each one before you buy.</p><ul class="aff-links"><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-rackets")}" {AFF_ATTR}>All rackets</a></li><li><a href="{go("padel-balls")}" {AFF_ATTR}>Padel balls</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li></ul>{AFF_NOTE}</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 24 Nov 2026: HEAD "How to choose a padel racquet for kids" (start from about 3; under 10 about 300 g, over 10 about 330 g, junior about a finger shorter; adult racket from about 12 or 13), Decathlon UK "How to choose a padel racket for children" (round control rackets; about 265 g for 5 to 8, 310 g for 8 to 11, 330 g for 12+; EVA foam), Padel Browser "Best junior padel rackets 2026" (10 Jun 2026: age and height bands, round shape, soft core, fibreglass, wrist cord, don't cut down adult rackets, move up at 12 to 14), LTA Padel "Padel for kids" and "Youth padel competitions". Weight bands in our table combine these and are rounded.</p></div></section>'''
jr_faq = [
    ("What size padel racket should a child use?", "Choose by weight more than length: about 210 to 260 g for ages 3 to 6, 260 to 300 g for 7 to 9, 300 to 330 g for 10 to 12 and 330 to 355 g for 13 to 14. Adjust for the child's height and strength."),
    ("How heavy should a junior padel racket be?", "Most junior rackets weigh between about 260 and 330 g. Younger children need the lighter end. Adult rackets usually weigh about 355 to 375 g."),
    ("At what age can a child use an adult padel racket?", "Usually around 12 to 14, when they are strong enough. Start with a light, round adult racket of about 350 to 360 g."),
    ("What shape padel racket is best for kids?", "Round. It has a low, central sweet spot that forgives off-centre hits. Teardrop and diamond rackets are harder to control."),
    ("At what age can kids start padel?", "Children can start hitting first shots from about age three, once they can hold a light racket. Coaching sessions for juniors are common at clubs."),
    ("Can a child use a cut-down adult padel racket?", "It is better not to. A shortened adult racket is still heavy and stiff and tires a young arm. Junior rackets are lighter and softer all over."),
    ("Are junior padel rackets shorter than adult rackets?", "Only a little. Older junior rackets are often about a finger shorter than an adult racket. The main difference is a lighter weight and a thinner handle."),
]
page("padel-racket-for-kids.html", "Padel Racket for Kids: Junior Size and Weight Finder by Age | Padel Glass Box",
     "Which padel racket for a child? Junior racket weight by age and height (3 to 14), shape and core, signs it is too heavy, and a free junior size finder.",
     jr, jr_faq, "Padel racket for kids")

# ---------------- PADEL LESSONS (25 Nov 2026, DEMAND R3 "padel lessons") ----------------
def lsq(name, title, opts, on):
    b = "".join(f'<button type="button" class="opt" data-v="{val}" aria-pressed="{"true" if val == on else "false"}">{e(lab)}</button>' for val, lab in opts)
    return f'<div class="q"><h3>{e(title)}</h3><div class="opts" data-ls="{name}" role="group" aria-label="{e(title)}">{b}</div></div>'
LSQ = [
    ("reg", "Where do you play?", [("uk", "UK (£)"), ("us", "US ($)"), ("eu", "Europe (€)"), ("ae", "UAE (AED)")], "uk"),
    ("type", "What kind of lesson?", [("p1", "Private, just me"), ("p2", "Shared private, 2 players"), ("p4", "Small group, 3 or 4"), ("cl", "Group clinic, 5 to 8")], "p1"),
    ("per", "The price you were quoted is", [("all", "For the whole lesson"), ("pp", "Per person")], "all"),
    ("len", "How long is the lesson?", [("30", "30 min"), ("60", "60 min"), ("90", "90 min")], "60"),
    ("blk", "How many lessons will you book?", [("1", "Just one"), ("4", "4"), ("6", "6"), ("10", "10")], "1"),
]
ls_nums = '''<div class="gen-nums">
<div class="q"><h3><label for="ls-price">Price quoted</label></h3><input class="search" id="ls-price" type="number" min="0" step="1" value="60" inputmode="decimal" style="margin:0"></div>
<div class="q"><h3><label for="ls-court">Court hire extra (0 if included)</label></h3><input class="search" id="ls-court" type="number" min="0" step="1" value="0" inputmode="decimal" style="margin:0"></div>
</div>
<div class="gen-nums">
<div class="q"><h3><label for="ls-n">Players sharing the cost</label></h3><input class="search" id="ls-n" type="number" min="1" max="8" step="1" value="1" inputmode="numeric" style="margin:0"></div>
<div class="q"><h3><label for="ls-disc">Block discount</label></h3><select class="search" id="ls-disc" style="margin:0"><option value="0">None</option><option value="10">10%</option><option value="15">15%</option><option value="20">20%</option></select></div>
</div>'''
LS_GO = {k: go(k) for k in ("padel-round-rackets", "padel-shoes", "padel-balls")}
LS_ASK = [
    "Is the coach qualified? (UK: an LTA-accredited padel coach. Elsewhere: ask which padel course they did.)",
    "Is the price for the whole lesson or per person?",
    "Is court hire included, and are there extra fees for floodlights or peak times?",
    "Are rackets and balls provided, or do I bring my own?",
    "How many players will be in the group, and are they my level?",
    "What is the cancellation window, and is there a no-show fee?",
    "Is there a discount if I book a block of lessons?",
    "What should I work on after the lesson, and what is the next step?",
]
ls = f'''<header class="hero"><div class="wrap"><h1>Padel lessons: what they cost and what to expect.</h1>
<p class="lead">Private, shared or group: see typical padel lesson prices in the UK and US, work out what your lesson really costs each, and learn what happens in a first lesson and how to pick a good coach.</p>
{quick("A private padel lesson usually costs about £40 to £80 an hour in the UK and about $50 to $160 an hour in the US. Group sessions and clinics are cheaper: about £10 to £30 or $20 to $60 per person. Many US clubs run 60-minute intro clinics for free to $40. Sharing a private lesson with 1 to 3 friends cuts the cost each a lot.")}</div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="ls">
<div class="card">
<h2 style="font-size:1.3rem;margin-bottom:4px">Lesson cost checker</h2>
<p class="muted" style="margin-top:0">Enter the price a club or coach gave you. See what it costs you per lesson, per hour and for a block, and how it compares with typical prices.</p>
{"".join(lsq(*x) for x in LSQ[:3])}
{ls_nums}
{"".join(lsq(*x) for x in LSQ[3:])}
<p class="muted" style="margin:0;font-size:.92rem">Typical ranges come from published 2026 price guides (sources below) and are rounded. Your answers are saved on this device only.</p>
</div>
<aside class="result" id="ls-out" aria-live="polite"><h2 id="ls-h">Your lesson</h2><p id="ls-p"></p><dl class="spec" id="ls-spec"></dl><p id="ls-v"></p><p id="ls-tip"></p><p id="ls-next" class="wr-src"></p></aside>
</div></section>
<script>window.LSGO={json.dumps(LS_GO)};</script>
{AD.format("lessons-mid")}
<section><div class="wrap"><div class="sh"><h2>How much do padel lessons cost?</h2><p class="muted">Typical 2026 prices. London and big US cities are often at the top of the range.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Lesson type</th><th scope="col">UK</th><th scope="col">US</th></tr></thead><tbody>
<tr><td>Private lesson, 1 player</td><td>£40 to £80 an hour</td><td>$50 to $160 an hour</td></tr>
<tr><td>Shared private, 2 players</td><td>About £25 to £50 each</td><td>No reliable published range</td></tr>
<tr><td>Group session or clinic</td><td>About £10 to £30 per person</td><td>About $20 to $60 per person</td></tr>
<tr><td>Intro or taster session</td><td>Often free or low cost at clubs; some charge for a short level check</td><td>Free to $40 for 60 minutes</td></tr>
<tr><td>Beginner course, 4 to 6 weeks</td><td>About £80 to £150</td><td>Starter packs of 4 to 6 lessons about $100 to $200</td></tr>
<tr><td>Block of lessons booked ahead</td><td>Often 10 to 20% off</td><td>Packs common, discount varies</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Always check two things: whether the price is per person or for the whole lesson, and whether court hire is included. In Europe and the UAE prices vary a lot by city and club, and we found no reliable published range, so compare two or three local quotes in the checker above.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Private, shared or group: which padel lesson should you book?</h2></div><div class="grid">
<div class="card"><span class="pill b">Private</span><h3 style="margin-top:10px">Best for fixing one thing fast</h3><p>The coach watches only you. Good for a stubborn problem like your grip, serve or play off the back glass. It is the most expensive option per person.</p></div>
<div class="card"><span class="pill b">Shared private</span><h3 style="margin-top:10px">Best value with a regular partner</h3><p>Two to four friends split one coach. Many clubs charge only a small extra amount per added player, so the cost each drops a lot. You also learn to play as a pair.</p></div>
<div class="card"><span class="pill b">Group clinic</span><h3 style="margin-top:10px">Best for your first steps</h3><p>A cheap way to learn the basics and meet players at your level. You get less personal feedback, and you may be grouped with people at a different level.</p></div>
<div class="card"><span class="pill i">Course</span><h3 style="margin-top:10px">Best for building a habit</h3><p>A weekly block of 4 to 6 sessions with the same coach and group. You repeat skills often enough to keep them.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What happens in a first padel lesson?</h2><p class="muted">Most coaches cover the same basics. The order and timing below are a typical example for a 60-minute session.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">About</th><th scope="col">What you do</th></tr></thead><tbody>
<tr><td>5 to 10 min</td><td>Warm-up and a short chat about your sport background. Some clubs do a quick level check.</td></tr>
<tr><td>10 min</td><td>How to hold the racket (the continental grip) and the ready position. Strap round your wrist.</td></tr>
<tr><td>10 to 15 min</td><td>Forehand and backhand from the back of the court, with control rather than power.</td></tr>
<tr><td>10 min</td><td>Letting the ball come off the back glass and hitting it after it rebounds. This is the new skill for most people.</td></tr>
<tr><td>10 min</td><td>Volleys at the net and where to stand with your partner.</td></tr>
<tr><td>5 min</td><td>The underarm serve: bounce, hit at or below the waist, land it diagonally.</td></tr>
<tr><td>5 to 10 min</td><td>A short game or cooperative rally to put it together. Basic scoring.</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Most coaches leave the smash, bandeja and víbora for later lessons. Read ahead with our guides to the <a href="{href("padel-grip.html")}">padel grip</a>, <a href="{href("wall-rules.html")}">playing off the walls</a> and <a href="{href("serve-rules.html")}">the serve</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What should I bring to my first padel lesson?</h2></div><div class="grid">
<div class="card"><h3>Racket and balls</h3><p>Intro sessions and clinics usually provide them. Ask when you book. If you buy later, a round racket is easiest to learn with: see the <a href="{href("racket-finder.html")}">racket finder</a>.</p></div>
<div class="card"><h3>Shoes</h3><p>Padel or tennis shoes grip best on sandy turf. Trainers are usually fine for a first intro session, but not for regular play. See the <a href="{href("padel-shoes.html")}">padel shoes guide</a>.</p></div>
<div class="card"><h3>Clothes and water</h3><p>Normal gym clothes, layers if you play outdoors in winter, and a full water bottle. Arrive about 10 minutes early. Full list in the <a href="{href("padel-equipment.html")}">kit planner</a>.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do I find a good padel coach?</h2></div><div class="grid">
<div class="card"><h3>In the UK</h3><p>Use the LTA "Find a coach" tool with the padel filter, or ask your club which coach runs beginner sessions. The main LTA qualification is the LTA Padel Instructor, a five-day course (want to coach yourself? See <a href="{href("padel-coach.html")}">how to become a padel coach</a>). Check the coach is insured and has safeguarding and first-aid training, especially for children.</p></div>
<div class="card"><h3>In the US and elsewhere</h3><p>Ask the club's pro shop or front desk, or look in the coaching section of booking apps such as Playtomic. There is no single required padel qualification everywhere, so ask what padel-specific training and experience the coach has. Some tennis pros also coach padel.</p></div>
<div class="card"><h3>Good signs</h3><p>The coach asks about your level and goals first, the lesson has a clear plan, they give you one or two things to work on, and they tell you what to do next. A "lesson" that is only feeding balls with no feedback is poor value.</p></div>
</div>
<p class="muted" style="margin-top:12px">Good-sign list is general advice in our own words.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How many padel lessons does a beginner need?</h2></div>
<div class="card"><p>There is no fixed number. A common path, in our own words:</p>
<ul style="margin:8px 0 12px;padding-left:20px;display:grid;gap:6px"><li>Take one intro session or lesson before your first proper match, so you know the grip, the serve and how the walls work.</li><li>Add two or three more hours of coached play or clinics, then join beginner open play or a social like an <a href="{href("americano.html")}">Americano</a>.</li><li>After that, many players book a 4 to 6 week course or a block of shared lessons, and take a private lesson when one thing keeps going wrong.</li></ul>
<p>Check your progress with the <a href="{href("level-calculator.html")}">padel level calculator</a>, and practise between lessons with the <a href="{href("drills.html")}">drills planner</a>.</p></div></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:860px"><div class="sh"><h2>What should I ask before booking a padel lesson?</h2><p class="muted">Tick each one off as you ask. Saved on this device.</p></div>
<div class="card">{checklist("lsask", LS_ASK)}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Before your first lesson</h3><p>Learn the four basic rules in the <a href="{href("beginners.html")}">beginner's guide</a>, follow the <a href="{href("padel-beginner-plan.html")}">30-day beginner plan</a>, and see your full budget with the <a href="{href("padel-cost.html")}">padel cost calculator</a>.</p></div>
<div class="card"><h3>After a few lessons</h3><p>Find your level with the <a href="{href("level-calculator.html")}">level calculator</a> so you join the right group sessions.</p></div>
<div class="card"><h3>Ready for your own racket?</h3><p>Answer three questions in the <a href="{href("racket-finder.html")}">racket finder</a>, check one you found with the <a href="{href("best-padel-racket-for-beginners.html")}">beginner racket checker</a>, or see <a href="{href("cheap-padel-rackets.html")}">good cheap rackets</a>.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Gear for your lessons</h3><p>Most clubs lend rackets for intro sessions. Once you book regular lessons, your own racket and shoes help you improve faster.</p><ul class="aff-links"><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-shoes")}" {AFF_ATTR}>Padel shoes</a></li><li><a href="{go("padel-balls")}" {AFF_ATTR}>Padel balls</a></li></ul>{AFF_NOTE}</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 25 Nov 2026. UK prices: UK Padel Guide "Padel coaching cost UK 2026" (13 Oct 2026), Padeli "Padel coaching in the UK 2026" (updated 22 Nov 2026) and "Padel lessons for beginners UK" (28 Oct 2026), RacketRise "How to find a padel coach in the UK" (updated 6 Nov 2026), Padel Finders "How much does padel cost in the UK" (Feb 2026), Park Sports London (shared lessons up to 3 players, small fee per extra player). US prices: Padel Browser "How much does padel cost in the US" (8 Jun 2026), "First padel lesson: intro clinics in the US" (15 Oct 2026) and "How to choose a padel coach" (18 May 2026), Bounce "Why is padel so expensive" (23 Jul 2026), Miami Living "Best padel clubs in Miami 2026" (20 Sep 2026). First lesson content: LTA Padel "What to expect from your first padel session" (16 Oct 2026) plus the UK and US guides above. Coach qualification: LTA Level 2 Padel Instructor, five-day course (Padeli, RacketRise). Prices are rounded ranges, not quotes, and change often. Left out: UAE and European price ranges (no reliable published data), single-source coach certifications.</p></div></section>'''
ls_faq = [
    ("How much does a padel lesson cost?", "A private padel lesson usually costs about £40 to £80 an hour in the UK and about $50 to $160 an hour in the US. Group sessions and clinics cost about £10 to £30 or $20 to $60 per person."),
    ("How much is a group padel lesson?", "In the UK about £10 to £30 per person per session. In the US clinics usually cost about $20 to $60 per person, and many clubs run 60-minute intro clinics for free to $40."),
    ("Can I share a private padel lesson with friends?", "Usually yes. Many coaches let 2 to 4 players share one private lesson for a small extra fee per player, which makes the cost each much lower. Ask when you book."),
    ("How long is a padel lesson?", "Most private lessons are 60 minutes. Group clinics are usually 60 or 90 minutes, and US intro clinics are usually 60 minutes."),
    ("What do you learn in a first padel lesson?", "The grip and ready position, forehand and backhand, playing the ball after it comes off the back glass, volleys at the net, the underarm serve and a short game with basic scoring."),
    ("Do I need my own racket for a padel lesson?", "Not for a first lesson. Intro sessions and clinics usually lend rackets and balls. Ask the club when you book."),
    ("How many padel lessons do I need as a beginner?", "There is no fixed number. One intro session before your first match, then two or three more hours of coaching or clinics, is a common way to start. After that many players book a 4 to 6 week course."),
]
page("padel-lessons.html", "Padel Lessons: UK and US Cost, First Lesson, Cost Checker",
     "How much do padel lessons cost? Private about £40-£80 or $50-$160 an hour, groups less. What a first lesson covers, finding a coach, and a cost checker.",
     ls, ls_faq, "Padel lessons")

page("privacy.html", f"Privacy Policy | {SITE}", f"{SITE} privacy policy: how we use cookies, Google AdSense, Google Analytics and affiliate links, what data is stored and how to opt out.",
     f'<section><div class="wrap" style="max-width:760px"><h1>Privacy policy</h1><p>Last updated: {e(UPDATED)}.</p><h2>What we collect</h2><p>Your score, checklist ticks and quiz answers are saved only in your own browser. If you join our email list, we keep your email address with our email provider, Kit (kit.com), to send you the cheat sheet and our updates. Every email has an unsubscribe link, and you can ask us to delete your address at any time.</p><h2>Analytics</h2><p>We use Google Analytics to count visits and see which pages are popular. It uses cookies and collects details like pages viewed, approximate location and device type.</p><h2>Advertising</h2><p>This site uses Google AdSense. Google and its partners use cookies to show ads based on your visits to this and other websites. You can turn off personalised ads at <a href="https://adssettings.google.com">Google Ads Settings</a>. Learn more at <a href="https://policies.google.com/technologies/partner-sites">policies.google.com/technologies/partner-sites</a>.</p><h2>Affiliate links</h2><p>Some links may be affiliate links. If you buy through them, we may earn a small fee at no extra cost to you.</p><h2>Contact</h2><p>Email <a href="mailto:awaiskaramat@hotmail.com">awaiskaramat@hotmail.com</a>.</p></div></section>', crumb="Privacy policy")
page("404.html", f"Page not found | {SITE}", "This page doesn't exist.",
     f'<section><div class="wrap"><h1>That one went out.</h1><p class="lead">This page doesn\'t exist.</p><a class="btn lime" href="{href("index.html")}">Back to the home page</a></div></section>')

page("thanks.html", f"Check your inbox | {SITE}", "Confirm your email to get the free padel rules cheat sheet.", NL_THANKS)
page("welcome.html", f"Your padel cheat sheet | {SITE}", "Download your free padel rules cheat sheet.", NL_WELCOME)

# ---------------- PADEL RANKINGS (25 Nov 2026, RADAR P1 "best padel player in the world" / "padel rankings") ----------------
RK_DATE = "14 Dec 2026"
RK_PREV = "30 Nov 2026"
# FIP ranking of 14 Dec 2026 (first ranking after the Premier Padel Finals, Barcelona 10-13 Dec). Checked 20 Dec 2026.
# Men: Padel Addict "Ranking FIP y Race 2026 tras las Premier Padel Finals" (16 Dec), Tennis Tonic (16 Dec) and StudyPadel "Official FIP World Ranking" (updated 14 Dec): same names and points in all three.
# Women: top 10 in Padel Addict + Tennis Tonic (same); 11-20 Padel Addict only (labelled on the page).
# Moves = OUR comparison with the 30 Nov 2026 table we published (sources use different baselines). None = new in the top 20.
# Country: men from StudyPadel + Actu Padel (30 Nov); Esbrí single-source, left blank. Women: top 10 from our earlier two-source tables.
RK_MEN = [("1", "Arturo Coello", "Spain", 19720, 0), ("1", "Agustín Tapia", "Argentina", 19720, 0), ("3", "Alejandro Galán", "Spain", 12580, 0), ("3", "Federico Chingotto", "Argentina", 12580, 0),
          ("5", "Juan Lebrón", "Spain", 9430, 0), ("5", "Leandro Augsburger", "Argentina", 9430, 0), ("7", "Franco Stupaczuk", "Argentina", 5800, 0), ("8", "Miguel Yanguas", "Spain", 4860, 1),
          ("9", "Jon Sanz", "Spain", 4780, 2), ("10", "Paquito Navarro", "Spain", 4770, -2), ("11", "Martín Di Nenno", "Argentina", 4520, -1), ("12", "Fran Guerrero", "Spain", 4430, 0),
          ("13", "Gonzalo Alfonso", "Argentina", 4225, 0), ("14", "Tino Libaak", "Argentina", 4135, 0), ("15", "Juan Tello", "Argentina", 3980, 1), ("16", "Maxi Arce", "Argentina", 3820, 4),
          ("17", "Lucas Bergamini", "Brazil", 3615, 0), ("18", "Javier Leal", "Spain", 3575, -3), ("19", "Juanlu Esbrí", "", 3490, None), ("20", "Momo González", "Spain", 3470, -1)]
RK_WOMEN = [("1", "Gemma Triay", "Spain", 14830, 0), ("2", "Delfina Brea", "Argentina", 14740, -1), ("3", "Bea González", "Spain", 14080, 0), ("3", "Paula Josemaría", "Spain", 14080, 1),
            ("5", "Ariana Sánchez", "Spain", 12590, 0), ("5", "Andrea Ustero", "Spain", 12590, 1), ("7", "Claudia Fernández", "Spain", 10970, 0), ("8", "Martina Calvo", "Spain", 10370, 0),
            ("9", "Sofía Araújo", "Portugal", 5680, 0), ("10", "Claudia Jensen", "Argentina", 5460, 0), ("11", "Tamara Icardo", "", 5115, 1), ("12", "Marta Ortega", "", 5080, -1),
            ("13", "Marina Guinart", "", 4020, 0), ("14", "Alejandra Alonso", "", 3690, 0), ("15", "Alejandra Salazar", "", 3330, 0), ("16", "Aranzazu Osoro", "", 3180, 1),
            ("16", "Verónica Virseda", "", 3180, 0), ("18", "Beatriz Caldera", "", 2995, 2), ("19", "Raquel Eugenio", "", 2960, None), ("20", "Núria Rodríguez", "", 2940, -2)]
RK_PREV_PTS = {'Arturo Coello': 20320, 'Agustín Tapia': 20320, 'Alejandro Galán': 12880, 'Federico Chingotto': 12880, 'Juan Lebrón': 8200, 'Leandro Augsburger': 8200, 'Franco Stupaczuk': 6000, 'Paquito Navarro': 4900, 'Miguel Yanguas': 4860, 'Martín Di Nenno': 4850, 'Jon Sanz': 4780, 'Fran Guerrero': 4430, 'Gonzalo Alfonso': 4000, 'Tino Libaak': 3910, 'Javier Leal': 3800, 'Juan Tello': 3760, 'Lucas Bergamini': 3750, 'Coki Nieto': 3690, 'Momo González': 3670, 'Maxi Arce': 3600, 'Gemma Triay': 15460, 'Delfina Brea': 15460, 'Bea González': 14080, 'Paula Josemaría': 13180, 'Ariana Sánchez': 12920, 'Andrea Ustero': 12720, 'Claudia Fernández': 11570, 'Martina Calvo': 9740, 'Sofía Araújo': 5680, 'Claudia Jensen': 5265, 'Marta Ortega': 4950, 'Tamara Icardo': 4785, 'Marina Guinart': 4020, 'Alejandra Alonso': 3690, 'Alejandra Salazar': 3330, 'Verónica Virseda': 3180, 'Aranzazu Osoro': 3135, 'Núria Rodríguez': 2965, 'Giulia Dal Pozzo': 2910, 'Beatriz Caldera': 2905}  # FIP ranking of 30 Nov 2026 (our earlier table)
# Points per round. 2026: LTA Padel guide (17 Apr 2026) + "old" values on Premier Padel's 2027 table + Wikipedia copy of FIP table. 2027: Premier Padel (10 Jun 2026).
RK_PTS = {
    "2026": {"major": {"w": 2000, "f": 1200, "sf": 720, "qf": 360, "r16": 180, "r32": 90, "r64": 35},
             "p1": {"w": 1000, "f": 600, "sf": 360, "qf": 180, "r16": 90, "r32": 45, "r64": 22},
             "p2": {"w": 600, "f": 360, "sf": 180, "qf": 90, "r16": 45, "r32": 22}},
    "2027": {"major": {"w": 2000, "f": 1200, "sf": 720, "qf": 380, "r16": 200, "r32": 100, "r64": 50},
             "p1": {"w": 1000, "f": 600, "sf": 380, "qf": 200, "r16": 110, "r32": 55, "r64": 35},
             "p2": {"w": 600, "f": 380, "sf": 200, "qf": 110, "r16": 55, "r32": 35}},
}
RK_RN = [("w", "Winner"), ("f", "Runner-up (lost the final)"), ("sf", "Semi-final"), ("qf", "Quarter-final"), ("r16", "Last 16"), ("r32", "Last 32"), ("r64", "Last 64 (first round)")]
def _rk_mv(m):
    if m is None: return f'<span class="rk-up" title="Not in the top 20 on {RK_PREV}">New</span>'
    if m > 0: return f'<span class="rk-up" title="Up {m} since {RK_PREV}">&#9650; {m}</span>'
    if m < 0: return f'<span class="rk-dn" title="Down {-m} since {RK_PREV}">&#9660; {-m}</span>'
    return f'<span class="muted" title="Same place as {RK_PREV}">=</span>'
def _rk_table(rows, gid):
    top = rows[0][3]
    return (f'<div class="card" style="padding:8px 16px;overflow-x:auto"><table class="mt rk-t" id="{gid}"><thead><tr><th scope="col">Rank</th><th scope="col">Move</th><th scope="col">Player</th><th scope="col">Points</th><th scope="col">Behind No.1</th></tr></thead><tbody>' + "".join(
        f'<tr data-n="{e(n.lower())}"><td>{"=" + r if [x[0] for x in rows].count(r) > 1 else r}</td><td>{_rk_mv(m)}</td><td>{e(n)}{f" <span class=muted>({e(c)})</span>" if c else ""}</td><td>{p:,}</td><td>{"-" if p == top else f"{top - p:,}"}</td></tr>' for r, n, c, p, m in rows) + "</tbody></table></div>")
def _rk_pts(y):
    t = RK_PTS[y]
    return '<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Round reached</th><th scope="col">Major</th><th scope="col">P1</th><th scope="col">P2</th></tr></thead><tbody>' + "".join(
        f'<tr><td>{lab}</td>' + "".join(f'<td>{t[c][k]:,}</td>' if k in t[c] else '<td>No round</td>' for c in ("major", "p1", "p2")) + "</tr>" for k, lab in RK_RN) + "</tbody></table></div>"
def rkq(name, title, opts, on):
    b = "".join(f'<button type="button" class="opt" data-v="{val}" aria-pressed="{"true" if val == on else "false"}">{e(lab)}</button>' for val, lab in opts)
    return f'<div class="q"><h3>{e(title)}</h3><div class="opts" data-rk="{name}" role="group" aria-label="{e(title)}">{b}</div></div>'
def _rk_chg_tbl(n=8):
    def rows(L):
        return "".join(f'<tr><td>{e(nm)}</td><td>{RK_PREV_PTS[nm]:,}</td><td>{p:,}</td><td>{"+" if p - RK_PREV_PTS[nm] > 0 else ""}{p - RK_PREV_PTS[nm]:,}</td></tr>' for r, nm, c, p, m in L[:n] if nm in RK_PREV_PTS)
    head = f'<thead><tr><th scope="col">Player</th><th scope="col">{RK_PREV}</th><th scope="col">{RK_DATE}</th><th scope="col">Change</th></tr></thead>'
    return ('<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));margin-top:16px">'
            f'<div class="card" style="padding:8px 16px;overflow-x:auto"><h3 style="margin:10px 0 4px">Men\'s top 8: points before and after</h3><table class="mt">{head}<tbody>{rows(RK_MEN)}</tbody></table></div>'
            f'<div class="card" style="padding:8px 16px;overflow-x:auto"><h3 style="margin:10px 0 4px">Women\'s top 8: points before and after</h3><table class="mt">{head}<tbody>{rows(RK_WOMEN)}</tbody></table></div></div>')
# 26 Dec 2026 striking distance 4th pass: 2027 pairs ("padel new pairs 2027", "who will X play with in 2027").
# Checked 26 Dec 2026 in: Tennis Tonic (15 Dec), Actu Padel men (14 Dec) + women (10 Dec), Analistas Padel EN (17 Dec, upd. 22 Dec),
# Vibrando Padel (22 Dec), Padel Addict women (14 Dec), PadelStar (18 Dec, upd. 21 Dec). Status label = what 2+ of them agree on.
# Points: our sum of the 14 Dec ranking above when both players are in our top 20; "*" = one player outside our top 20, total from Actu Padel (14 Dec ranking).
RK_PAIRS_MEN = [
    ("Arturo Coello / Agustín Tapia", "Same pair", "Expected to stay together", 39440, ""),
    ("Alejandro Galán / Federico Chingotto", "Same pair", "Staying together", 25160, ""),
    ("Juan Lebrón / Leo Augsburger", "Same pair", "Staying together", 18860, ""),
    ("Franco Stupaczuk / Jon Sanz", "Same pair", "Expected to stay together", 10580, ""),
    ("Paquito Navarro / Martín Di Nenno", "Same pair", "Staying together", 9290, ""),
    ("Gonzalo Alfonso / Tino Libaak", "Same pair", "Expected to stay together", 8360, ""),
    ("Miguel Yanguas / Aimar Goñi", "New", "Agreed (Goñi)", 7915, "*"),
    ("Fran Guerrero / Coki Nieto", "New", "Reported, not announced", 7890, "*"),
    ("Maxi Arce / Javier Leal", "New", "Announced (Arce)", 7395, ""),
    ("Juan Tello / Lucas Campagnolo", "New", "Reported, not announced", 7370, "*"),
    ("Momo González / Edu Alonso", "Together again", "Reported, not announced", 6855, "*"),
]
RK_PAIRS_WOMEN = [
    ("Gemma Triay / Delfina Brea", "Open", "No decision: both injured", 29570, ""),
    ("Ariana Sánchez / Paula Josemaría", "Together again", "Reported, not announced", 26670, ""),
    ("Bea González / Andrea Ustero", "New", "Expected, not announced", 26670, ""),
    ("Claudia Fernández / Martina Calvo", "Same pair", "Staying together", 21340, ""),
]
def _rk_pairs_tbl(rows, cap):
    return (f'<div class="card" style="padding:8px 16px;overflow-x:auto"><h3 style="margin:10px 0 4px">{cap}</h3><table class="mt"><thead><tr><th scope="col">Pair for 2027</th><th scope="col">New?</th><th scope="col">Status (26 Dec)</th><th scope="col">Combined points</th></tr></thead><tbody>'
            + "".join(f'<tr><td>{e(n)}</td><td>{e(k)}</td><td>{e(st)}</td><td>{p:,}{fl}</td></tr>' for n, k, st, p, fl in rows) + '</tbody></table></div>')
RK_JS = {"pts": RK_PTS, "men": [[r, n, p] for r, n, c, p, m in RK_MEN], "women": [[r, n, p] for r, n, c, p, m in RK_WOMEN], "date": RK_DATE, "prevDate": RK_PREV, "prev": RK_PREV_PTS, "pairs": {"men": [[n, p] for n, k, st, p, fl in RK_PAIRS_MEN], "women": [[n, p] for n, k, st, p, fl in RK_PAIRS_WOMEN]}}
rk = f'''<header class="hero"><div class="wrap"><h1>Padel rankings 2026: the FIP world ranking top 20</h1>
<p class="lead">The men's and women's FIP padel world ranking, with points, places moved this week and the gap to number 1. Then learn how FIP ranking points work and test a season in the points calculator.</p>
{quick(f"In the first FIP ranking after the Premier Padel Finals ({RK_DATE}), Arturo Coello and Agustín Tapia are joint men's world number 1 with 19,720 points, 7,140 ahead of Galán and Chingotto, and Gemma Triay is the women's number 1 with 14,830 points, only 90 ahead of Delfina Brea. Juan Lebrón and Leo Augsburger won the Finals in Barcelona (7-5, 6-7, 7-6 over Coello and Tapia) and gained 1,230 points; Paula Josemaría and Bea González won the women's title. The FIP ranking adds each player's best 22 results from the last 52 weeks: a Major win is worth 2,000 points, the Finals 1,500, a P1 1,000 and a P2 600. For 2027, the top six men's pairs are set to stay together, while Ari Sánchez and Paula Josemaría (reported) and Bea González and Andrea Ustero (expected) lead the women's partner changes.", "2026-12-26")}
<p class="muted" style="margin:10px 0 0">Jump to: <a href="#pairs-2027">new pairs for 2027</a> · <a href="#after-finals">points won and lost after the Finals</a> · <a href="#finals-2026">Finals 2026 results</a> · <a href="#year-end">year-end number 1</a> · <a href="#rk-gap">compare two players</a> · <a href="#rk">points calculator</a>. The tables below are the FIP ranking of {RK_DATE}, the first after the Finals, checked in three sources on 20 Dec 2026.</p></div></header>
<script>window.RK={json.dumps(RK_JS, ensure_ascii=False)};</script>
<section style="padding-top:10px"><div class="wrap"><div class="sh"><h2>Who is number 1 in padel right now?</h2><p class="muted">FIP world ranking of {RK_DATE}, the first ranking after the Premier Padel Finals. "Move" shows places gained or lost since the ranking of {RK_PREV} (before the Finals); "New" means not in that top 20.</p></div>
<div class="card rk-find"><label for="rk-q"><strong>Find a player</strong></label> <input id="rk-q" class="ag-q" type="search" placeholder="Type a name, e.g. Galán or Brea" autocomplete="off"> <span id="rk-qn" class="muted" aria-live="polite"></span></div>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));margin-top:14px">
<div><h3 style="margin:0 0 10px">Men's FIP ranking top 20</h3>{_rk_table(RK_MEN, "rk-men")}</div>
<div><h3 style="margin:0 0 10px">Women's FIP ranking top 20</h3>{_rk_table(RK_WOMEN, "rk-women")}</div>
</div>
<p class="muted" style="margin-top:12px">"=" before a rank means players share that place on the same points. Partners who play the same events together usually end up level, which is why the men's number 1 spot is shared. Countries are shown where two sources agree. Women's places 11 to 20 come from one source (Padel Addict); the men's top 20 and women's top 10 match in two or three.</p></div></section>
<section style="padding-top:0" id="after-finals"><div class="wrap"><div class="sh"><h2>Who gained and lost ranking points after the Finals?</h2><p class="muted">Points in the FIP ranking of {RK_DATE} compared with {RK_PREV}, the last ranking before Barcelona. Points from the same weeks a year ago drop off as new ones are added, so a title is not always a straight +1,500.</p></div>
<div class="grid">
<div class="card"><span class="pill i">Men</span><h3 style="margin-top:10px">Lebrón and Augsburger +1,230</h3><p>The Finals champions went from 8,200 to 9,430 points. They stay joint 5th, but the gap to Galán and Chingotto shrank from 4,680 to 3,150 points.</p></div>
<div class="card"><span class="pill i">Men</span><h3 style="margin-top:10px">Coello and Tapia still far ahead</h3><p>They lost the final and dropped 600 points to 19,720, but they still lead by 7,140 points, more than three Major titles.</p></div>
<div class="card"><span class="pill i">Women</span><h3 style="margin-top:10px">Triay alone at number 1</h3><p>Gemma Triay (14,830) now leads Delfina Brea (14,740) by just 90 points. Finals champions Josemaría and González are level on 14,080, 750 behind.</p></div>
<div class="card"><span class="pill i">Top 20</span><h3 style="margin-top:10px">Who moved in and out</h3><p>Jon Sanz is back in the men's top 10 (9th) and Paquito Navarro drops to 10th. Maxi Arce climbs four places to 16th. New in the top 20: Juanlu Esbrí (19th) and Raquel Eugenio (19th).</p></div>
</div>
<div class="card" id="rk-chg" style="margin-top:16px">
<h3 style="margin:0 0 4px">Points change chart: the whole top 20</h3>
<p class="muted" style="margin:0 0 12px;font-size:.92rem">Pick a list and an order. Green bars gained points, red bars lost points.</p>
<div style="display:flex;gap:12px;flex-wrap:wrap;margin-bottom:12px"><div class="seg" id="rkc-g" role="group" aria-label="Which ranking"><button type="button" data-v="men" aria-pressed="true">Men</button><button type="button" data-v="women" aria-pressed="false">Women</button></div>
<div class="seg" id="rkc-o" role="group" aria-label="Order"><button type="button" data-v="rank" aria-pressed="true">By rank</button><button type="button" data-v="up" aria-pressed="false">Biggest gains</button><button type="button" data-v="dn" aria-pressed="false">Biggest drops</button></div></div>
<div id="rkc-out" aria-live="polite"></div>
<p id="rkc-sum" class="muted" style="margin:10px 0 0;font-size:.92rem"></p>
</div>
{_rk_chg_tbl()}
<p class="muted" style="margin-top:12px;font-size:.9rem">Change = points on {RK_DATE} minus points on {RK_PREV}, worked out by us from the two rankings on this page. It covers both weeks (7 and 14 Dec), not only the Finals.</p></div></section>
<section style="padding-top:0" id="finals-2026"><div class="wrap" style="max-width:860px"><div class="sh"><h2>Premier Padel Finals 2026 results: who won in Barcelona?</h2><p class="muted">The last event of the season, Palau Sant Jordi, Barcelona, 10 to 13 December 2026. Finals played on Sunday 13 December.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Draw</th><th scope="col">Champions</th><th scope="col">Runners-up</th><th scope="col">Score</th></tr></thead><tbody>
<tr><td>Men</td><td><strong>Juan Lebrón / Leo Augsburger</strong></td><td>Agustín Tapia / Arturo Coello</td><td>7-5, 6-7, 7-6</td></tr>
<tr><td>Women</td><td><strong>Paula Josemaría / Bea González</strong></td><td>Martina Calvo / Claudia Fernández</td><td>6-4, 6-2</td></tr>
</tbody></table></div>
<div class="grid" style="margin-top:16px">
<div class="card"><span class="pill i">Men</span><h3 style="margin-top:10px">A 2 hour 45 minute final</h3><p>Lebrón and Augsburger, ranked joint 5th, beat the world number 1s in a third-set tie-break. Every set at the Finals is settled by a <a href="{href("tie-break.html")}">tie-break at 6-6</a>.</p></div>
<div class="card"><span class="pill i">Women</span><h3 style="margin-top:10px">The top seeds hold on</h3><p>Josemaría and González won in straight sets in about 1 hour 37 minutes, their 8th title together in 2026, the most of any women's pair this season.</p></div>
<div class="card"><span class="pill b">Ranking</span><h3 style="margin-top:10px">What it means for points</h3><p>Each Finals winner gets 1,500 points. Those points replace whatever the player won at the 2025 Finals, so the real change is the new points minus last year's. Use the <a href="#rk-gap">player gap tool</a> to see what 1,500 points can close.</p></div>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Results: Padel Addict ("2026 Premier Padel Finals Champions", 14 Dec 2026) and StudyPadel ("Barcelona Finals 2026" results and draw), checked 14 Dec 2026; both give the same finalists and scores. Match lengths and the 8 titles: Padel Addict, with StudyPadel also listing an 8th title together. Draws, times and tickets: <a href="{href("premier-padel-finals.html")}">Premier Padel Finals 2026</a>.</p></div></section>
<section style="padding-top:0" id="year-end"><div class="wrap" style="max-width:860px"><div class="sh"><h2>Who finished 2026 as the padel world number 1?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col"></th><th scope="col">Men</th><th scope="col">Women</th></tr></thead><tbody>
<tr><td>Year-end number 1</td><td>Arturo Coello (Spain) and Agustín Tapia (Argentina)</td><td>Gemma Triay (Spain) and Delfina Brea (Argentina)</td></tr>
<tr><td>Points before the Finals</td><td>20,320 each ({RK_PREV})</td><td>15,460 each ({RK_PREV})</td></tr>
<tr><td>Lead before the Finals</td><td>7,440 over Galán and Chingotto</td><td>1,380 over Bea González</td></tr>
<tr><td>Points after the Finals ({RK_DATE})</td><td>19,720 each, 7,140 ahead</td><td>Triay 14,830, Brea 14,740: Triay alone at number 1 by 90 points</td></tr>
<tr><td>Why it was safe</td><td>The lead was almost five times the 1,500 points for winning the Finals</td><td>FIP confirmed it on 30 Nov 2026, before the Finals</td></tr>
<tr><td>Season in short</td><td>All four 2026 Majors won</td><td>7 titles and 15 finals in 23 tour events; number 1 for the second year in a row</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Women: FIP news "Triay and Brea end 2026 on the throne" (30 Nov 2026). Men: Padel Addict (14 Dec 2026) says Coello and Tapia end the year as number 1s; our own check is the maths above using the {RK_PREV} ranking (Padel Addict + Actu Padel), and the {RK_DATE} ranking keeps them on top. Every past men's number 1: <a href="{href("best-padel-players.html")}">best padel players of all time</a>.</p></div></section>
<section style="padding-top:0" id="pairs-2027"><div class="wrap"><div class="sh"><h2>Padel pairs 2027: who plays with whom, and where do they start?</h2><p class="muted">The off-season is when pros change partners. This is what was known on 26 December 2026, with each pair's combined points in the FIP ranking of {RK_DATE}.</p></div>
<p><strong>Quick answer:</strong> the top six men's pairs, led by Coello and Tapia, are set to stay together for 2027. The big changes are in the women's game: Ari Sánchez and Paula Josemaría are reported to be reuniting and Bea González and Andrea Ustero to be teaming up, but neither pair had been announced by 26 December. Number 1s Triay and Brea have made no decision while both recover from injuries.</p>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,460px),1fr));margin-top:14px">
{_rk_pairs_tbl(RK_PAIRS_MEN, "Men's pairs for 2027")}
{_rk_pairs_tbl(RK_PAIRS_WOMEN, "Women's pairs for 2027")}
</div>
<div class="grid" style="margin-top:16px">
<div class="card"><span class="pill i">Men</span><h3 style="margin-top:10px">The top six stay, the changes start at 7th</h3><p>No top-six men's pair has announced a split. Below them, Yanguas joins Aimar Goñi, Arce joins Javier Leal, and Guerrero, Tello and Momo González are reported with new partners. The pairs ranked 7th to 10th are only 545 points apart, so early 2027 results will sort them out.</p></div>
<div class="card"><span class="pill i">Women</span><h3 style="margin-top:10px">Two new pairs on exactly the same points</h3><p>Sánchez and Josemaría add up to 26,670 points. So do González and Ustero (14,080 + 12,590 in both cases). Only Triay and Brea, if they stay together, would start higher, with 29,570.</p></div>
<div class="card"><span class="pill b">Ranking</span><h3 style="margin-top:10px">Points stay with the player</h3><p>A player who changes partner keeps every point they have won. Entry lists and seeds go by the two players' ranking points, so the combined total is a good guide to where a new pair starts, and a split does not cost ranking points. They only fall when last year's results drop off.</p></div>
</div>
<div class="card" id="rkp" style="margin-top:16px">
<h3 style="margin:0 0 4px">Make your own 2027 pair</h3>
<p class="muted" style="margin:0 0 12px;font-size:.92rem">Pick any two players from the same top 20. See their combined points and where that pair would sit among the 2027 pairs above.</p>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:14px">
<div><label for="rkp-a"><strong>Player 1</strong></label><select class="search" id="rkp-a" style="margin-top:6px"></select></div>
<div><label for="rkp-b"><strong>Player 2</strong></label><select class="search" id="rkp-b" style="margin-top:6px"></select></div></div>
<div id="rkp-out" aria-live="polite" style="margin-top:14px"></div>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">How we label each pair: "Staying together", "Agreed" or "Announced" means a player said so, reported by at least two outlets; "Expected" means outlets agree but no player has said it; "Reported, not announced" means press reports only. Combined points are our sum of the {RK_DATE} ranking; * = one player is outside our top 20, total from Actu Padel. Pairs that only one outlet reported are left out. Sources, checked 26 Dec 2026: Tennis Tonic (15 Dec), Actu Padel (men 14 Dec, women 10 Dec), Analistas Padel "New Premier Padel pairs 2027" (17 Dec, updated 22 Dec), Vibrando Padel (22 Dec), Padel Addict (women, 14 Dec) and PadelStar (18 Dec, updated 21 Dec). Injuries: Padel Addict, PadelStar and Analistas Padel. We will update this when Premier Padel publishes the first 2027 entry lists.</p></div></section>
<section style="padding-top:0" id="rk-gap"><div class="wrap" style="max-width:860px"><div class="sh"><h2>How far apart are two players in the ranking?</h2><p class="muted">Pick any two players from the same top 20. See the points gap and how many titles it equals.</p></div>
<div class="card" id="rkg"><div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:14px">
<div><label for="rkg-a"><strong>Player 1</strong></label><select class="search" id="rkg-a" style="margin-top:6px"></select></div>
<div><label for="rkg-b"><strong>Player 2</strong></label><select class="search" id="rkg-b" style="margin-top:6px"></select></div></div>
<div id="rkg-out" aria-live="polite" style="margin-top:14px"></div>
<p class="muted" style="margin:10px 0 0;font-size:.9rem">Uses the FIP ranking of {RK_DATE}. Titles needed is a simple guide: real changes also depend on which old points drop off that week.</p></div></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:860px"><div class="sh"><h2>FIP ranking or FIP Race: what is the difference?</h2><p class="muted">Two lists, two jobs. This is why the 15th-ranked man is not at the Finals.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col"></th><th scope="col">FIP ranking</th><th scope="col">FIP Race</th></tr></thead><tbody>
<tr><td>Results counted</td><td>Best 22 from the last 52 weeks</td><td>Best 22 from this calendar year only</td></tr>
<tr><td>Used for</td><td>Entry to events and seeding</td><td>Who plays the season Finals (top 16)</td></tr>
<tr><td>Resets</td><td>Never: old points drop off week by week</td><td>Every 1 January</td></tr>
<tr><td>Men's No.1 (after the Mexico Major)</td><td>Coello and Tapia, 20,320</td><td>Coello and Tapia, 18,820</td></tr>
<tr><td>Example</td><td>Javier Leal is 15th (3,800)</td><td>Leal is 17th (3,575), one place short of the Finals</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Race figures: Padel Addict's Race table after the Mexico Major. The 16 men and 16 women who qualified are listed on our <a href="{href("premier-padel-finals.html")}#qualified">Premier Padel Finals 2026</a> page.</p></div></section>
{AD.format("rankings-mid")}
<section style="padding-top:0"><div class="wrap quiz" id="rk">
<div class="card">
<h2 style="font-size:1.3rem;margin-bottom:4px">Ranking points calculator</h2>
<p class="muted" style="margin-top:0">Add tournament results one by one: the level and the round reached. See the points, the total from your best results, and where that total would sit against today's top 10.</p>
{rkq("yr", "Which points table?", [("2026", "2026 (current)"), ("2027", "2027 (new table)")], "2026")}
{rkq("cat", "Tournament level", [("major", "Major"), ("p1", "P1"), ("p2", "P2")], "p1")}
{rkq("rd", "Round reached", [(k, lab.split(" (")[0]) for k, lab in RK_RN], "qf")}
<div style="display:flex;gap:10px;flex-wrap:wrap;margin:6px 0 14px"><button class="btn sm" type="button" id="rk-add">Add this result</button><button class="btn sm ghost" type="button" id="rk-demo">Try an example season</button><button class="btn sm ghost" type="button" id="rk-clear">Clear all</button></div>
<ol id="rk-list" class="rk-list"></ol>
<p class="muted" style="margin:0;font-size:.92rem">Only Major, P1 and P2 events are in the calculator. Real totals also include season Finals and CUPRA FIP Tour events, and points from a year ago drop off week by week. Your list is saved on this device only.</p>
</div>
<aside class="result" id="rk-out" aria-live="polite"><h2 id="rk-h">0 points</h2><p id="rk-p">Add a result to start.</p><dl class="spec" id="rk-spec"></dl><p id="rk-v"></p><p id="rk-next" class="wr-src"></p></aside>
</div></section>

<section><div class="wrap"><div class="sh"><h2>How does the padel world ranking work?</h2></div><div class="grid">
<div class="card"><span class="pill b">Counting</span><h3 style="margin-top:10px">Best 22 results</h3><p>Each player's ranking is the total of their best 22 results in Premier Padel and CUPRA FIP Tour events. Weaker results beyond those 22 do not count.</p></div>
<div class="card"><span class="pill b">Time</span><h3 style="margin-top:10px">A rolling 52 weeks</h3><p>Points stay for one year. When the same week comes round again, last year's points drop off and this year's result replaces them. To keep points, a player must match or beat what they did a year earlier.</p></div>
<div class="card"><span class="pill b">Players</span><h3 style="margin-top:10px">Points belong to each player</h3><p>Padel is played in pairs, but the ranking is for individuals. If a player changes partner, they keep the points they have already won.</p></div>
<div class="card"><span class="pill b">Race</span><h3 style="margin-top:10px">The Race is this year only</h3><p>The FIP Race counts only results from the current calendar year, again the best 22. The top 16 in the Race qualify for the season-ending Premier Padel Finals, held in Barcelona.</p></div>
<div class="card"><span class="pill b">Levels</span><h3 style="margin-top:10px">Bigger events, more points</h3><p>The Premier Padel tour has four levels: Majors, P1, P2 and the Finals. Below it, the CUPRA FIP Tour has Platinum, Gold, Silver and Bronze events, worth far fewer points.</p></div>
<div class="card"><span class="pill b">You</span><h3 style="margin-top:10px">Not the same as your club level</h3><p>The FIP ranking is only for players in pro tour events. Club and app levels, such as Playtomic's, are a separate system. Find yours with the <a href="{href("level-calculator.html")}">padel level calculator</a>.</p></div>
</div>
<p class="muted" style="margin-top:12px">The partner line is general background in our own words; the rest follows the FIP and LTA Padel explanations listed below.</p></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:860px"><div class="sh"><h2>How many points do you get for winning a padel tournament?</h2><p class="muted">FIP ranking points per player in 2026, by the round you reach.</p></div>
{_rk_pts("2026")}
<p class="muted" style="margin-top:12px">Winning the season-ending Premier Padel Finals is worth 1,500 points. A FIP Platinum title is worth 300 and a FIP Gold title 150. Some first-round and qualifying values differ between the men's and women's draws, so treat the last row as a guide.</p></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:860px"><div class="sh"><h2>What changes in the padel ranking in 2027?</h2><p class="muted">Agreed by Premier Padel and FIP and announced on 10 June 2026.</p></div>
{_rk_pts("2027")}
<div class="grid" style="margin-top:16px">
<div class="card"><h3>More points for middle rounds</h3><p>Titles and finals keep the same points. Quarter-finals, last 16, last 32 and first rounds are worth more, so steady results count for a bit more.</p></div>
<div class="card"><h3>21 results, not 22</h3><p>From 2027 the ranking counts each player's best 21 results instead of 22.</p></div>
<div class="card"><h3>Top players out of small events</h3><p>Higher-ranked players can no longer enter the main draw of lower CUPRA FIP events (Gold, Silver, Bronze), leaving more room for rising players.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid"><div class="card"><h3>Latest results</h3><p>Lebrón and Augsburger and Josemaría and González won the <a href="#finals-2026">Premier Padel Finals 2026</a>. Before that, Coello and Tapia won the Mexico Major to complete all four 2026 Majors: <a href="{href("premier-padel-mexico-major.html")}">Mexico Major 2026 results</a>. Who played in Barcelona: <a href="{href("premier-padel-finals.html")}#qualified">Finals qualifiers</a>. Next season: <a href="{href("premier-padel-2027.html")}">Premier Padel 2027 calendar</a>.</p></div>
<div class="card"><h3>Play like the pros</h3><p>Learn the overheads you see on the tour in <a href="{href("bandeja-vs-vibora.html")}">bandeja vs víbora vs smash</a> and the <a href="{href("shots.html")}">shot library</a>.</p></div>
<div class="card"><h3>Know your own level</h3><p>Answer a few questions in the <a href="{href("level-calculator.html")}">level calculator</a> to see where you sit on the 1 to 7 club scale.</p></div>
<div class="card"><h3>Run your own ranking</h3><p>Keep a club or friends ranking with the <a href="{href("ladder.html")}">padel ladder tracker</a>, or run a social night with the <a href="{href("americano.html")}">Americano generator</a>.</p></div>
</div>
<div class="sh" style="margin-top:28px" id="calendar-2027"><h2>Which pro padel events are confirmed for 2027?</h2></div>
<div class="card"><p>The full Premier Padel 2027 calendar has not been published yet (checked 17 Dec 2026), but eight events already have dates, starting with the Gijón P2 on 1 to 7 March: see the <a href="{href("premier-padel-2027.html")}">Premier Padel 2027 calendar</a>. The new team event, the <strong>Hexagon World Series</strong> (eight teams, run with FIP), has confirmed its 2027 season:</p>
<div class="tbl"><table><thead><tr><th>Dates</th><th>Event</th><th>Place</th></tr></thead><tbody>
<tr><td>21 to 24 Jan 2027</td><td>Hexagon Cup Madrid (season opener)</td><td>Caja Mágica, Madrid, Spain</td></tr>
<tr><td>March 2027</td><td>Hexagon World Series</td><td>North America, city to be announced</td></tr>
<tr><td>June 2027</td><td>Hexagon World Series</td><td>Scandinavia, city to be announced</td></tr>
<tr><td>21 to 24 Oct 2027</td><td>Hexagon World Series finale</td><td>Abu Dhabi, UAE</td></tr>
</tbody></table></div>
<p class="muted" style="margin:10px 0 0;font-size:.9rem">Sources: FIP news (12 Aug 2026 and 21 Oct 2026 Hexagon World Series releases) and SportCal (Madrid dates). We will add Premier Padel 2027 dates when FIP and Premier Padel publish them.</p></div>
<div class="sh" style="margin-top:28px"><h2>When were the Premier Padel Finals 2026?</h2></div>
<div class="card"><p>The 2026 Premier Padel Finals were played on <strong>10 to 13 December 2026</strong> at the <strong>Palau Sant Jordi in Barcelona</strong>. The top 16 men and women in the FIP Race qualified, and the winners get 1,500 ranking points. Lebrón and Augsburger won the men's title and Josemaría and González the women's: <a href="#finals-2026">full results above</a>. The draw and who qualified: <a href="{href("premier-padel-finals.html")}">Premier Padel Finals 2026</a>.</p>
<p>Missed it? See <a href="{href("how-to-watch-premier-padel.html")}">how to watch Premier Padel</a> for replays and next season. The top 20 above is the first ranking after the Finals ({RK_DATE}).</p>
<p class="muted" style="margin:0;font-size:.9rem">Dates and venue: Premier Padel "Tour Finals" page and the Palau Sant Jordi event page, both checked 26 Nov 2026.</p></div>
<div class="sh" style="margin-top:28px" id="lta"><h2>How do LTA Padel rankings work in the UK?</h2></div>
<div class="card"><p>Club and amateur players in Great Britain are ranked by the LTA, not by FIP. The rules are simpler than the pro ranking:</p>
<div class="tbl"><table><thead><tr><th></th><th>LTA Padel ranking (UK)</th><th>FIP ranking (pro)</th></tr></thead><tbody>
<tr><td>Events that count</td><td>LTA Padel Tour and LTA Padel Senior Tour events</td><td>Premier Padel and CUPRA FIP Tour</td></tr>
<tr><td>Results counted</td><td>Your best 6</td><td>Your best 22 (21 from 2027)</td></tr>
<tr><td>Time window</td><td>The previous 52 weeks</td><td>A rolling 52 weeks</td></tr>
<tr><td>Points depend on</td><td>The grade and type of the tournament, and how far you get</td><td>The event level (Major, P1, P2...) and round</td></tr>
<tr><td>Lists</td><td>LTA Padel Rankings (Open and age groups 11U to 18U) and LTA Padel Senior Rankings</td><td>One men's and one women's list</td></tr>
</tbody></table></div>
<p>You get one set of points per event: if you play qualifying and then the main draw, only one set counts. You can appear on more than one list if you play on more than one circuit. All GB Seniors Tour events count as grade 2 seniors tournaments. The exact points per round are in the LTA's points tables (PDFs on the LTA Padel rankings page). New to competitions? See <a href="{href("level-calculator.html")}">padel levels</a> and the <a href="{href("padel-for-seniors.html")}">over 50s guide</a> for age-group events.</p>
<p class="muted" style="margin:0;font-size:.9rem">Sources, checked 29 Nov 2026: LTA support centre "How are padel rankings awarded and calculated?" and LTA Padel "LTA Padel rankings" page (best 6 results in 52 weeks, one set of points per event, Open and Senior lists, GB Seniors Tour as grade 2).</p></div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, top 20 tables checked 20 Dec 2026: FIP ranking of 14 Dec 2026 as published by Padel Addict ("Ranking FIP y Race 2026 tras las Premier Padel Finals", 16 Dec 2026), Tennis Tonic ("FIP ranking and 2026 Race confirm final standings after Premier Padel Finals in Barcelona", 16 Dec 2026) and StudyPadel ("Official FIP World Ranking", updated 14 Dec 2026). Men: all three give the same names and points. Women: top 10 the same in Padel Addict and Tennis Tonic; places 11 to 20 from Padel Addict only. Moves and points changes are our own comparison with the 30 Nov 2026 table (Padel Addict + Actu Padel), because the sources compare with different weeks. Ranking rules: FIP "Ranking System and Points Breakdown" (best 22 results, 52-week point defence, FIP Race), LTA Padel "Your guide to Premier Padel" (17 Apr 2026: points per round, Finals 1,500, best 22 in a rolling 52 weeks), Padel Addict and Padel Magazine (10 Nov 2026) for the Race and the top 16 going to the Finals in Barcelona. 2026 points table also matches the old values shown on Premier Padel's 2027 table. Platinum and Gold title points: FIP announcement of the 2025 ranking points (17 Jan 2025). 2027 changes: Premier Padel and FIP "2027 changes to support player welfare" (10 Jun 2026). We have no link with FIP or Premier Padel. Player names only; no photos.</p></div></section>'''
rk_faq = [
    ("Who is number 1 in the padel world ranking?", f"In the FIP ranking of {RK_DATE}, the first after the Premier Padel Finals, Arturo Coello (Spain) and Agustín Tapia (Argentina) are joint men's number 1 with 19,720 points, and Gemma Triay (Spain) is the women's number 1 with 14,830 points, 90 ahead of Delfina Brea (Argentina)."),
    ("Who is the women's number 1 in padel?", f"Gemma Triay is the women's world number 1 in the FIP ranking of {RK_DATE} with 14,830 points. Her partner Delfina Brea is second with 14,740, and Bea González and Paula Josemaría share third on 14,080."),
    ("How many points did Lebrón and Augsburger gain by winning the Finals?", "Their total went from 8,200 (30 Nov 2026) to 9,430 (14 Dec 2026), a net gain of 1,230 points each. A Finals title is worth 1,500, but points from the same weeks a year earlier drop off at the same time, so the net gain is smaller. They stay joint 5th."),
    ("Why did Coello and Tapia lose ranking points after the Finals?", "Points won a year earlier drop off each week and the new result replaces them. Losing the 2026 final earned them fewer points than dropped off, so their total fell by 600 from 20,320 to 19,720. They still lead by 7,140 points."),
    ("When was the padel world ranking last updated?", "The latest FIP ranking on this page is from 14 December 2026, the first one after the Premier Padel Finals in Barcelona. We checked it in three sources on 20 December 2026 and update the page when a new ranking changes the top 20."),
    ("What is the FIP ranking?", "The FIP ranking is the official world ranking of professional padel, run by the International Padel Federation (FIP). It covers Premier Padel and CUPRA FIP Tour events and adds up each player's best 22 results over a rolling 52 weeks."),
    ("Who is in the padel top 10 right now?", "Men (14 Dec 2026): Coello, Tapia, Galán, Chingotto, Lebrón, Augsburger, Stupaczuk, Yanguas, Sanz and Navarro. Women: Triay, Brea, Bea González, Josemaría, Sánchez, Ustero, Fernández, Calvo, Araújo and Jensen."),
    ("How does the padel ranking work?", "The FIP ranking adds up each player's best 22 results in Premier Padel and CUPRA FIP Tour events over a rolling 52 weeks. Points from a year ago drop off and are replaced by the result from the same week this year."),
    ("What is the difference between the FIP ranking and the FIP Race?", "The FIP ranking uses results from the last 52 weeks. The Race uses only results from the current year and starts again each January. The top 16 in the Race qualify for the Premier Padel Finals."),
    ("How many points is a padel Major worth?", "Winning a Major is worth 2,000 FIP points. The runner-up gets 1,200, semi-finalists 720 and quarter-finalists 360 in 2026."),
    ("How many points do you get for winning a P1 or P2?", "A P1 title is worth 1,000 points and a P2 title 600 points. The runners-up get 600 at a P1 and 360 at a P2."),
    ("Why do padel partners have the same ranking points?", "Points are won by each player, but partners who play the same events together win the same points, so they often end up level and share a ranking place."),
    ("Is the FIP ranking the same as a Playtomic level?", "No. The FIP ranking is for players in professional tour events. Playtomic and club levels are separate rating systems for everyday players."),
    ("When were the Premier Padel Finals 2026?", "The 2026 Premier Padel Finals were played on 10 to 13 December 2026 at the Palau Sant Jordi in Barcelona, with the top 16 in the FIP Race playing. The winners get 1,500 ranking points."),
    ("Who won the Premier Padel Finals 2026?", "Juan Lebrón and Leo Augsburger won the men's title, beating Agustín Tapia and Arturo Coello 7-5, 6-7, 7-6. Paula Josemaría and Bea González won the women's title, beating Martina Calvo and Claudia Fernández 6-4, 6-2."),
    ("Who is the padel world number 1 at the end of 2026?", "Arturo Coello and Agustín Tapia finish 2026 as the men's number 1 after winning all four Majors. Gemma Triay and Delfina Brea finish as the women's number 1 pair for the second year in a row; in the 14 Dec ranking Triay is number 1 on her own by 90 points."),
    ("Can losing at the Finals cost a player the number 1 spot?", "Only if the lead is smaller than the points at stake. Before the 2026 Finals, Coello and Tapia led by 7,440 points and the winners get 1,500, so they stayed number 1 even after losing the final."),
    ("How many points is the Premier Padel Finals worth?", "The Premier Padel Finals winners get 1,500 FIP ranking points each. Those points replace the points the player won at the previous year's Finals."),
    ("What changes in the padel ranking in 2027?", "From 2027 the ranking counts the best 21 results instead of 22, and quarter-finals and earlier rounds give more points. Titles and finals keep the same points."),
    ("How are LTA Padel rankings calculated?", "In Great Britain, LTA Padel rankings add up your best 6 results from LTA Padel Tour or Senior Tour events in the previous 52 weeks. Points depend on the grade and type of tournament and how far you get, with one set of points per event."),
    ("Who are the new padel pairs for 2027?", "As of 26 December 2026, the new men's pairs include Miguel Yanguas with Aimar Goñi and Maxi Arce with Javier Leal (both announced), plus reported pairs Guerrero / Nieto, Tello / Campagnolo and Momo González / Edu Alonso. In the women's game, Ari Sánchez and Paula Josemaría are reported to be reuniting and Bea González and Andrea Ustero are expected to team up, but neither was announced yet."),
    ("Are Coello and Tapia still playing together in 2027?", "Yes, as far as anyone has reported. No split has been announced and every outlet we checked on 26 December 2026 lists Arturo Coello and Agustín Tapia as a pair for 2027. Together they start the year on 39,440 points, far ahead of Galán and Chingotto (25,160)."),
    ("Who will Ari Sánchez play with in 2027?", "Ari Sánchez is reported in the Spanish press to be reuniting with Paula Josemaría, her partner for 44 titles. It had not been officially announced by 26 December 2026. Her 2026 partner Andrea Ustero is expected to play with Bea González."),
    ("Do padel players lose ranking points when they change partner?", "No. FIP ranking points belong to each player, not to the pair. A new pair's starting position is based on the two players' points, so changing partner does not cost points."),
    ("When is the first pro padel event of 2027?", "The Hexagon Cup Madrid, 21 to 24 January 2027 at the Caja Mágica, opens the 2027 Hexagon World Series. The full Premier Padel 2027 calendar had not been published as of 17 December 2026; the first event with announced dates is the Gijón P2, 1 to 7 March 2027."),
]
page("padel-rankings.html", "Padel Ranking 2026: FIP World Ranking Top 20 Men and Women",
     "FIP padel ranking after the 2026 Finals (14 Dec): men's and women's top 20 with points and moves, who gained and lost, year-end No.1 and a points calculator.",
     rk, rk_faq, "Padel rankings")

# ---------------- PADEL RACKET MATERIALS + LABEL DECODER (25 Nov 2026, competitor watch item 5) ----------------
def mtq(name, title, opts, on):
    b = "".join(f'<button type="button" class="opt" data-v="{val}" aria-pressed="{"true" if val == on else "false"}">{e(lab)}</button>' for val, lab in opts)
    return f'<div class="q"><h3>{e(title)}</h3><div class="opts" data-mt="{name}" role="group" aria-label="{e(title)}">{b}</div></div>'
MTQ_RACKET = [
    ("face", "Face (the skin over the core)", [("glass", "Fibreglass"), ("hybrid", "Fibreglass + carbon"), ("carbon", "Carbon"), ("x", "Not stated")], "glass"),
    ("k", "Carbon number on the label", [("none", "None"), ("3", "3K"), ("12", "12K"), ("18", "18K"), ("24", "24K or more"), ("x", "Not stated")], "none"),
    ("core", "Core", [("foam", "Foam"), ("soft", "Soft EVA"), ("med", "Medium EVA"), ("hard", "Hard EVA"), ("multi", "Two layers / mixed"), ("x", "Not stated")], "soft"),
    ("surf", "Surface", [("smooth", "Smooth"), ("sand", "Sandy / gritty"), ("3d", "3D relief"), ("both", "3D + sand"), ("x", "Not stated")], "smooth"),
]
MTQ_YOU = [
    ("lvl", "Your level", [("new", "New or under 1 year"), ("mid", "Improving, plays weekly"), ("adv", "Advanced, plays a lot")], "new"),
    ("arm", "Do your elbow, wrist or shoulder get sore?", [("no", "No"), ("yes", "Sometimes")], "no"),
]
MT_GO = {"round": go("padel-round-rackets"), "teardrop": go("padel-teardrop-rackets"), "diamond": go("padel-diamond-rackets"), "all": go("padel-rackets")}
MT_SVG = '''<svg viewBox="0 0 360 250" role="img" aria-label="Cut-away drawing of a padel racket head: textured surface, face skin, foam core, second face skin and the hollow frame" style="width:100%;height:auto;display:block">
<rect x="0" y="0" width="360" height="250" rx="18" fill="#0e2468"/>
<g font-family="Onest, sans-serif" font-size="12" fill="#dfe8ff">
<rect x="24" y="34" width="210" height="10" rx="4" fill="#d4f53c"/>
<g fill="#0b1530">''' + "".join(f'<circle cx="{30 + i * 10}" cy="39" r="1.6"/>' for i in range(21)) + '''</g>
<text x="246" y="43">Surface texture</text>
<rect x="24" y="52" width="210" height="18" rx="4" fill="#9cc4ea"/>
<path d="M24 61h210" stroke="#5f8fd0" stroke-dasharray="6 4"/>
<text x="246" y="65">Face skin</text><text x="246" y="80" font-size="10.5" fill="#9fb0e0">fibreglass or carbon</text>
<rect x="24" y="78" width="210" height="74" rx="6" fill="#ffffff" opacity=".9"/>
<g fill="#0e2468" opacity=".25">''' + "".join(f'<circle cx="{40 + (i % 9) * 23}" cy="{92 + (i // 9) * 22}" r="{5 if i % 2 else 3}"/>' for i in range(27)) + '''</g>
<text x="246" y="112">Core</text><text x="246" y="127" font-size="10.5" fill="#9fb0e0">EVA rubber or foam</text>
<rect x="24" y="160" width="210" height="18" rx="4" fill="#9cc4ea"/>
<path d="M24 169h210" stroke="#5f8fd0" stroke-dasharray="6 4"/>
<text x="246" y="173">Face skin</text>
<rect x="24" y="186" width="210" height="10" rx="4" fill="#d4f53c"/>
<rect x="24" y="208" width="210" height="22" rx="11" fill="none" stroke="#e8f84a" stroke-width="3"/>
<rect x="30" y="213" width="198" height="12" rx="6" fill="#ffffff" opacity=".35"/>
<text x="246" y="219">Frame</text><text x="246" y="234" font-size="10.5" fill="#9fb0e0">hollow tube, often carbon</text>
<text x="24" y="22" font-size="11" fill="#9fb0e0">Side view of the racket head, cut open (not to scale)</text>
</g></svg>'''
mt = f'''<header class="hero"><div class="wrap"><h1>Padel racket materials: carbon, fibreglass, EVA and foam explained</h1>
<p class="lead">Racket labels are full of words like 3K carbon, hard EVA and 3D rough face. Put in what the label says and see what it means for comfort, power and spin. Compare two rackets side by side.</p>
{quick("A padel racket has a foam core (EVA rubber or softer foam) inside two face skins (fibreglass, carbon or a mix), with a hollow frame. Fibreglass faces and soft cores feel softer and more forgiving and suit most beginners. Carbon faces and hard EVA cores feel stiffer and give more power on fast swings but forgive less. Numbers like 3K, 12K and 18K only describe the carbon weave, usually of the outer layer, so don't choose by them.")}</div></header>
<section style="padding-top:10px"><div class="wrap quiz" id="mt">
<div class="card">
<h2 style="font-size:1.3rem;margin-bottom:8px">Racket label decoder</h2>
<div class="dim-bar"><span class="muted" style="font-weight:600">Editing</span><div class="seg" id="mt-which" role="group" aria-label="Which racket you are editing"><button type="button" data-v="a" aria-pressed="true">Racket A</button><button type="button" data-v="b" aria-pressed="false">Racket B</button></div></div>
<p class="muted" style="margin:10px 0 6px;font-size:.92rem">Read the shop page or the frame. If a word is missing, pick "Not stated".</p>
{"".join(mtq(*x) for x in MTQ_RACKET)}
<h2 style="font-size:1.3rem;margin:18px 0 4px">About you</h2>
{"".join(mtq(*x) for x in MTQ_YOU)}
<p class="muted" style="margin:0;font-size:.92rem">Bars are our rough guide from racket guides and shops, not lab tests. Shape, weight and balance change feel too. Your answers are saved on this device.</p>
</div>
<aside class="result" id="mt-out" aria-live="polite"><h2 id="mt-h">What the label means</h2><p id="mt-p"></p><div id="mt-bars"></div><ul class="b-why" id="mt-why"></ul><p id="mt-next"></p><p class="wr-src">Try a demo racket before you buy: feel beats any label.</p></aside>
</div></section>
<script>window.MTGO={json.dumps(MT_GO)};</script>
{AD.format("materials-mid")}
<section><div class="wrap"><div class="sh"><h2>What is a padel racket made of?</h2><p class="muted">Every padel racket is built in layers. There are no strings.</p></div>
<div class="grid" style="align-items:start;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))">
<div class="card" style="padding:14px">{MT_SVG}</div>
<div class="card"><ul style="margin:0;padding-left:18px;line-height:1.7">
<li><strong>Core:</strong> the thick middle, made of EVA rubber or a softer foam. It decides most of the soft or hard feel.</li>
<li><strong>Face skins:</strong> thin sheets on both sides, made of fibreglass, carbon or both.</li>
<li><strong>Surface:</strong> the top finish. Smooth, gritty (sand) or with raised 3D bumps for spin.</li>
<li><strong>Frame:</strong> a hollow tube around the head and handle, often carbon.</li>
<li><strong>Holes:</strong> they make the racket lighter and easier to swing.</li>
</ul></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Carbon or fibreglass: which padel racket face is better?</h2><p class="muted">Neither is better for everyone. It depends on your level and your arm.</p></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col"></th><th scope="col">Fibreglass</th><th scope="col">Fibreglass + carbon</th><th scope="col">Carbon</th></tr></thead><tbody>
<tr><td>Feel</td><td>Softer, more flex</td><td>In between</td><td>Stiffer, more direct</td></tr>
<tr><td>Forgives mis-hits</td><td>Most</td><td>Medium</td><td>Least</td></tr>
<tr><td>Power on fast swings</td><td>Less</td><td>Medium</td><td>More</td></tr>
<tr><td>Vibration to the arm</td><td>Less</td><td>Medium</td><td>More</td></tr>
<tr><td>Wear</td><td>Can wear faster with heavy use</td><td>Medium</td><td>Usually lasts longer</td></tr>
<tr><td>Price</td><td>Usually cheaper</td><td>Mid range</td><td>Usually costs more</td></tr>
<tr><td>Often suits</td><td>Beginners, sore arms</td><td>Improving players</td><td>Experienced, hard hitters</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">Racket guides agree on the direction. How big the difference feels depends on the whole racket, especially the core.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What do 3K, 12K and 18K mean on a padel racket?</h2></div>
<div class="grid">
<div class="card"><span class="pill b">The number</span><h3 style="margin-top:10px">K means thousands of fibres</h3><p>Carbon is woven from bundles of very thin fibres. 3K means about 3,000 fibres per bundle, 12K about 12,000 and 18K about 18,000.</p></div>
<div class="card"><span class="pill b">The layer</span><h3 style="margin-top:10px">Usually only the top sheet</h3><p>A racket face has several layers. The K number on the label usually names the outer, visible layer, not the whole face.</p></div>
<div class="card"><span class="pill a">The catch</span><h3 style="margin-top:10px">Guides don't agree on feel</h3><p>Some shops say a higher K feels stiffer. Others say 18K feels softer and springier than 3K. A detailed tech guide says K on its own has little direct effect on play.</p></div>
<div class="card"><span class="pill i">What to do</span><h3 style="margin-top:10px">Judge the whole racket</h3><p>Look at the core, shape, weight and balance first. Two 12K rackets can feel very different. A higher number is not a higher level.</p></div>
</div>
<div class="card" style="padding:8px 24px;overflow-x:auto;margin-top:16px"><table class="mt mt-plain"><thead><tr><th scope="col">Label</th><th scope="col">What it tells you</th><th scope="col">What it doesn't tell you</th></tr></thead><tbody>
<tr><td>3K</td><td>Fine carbon weave, common on the outer layer</td><td>That the racket is soft or hard</td></tr>
<tr><td>12K</td><td>A thicker weave, very common on mid and high-end rackets</td><td>How much carbon is inside</td></tr>
<tr><td>18K</td><td>An even thicker weave</td><td>That it is better than 12K</td></tr>
<tr><td>24K and up</td><td>The thickest weaves</td><td>That it is worth the higher price</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>EVA or foam: which core should I pick?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Core</th><th scope="col">How it feels</th><th scope="col">Good for</th><th scope="col">Watch out</th></tr></thead><tbody>
<tr><td>Foam</td><td>Very soft, ball leaves easily</td><td>Beginners, sore arms, slow swings</td><td>Less punch on smashes; less common now</td></tr>
<tr><td>Soft EVA</td><td>Soft and comfortable, absorbs shock</td><td>Most beginners and many improving players</td><td>Less control on very hard hits</td></tr>
<tr><td>Medium EVA</td><td>A mix of comfort and firmness</td><td>Improving all-round players</td><td>Names like "medium" vary by brand</td></tr>
<tr><td>Hard EVA</td><td>Firm, stiff, lively at high speed</td><td>Strong players with fast, clean swings</td><td>Forgives less; harder on the arm</td></tr>
<tr><td>Two layers / mixed</td><td>Brands mix densities to blend comfort and power</td><td>Players who want a bit of both</td><td>Check reviews for the real feel</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">EVA and foam slowly compress with use, which is one reason an old racket can feel "dead". Test yours with the <a href="{href("racket-care.html")}">racket health check</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Does a rough padel racket give more spin?</h2></div><div class="grid">
<div class="card"><span class="pill i">Yes, a little</span><h3 style="margin-top:10px">Grip on the ball</h3><p>A rough face holds the ball a fraction longer, which helps slice on bandejas, víboras and chiquitas. Technique still makes most of the spin.</p></div>
<div class="card"><span class="pill b">Sand</span><h3 style="margin-top:10px">Gritty finish</h3><p>Sand or grit mixed into the top layer. It grips well when new. One racket shop notes the grit can wear smooth over time.</p></div>
<div class="card"><span class="pill b">3D</span><h3 style="margin-top:10px">Raised bumps</h3><p>A pattern moulded into the face. The same shop says it keeps its texture longer than sand. Some rackets use both.</p></div>
<div class="card"><span class="pill a">Smooth</span><h3 style="margin-top:10px">Clean contact</h3><p>Smooth faces favour flat, controlled shots. For a beginner learning to hit cleanly, smooth or a light texture is fine.</p></div>
</div>
<p class="muted" style="margin-top:14px">Learn the spin shots on <a href="{href("bandeja-vs-vibora.html")}">bandeja vs víbora</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Which racket materials suit my level?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">You are</th><th scope="col">Face</th><th scope="col">Core</th><th scope="col">Surface</th></tr></thead><tbody>
<tr><td>New to padel</td><td>Fibreglass</td><td>Soft EVA or foam</td><td>Any; smooth is fine</td></tr>
<tr><td>Improving, playing every week</td><td>Fibreglass or a carbon mix</td><td>Soft or medium EVA</td><td>Light texture helps spin</td></tr>
<tr><td>Advanced, attacking</td><td>Carbon</td><td>Medium or hard EVA</td><td>Rough for spin</td></tr>
<tr><td>Sore elbow, wrist or shoulder</td><td>Fibreglass or soft carbon mix</td><td>Soft EVA or foam</td><td>Any</td></tr>
</tbody></table></div>
<p class="muted" style="margin-top:12px">General advice from racket guides, in our own words. Match the shape and weight too with the <a href="{href("racket-finder.html")}">racket finder</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What next?</h2></div><div class="grid">
<div class="card"><h3>Find your racket</h3><p>Answer five questions in the <a href="{href("racket-finder.html")}">racket finder</a> to get the shape, weight and balance for your game.</p></div>
<div class="card"><h3>Read weight and balance</h3><p>Decode the grams and the balance point with the <a href="{href("racket-balance.html")}">weight and balance decoder</a>.</p></div>
<div class="card"><h3>Ready to upgrade?</h3><p>See what changes from a first racket in the <a href="{href("intermediate-padel-racket.html")}">intermediate racket check</a>, or good value picks in <a href="{href("cheap-padel-rackets.html")}">cheap padel rackets</a>.</p></div>
</div></div></section>
<section><div class="wrap"><div class="aff-box"><h3>Shop rackets by shape</h3><p>Pick a shape first, then check the face, core and surface in the product details against your result above.</p><ul class="aff-links"><li><a href="{go("padel-round-rackets")}" {AFF_ATTR}>Round rackets</a></li><li><a href="{go("padel-teardrop-rackets")}" {AFF_ATTR}>Teardrop rackets</a></li><li><a href="{go("padel-diamond-rackets")}" {AFF_ATTR}>Diamond rackets</a></li><li><a href="{go("padel-rackets")}" {AFF_ATTR}>All rackets</a></li><li><a href="{go("padel-overgrips")}" {AFF_ATTR}>Overgrips</a></li><li><a href="{go("padel-bags")}" {AFF_ATTR}>Bags</a></li></ul>{AFF_NOTE}</div>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 25 Nov 2026: Padel Browser "Padel racket carbon 3K, 12K, 18K explained" (16 Jun 2026: K = thousands of filaments per thread, describes the top sheet only, higher K is not always stiffer, core matters more than weave), Tennis Warehouse University "Carbon layup" (15 Jul 2025: K = filaments per tow, label usually names the visible layer, K has little direct effect on performance; frame is a carbon tube filled with foam), STIGA "How to choose a padel racket" (carbon stiffer and longer lasting, fibreglass softer, cheaper, can wear faster; soft vs hard EVA; EVA can compress; rough faces help spin, smooth for control), Justpadel "Difference between padel racket materials" (carbon stiffer, smaller sweet spot; fibreglass more elastic and forgiving; soft vs hard EVA; foam very soft, less durable, less common), Zona de Padel "Padel rackets with more roughness" (30 Jul 2024: roughness adds spin; multi-density EVA cores), Padel Racket ID "Sand, 3D and hybrid surfaces" (23 Aug 2023: sand texture wears, 3D relief lasts longer; single retailer, so labelled). The sources disagree on whether higher K feels stiffer or softer, so we say so and don't score it. Decoder bars are our own estimate.</p></div></section>'''
mt_faq = [
    ("Is carbon or fibreglass better for a padel racket?", "Neither is better for everyone. Fibreglass is softer, more forgiving and usually cheaper, which suits beginners and sore arms. Carbon is stiffer and gives more power on fast swings, which suits experienced players."),
    ("What does 3K, 12K or 18K mean on a padel racket?", "It is the number of carbon fibres in each woven bundle: about 3,000, 12,000 or 18,000. It usually describes only the outer layer of the face, so it says little about how the whole racket plays."),
    ("Is 18K carbon better than 12K or 3K?", "Not by itself. Racket guides disagree on whether a higher K feels stiffer or softer, and a detailed tech guide says the K number has little direct effect. The core, shape, weight and balance matter more."),
    ("What is EVA in a padel racket?", "EVA is a rubbery foam used for the core of most padel rackets. Soft EVA feels comfortable and forgiving; hard EVA feels firm and gives more power to fast, clean swings."),
    ("Is a soft or hard padel racket better for beginners?", "Soft. A soft EVA or foam core with a fibreglass face is easier on the arm and forgives mis-hits while you learn."),
    ("Do rough padel rackets give more spin?", "A little. A rough or 3D face grips the ball slightly longer, which helps slice. Technique makes most of the spin. Sandy finishes can wear smoother over time."),
    ("Which padel racket material is best for tennis elbow?", "Racket guides usually suggest a soft core (soft EVA or foam), a fibreglass or soft mixed face, a lighter weight and a low balance. See a doctor or physio if pain lasts."),
]
page("padel-racket-materials.html", "Padel Racket Materials: Carbon vs Fibreglass, 3K to 18K",
     "Padel racket materials explained: carbon vs fibreglass faces, what 3K, 12K and 18K mean, soft vs hard EVA vs foam cores, and a free label decoder.",
     mt, mt_faq, "Racket materials")


exec((ROOT / "courts.py").read_text())
exec((ROOT / "improve.py").read_text())
exec((ROOT / "skills.py").read_text())
exec((ROOT / "demand.py").read_text())

# ---- All guides A-Z (30 Nov footer redesign) ----
def _ag_group(f, n):
    s = (f + " " + n).lower()
    if any(w in s for w in ("racket", "shoe", "ball", "equipment", "gift", "black-friday", "cheap", "cost", "lessons", "bag", "grip")): return "Rackets, gear and costs"
    if any(w in s for w in ("pickleball", "tennis", "squash", "olympic")): return "Padel vs other sports"
    if any(w in s for w in ("generator", "calculator", "finder", "score", "ladder", "round-robin", "americano", "checker", "tracker", "quiz", "test", "king-of-the-court", "picker")): return "Free tools"
    if any(w in s for w in ("rule", "serve", "net", "wall", "tie-break", "golden", "point", "court", "glossary", "out-of-court", "how long", "ranking", "premier", "finals")): return "Rules, courts and pro padel"
    if any(w in s for w in ("injur", "knee", "wrist", "shoulder", "calorie", "fitness", "warm", "eat", "nerve", "over 50", "benefit", "elbow", "back")): return "Fitness and health"
    return "Shots, tactics and getting better"
_seen, _ag = set(), {}
for _f, _n in NAV + FOOT_GUIDES + FOOT_BUY:
    if _f in _seen or _f in ("about.html", "privacy.html"): continue
    _seen.add(_f); _ag.setdefault(_ag_group(_f, _n), []).append((_f, _n))
_ag_order = ["Free tools", "Rules, courts and pro padel", "Shots, tactics and getting better", "Rackets, gear and costs", "Fitness and health", "Padel vs other sports"]
_ag_n = sum(len(v) for v in _ag.values())
ag_body = (f'<section class="sec"><div class="wrap"><h1>All Padel Glass Box guides, A to Z</h1><p class="lead">{_ag_n} free padel tools and guides in one place. Type to filter.</p>'
    '<p><label class="sr-only" for="ag-q">Filter guides</label><input id="ag-q" class="ag-q" type="search" placeholder="Filter, e.g. bandeja, rules, racket" autocomplete="off"></p>'
    '<nav class="ag-jump" aria-label="Sections">' + "".join(f'<a href="#ag-{i}">{e(g)} ({len(_ag[g])})</a>' for i, g in enumerate(_ag_order) if _ag.get(g)) + '</nav>'
    + "".join(f'<h2 id="ag-{i}" class="ag-h">{e(g)}</h2><ul class="ag-list">' + "".join(f'<li><a href="{href(f)}">{e(n)}</a></li>' for f, n in sorted(_ag[g], key=lambda x: x[1].lower())) + '</ul>' for i, g in enumerate(_ag_order) if _ag.get(g))
    + '<p class="ag-none" hidden>No guide matches that. Try a shorter word.</p></div></section>'
    '<script>(function(){var q=document.getElementById("ag-q");if(!q)return;q.addEventListener("input",function(){var v=q.value.trim().toLowerCase(),any=0;document.querySelectorAll(".ag-list").forEach(function(ul){var n=0;ul.querySelectorAll("li").forEach(function(li){var s=!v||li.textContent.toLowerCase().indexOf(v)>-1;li.hidden=!s;if(s)n++;});ul.hidden=!n;ul.previousElementSibling.hidden=!n;any+=n;});document.querySelector(".ag-none").hidden=!!any;});})();</script>')
page("all-guides.html", f"All Padel Guides and Tools A to Z | {SITE}",
     f"Every {SITE} page in one list: {_ag_n} free padel tools, rules, shot guides, racket buying guides and fitness tips.", ag_body, crumb="All guides")

urls = ["index.html", "all-guides.html", "cheap-padel-rackets.html", "padel-black-friday.html", "racket-finder.html", "score.html", "rules.html", "shots.html", "beginners.html", "glossary.html", "americano.html", "court-dimensions.html", "level-calculator.html", "golden-point-star-point.html", "positioning.html", "serve-rules.html", "warm-up.html", "padel-balls.html", "wall-rules.html", "padel-vs-tennis-vs-pickleball.html", "racket-balance.html", "round-robin.html", "padel-shoes.html", "padel-calories.html", "ladder.html", "net-rules.html", "racket-care.html", "drills.html", "king-of-the-court.html", "tie-break.html", "out-of-court-play.html", "padel-injuries.html", "padel-grip.html", "bandeja-vs-vibora.html", "intermediate-padel-racket.html", "padel-gifts.html", "padel-equipment.html", "padel-racket-for-kids.html", "padel-court-cost.html", "padel-lessons.html", "padel-rankings.html", "padel-racket-materials.html"] + COURT_PAGES + IMPROVE_PAGES + SKILL_PAGES + DEMAND_PAGES + ["about.html", "privacy.html"]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{canon(u)}</loc><lastmod>{UPDATED}</lastmod><changefreq>weekly</changefreq><priority>{'1.0' if u == 'index.html' else '0.8'}</priority></url>\n" for u in urls) + "</urlset>\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /go/\n\nSitemap: {DOMAIN}/sitemap.xml\n")
if not (ROOT / "ads.txt").exists():
    (ROOT / "ads.txt").write_text("google.com, pub-1558743317014653, DIRECT, f08c47fec0942fa0\n")
print("built", len(urls) + 1, "pages", "(preview)" if PREVIEW else "(live)")
write_redirects(ROOT)

# --- honest sitemap: every indexable page, lastmod only when content changes (seo_post.py, 26 Nov) ---
import subprocess as _sp, sys as _sys, pathlib as _pl
_sp.run([_sys.executable, str(_pl.Path(__file__).resolve().parent / "seo_post.py"), str(_pl.Path(__file__).resolve().parent), DOMAIN])
