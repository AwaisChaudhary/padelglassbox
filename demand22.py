# ---------------- DEMAND RUN 23 (28 Nov 2026): padel knee pain checker, Premier Padel Finals 2026 hub, indoor vs outdoor merge ----------------
# Executed from demand21.py (shares page(), quick(), href(), e(), AD, _bq2, _cards).

# ---------- 1. PADEL KNEE PAIN (checker) ----------
# Evidence: 'padel knee pain' results 28 Nov 2026: The Padel Paper (physio Paul Deane), Zamst, RecoverFit, Tienda Padel Point
# 'knee pain prevention padel', Disc-me drills, Chinmay Gupte (knee surgeon) 'protecting your knees on court', Padel School physio series,
# Whitehouse Clinic, padel-rules mini-site. /padel-injuries had only one knee row.
kn_where = [("front", "Front, around the kneecap"), ("below", "Just below the kneecap"), ("inside", "Inside of the knee"),
            ("outside", "Outside of the knee"), ("back", "Back of the knee"), ("all", "All over / swollen")]
kn_how = [("slow", "Slowly, over days or weeks"), ("twist", "Suddenly, on a twist, stop or landing"), ("knock", "After a fall or hitting the wall")]
kn_flags = ["You can't put weight on the leg or can't move the knee",
            "You heard or felt a pop and the knee swelled up quickly",
            "The knee is badly swollen or looks a different shape",
            "The knee locks, gives way or clicks painfully",
            "The knee is red or hot and you have a very high temperature",
            "The pain is very bad"]
