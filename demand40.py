# ---------------- DEMAND RUN 46 (5 Dec 2026): padel tactics board ----------------
# Executed from demand39.py (shares page(), quick(), href(), AD, go(), AFF_ATTR, AFF_NOTE).
# Evidence: search 5 Dec 2026 'padel calculator OR planner OR generator tool online' and 'padel tactics board online free drag
# players court': tactical-board.com/uk/padel (online padel board), App Store: Racket TactiX (padel tactics board, several
# country stores), Padel Tactics (id1612948573, 2 stores), Padel Chess: Tactics Trainer, Coach Tactic Board family apps,
# Tennis Playboard. People (coaches, captains, club players) want a free board to draw padel plays and share them. We had
# only /positioning (fixed scenes) and /padel-tactics (a decision quiz), no free drawing board.
# Facts: court 20 x 10 m, service lines 6.95 m from the net (FIP Rules of Padel, LTA Padel court guide, already on
# /court-dimensions). Tactical patterns are the same general advice as /positioning, /padel-communication and /padel-lob.
TB_SVG = '''<svg viewBox="0 0 340 640" id="tk-court" role="application" aria-label="Padel tactics board: top view of a court with four players and a ball you can move" tabindex="-1">
<defs><marker id="tk-ar-ball" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#e8f84a"/></marker>
<marker id="tk-ar-run" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#ffffff"/></marker></defs>
<rect x="0" y="0" width="340" height="640" fill="#0e2468"/>
<rect x="20" y="20" width="300" height="600" fill="#1e46c8"/>
<rect x="20" y="20" width="300" height="600" fill="none" stroke="#9cc4ea" stroke-width="8" opacity=".55"/>
<path d="M20 111.5h300M20 528.5h300M170 111.5v417" stroke="#fff" stroke-width="2"/>
<path d="M14 320h312" stroke="#e4eef6" stroke-width="5"/>
<g id="tk-arrows"></g><g id="tk-pieces"></g>
</svg>'''

def _tb_tool(v, label, on=False):
    return f'<button type="button" data-tool="{v}" aria-pressed="{"true" if on else "false"}">{label}</button>'

def _tb_play(v, label):
    return f'<button class="opt" type="button" data-play="{v}" aria-pressed="false">{label}</button>'