kn = f'''<header class="hero"><div class="wrap"><h1>Padel knee pain: what it could be and what helps</h1>
<p class="lead">Tell the checker where your knee hurts and how it started. It shows the problems physios most often link with that pattern, what helps, and when to get it checked. It is general information, not a diagnosis.</p>
{quick("Most padel knee pain comes from <strong>overload</strong>: playing much more than before, with lots of lunges, sudden stops and turns. Pain at the front of the knee (around the kneecap) and just below it are the most common overuse problems. A sudden twist can injure the meniscus or a ligament. Ease off, use ice wrapped in a towel for up to 20 minutes every 2 to 3 hours, build leg strength, warm up and wear padel shoes. Get urgent advice (NHS 111 in the UK) if you can't put weight on it, it is badly swollen or changed shape, it locks or gives way, or it is hot and red with a high temperature.", "2026-11-28")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="quiz" id="kn">
<div>
{_bq2("kn", "where", "Where does it hurt most?", kn_where, "front")}
{_bq2("kn", "how", "How did it start?", kn_how, "slow")}
<div class="q"><h3>Do any of these apply?</h3><ul class="check" id="kn-flags">{"".join(f'<li><label><input type="checkbox"><span>{e(x)}</span></label></li>' for x in kn_flags)}</ul></div>
</div>
<aside class="result" id="kn-out" aria-live="polite"><h2>Your knee</h2><p>Pick where it hurts and how it started.</p></aside>
</div>
<p class="muted" style="margin-top:12px">The checker never replaces a doctor or physio. It only matches common patterns described by NHS guidance and padel physios and surgeons. Your answers stay on this device.</p>
</div></section>
{AD.format("kn-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Why does padel hurt your knees?</h2></div><div class="grid">{_cards([
    ("Too much, too soon", "The most common cause. Players go from one game a week to three or four, and the knee can't keep up. Physios see the same pattern again and again."),
    ("Lunges, stops and turns", "Padel is short sprints, low lunges for volleys and quick changes of direction. Every hard stop puts big forces through the knee."),
    ("Weak legs", "If the thigh, hip and bottom muscles are not strong enough for the load, the knee joint and tendons take more of it."),
    ("Twisting on a grippy floor", "A foot that stays planted while the body turns can twist the knee. This is how many meniscus and ligament injuries happen."),
    ("Hitting the wall or a fall", "Running into the glass, the fence or the net post can bruise the knee. Swelling that lasts needs a check."),
    ("Skipping the warm-up", "Going straight into hard rallies with cold muscles is a known risk for padel injuries. A short warm-up helps."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Common padel knee problems</h2></div>
<div class="tbl"><table><thead><tr><th>Problem</th><th>Where it hurts</th><th>Typical start</th><th>What usually helps</th></tr></thead><tbody>
<tr><td>Patellofemoral pain (front-of-knee pain)</td><td>Around or behind the kneecap; worse running, jumping, on stairs or squatting</td><td>Slowly, after playing more</td><td>Less load for a while, then leg strength work such as wall sits and split squats</td></tr>
<tr><td>Patellar tendinopathy (jumper's knee)</td><td>Just below the kneecap, on the tendon to the shin</td><td>Slowly, with lots of jumping and smashing</td><td>Fewer jumps for a while, then gradual tendon loading, ideally guided by a physio</td></tr>
<tr><td>Meniscus tear (cartilage)</td><td>Inside or outside of the joint line; may catch, lock or swell</td><td>A twist with the foot planted, or slowly in older players</td><td>Stop playing and get it checked</td></tr>
<tr><td>Ligament sprain (MCL, ACL)</td><td>Inside of the knee (MCL); a pop and fast swelling can mean the ACL</td><td>Suddenly, on a twist, stop or landing</td><td>Stop playing; get it checked, urgently if it gives way or swells fast</td></tr>
<tr><td>Bruise from a knock</td><td>Where you hit the wall, fence or ground</td><td>After a fall or collision</td><td>Ice and rest; get it checked if the swelling lasts more than 2 days</td></tr>
</tbody></table></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What can I do at home for knee pain?</h2></div><div class="grid">{_cards([
    ("Take weight off it", "Put as little weight on the knee as you can and avoid standing for long. Stop playing padel until it settles."),
    ("Ice, wrapped", "Use an ice pack or a bag of frozen peas wrapped in a tea towel for up to 20 minutes, every 2 to 3 hours."),
    ("Painkillers", "The NHS suggests painkillers such as paracetamol, or ibuprofen gel or tablets. Follow the packet and ask a pharmacist if you're not sure they suit you."),
    ("Give it a few weeks", "Knee pain often gets better in a few days. If it doesn't improve within a few weeks, see a GP or a physio. In England you can often refer yourself to a physio."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do I protect my knees in padel?</h2></div><div class="grid">{_cards([
    ("Build up slowly", "Add one extra session at a time, not three. If your knee aches the next day, keep the load the same for a week before adding more."),
    ("Strength twice a week", "Wall sits, Bulgarian split squats (back foot on a bench) and split-stance Romanian deadlifts work the thighs, hips and hamstrings. Build a plan with the <a href='" + href("padel-workout.html") + "'>padel workout builder</a>."),
    ("Balance work", "Single-leg balance and single-leg drills teach the knee to stay stable when you land and turn."),
    ("Warm up every time", "10 minutes of easy movement, lunges and gentle rallies first. Use the <a href='" + href("warm-up.html") + "'>warm-up timer</a>."),
    ("Padel shoes, not running shoes", "Padel shoes grip sideways and cushion stops. Running shoes slip on turf and twist. See the <a href='" + href("padel-shoes.html") + "'>padel shoes guide</a>."),
    ("Small steps, bent knees", "Good footwork means fewer big lunges and less twisting on a planted foot. Train it with the <a href='" + href("padel-footwork.html") + "'>split-step trainer</a>."),
])}</div>
<p class="muted" style="margin-top:14px">Don't play through pain that gets worse during a game. Sore elbow too? See <a href="{href("padel-elbow.html")}">padel elbow</a>. All body areas: <a href="{href("padel-injuries.html")}">padel injuries and prevention</a>.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 28 Nov 2026: NHS "Knee pain" (put as little weight as possible on the knee, ice wrapped in a tea towel up to 20 minutes every 2 to 3 hours, paracetamol or ibuprofen; see a GP if it doesn't improve within a few weeks; get advice from 111 if very painful, can't move it or put weight on it, badly swollen or changed shape, locks, gives way or painfully clicks, or a very high temperature with redness or heat; self-referral for joint help; causes incl. sprains, tendonitis, meniscus and ligament tears); NHS 111 Wales "Knee pain" (same advice); nidirect "Knee pain" (go to an emergency department if the pain is very bad or sudden, badly swollen or changed shape, or very high temperature with a red or hot knee); The Padel Paper "The Padel Physio: how to fix knee pain" (Paul Deane, Jul 2025: patellofemoral pain, overload from a sudden rise in playing, weak legs, wall sit, Bulgarian split squat, split-stance RDL); Chinmay Gupte "Padel tennis injuries: protecting your knees on court" (updated Jul 2026: meniscus tears, ACL/MCL sprains, patellar tendinitis, wall impacts, swelling over 48 hours, giving way, strength, balance, shoes); The Padel School physio series (playing volume, multidirectional movement, warm-up, footwear); HCA Healthcare UK padel injuries (warm-up, build up gradually, supportive shoes, don't play through pain). The checker is our own summary in our own words, not medical advice.</p></div></section>'''
kn_faq = [
    ("Why do my knees hurt after padel?", "Most often because of overload: more games than your legs are used to, with lots of lunges, stops and turns. Pain at the front of the knee or just below the kneecap is the most common pattern. Ease off, build leg strength and wear padel shoes."),
    ("Is padel bad for your knees?", "Not by itself, but quick stops, lunges and twists load the knee, and the knee is one of the most often injured areas in padel. Building up slowly, strength work, a warm-up and good shoes lower the risk."),
    ("Should I play padel with knee pain?", "Not if the pain gets worse while you play, the knee is swollen, or it locks or gives way. Rest it first. Mild aches that settle quickly may allow light play, but get pain that lasts a few weeks checked."),
    ("What is jumper's knee in padel?", "Patellar tendinopathy: pain on the tendon just below the kneecap, often from lots of jumping and smashing. It usually improves with less jumping for a while and gradual tendon loading, best guided by a physio."),
    ("When should I see a doctor about knee pain?", "See a GP if it doesn't improve within a few weeks. Get urgent advice (NHS 111 in the UK) if it is very painful, you can't put weight on it, it is badly swollen or changed shape, it locks or gives way, or it is red and hot with a very high temperature."),
    ("Does a knee brace help for padel?", "A brace or support can feel reassuring, but it doesn't replace rest, strength work and getting an injury checked. Ask a physio whether one suits your knee."),
    ("What exercises help knee pain from padel?", "Padel physios often use wall sits, Bulgarian split squats and split-stance Romanian deadlifts to build the thighs, hips and hamstrings, plus single-leg balance work. Start easy and stop if an exercise makes the pain worse."),
]
page("padel-knee-pain.html", "Padel Knee Pain: Causes, What Helps + Knee Checker",
     "Padel knee pain explained: front-of-knee pain, jumper's knee, meniscus and ligament injuries. Free checker by where it hurts, home care and red flags.",
     kn, kn_faq, "Padel knee pain")
DEMAND_PAGES += ["padel-knee-pain.html"]

# ---------- 2. PREMIER PADEL FINALS 2026 (countdown + local session times + ticket estimate) ----------
# Evidence: DEMAND N4 / K4; 28 Nov 2026 search 'Premier Padel Finals 2026 Barcelona': premierpadel.com/tourfinals, padelfip (17 Nov 2026
# presentation), Red Bull preview + 'season so far' in 8 locales, Ajuntament de Barcelona. Facts: padelfip + Premier Padel + Red Bull all say 10-13 Dec.
SESS = [("2026-12-10T13:00:00+01:00", "Thursday 10 December", "13:00", "Quarter-finals"),
        ("2026-12-10T17:00:00+01:00", "Thursday 10 December", "17:00", "Quarter-finals"),
        ("2026-12-11T13:00:00+01:00", "Friday 11 December", "13:00", "Quarter-finals or semi-finals"),
        ("2026-12-12T11:00:00+01:00", "Saturday 12 December", "11:00", "Semi-finals"),
        ("2026-12-13T11:00:00+01:00", "Sunday 13 December", "11:00", "Finals")]
pf = f'''<header class="hero"><div class="wrap"><h1>Premier Padel Finals 2026 results: Lebrón and Augsburger, Josemaría and González win in Barcelona</h1>
<p class="lead">Both finals were played on Sunday 13 December 2026 at the Palau Sant Jordi. Here are the results, who qualified and what the title means for the ranking.</p>
{quick("<strong>Juan Lebrón and Leo Augsburger</strong> won the men's title, beating Arturo Coello and Agustín Tapia <strong>7-5, 6-7, 7-6</strong> in 2 hours 45 minutes. <strong>Paula Josemaría and Bea González</strong> won the women's title, beating Martina Calvo and Claudia Fernández <strong>6-4, 6-2</strong>. Coello and Tapia still finish 2026 as the men's world number 1. The <strong>Qatar Airways Premier Padel Finals 2026</strong> were played on <strong>10 to 13 December 2026</strong> at the <strong>Palau Sant Jordi, Barcelona</strong>. Only the season's top eight men's pairs and top eight women's pairs play, on one centre court, in a knockout from the quarter-finals. Top of the Race: <strong>Coello and Tapia</strong> (men) and <strong>Triay and Brea</strong> (women). The winners get <strong>1,500 ranking points</strong>. Tickets are sold per session on the official Premier Padel Finals ticket site; children under 6 go free and ages 6 to 14 pay half.", "2026-12-14")}</div></header>
<section style="padding-top:10px"><div class="wrap"><div class="card"><h2 style="font-size:1.5rem">Premier Padel Finals 2026 results</h2><div class="tbl"><table class="mt-plain"><thead><tr><th scope="col">Final</th><th scope="col">Winners</th><th scope="col">Runners-up</th><th scope="col">Score</th></tr></thead><tbody>
<tr><td>Men</td><td>Juan Lebrón / Leo Augsburger</td><td>Arturo Coello / Agustín Tapia</td><td>7-5, 6-7, 7-6</td></tr>
<tr><td>Women</td><td>Paula Josemaría / Bea González</td><td>Martina Calvo / Claudia Fernández</td><td>6-4, 6-2</td></tr>
</tbody></table></div><p class="muted" style="margin-top:10px">In the men's semi-finals Lebrón and Augsburger knocked out Galán and Chingotto. Each winning pair takes 1,500 ranking points. Sources: Premier Padel results (13 Dec 2026) and Padel Addict (14 Dec 2026). Full year-end ranking: <a href="/padel-rankings">padel ranking 2026</a>.</p></div></div></section>
<section style="padding-top:10px"><div class="wrap"><div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">
<div class="card" id="ppf-count"><h2 style="font-size:1.5rem">Countdown to the first ball</h2><p class="muted">Thursday 10 December, 13:00 in Barcelona.</p><p style="font-family:Unbounded,sans-serif;font-size:2rem;margin:8px 0" id="ppf-left">10 to 13 December 2026</p></div>
<div class="card"><h2 style="font-size:1.5rem">Key facts</h2><div class="tbl"><table class="mt-plain"><tbody>
<tr><th scope="row">Dates</th><td>10 to 13 December 2026</td></tr>
<tr><th scope="row">Venue</th><td>Palau Sant Jordi, Passeig Olímpic 5-7, Barcelona</td></tr>
<tr><th scope="row">Who plays</th><td>Top 16 men and top 16 women in the 2026 Race (8 pairs each)</td></tr>
<tr><th scope="row">Race leaders</th><td>Coello / Tapia (18,820 pts), Triay / Brea (14,740 pts)</td></tr>
<tr><th scope="row">Courts</th><td>One central court for every match</td></tr>
<tr><th scope="row">Winners' points</th><td>1,500 (a Major is 2,000)</td></tr>
</tbody></table></div></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What time is the Premier Padel Finals in my time zone?</h2><p class="muted">Session start times published in Barcelona time (CET, UTC+1). Pick your time zone; your device's zone is chosen first.</p></div>
<div class="q" style="max-width:420px"><h3><label for="ppf-tz">Your time zone</label></h3><select class="search" id="ppf-tz" style="margin:0">
<option value="Europe/London">UK and Ireland (London)</option><option value="Europe/Madrid">Spain and central Europe</option><option value="Asia/Dubai">UAE (Dubai)</option><option value="Asia/Qatar">Qatar (Doha)</option><option value="Asia/Riyadh">Saudi Arabia (Riyadh)</option><option value="Asia/Karachi">Pakistan (Karachi)</option><option value="America/New_York">US East (New York, Miami)</option><option value="America/Chicago">US Central (Chicago, Dallas)</option><option value="America/Los_Angeles">US West (Los Angeles)</option><option value="America/Mexico_City">Mexico City</option><option value="America/Argentina/Buenos_Aires">Argentina (Buenos Aires)</option><option value="Australia/Sydney">Australia (Sydney)</option></select></div>
<div class="tbl" style="margin-top:14px"><table><thead><tr><th>Day</th><th>Barcelona</th><th>Your time</th><th>Round (expected)</th></tr></thead><tbody id="ppf-sess">
{"".join(f'<tr data-t="{t}"><td>{d}</td><td>{h}</td><td class="ppf-loc">{h} CET</td><td>{r}</td></tr>' for t, d, h, r in SESS)}
</tbody></table></div>
<p class="muted" style="margin-top:12px">Order of play for each session is set by the organisers a day or two before. The round names are our reading of the published sessions (quarter-finals, semi-finals and finals); check the official schedule on the day. Where to stream it: <a href="{href("how-to-watch-premier-padel.html")}">how to watch Premier Padel</a>.</p></div></section>
{AD.format("ppf-mid")}
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How much are Premier Padel Finals tickets for my group?</h2><p class="muted">Enter the adult price for the zone and session you like on the official site. We apply the published child rules.</p></div>
<div class="quiz" id="ppf-tix"><div>
<div class="gen-nums"><div class="q"><h3><label for="ppf-p">Adult ticket price (€)</label></h3><input class="search" id="ppf-p" type="number" min="0" step="1" value="40" inputmode="decimal" style="margin:0"></div>
<div class="q"><h3><label for="ppf-s">Sessions you want</label></h3><input class="search" id="ppf-s" type="number" min="1" max="5" step="1" value="1" style="margin:0"></div></div>
<div class="gen-nums"><div class="q"><h3><label for="ppf-a">Adults (15 and over)</label></h3><input class="search" id="ppf-a" type="number" min="0" step="1" value="2" style="margin:0"></div>
<div class="q"><h3><label for="ppf-k">Children 6 to 14</label></h3><input class="search" id="ppf-k" type="number" min="0" step="1" value="1" style="margin:0"></div></div>
<div class="gen-nums"><div class="q"><h3><label for="ppf-u">Children under 6</label></h3><input class="search" id="ppf-u" type="number" min="0" step="1" value="0" style="margin:0"></div><div></div></div>
</div><aside class="result" id="ppf-out" aria-live="polite"><h2>Your estimate</h2><p>Enter a price to see the total.</p></aside></div>
<p class="muted" style="margin-top:12px">Rules from the official ticket FAQ: one ticket per session (you can stay all day), numbered seats, up to 10 tickets per purchase, under-6s free with a child ticket, ages 6 to 14 half price, under-16s with an adult, no resale. Prices change by zone and session, so the total is only a guide. Buy only from the official site linked from premierpadel.com: it is the only authorised seller.</p></div></section>
<section style="padding-top:0" id="qualified"><div class="wrap"><div class="sh"><h2>Who qualified for the Premier Padel Finals 2026?</h2><p class="muted">Final 2026 Race after the Mexico Major (closed 30 November). Points as reported on 2 December 2026.</p></div>
<div class="seg" role="group" aria-label="Draw" id="ppq-seg" style="margin-bottom:14px;background:var(--deep)"><button type="button" data-v="m" aria-pressed="true">Men</button><button type="button" data-v="w" aria-pressed="false">Women</button></div>
<div id="ppq-m"><div class="tbl"><table><thead><tr><th>Race</th><th>Player</th><th>Country</th><th>Points</th><th>Partner</th></tr></thead><tbody><tr><td>1</td><td>Agustín Tapia</td><td>Argentina</td><td>18,820</td><td>Coello</td></tr><tr><td>1</td><td>Arturo Coello</td><td>Spain</td><td>18,820</td><td>Tapia</td></tr><tr><td>3</td><td>Fede Chingotto</td><td>Argentina</td><td>11,980</td><td>Galán</td></tr><tr><td>3</td><td>Ale Galán</td><td>Spain</td><td>11,980</td><td>Chingotto (injured right hand, playing not confirmed)</td></tr><tr><td>5</td><td>Leo Augsburger</td><td>Argentina</td><td>8,020</td><td>Lebrón</td></tr><tr><td>5</td><td>Juan Lebrón</td><td>Spain</td><td>8,020</td><td>Augsburger</td></tr><tr><td>7</td><td>Franco Stupaczuk</td><td>Argentina</td><td>5,490</td><td>Sanz</td></tr><tr><td>8</td><td>Mike Yanguas</td><td>Spain</td><td>4,680</td><td>Not confirmed (Guerrero possible)</td></tr><tr><td>9</td><td>Paquito Navarro</td><td>Spain</td><td>4,522</td><td>Di Nenno</td></tr><tr><td>10</td><td>Jon Sanz</td><td>Spain</td><td>4,425</td><td>Stupaczuk</td></tr><tr><td>11</td><td>Martín Di Nenno</td><td>Argentina</td><td>4,295</td><td>Navarro</td></tr><tr><td>12</td><td>Fran Guerrero</td><td>Spain</td><td>4,205</td><td>Not confirmed (Yanguas possible)</td></tr><tr><td>13</td><td>Gonza Alfonso</td><td>Argentina</td><td>4,000</td><td>Libaak</td></tr><tr><td>14</td><td>Tino Libaak</td><td>Argentina</td><td>3,910</td><td>Alfonso</td></tr><tr><td>15</td><td>Juan Tello</td><td>Argentina</td><td>3,760</td><td>Arce</td></tr><tr><td>16</td><td>Maxi Arce</td><td>Argentina</td><td>3,600</td><td>Tello</td></tr></tbody></table></div></div><div id="ppq-w" hidden><div class="tbl"><table><thead><tr><th>Race</th><th>Player</th><th>Country</th><th>Points</th><th>Partner</th></tr></thead><tbody><tr><td>1</td><td>Delfi Brea</td><td>Argentina</td><td>14,740</td><td>Triay</td></tr><tr><td>1</td><td>Gemma Triay</td><td>Spain</td><td>14,740</td><td>Brea</td></tr><tr><td>3</td><td>Paula Josemaría</td><td>Spain</td><td>12,760</td><td>González</td></tr><tr><td>3</td><td>Bea González</td><td>Spain</td><td>12,760</td><td>Josemaría</td></tr><tr><td>5</td><td>Ari Sánchez</td><td>Spain</td><td>12,320</td><td>Ustero</td></tr><tr><td>5</td><td>Andrea Ustero</td><td>Spain</td><td>12,320</td><td>Sánchez</td></tr><tr><td>7</td><td>Claudia Fernández</td><td>Spain</td><td>10,160</td><td>Calvo</td></tr><tr><td>8</td><td>Martina Calvo</td><td>Spain</td><td>9,515</td><td>Fernández</td></tr><tr><td>9</td><td>Sofía Araújo</td><td>Portugal</td><td>5,370</td><td>Ortega</td></tr><tr><td>10</td><td>Claudia Jensen</td><td>Argentina</td><td>4,950</td><td>Icardo</td></tr><tr><td>11</td><td>Marta Ortega</td><td>Spain</td><td>4,725</td><td>Araújo</td></tr><tr><td>12</td><td>Tamara Icardo</td><td>Spain</td><td>4,515</td><td>Jensen</td></tr><tr><td>13</td><td>Marina Guinart</td><td>Spain</td><td>3,800</td><td>Alonso</td></tr><tr><td>14</td><td>Ale Alonso</td><td>Spain</td><td>3,470</td><td>Guinart</td></tr><tr><td>15</td><td>Ale Salazar</td><td>Spain</td><td>3,110</td><td>Virseda</td></tr><tr><td>16</td><td>Vero Virseda</td><td>Spain</td><td>2,990</td><td>Salazar</td></tr></tbody></table></div></div>
<div class="grid" style="margin-top:16px">
<div class="card"><h3>Galán's hand</h3><p>Ale Galán has missed every event since the Milan P1 with a right-hand injury. If he cannot play, the first reserve, Javi Leal (17th, 25 points behind Arce), takes the place, and some pairs may change.</p></div>
<div class="card"><h3>Just missed out</h3><p>Men: Íñigo Jofre and Juanlu Esbrí needed to win in Acapulco and lost the final; Javi Leal, Coki Nieto (2024 Finals champion), Momo González, Edu Alonso and Aimar Goñi are also out. Women: Aranza Osoro (17th) is first reserve.</p></div>
<div class="card"><h3>Pairs can change</h3><p>Partners are listed as they played in the last events. Yanguas and Guerrero lost their usual partners (Nieto and Leal) in the Race, and other swaps have been rumoured. The organisers confirm the pairs and the draw before 10 December.</p></div>
</div>
<p class="muted" style="margin-top:12px;font-size:.9rem">Sources, checked 3 Dec 2026: Padel Addict "Clasificados para el Finals Barcelona 2026" (2 Dec, full Race table) and "Mexico Major 2026 champions" (1 Dec); The Padel Report "The Mexico Major rundown" (Coello/Tapia, Triay/Brea, Alfonso/Libaak and Tello/Arce through). The full points table comes from one report; check premierpadel.com for the official draw.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>How do players qualify for the Finals?</h2></div><div class="grid">{_cards([
    ("Top eight pairs", "The top 16 men and top 16 women of the season qualify, which makes eight pairs in each draw. The last Major in Acapulco (23 to 29 November) is the final chance to earn a place. See the <a href='" + href("premier-padel-mexico-major.html") + "'>Mexico Major</a>."),
    ("The Race", "Only results from the 2026 calendar year count, and the Race closed after the Mexico Major. Coello and Tapia (18,820 points) and Triay and Brea (14,740) top it. Full list: <a href='#qualified'>who qualified</a>."),
    ("Defending champions", "FIP named Agustín Tapia as world number one and defending Finals champion. The 2024 titles went to Jon Sanz and Coki Nieto, and to Paula Josemaría and Ari Sánchez."),
    ("Ranking points", "1,500 points to the winners, the most outside the four Majors. How the ranking works: <a href='" + href("padel-rankings.html") + "'>FIP world ranking top 20 and how points work</a>."),
])}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Tips for going to the Palau Sant Jordi</h2></div><div class="grid">{_cards([
    ("Book early for the weekend", "At the launch on 17 November the organisers said very few tickets were left for Saturday and Sunday."),
    ("Food and drink", "Only packaged food that needs no cutlery. No glass, no alcohol, and drinks only in plastic bottles without caps, up to 50 cl."),
    ("One court, all day", "Every match is on the one centre court, so any seat sees every match of your session."),
    ("Learn the scoring", "Premier Padel uses Star Point at 40-40 in 2026. Read <a href='" + href("golden-point-star-point.html") + "'>golden point vs Star Point</a> before you go."),
])}</div>
<p class="muted" style="margin-top:14px">After the Finals the 2027 season starts in January: <a href="{href("premier-padel-2027.html")}">Premier Padel 2027 calendar</a>.</p>
<p class="muted" style="margin-top:14px;font-size:.9rem">Sources, checked 28 Nov 2026: Premier Padel "Tour Finals" page and ticket FAQ (10 to 13 December, Palau Sant Jordi address, one central court, sessions for quarter-finals, semi-finals and final, official site the only seller, numbered seats, 10 per purchase, under 6 free, 6 to 14 half price, under 16 with an adult, food and drink rules; 2024 winners); FIP "Barcelona presents the Qatar Airways Premier Padel Finals 2026" (17 Nov 2026: 10 to 13 December, Palau Sant Jordi, few weekend tickets left, Tapia defending champion); Red Bull "Premier Padel 2026 season so far" (28 Sep 2026: 10 to 13 December, top 16 qualify, 1,500 points, Lebrón and Augsburger and seven women including Claudia Fernández already qualified); session times as listed on our <a href="{href("padel-rankings.html")}">rankings page</a> from the Premier Padel ticket site. We have no link with FIP or Premier Padel. Names only, no photos. </p></div></section>'''
pf_faq = [
    ("Who won the Premier Padel Finals 2026?", "Juan Lebrón and Leo Augsburger won the men's title, beating Coello and Tapia 7-5, 6-7, 7-6 on 13 December 2026. Paula Josemaría and Bea González won the women's title, beating Martina Calvo and Claudia Fernández 6-4, 6-2."),
    ("When are the Premier Padel Finals 2026?", "They were played from Thursday 10 to Sunday 13 December 2026, at the Palau Sant Jordi in Barcelona."),
    ("Where are the Premier Padel Finals 2026?", "At the Palau Sant Jordi, the indoor arena on the Montjuïc Olympic site in Barcelona (Passeig Olímpic 5-7). All matches are on one central court."),
    ("Who plays in the Premier Padel Finals?", "The top 16 men and top 16 women in the 2026 Race, so eight pairs in each draw. Men's pairs include Coello and Tapia, Chingotto and Galán, Lebrón and Augsburger, Stupaczuk and Sanz, Navarro and Di Nenno, Alfonso and Libaak, and Tello and Arce. Women's pairs include Triay and Brea, Josemaría and González, Sánchez and Ustero, and Calvo and Fernández."),
    ("Who was the last pair to qualify for the Premier Padel Finals 2026?", "Juan Tello and Maxi Arce took the last two men's places after the Mexico Major. Javi Leal finished 17th, 25 points behind, and is first reserve. In the women's Race, Ale Salazar and Vero Virseda took the last places; Aranza Osoro is first reserve."),
    ("How many points is the Premier Padel Finals worth?", "1,500 ranking points to the winners. A Major is worth 2,000 and a P1 1,000."),
    ("How much are Premier Padel Finals tickets?", "It depends on the zone and the session. Each ticket covers one session and you can stay all day. Children under 6 go free with a child ticket and children 6 to 14 pay half. Buy only on the official site."),
    ("Who won the Premier Padel Finals in 2024?", "Jon Sanz and Coki Nieto won the men's title, and Paula Josemaría and Ari Sánchez won the women's title."),
    ("Can I take food into the Palau Sant Jordi?", "Only packaged food that needs no cutlery. Glass and alcohol are not allowed, and drinks must be in plastic bottles without caps of up to 50 cl."),
]
page("premier-padel-finals.html", "Premier Padel Finals 2026 Results: Who Won in Barcelona",
     "Premier Padel Finals 2026 results: Lebrón and Augsburger beat Coello and Tapia 7-5, 6-7, 7-6; Josemaría and González won the women's title 6-4, 6-2.",
     pf, pf_faq, "Premier Padel Finals 2026")
DEMAND_PAGES += ["premier-padel-finals.html"]
exec((ROOT / "demand23.py").read_text())