tb = f'''<header class="hero"><div class="wrap"><h1>Padel tactics board: draw your plays.</h1>
<p class="lead">A free board for coaches, captains and players. Drag the four players and the ball, draw runs and shots, add steps and press play to watch the move. Save it as a picture or send a link to your partner. No app, no sign-up.</p>
{quick("Drag any player or the ball to move it. Pick <strong>Ball path</strong> or <strong>Player run</strong> and drag on the court to draw an arrow. Press <strong>Add step</strong> to start the next moment of the point, then <strong>Play</strong> to animate all steps. <strong>Copy link</strong> shares the whole play; <strong>Save picture</strong> downloads the current step as a PNG. Your board is also kept on this device.", "2026-12-05")}</div></header>
<section style="padding-top:10px"><div class="wrap">
<div class="tk-layout">
<div class="court-art tk-art">
<div class="tk-bar"><div class="seg" id="tk-tools" role="group" aria-label="Board tool">{_tb_tool("move", "Move", True)}{_tb_tool("ball", "Ball path")}{_tb_tool("run", "Player run")}</div>
<div class="tk-mini"><button type="button" id="tk-undo">Undo</button><button type="button" id="tk-clear">Clear arrows</button></div></div>
{TB_SVG}
<p class="pos-key"><span><i style="background:#e8f84a"></i><b id="tk-k0">You</b></span><span><i style="background:#fff"></i><b id="tk-k1">Partner</b></span><span><i style="background:#ff8a5c"></i>Opponents</span><span><i class="ball"></i>Ball</span><span class="tk-dash">- - - ball path</span><span class="tk-solid">--- player run</span></p>
</div>
<aside class="card tk-panel">
<h2 style="font-size:1.35rem;margin-top:0">Steps</h2>
<div class="tk-steps" id="tk-steps" role="group" aria-label="Steps of the play"></div>
<div class="btns" style="margin-top:12px"><button class="btn sm" type="button" id="tk-add">Add step</button><button class="btn sm lime" type="button" id="tk-play">Play</button><button class="btn sm ghost" type="button" id="tk-del">Delete step</button></div>
<h3 style="margin-top:18px"><label for="tk-note">Note for this step</label></h3>
<textarea class="search" id="tk-note" rows="3" maxlength="240" placeholder="For example: lob over the left player, then both move up."></textarea>
<h3 style="margin-top:14px">Player names</h3>
<div class="tk-names">
<input class="search" id="tk-n0" maxlength="10" aria-label="Name of yellow player" value="You">
<input class="search" id="tk-n1" maxlength="10" aria-label="Name of white player" value="Partner">
<input class="search" id="tk-n2" maxlength="10" aria-label="Name of first opponent" value="Opp 1">
<input class="search" id="tk-n3" maxlength="10" aria-label="Name of second opponent" value="Opp 2">
</div>
<div class="btns" style="margin-top:14px"><button class="btn sm" type="button" id="tk-png">Save picture</button><button class="btn sm" type="button" id="tk-link">Copy link</button><button class="btn sm ghost" type="button" id="tk-new">New board</button></div>
<p class="muted" style="margin:12px 0 0;font-size:.88rem">Keyboard: press Tab to pick a player or the ball, then use the arrow keys to move it (hold Shift for big steps).</p>
</aside>
</div>
<h2 style="font-size:1.45rem;margin-top:26px">Start from a ready-made play</h2>
<p class="muted" style="margin-top:0">Each one loads 2 or 3 steps. Press Play to watch it, then change anything you like.</p>
<div class="opts" id="tk-plays" role="group" aria-label="Ready-made plays">
{_tb_play("serve", "Serve and join the net")}{_tb_play("lobnet", "Lob to win the net")}{_tb_play("lobbed", "Lobbed: both go back")}{_tb_play("middle", "Ball down the middle")}{_tb_play("bandeja", "Bandeja and stay up")}{_tb_play("chiquita", "Chiquita, then attack")}
</div>
<div class="card" id="tk-play-note" aria-live="polite" style="margin-top:14px"><p style="margin:0">Pick a play above, or build your own on the court.</p></div>
</div></section>
{AD.format("tk-mid")}
<section style="padding-top:0"><div class="wrap" style="max-width:900px"><div class="sh"><h2>How do you use a padel tactics board?</h2></div>
<p>A tactics board turns "you go there, I go here" into a picture both players can see. Most padel points follow a few patterns: who serves and moves up, who takes the lob, who covers the middle, and when the pair goes back or forward together. Drawing them once makes them easier to remember on court.</p>
<div class="grid">
<div class="card"><h3>1. Set the start</h3><p>Drag the four players to where they are when the move begins. Your team is at the bottom. The yellow player is you, the white player is your partner, and the orange players are the opponents.</p></div>
<div class="card"><h3>2. Draw what happens</h3><p>Pick <strong>Ball path</strong> to draw a dashed yellow arrow for a shot, or <strong>Player run</strong> for a solid white arrow showing where someone moves. Use Undo if an arrow goes wrong.</p></div>
<div class="card"><h3>3. Add the next step</h3><p>Press <strong>Add step</strong>. The players stay where they were, so you only move the ones who changed place. Up to 12 steps fit one play, which is more than most padel points need.</p></div>
<div class="card"><h3>4. Play and share</h3><p>Press <strong>Play</strong> to watch the players glide from step to step. <strong>Copy link</strong> puts the whole play in a link you can send in a chat; <strong>Save picture</strong> gives a PNG of the step on screen.</p></div>
</div></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:900px"><div class="sh"><h2>What do the ready-made plays teach?</h2></div>
<div class="card" style="padding:8px 24px;overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Play</th><th scope="col">The idea</th><th scope="col">Learn more</th></tr></thead><tbody>
<tr><td>Serve and join the net</td><td>The server serves diagonally, then moves forward to stand beside the partner, about 2 to 2.5 m from the net.</td><td><a href="{href("how-to-serve-padel.html")}">How to serve</a></td></tr>
<tr><td>Lob to win the net</td><td>When the opponents hold the net, a deep lob over them makes them turn and run back, and your pair walks forward together to take the net.</td><td><a href="{href("padel-lob.html")}">How to hit a lob</a></td></tr>
<tr><td>Lobbed: both go back</td><td>If a lob goes over you, both players turn and go back together, so you defend side by side, not one up and one back.</td><td><a href="{href("positioning.html")}">Where to stand</a></td></tr>
<tr><td>Ball down the middle</td><td>A ball between two net players is the most common "yours or mine" moment. Agree a rule first; many pairs give it to the player whose forehand is in the middle.</td><td><a href="{href("padel-communication.html")}">Partner calls</a></td></tr>
<tr><td>Bandeja and stay up</td><td>A short lob does not have to push you back. Step back, play a controlled bandeja deep to the corner, and return to the net.</td><td><a href="{href("bandeja-vs-vibora.html")}">Bandeja vs víbora</a></td></tr>
<tr><td>Chiquita, then attack</td><td>From the back, a soft low ball at the feet of a net player forces a weak volley up. Both of you move forward while they deal with it.</td><td><a href="{href("padel-chiquita.html")}">The chiquita</a></td></tr>
</tbody></table></div>
<p style="margin-top:14px">These are common patterns, not rules. Good pairs change them to suit their own strengths, the side each player covers and whether someone is left-handed. Draw your own version and talk it through before the next match.</p></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:900px"><div class="sh"><h2>Tips for coaches and captains</h2></div>
<div class="grid">
<div class="card"><h3>One idea per play</h3><p>A board with ten arrows teaches nothing. Show one decision, such as who takes the middle ball, then let players try it in a drill straight away.</p></div>
<div class="card"><h3>Show the pair, not the player</h3><p>Padel is won by two players moving together. Draw both partners' runs in every step so the "invisible rope" between them is clear.</p></div>
<div class="card"><h3>Use real distances</h3><p>The board is drawn to scale: 20 m by 10 m, with the service lines 6.95 m from the net. Net players about 2 m from the net and defenders about 1 m off the back glass look right on it.</p></div>
<div class="card"><h3>Send it before the session</h3><p>Copy the link into your group chat the day before. Players arrive knowing the plan, and you spend court time playing, not talking.</p></div>
<div class="card"><h3>Pair it with a drill</h3><p>Turn each play into a drill on the <a href="{href("drills.html")}">padel drills planner</a>, then test decisions with the <a href="{href("padel-tactics.html")}">tactics trainer</a>.</p></div>
<div class="card"><h3>Review a match</h3><p>Used the <a href="{href("padel-match-tracker.html")}">match tracker</a>? Draw the point you lost most often and plan what to do instead next time.</p></div>
</div>
<p class="muted" style="margin-top:16px;font-size:.9rem">Court size from the FIP Rules of Padel and LTA Padel court guidance (20 x 10 m, service lines 6.95 m from the net); see <a href="{href("court-dimensions.html")}">padel court dimensions</a>. Positions follow our <a href="{href("positioning.html")}">positioning guide</a>. Checked 5 Dec 2026. The board runs in your browser; boards are kept only on this device and in links you choose to share.</p>
</div></section>'''
tb_faq = [
    ("Is there a free padel tactics board?", "Yes. This board is free and runs in your browser on a phone, tablet or computer, with no app or account. Drag four players and the ball, draw arrows, add steps, play them back and share a link or a picture."),
    ("How do I share a padel play with my partner?", "Press Copy link. The whole play, with every step, arrow, note and name, is stored inside the link, so your partner sees exactly the same board when they open it. Save picture downloads the current step as a PNG for chats that prefer images."),
    ("Can I animate a padel tactic?", "Yes. Build the play in steps with Add step, then press Play. The players and the ball move smoothly from one step to the next, with each step's arrows and note shown on the way."),
    ("Is the padel court on the board to scale?", "Yes. It is 20 m long and 10 m wide with the service lines 6.95 m from the net, the size set in the FIP rules. That makes distances such as standing 2 m from the net or 1 m off the glass look right."),
    ("Where should padel players stand?", "At the net, about 2 to 2.5 m from it; when defending, about 1 m in front of the back glass. Move as a pair and avoid one up and one back. The positioning guide shows each situation."),
    ("Who takes the ball down the middle in padel?", "There is no rule; the pair agrees it. Many pairs give the middle ball to the player whose forehand is in the middle, which for two right-handers is the player on the left. Draw your own rule on the board and agree it before you play."),
]
page("padel-tactics-board.html", "Padel Tactics Board: Free Online Board to Draw Plays",
     "Free padel tactics board: drag players and the ball, draw runs and shots, add steps, animate the play and share it as a link or picture. No app needed.",
     tb, tb_faq, "Padel tactics board")
DEMAND_PAGES += ["padel-tactics-board.html"]

exec((ROOT / "demand41.py").read_text())
