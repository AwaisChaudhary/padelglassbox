/* Padel Glass Box interactions */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var D = window.PP || {};
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };
  var t;
  function toast(m) {
    if (!t) { t = document.createElement("div"); t.className = "toast"; t.setAttribute("role", "status"); document.body.appendChild(t); }
    t.textContent = m; t.classList.add("show"); clearTimeout(t.x); t.x = setTimeout(function () { t.classList.remove("show"); }, 1800);
  }
  var head = $(".head"), bg = $(".burger");
  if (bg) bg.addEventListener("click", function () { var o = head.classList.toggle("open"); bg.setAttribute("aria-expanded", o); });
  // mega menu (29 Nov): click/tap toggles a group, Esc or a click outside closes, one open at a time
  var groups = $$(".nav-g");
  function closeAll(except) { groups.forEach(function (g) { if (g !== except) { g.classList.remove("open"); var t = $(".nav-t", g); if (t) t.setAttribute("aria-expanded", "false"); } }); }
  groups.forEach(function (g) {
    var t = $(".nav-t", g); if (!t) return;
    g.addEventListener("focusout", function (ev) { if (ev.relatedTarget && !g.contains(ev.relatedTarget)) { g.classList.remove("open"); t.setAttribute("aria-expanded", "false"); } });
    t.addEventListener("click", function (ev) { ev.stopPropagation(); var o = !g.classList.contains("open"); closeAll(g); g.classList.toggle("open", o); t.setAttribute("aria-expanded", o); });
  });
  document.addEventListener("click", function (ev) { if (!ev.target.closest || !ev.target.closest(".nav-g")) closeAll(); });
  document.addEventListener("keydown", function (ev) {
    if (ev.key !== "Escape") return;
    var g = document.activeElement && document.activeElement.closest ? document.activeElement.closest(".nav-g") : null;
    closeAll(); if (g) { var t = $(".nav-t", g); if (t) t.focus(); }
    if (head && head.classList.contains("open")) { head.classList.remove("open"); if (bg) { bg.setAttribute("aria-expanded", "false"); bg.focus(); } }
  });

  function choose(group, cb) {
    $$("button", group).forEach(function (b) {
      b.addEventListener("click", function () {
        $$("button", group).forEach(function (x) { x.setAttribute("aria-pressed", "false"); });
        b.setAttribute("aria-pressed", "true"); cb(b.dataset.v);
      });
    });
  }

  /* ---------- racket finder ---------- */
  var RS = {
    round: '<svg class="racket-svg" viewBox="0 0 120 200" aria-hidden="true"><ellipse cx="60" cy="62" rx="50" ry="56" fill="#d4f53c"/><g fill="#0b1530">' + holes(60, 62, 34, 38) + '</g><rect x="52" y="116" width="16" height="70" rx="7" fill="#d4f53c"/></svg>',
    teardrop: '<svg class="racket-svg" viewBox="0 0 120 200" aria-hidden="true"><path d="M60 6 C108 6 114 50 106 78 C98 104 76 118 60 120 C44 118 22 104 14 78 C6 50 12 6 60 6Z" fill="#d4f53c"/><g fill="#0b1530">' + holes(60, 58, 32, 36) + '</g><rect x="52" y="116" width="16" height="70" rx="7" fill="#d4f53c"/></svg>',
    diamond: '<svg class="racket-svg" viewBox="0 0 120 200" aria-hidden="true"><path d="M60 4 C90 4 112 18 112 40 L104 76 C96 100 76 118 60 120 C44 118 24 100 16 76 L8 40 C8 18 30 4 60 4Z" fill="#d4f53c"/><g fill="#0b1530">' + holes(60, 50, 34, 30) + '</g><rect x="52" y="116" width="16" height="70" rx="7" fill="#d4f53c"/></svg>'
  };
  function holes(cx, cy, rx, ry) {
    var s = "";
    for (var y = -ry; y <= ry; y += 12) for (var x = -rx; x <= rx; x += 12) {
      if ((x * x) / (rx * rx) + (y * y) / (ry * ry) <= 1) s += '<circle cx="' + (cx + x) + '" cy="' + (cy + y) + '" r="2.6"/>';
    }
    return s;
  }
  var quiz = $("#quiz");
  if (quiz) {
    var A = { level: "new", style: "control", arm: "no" };
    var out = $("#result");
    var draw = function () {
      var shape, bal, wt, core, face, ctrl, pow, why = [];
      if (A.level === "new") { shape = "round"; why.push("Round rackets have the biggest, most central sweet spot, so mis-hits still go over."); }
      else if (A.level === "improving") { shape = A.style === "control" ? "round" : "teardrop"; why.push(shape === "round" ? "You like control, so a round head still suits you." : "A teardrop mixes control and power while you develop."); }
      else { shape = A.style === "attack" ? "diamond" : A.style === "allround" ? "teardrop" : "round"; why.push(shape === "diamond" ? "Diamond rackets put weight towards the tip for power, but need clean technique." : shape === "teardrop" ? "A teardrop gives an all-court balance of power and control." : "Many top players still pick round rackets for control."); }
      bal = { round: "Low (towards the handle)", teardrop: "Medium", diamond: "High (towards the head)" }[shape];
      var lo = 355, hi = 365;
      if (A.level === "new") { lo = 345; hi = 360; }
      if (A.level === "advanced" && A.style === "attack") { lo = 360; hi = 375; }
      if (A.arm === "yes") { lo -= 10; hi -= 10; why.push("A lighter racket with a soft core is kinder to sore elbows and shoulders."); }
      wt = lo + " to " + hi + " g";
      core = A.arm === "yes" || A.level === "new" ? "Soft foam (comfortable, easy power)" : A.level === "advanced" && A.style === "attack" ? "Harder foam (more control at high speed)" : "Medium foam";
      face = A.arm === "yes" || A.level === "new" ? "Fiberglass (softer, more forgiving)" : A.level === "advanced" ? "Carbon (stiffer, more precise)" : "Fiberglass or a carbon mix";
      ctrl = { round: 90, teardrop: 65, diamond: 40 }[shape]; pow = { round: 45, teardrop: 70, diamond: 92 }[shape];
      // 28 Dec 2026: next-step line (upgrade path), same rules as the #upgrade table
      var nxt;
      if (A.arm === "yes") nxt = "Stay light, head-light and soft until your arm is pain-free; do not move up in weight yet.";
      else if (shape === "round" && A.level === "new") nxt = "After 6 months or more, when you hit cleanly from the middle of the face, try a teardrop at a similar weight.";
      else if (shape === "round") nxt = "Happy with control? Stay round. Want more punch on volleys and smashes? Try a teardrop at a similar weight.";
      else if (shape === "teardrop" && A.style === "attack") nxt = "After 2 or more years, if you finish most points at the net, try a diamond.";
      else if (shape === "teardrop") nxt = "A teardrop suits most club players for years. Change only when it is worn out.";
      else nxt = "If your arm hurts or you miss more off-centre shots, step back to a teardrop or a lighter racket.";
      var upg = '<p style="font-size:.95rem"><strong>Your next step:</strong> ' + nxt + ' <a href="#upgrade">When to upgrade</a></p>';
      out.innerHTML = RS[shape] + '<span class="pill b">Your match</span><h2 style="margin-top:10px">' + shape.charAt(0).toUpperCase() + shape.slice(1) + ' racket</h2>' +
        '<dl class="spec"><dt>Balance</dt><dd>' + bal + "</dd><dt>Weight</dt><dd>" + wt + "</dd><dt>Core</dt><dd>" + core + "</dd><dt>Face</dt><dd>" + face + "</dd></dl>" +
        '<div style="clear:both"></div><div style="display:grid;gap:8px;margin:8px 0 14px"><div><small>Control</small><div class="meter"><i style="width:' + ctrl + '%"></i></div></div><div><small>Power</small><div class="meter"><i style="width:' + pow + '%"></i></div></div></div>' +
        "<p>" + why.join(" ") + "</p>" + upg + '<p class="aff-disclosure-inline" role="note"><strong>Affiliate disclosure:</strong> the shop link below is an affiliate link. If you buy through it we may earn a small commission, at no extra cost to you. It does not change your result.</p><div class="btns"><button class="btn lime sm" type="button" id="copy-fit">Copy my racket profile</button><a class="btn sm" href="/go/padel-' + shape + '-rackets" rel="sponsored nofollow noopener" target="_blank">Shop ' + shape + ' rackets</a></div>';
      $("#copy-fit").addEventListener("click", function () {
        var txt = "My padel racket profile: " + shape + " shape, " + bal.toLowerCase() + " balance, " + wt + ", " + core.toLowerCase() + ", " + face.toLowerCase() + ".";
        navigator.clipboard.writeText(txt).then(function () { toast("Profile copied"); }, function () { toast("Copy blocked here"); });
      });
    };
    $$("[data-q]", quiz).forEach(function (g) { choose(g, function (v) { A[g.dataset.q] = v; draw(); }); });
    draw();
  }

  /* ---------- score keeper (30 Dec: match format, super tie-break, tie-break serve order, ends + break point prompts, copy result) ---------- */
  var sc = $("#score");
  if (sc) {
    var L = ["0", "15", "30", "40"];
    var S = store.get("pp-score", null) || { p: [0, 0], g: [0, 0], sets: [], srv: 0, mode: "adv", tb: false, done: false, names: ["Team A", "Team B"] };
    if (!S.fmt) S.fmt = "3";
    var hist = [];
    var save = function () { store.set("pp-score", S); };
    var setsWon = function (i) { return S.sets.filter(function (s) { return s[i] > s[1 - i]; }).length; };
    var need = function () { return S.fmt === "1" ? 1 : 2; };
    var tbTo = function () { return S.stb ? 10 : 7; };
    var setStr = function (s) {
      if (s.length > 3) return "[" + s[3] + "-" + s[4] + "]";
      return s[0] + "-" + s[1] + (s.length > 2 && s[2] !== null ? "(" + s[2] + ")" : "");
    };
    var label = function (i) {
      var me = S.p[i], them = S.p[1 - i];
      if (S.tb) return String(me);
      if (me >= 3 && them >= 3) { if (S.mode === "golden" || me === them) return "40"; return me > them ? "AD" : "40"; }
      return L[Math.min(me, 3)];
    };
    // who serves now: in a tie-break the first server serves 1 point, then 2 each (FIP tie-break point 3)
    var server = function () {
      if (!S.tb) return S.srv;
      var n = S.p[0] + S.p[1];
      return ((n + 1) >> 1) % 2 ? 1 - S.tbs : S.tbs;
    };
    var resultText = function () {
      var parts = S.sets.map(setStr);
      if (!S.done && (S.g[0] || S.g[1] || S.p[0] || S.p[1])) parts.push("(in play " + S.g[0] + "-" + S.g[1] + ")");
      var w = S.done ? S.names[setsWon(0) >= need() ? 0 : 1] + " won " : S.names[0] + " v " + S.names[1] + ": ";
      return w + parts.join(" ");
    };
    var render = function () {
      var sv = server();
      [0, 1].forEach(function (i) {
        var b = $('.team[data-i="' + i + '"]', sc);
        $(".pts", b).textContent = label(i);
        $(".gs", b).textContent = "Games " + S.g[i] + (S.sets.length ? " · Sets " + setsWon(i) : "");
        $(".srv", b).style.visibility = (!S.done && sv === i) ? "visible" : "hidden";
        $(".tname", b).textContent = S.names[i];
      });
      $("#sets").innerHTML = S.sets.map(function (s, n) { return "<span>" + (s.length > 3 ? "Super tie-break" : "Set " + (n + 1)) + ": " + setStr(s) + "</span>"; }).join("") + (S.done ? "" : "<span>Now: " + (S.stb ? "super tie-break" : S.g[0] + "-" + S.g[1] + (S.tb ? " (tie-break)" : "")) + "</span>");
      var m = "", r = 1 - S.srv;
      if (S.done) m = S.names[setsWon(0) >= need() ? 0 : 1] + " win the match! Copy the result below.";
      else if (S.tb) m = (S.stb ? "Super tie-break: first to 10, two clear." : "Tie-break: first to 7, two clear.") + " " + S.names[sv] + " serve" + ((S.p[0] + S.p[1]) % 2 ? " (1st of 2)" : (S.p[0] + S.p[1]) ? " (2nd of 2)" : " 1 point") + ".";
      else if (S.p[0] >= 3 && S.p[1] >= 3 && S.p[0] === S.p[1]) m = S.mode === "golden" ? "Golden point! The receiving pair picks the side." : S.mode === "star" ? ((S.dc || 1) >= 3 ? "Star Point! Next point wins. The receiving pair picks the side." : (S.dc || 1) === 2 ? "Second deuce. Lose the next advantage and it goes to Star Point." : "Deuce (Star Point format: advantage twice, then a deciding point)") : "Deuce";
      else if (S.p[r] >= 3 && S.p[r] > S.p[S.srv]) m = "Break point to " + S.names[r] + ".";
      if (S.note && !S.done) m = S.note + (m ? " " + m : "");
      $("#msg").textContent = m;
      $$("#mode button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === S.mode); });
      var f = $("#fmt"); if (f) $$("button", f).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === S.fmt); });
      var cp = $("#copy-res"); if (cp) cp.hidden = !S.sets.length;
      save();
    };
    var startDecider = function () {
      if (!S.done && S.fmt === "stb" && S.sets.length === 2 && setsWon(0) === 1) { S.tb = true; S.stb = true; S.tbs = S.srv; }
    };
    var winGame = function (i) {
      var wasTb = S.tb, tp = S.p.slice();
      S.g[i]++; S.p = [0, 0]; S.dc = 0;
      var a = S.g[i], b = S.g[1 - i];
      if (wasTb) {
        if (S.stb) { S.sets.push([i === 0 ? 1 : 0, i === 0 ? 0 : 1, null, tp[0], tp[1]]); }
        else S.sets.push([S.g[0], S.g[1], Math.min(tp[0], tp[1])]);
        S.srv = 1 - S.tbs; S.g = [0, 0]; S.tb = false; S.stb = false;
        S.note = "Set over. The FIP rules do not say if you change ends after a tie-break: agree it.";
      } else {
        S.srv = 1 - S.srv;
        var odd = (S.g[0] + S.g[1]) % 2 === 1;
        if (a >= 6 && a - b >= 2) { S.sets.push(S.g.slice()); S.g = [0, 0]; S.note = odd ? "Set over. Change ends." : "Set over. Stay on this side for the first game."; }
        else if (S.g[0] === 6 && S.g[1] === 6) { S.tb = true; S.tbs = S.srv; S.note = "6-6: tie-break."; }
        else S.note = odd ? "Change ends." : "";
      }
      if (setsWon(i) >= need()) S.done = true;
      startDecider();
    };
    var point = function (i) {
      if (S.done) return;
      hist.push(JSON.stringify(S));
      S.note = "";
      var gBefore = S.g.join();
      S.p[i]++;
      var me = S.p[i], them = S.p[1 - i];
      if (S.tb) {
        if (me >= tbTo() && me - them >= 2) winGame(i);
        else if ((S.p[0] + S.p[1]) % 6 === 0) S.note = "Change ends (every 6 points).";
      }
      else if (S.mode === "golden") { if (me >= 4) winGame(i); }
      else if (S.mode === "star" && (S.dc || 0) >= 3) winGame(i);
      else if (me >= 4 && me - them >= 2) winGame(i);
      else if (me >= 4 && them >= 4 && me === them) { S.p = [3, 3]; }
      if (!S.tb && S.p[0] === 3 && S.p[1] === 3 && S.g.join() === gBefore) S.dc = (S.dc || 0) + 1;
      if (navigator.vibrate) try { navigator.vibrate(15); } catch (e) {}
      render();
    };
    $$(".team", sc).forEach(function (b) { b.addEventListener("click", function () { point(+b.dataset.i); }); });
    $("#undo").addEventListener("click", function () { if (hist.length) { S = JSON.parse(hist.pop()); render(); } else toast("Nothing to undo"); });
    $("#reset").addEventListener("click", function () { hist.push(JSON.stringify(S)); S = { p: [0, 0], g: [0, 0], dc: 0, sets: [], srv: 0, mode: S.mode, fmt: S.fmt, tb: false, done: false, names: S.names }; render(); toast("New match"); });
    $("#swap-srv").addEventListener("click", function () { if (S.tb) S.tbs = 1 - S.tbs; else S.srv = 1 - S.srv; render(); });
    $("#rename").addEventListener("click", function () {
      var box = $("#names"); box.hidden = !box.hidden;
      if (!box.hidden) { $("#n0").value = S.names[0]; $("#n1").value = S.names[1]; $("#n0").focus(); }
    });
    $("#names").addEventListener("submit", function (e) { e.preventDefault(); S.names = [$("#n0").value.trim() || "Team A", $("#n1").value.trim() || "Team B"]; $("#names").hidden = true; render(); });
    choose($("#mode"), function (v) { S.mode = v; render(); });
    if ($("#fmt")) choose($("#fmt"), function (v) {
      if (S.stb && v !== "stb") { toast("Super tie-break already started: undo or start a new match"); render(); return; }
      S.fmt = v; S.done = false; if (setsWon(0) >= need() || setsWon(1) >= need()) S.done = true; startDecider(); render();
    });
    if ($("#copy-res")) $("#copy-res").addEventListener("click", function () {
      var txt = resultText();
      try { navigator.clipboard.writeText(txt).then(function () { toast("Copied: " + txt); }, function () { toast(txt); }); } catch (e) { toast(txt); }
    });
    render();
  }

  /* ---------- rules court ---------- */
  var zp = $("#zpanel");
  if (zp) {
    var Z = D.zones || [];
    var show = function (id) {
      var z = Z.filter(function (x) { return x.id === id; })[0]; if (!z) return;
      $$(".zone").forEach(function (g) { g.classList.toggle("on", g.dataset.id === id); g.setAttribute("aria-pressed", g.dataset.id === id); });
      zp.innerHTML = '<span class="pill i">Court explorer</span><h3 style="margin-top:12px">' + z.name + "</h3><p>" + z.text + '</p><p class="muted" style="margin:0">Tap another part of the court to keep exploring.</p>';
    };
    $$(".zone").forEach(function (g) {
      g.addEventListener("click", function () { show(g.dataset.id); });
      g.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); show(g.dataset.id); } });
    });
    show("court");
  }

  /* ---------- shots filter ---------- */
  var sf = $("#shot-filter");
  if (sf) choose(sf, function (v) { $$(".shot").forEach(function (c) { c.hidden = v !== "all" && c.dataset.level !== v; }); });

  /* ---------- checklist ---------- */
  $$("[data-check]").forEach(function (list) {
    var key = "pp-" + list.dataset.check, done = store.get(key, {}), bar = $("#" + list.dataset.check + "-bar");
    var upd = function () { var all = $$("input", list), n = all.filter(function (x) { return x.checked; }).length; if (bar) bar.style.width = (n / all.length * 100) + "%"; var c = $("#" + list.dataset.check + "-count"); if (c) c.textContent = n + " of " + all.length + " done"; };
    $$("input", list).forEach(function (inp, i) { inp.checked = !!done[i]; inp.addEventListener("change", function () { done[i] = inp.checked; store.set(key, done); upd(); }); });
    upd();
  });

  /* ---------- glossary search ---------- */
  var gs = $("#gsearch");
  if (gs) (function () {
    var cat = "", gc = $("#gcat"), cnt = $("#gcount");
    var norm = function (x) { return x.toLowerCase().normalize ? x.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "") : x.toLowerCase(); };
    var run = function () {
      var q = norm(gs.value.trim()), n = 0, all = $$("#glist > div");
      all.forEach(function (d) { var h = (q && norm(d.textContent).indexOf(q) === -1) || (cat && d.dataset.cat !== cat); d.hidden = h; if (!h) n++; });
      if (cnt) cnt.textContent = n === all.length ? all.length + " terms" : n ? "Showing " + n + " of " + all.length + " terms" : "No match. Try a shorter word, or check the spelling.";
    };
    gs.addEventListener("input", run);
    if (gc) choose(gc, function (v) { cat = v; run(); });
    run();
  })();

  /* ---------- glossary flashcards (23 Dec 2026) ---------- */
  var gfc = $("#gfc");
  if (gfc && $("#glist")) (function () {
    var all = $$("#glist > div").map(function (d) {
      var sp = $$(":scope > span", d), mean = sp.length ? sp[sp.length - 1].textContent.replace(/\s*More$/, "") : "";
      var say = d.querySelector(".gl-say"), lit = d.querySelector(".gl-lit");
      return { t: d.querySelector("b").textContent, c: d.dataset.cat, m: mean, say: say ? say.textContent.replace("Say it: ", "") : "", lit: lit ? lit.textContent : "" };
    });
    var known = store.get("pgb-gfc", []), cat = "", deck = [], cur = null;
    if (!Array.isArray(known)) known = [];
    var el = function (id) { return $("#gfc-" + id); };
    var pool = function () { return all.filter(function (x) { return !cat || x.c === cat; }); };
    var shuffle = function (a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; };
    var build = function () { deck = shuffle(pool().filter(function (x) { return known.indexOf(x.t) === -1; })); next(); };
    var prog = function () { var p = pool(), k = p.filter(function (x) { return known.indexOf(x.t) !== -1; }).length; el("prog").textContent = "You know " + k + " of " + p.length + " terms" + (cat ? " in " + cat : "") + "."; };
    var show = function (flipped) { el("mean").hidden = !flipped; el("flip").hidden = flipped; el("yes").hidden = el("no").hidden = !flipped; };
    var next = function () {
      cur = deck.shift() || null; prog();
      if (!cur) { el("term").textContent = "All done!"; el("say").textContent = "You know every term in this group. Pick another group or start again."; el("mean").hidden = true; el("flip").hidden = el("yes").hidden = el("no").hidden = true; el("hear").hidden = true; return; }
      el("term").textContent = cur.t; el("say").textContent = cur.say ? "Say it: " + cur.say : (cur.c + " term");
      el("mean").textContent = cur.m + (cur.lit ? " (" + cur.lit + ")" : ""); el("hear").hidden = false; show(false);
    };
    el("flip").addEventListener("click", function () { show(true); el("yes").focus(); });
    el("yes").addEventListener("click", function () { if (cur && known.indexOf(cur.t) === -1) known.push(cur.t); store.set("pgb-gfc", known); next(); });
    el("no").addEventListener("click", function () { if (cur) deck.splice(Math.min(3, deck.length), 0, cur); next(); });
    el("reset").addEventListener("click", function () { var p = pool().map(function (x) { return x.t; }); known = known.filter(function (t) { return p.indexOf(t) === -1; }); store.set("pgb-gfc", known); build(); });
    el("hear").addEventListener("click", function () {
      if (!cur) return;
      try { var u = new SpeechSynthesisUtterance(cur.t); u.lang = cur.say ? "es-ES" : "en-GB"; u.rate = 0.8; window.speechSynthesis.cancel(); window.speechSynthesis.speak(u); }
      catch (e) { el("say").textContent = "Your browser can't play speech." + (cur.say ? " Say it: " + cur.say : ""); }
    });
    choose(el("cat"), function (v) { cat = v; build(); });
    build();
  })();

  /* ---------- glossary term decoder (29 Dec 2026) ---------- */
  var gdec = $("#gdec");
  if (gdec && $("#glist")) (function () {
    var norm = function (x) { x = (x || "").toLowerCase(); return x.normalize ? x.normalize("NFD").replace(/[\u0300-\u036f]/g, "") : x; };
    var esc = function (x) { return String(x).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
    var rx = function (x) { return x.replace(/[.*+?^${}()|[\]\\]/g, "\\$&").replace(/['\u2019]/g, "['\u2019]?").replace(/[\s-]+/g, "[\\s-]+"); };
    var terms = $$("#glist > div").map(function (d) {
      var sp = $$(":scope > span", d), last = sp[sp.length - 1], a = last ? last.querySelector("a") : null;
      var t = d.querySelector("b").textContent, forms = [t].concat((d.dataset.alias || "").split("|").filter(Boolean));
      return { t: t, c: d.dataset.cat, m: last ? last.textContent.replace(/\s*More$/, "") : "", href: a ? a.getAttribute("href") : "", forms: forms.map(norm).sort(function (x, y) { return y.length - x.length; }) };
    });
    var inp = $("#gdec-in"), out = $("#gdec-out"), sum = $("#gdec-sum"), mark = $("#gdec-mark");
    var run = function () {
      var raw = inp.value, txt = norm(raw), hits = [], found = [];
      if (raw.length !== txt.length) txt = raw.toLowerCase(); /* fallback keeps positions aligned */
      terms.forEach(function (T) {
        T.forms.forEach(function (f) {
          var re = new RegExp("(^|[^a-z0-9])(" + rx(f) + ")(?![a-z0-9])", "g"), m;
          while ((m = re.exec(txt))) { var s0 = m.index + m[1].length, e0 = s0 + m[2].length; hits.push({ s: s0, e: e0, T: T }); re.lastIndex = e0; }
        });
      });
      hits.sort(function (a, b) { return a.s - b.s || (b.e - b.s) - (a.e - a.s); });
      var keep = [], end = -1;
      hits.forEach(function (h) { if (h.s >= end) { keep.push(h); end = h.e; if (found.indexOf(h.T) === -1) found.push(h.T); } });
      if (!raw.trim()) { sum.textContent = "Paste a sentence or tap an example."; out.innerHTML = ""; mark.hidden = true; return; }
      var html = "", pos = 0;
      keep.forEach(function (h) { html += esc(raw.slice(pos, h.s)) + "<mark>" + esc(raw.slice(h.s, h.e)) + "</mark>"; pos = h.e; });
      mark.innerHTML = html + esc(raw.slice(pos)); mark.hidden = !keep.length;
      sum.textContent = found.length ? "Found " + found.length + " padel term" + (found.length === 1 ? "" : "s") + ":" : "No padel terms found. Try a word such as bandeja, globo, malla or golden point, or search the full list below.";
      out.innerHTML = found.map(function (T) {
        return '<div><b>' + esc(T.t) + '</b><span class="pill">' + esc(T.c) + '</span><span>' + esc(T.m) + (T.href ? ' <a href="' + esc(T.href) + '">More</a>' : "") + "</span></div>";
      }).join("");
    };
    var timer = null;
    inp.addEventListener("input", function () { clearTimeout(timer); timer = setTimeout(run, 250); });
    $("#gdec-go").addEventListener("click", run);
    $$("[data-gdec]", gdec).forEach(function (b) { b.addEventListener("click", function () { inp.value = b.dataset.gdec; run(); }); });
  })();

  /* ---------- home: live 3D court (canvas). Court in metres: x -5..5, y 0..20 (near to far), z up. ---------- */
  var cv3 = document.getElementById("court3d");
  if (cv3 && cv3.getContext) (function () {
    var ctx = cv3.getContext("2d"), W = 0, H = 0, dpr = 1, fit = null;
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var CAM = { y: -6.2, z: 6.4, pitch: 0.4 };
    var cp = Math.cos(CAM.pitch), sp = Math.sin(CAM.pitch);
    function raw(x, y, z) { var dy = y - CAM.y, dz = z - CAM.z, fw = dy * cp - dz * sp, up = dy * sp + dz * cp; return [x / fw, -up / fw, fw]; }
    function P(x, y, z) { var r = raw(x, y, z); return [fit.ox + r[0] * fit.s, fit.oy + r[1] * fit.s, r[2]]; }
    function size() {
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = cv3.clientWidth; H = cv3.clientHeight;
      cv3.width = Math.round(W * dpr); cv3.height = Math.round(H * dpr); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var pts = [[-5, 0, 0], [5, 0, 0], [-5, 20, 4], [5, 20, 4], [-5, 0, 3], [5, 0, 3], [-5, 20, 0]], minx = 1e9, maxx = -1e9, miny = 1e9, maxy = -1e9;
      pts.forEach(function (p) { var r = raw(p[0], p[1], p[2]); minx = Math.min(minx, r[0]); maxx = Math.max(maxx, r[0]); miny = Math.min(miny, r[1]); maxy = Math.max(maxy, r[1]); });
      var padX = W * 0.04, padT = H * 0.08, padB = H * 0.02;
      var s = Math.min((W - padX * 2) / (maxx - minx), (H - padT - padB) / (maxy - miny));
      fit = { s: s, ox: W / 2 - (minx + maxx) / 2 * s, oy: padT - miny * s + ((H - padT - padB) - (maxy - miny) * s) };
    }
    function poly(pts, fill, stroke, lw) {
      ctx.beginPath(); pts.forEach(function (p, i) { var q = P(p[0], p[1], p[2]); if (i) ctx.lineTo(q[0], q[1]); else ctx.moveTo(q[0], q[1]); }); ctx.closePath();
      if (fill) { ctx.fillStyle = fill; ctx.fill(); }
      if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw || 1; ctx.stroke(); }
    }
    function line(a, b, col, lw) { var p = P(a[0], a[1], a[2]), q = P(b[0], b[1], b[2]); ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.stroke(); }
    function glassWall(pts, alpha) {
      var a = P(pts[0][0], pts[0][1], pts[0][2]), c = P(pts[2][0], pts[2][1], pts[2][2]);
      var g = ctx.createLinearGradient(a[0], a[1], c[0], c[1]);
      g.addColorStop(0, "rgba(190,225,255," + alpha + ")"); g.addColorStop(0.55, "rgba(190,225,255," + alpha * 0.35 + ")"); g.addColorStop(1, "rgba(255,255,255," + alpha * 1.4 + ")");
      poly(pts, g, "rgba(210,235,255," + Math.min(0.9, alpha * 5) + ")", 1.2);
    }
    function mesh(x0, y0, x1, y1, z0, z1) {
      poly([[x0, y0, z0], [x1, y1, z0], [x1, y1, z1], [x0, y0, z1]], "rgba(122,139,168,0.10)", "rgba(160,176,205,0.5)", 1);
      var n = 14; for (var i = 1; i < n; i++) { var t = i / n; line([x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, z0], [x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, z1], "rgba(160,176,205,0.22)", 0.8); }
      for (var j = 1; j < 4; j++) { var zz = z0 + (z1 - z0) * j / 4; line([x0, y0, zz], [x1, y1, zz], "rgba(160,176,205,0.22)", 0.8); }
    }

    /* ---------- rally simulation ---------- */
    var G = 9.81, ball, shots = 0, glass = 0, maxShots = 8, ending = false, restartAt = 0, trail = [], flashes = [], lastSide = 0, bounces = 0, hitCool = 0, finished = false;
    var players = [{ x: -2.4, y: 2.2 }, { x: 2.4, y: 3.2 }, { x: -2.2, y: 16.5 }, { x: 2.2, y: 17.6 }];
    var hudS = document.getElementById("hud-shots"), hudG = document.getElementById("hud-glass");
    function rnd(a, b) { return a + Math.random() * (b - a); }
    function aim(tx, ty, T) {
      var vx = (tx - ball.x) / T, vy = (ty - ball.y) / T, vz = (0 - ball.z + 0.5 * G * T * T) / T;
      var t10 = (10 - ball.y) / vy, z10 = ball.z + vz * t10 - 0.5 * G * t10 * t10;
      if (t10 > 0 && t10 < T && z10 < 1.25) return aim(tx, ty, T + 0.15);
      ball.vx = vx; ball.vy = vy; ball.vz = vz;
    }
    function serve() {
      var sx = Math.random() < 0.5 ? -1 : 1;
      ball = { x: 2.6 * sx, y: 0.6, z: 0.85, vx: 0, vy: 0, vz: 0 };
      shots = 1; glass = 0; maxShots = Math.round(rnd(6, 13)); ending = false; finished = false; trail = []; bounces = 0; lastSide = 0; hitCool = 0.4;
      aim(-sx * rnd(1, 4), rnd(12.5, 16.4), 1.15);
      hud();
    }
    function hud() { if (hudS) hudS.textContent = shots; if (hudG) hudG.textContent = glass; }
    function hit() {
      var side = ball.y < 10 ? 0 : 1;
      shots++; bounces = 0; lastSide = side; hitCool = 0.35;
      var far = side === 0, T, tx = rnd(-4.2, 4.2), ty;
      if (shots >= maxShots) { ending = true; ty = far ? rnd(13, 17) : rnd(3, 7); T = 0.62; ball.z = Math.max(ball.z, 2.4); }
      else if (Math.random() < 0.28) { ty = far ? rnd(17.5, 19.4) : rnd(0.6, 2.5); T = rnd(1.7, 2.1); }
      else { ty = far ? rnd(14, 19.6) : rnd(0.4, 6); T = rnd(0.9, 1.25); }
      aim(tx, ty, T);
      hud();
    }
    function flash(x, y, z) { flashes.push({ x: x, y: y, z: z, t: 0 }); }
    function step(dt) {
      if (finished) { if (performance.now() > restartAt) serve(); return; }
      hitCool -= dt;
      ball.vz -= G * dt; ball.x += ball.vx * dt; ball.y += ball.vy * dt; ball.z += ball.vz * dt;
      if (ball.z < 0.033) { ball.z = 0.033; ball.vz = -ball.vz * 0.7; ball.vx *= 0.88; ball.vy *= 0.88; bounces++;
        if (bounces >= 2 && !ending) { ending = true; } }
      if (ball.z < 4) {
        if (ball.y < 0.04 && ball.vy < 0) { ball.y = 0.04; ball.vy = -ball.vy * 0.62; if (ball.z < 3) { glass++; flash(ball.x, 0, ball.z); hud(); } }
        if (ball.y > 19.96 && ball.vy > 0) { ball.y = 19.96; ball.vy = -ball.vy * 0.62; if (ball.z < 3) { glass++; flash(ball.x, 20, ball.z); hud(); } }
        if (Math.abs(ball.x) > 4.96 && ball.x * ball.vx > 0) { ball.x = 4.96 * Math.sign(ball.x); ball.vx = -ball.vx * 0.6; if (ball.y < 4 || ball.y > 16) { glass++; flash(ball.x, ball.y, ball.z); hud(); } }
      }
      var side = ball.y < 10 ? 0 : 1;
      if (!ending && hitCool <= 0 && side !== lastSide) {
        var deep = side === 0 ? ball.y < 7.5 : ball.y > 12.5;
        var volley = bounces === 0 && Math.abs(ball.y - 10) > 2.2 && Math.abs(ball.y - 10) < 4.5 && ball.z < 1.6 && ball.vz < 0 && Math.random() < 0.02;
        if ((bounces >= 1 && ball.vz < 0 && ball.z < 1.1 && deep) || volley) hit();
      }
      if (ending && (bounces >= 2 || Math.abs(ball.vz) < 0.4 && ball.z < 0.05)) { finished = true; restartAt = performance.now() + 1600; }
      if (ball.y < -2 || ball.y > 22 || Math.abs(ball.x) > 7) { finished = true; restartAt = performance.now() + 900; }
      trail.push([ball.x, ball.y, ball.z]); if (trail.length > 34) trail.shift();
      // players drift towards the ball on their side
      players.forEach(function (p, i) {
        var mySide = i < 2 ? 0 : 1, tx = p.x, ty = p.y;
        if (mySide === (ball.y < 10 ? 0 : 1) && ((i % 2 === 0) === (ball.x < 0))) { tx = ball.x * 0.9; ty = mySide === 0 ? Math.min(Math.max(ball.y, 1), 8) : Math.max(Math.min(ball.y, 19), 12); }
        else { tx = (i % 2 === 0 ? -2.3 : 2.3); ty = mySide === 0 ? 3 : 17; }
        p.x += (tx - p.x) * Math.min(1, dt * 2.2); p.y += (ty - p.y) * Math.min(1, dt * 2.2);
      });
      flashes.forEach(function (f) { f.t += dt; }); flashes = flashes.filter(function (f) { return f.t < 0.9; });
    }

    function drawBall() {
      // trail
      for (var i = 1; i < trail.length; i++) {
        var a = P(trail[i - 1][0], trail[i - 1][1], trail[i - 1][2]), b = P(trail[i][0], trail[i][1], trail[i][2]);
        ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.strokeStyle = "rgba(232,248,74," + (i / trail.length * 0.55) + ")"; ctx.lineWidth = 2.2 * i / trail.length + 0.4; ctx.stroke();
      }
      var s = P(ball.x, ball.y, 0), r0 = fit.s * 0.07 / s[2];
      ctx.beginPath(); ctx.ellipse(s[0], s[1], Math.max(2, r0 * 1.4 * (1 - Math.min(ball.z, 4) / 8)), Math.max(1, r0 * 0.5 * (1 - Math.min(ball.z, 4) / 8)), 0, 0, Math.PI * 2);
      ctx.fillStyle = "rgba(4,12,40," + (0.45 - Math.min(ball.z, 4) * 0.08) + ")"; ctx.fill();
      var b2 = P(ball.x, ball.y, ball.z), r = Math.max(3, fit.s * 0.11 / b2[2]);
      var g = ctx.createRadialGradient(b2[0] - r * 0.35, b2[1] - r * 0.35, r * 0.1, b2[0], b2[1], r * 1.1);
      g.addColorStop(0, "#fbffd0"); g.addColorStop(0.6, "#e8f84a"); g.addColorStop(1, "#b9c91f");
      ctx.beginPath(); ctx.arc(b2[0], b2[1], r, 0, Math.PI * 2); ctx.fillStyle = g; ctx.shadowColor = "rgba(232,248,74,0.7)"; ctx.shadowBlur = 14; ctx.fill(); ctx.shadowBlur = 0;
    }
    function drawPlayers(far) {
      players.forEach(function (p, i) {
        if ((i >= 2) !== far) return;
        var c = P(p.x, p.y, 0), r = fit.s * 0.3 / c[2];
        ctx.beginPath(); ctx.ellipse(c[0], c[1], r * 1.4, r * 0.55, 0, 0, Math.PI * 2); ctx.fillStyle = "rgba(6,16,52,0.35)"; ctx.fill();
        ctx.beginPath(); ctx.ellipse(c[0], c[1], r * 1.1, r * 0.42, 0, 0, Math.PI * 2); ctx.strokeStyle = i < 2 ? "rgba(255,255,255,0.75)" : "rgba(232,248,74,0.75)"; ctx.lineWidth = 2; ctx.stroke();
        var top = P(p.x, p.y, 1.75);
        var g = ctx.createLinearGradient(c[0], c[1], top[0], top[1]);
        g.addColorStop(0, i < 2 ? "rgba(255,255,255,0.32)" : "rgba(232,248,74,0.3)"); g.addColorStop(1, "rgba(255,255,255,0)");
        ctx.beginPath(); ctx.moveTo(c[0] - r * 0.6, c[1]); ctx.lineTo(top[0] - r * 0.25, top[1]); ctx.lineTo(top[0] + r * 0.25, top[1]); ctx.lineTo(c[0] + r * 0.6, c[1]); ctx.closePath(); ctx.fillStyle = g; ctx.fill();
      });
    }
    function drawFlashes() {
      flashes.forEach(function (f) {
        var c = P(f.x, f.y, f.z), k = f.t / 0.9, r = fit.s * (0.08 + k * 0.7) / c[2];
        ctx.beginPath(); ctx.arc(c[0], c[1], r, 0, Math.PI * 2); ctx.strokeStyle = "rgba(255,255,255," + (1 - k) * 0.9 + ")"; ctx.lineWidth = 2.5 * (1 - k) + 0.5; ctx.stroke();
        var g = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], r * 1.6); g.addColorStop(0, "rgba(220,240,255," + (1 - k) * 0.45 + ")"); g.addColorStop(1, "rgba(220,240,255,0)");
        ctx.fillStyle = g; ctx.beginPath(); ctx.arc(c[0], c[1], r * 1.6, 0, Math.PI * 2); ctx.fill();
      });
    }
    function draw() {
      ctx.clearRect(0, 0, W, H);
      // turf
      var a = P(0, 0, 0), b = P(0, 20, 0), tg = ctx.createLinearGradient(0, a[1], 0, b[1]);
      tg.addColorStop(0, "#2350d8"); tg.addColorStop(1, "#1a3fae");
      poly([[-5, 0, 0], [5, 0, 0], [5, 20, 0], [-5, 20, 0]], tg);
      // floodlight pools
      [[-2.5, 6], [2.5, 6], [-2.5, 14], [2.5, 14]].forEach(function (l) { var c = P(l[0], l[1], 0), r = fit.s * 3.2 / c[2]; if (r > W) r = W; var g = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], r); g.addColorStop(0, "rgba(255,255,255,0.10)"); g.addColorStop(1, "rgba(255,255,255,0)"); ctx.fillStyle = g; ctx.fillRect(c[0] - r, c[1] - r, r * 2, r * 2); });
      // lines
      var L = "rgba(255,255,255,0.92)";
      [[-5, 0, 5, 0], [-5, 20, 5, 20], [-5, 0, -5, 20], [5, 0, 5, 20], [-5, 3.05, 5, 3.05], [-5, 16.95, 5, 16.95], [0, 3.05, 0, 16.95]].forEach(function (l) { line([l[0], l[1], 0], [l[2], l[3], 0], L, 1.6); });
      // far back wall + mesh above, far side glass
      glassWall([[-5, 20, 0], [5, 20, 0], [5, 20, 3], [-5, 20, 3]], 0.16);
      mesh(-5, 20, 5, 20, 3, 4);
      [-5, 5].forEach(function (x) {
        glassWall([[x, 16, 0], [x, 20, 0], [x, 20, 3], [x, 18, 3], [x, 18, 2], [x, 16, 2]], 0.12);
        mesh(x, 4, x, 16, 0, 3);
      });
      drawPlayers(true);
      if (ball.y >= 10) drawBall();
      // net
      poly([[-5, 10, 0], [5, 10, 0], [5, 10, 0.92], [0, 10, 0.88], [-5, 10, 0.92]], "rgba(10,24,70,0.45)", "rgba(255,255,255,0.35)", 0.8);
      for (var i = -5; i <= 5; i += 0.5) line([i, 10, 0], [i, 10, 0.9], "rgba(255,255,255,0.12)", 0.6);
      line([-5, 10, 0.92], [0, 10, 0.88], "#ffffff", 2.2); line([0, 10, 0.88], [5, 10, 0.92], "#ffffff", 2.2);
      [-5.05, 5.05].forEach(function (x) { line([x, 10, 0], [x, 10, 1.0], "#dfe8f7", 3); });
      drawPlayers(false);
      if (ball.y < 10) drawBall();
      // near side glass and near back glass (we film from behind it)
      [-5, 5].forEach(function (x) { glassWall([[x, 0, 0], [x, 4, 0], [x, 4, 2], [x, 2, 2], [x, 2, 3], [x, 0, 3]], 0.08); });
      glassWall([[-5, 0, 0], [5, 0, 0], [5, 0, 3], [-5, 0, 3]], 0.05);
      line([-5, 0, 3], [5, 0, 3], "rgba(220,240,255,0.55)", 1.5);
      drawFlashes();
    }
    var last = 0, running = true, raf = 0;
    function loop(t) {
      var dt = Math.min(0.033, (t - last) / 1000 || 0); last = t;
      var sub = 3; for (var i = 0; i < sub; i++) step(dt * 0.82 / sub);
      draw();
      if (running) raf = requestAnimationFrame(loop);
    }
    size(); serve();
    if (reduce) {
      for (var k = 0; k < 40; k++) step(0.02);
      draw();
      var hint = document.getElementById("stage-hint"); if (hint) hint.hidden = true;
    } else {
      raf = requestAnimationFrame(loop);
      if ("IntersectionObserver" in window) new IntersectionObserver(function (en) {
        var vis = en[0].isIntersecting;
        if (vis && !running) { running = true; last = performance.now(); raf = requestAnimationFrame(loop); }
        if (!vis) { running = false; cancelAnimationFrame(raf); }
      }).observe(cv3);
      cv3.addEventListener("click", function () { serve(); var h = document.getElementById("stage-hint"); if (h) h.style.opacity = "0.4"; });
    }
    window.addEventListener("resize", function () { size(); if (reduce) draw(); });
  })();
  /* ---------- americano / mexicano draw maker ---------- */
  var mx = $("#mx-setup");
  if (mx) {
    var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };
    var shuffle = function (a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = a[i]; a[i] = a[j]; a[j] = x; } return a; };
    var M = store.get("pp-mx", null);
    var cfg = { fmt: (M && M.fmt) || "americano", pts: (M && M.pts) || 24 };
    var namesEl = $("#mx-names"), courtsEl = $("#mx-courts"), roundsEl = $("#mx-rounds"), err = $("#mx-err");
    var NOTE = { americano: "Partners change every round, planned so everyone mixes as much as possible.", mexicano: "Round one is random. Each next round is made from the leaderboard: 1st and 4th play 2nd and 3rd." };
    var parseNames = function () {
      var seen = {}, out = [];
      namesEl.value.split(/[\n,]+/).forEach(function (n) { n = n.trim().slice(0, 24); if (n && !seen[n.toLowerCase()]) { seen[n.toLowerCase()] = 1; out.push(n); } });
      return out;
    };
    var syncSetup = function (touchCourts) {
      var n = parseNames().length, maxC = Math.max(1, Math.floor(n / 4));
      $("#mx-count").textContent = n ? n + " player" + (n === 1 ? "" : "s") + (n >= 4 ? ", up to " + maxC + " court" + (maxC === 1 ? "" : "s") : ", add at least 4") : "";
      courtsEl.max = Math.min(6, maxC);
      if (touchCourts || +courtsEl.value > maxC) courtsEl.value = Math.min(6, maxC);
      if (touchCourts && cfg.fmt === "americano") roundsEl.value = Math.max(3, Math.min(12, n > 4 ? n - 1 : 3));
      $("#mx-fmt-note").textContent = NOTE[cfg.fmt];
      $("#mx-rounds-q").querySelector("label").textContent = cfg.fmt === "mexicano" ? "Rounds (planned, add more any time)" : "Rounds";
    };
    $$("[data-mx]", mx).forEach(function (g) {
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.v === String(cfg[g.dataset.mx]))); });
      choose(g, function (v) { cfg[g.dataset.mx] = g.dataset.mx === "pts" ? +v : v; syncSetup(false); });
    });
    namesEl.addEventListener("input", function () { syncSetup(true); });
    $("#mx-demo").addEventListener("click", function () { namesEl.value = ["Sam", "Priya", "Omar", "Lucia", "Ben", "Aisha", "Marco", "Hana"].join("\n"); syncSetup(true); });

    var pairCount = function (c, a, b) { return (c[a + "|" + b] || 0); };
    var bump = function (c, a, b) { c[a + "|" + b] = (c[a + "|" + b] || 0) + 1; c[b + "|" + a] = (c[b + "|" + a] || 0) + 1; };
    var history = function () {
      var part = {}, opp = {}, rests = M.names.map(function () { return 0; });
      M.rounds.forEach(function (r) {
        r.rest.forEach(function (i) { rests[i]++; });
        r.matches.forEach(function (m) { bump(part, m.a[0], m.a[1]); bump(part, m.b[0], m.b[1]); m.a.forEach(function (x) { m.b.forEach(function (y) { bump(opp, x, y); }); }); });
      });
      return { part: part, opp: opp, rests: rests };
    };
    var pickRest = function (h, order) {
      var n = M.names.length, k = n - M.courts * 4;
      var last = M.rounds.length ? M.rounds[M.rounds.length - 1].rest : [];
      var ids = shuffle(M.names.map(function (_, i) { return i; }));
      if (order) ids = order.slice().reverse();
      ids.sort(function (x, y) { return (h.rests[x] - h.rests[y]) || ((last.indexOf(x) > -1) - (last.indexOf(y) > -1)); });
      return ids.slice(0, k);
    };
    var standings = function () {
      var P = M.names.map(function (n, i) { return { i: i, name: n, pts: 0, played: 0, won: 0 }; });
      M.rounds.forEach(function (r) { r.matches.forEach(function (m) {
        if (m.sa === null || m.sb === null) return;
        m.a.forEach(function (x) { P[x].pts += m.sa; P[x].played++; if (m.sa > m.sb) P[x].won++; });
        m.b.forEach(function (x) { P[x].pts += m.sb; P[x].played++; if (m.sb > m.sa) P[x].won++; });
      }); });
      var uneven = M.names.length > M.courts * 4 && P.some(function (p) { return p.played !== P[0].played; });
      P.forEach(function (p) { p.avg = p.played ? p.pts / p.played : 0; });
      P.sort(function (a, b) { return (uneven ? b.avg - a.avg : 0) || (b.pts - a.pts) || (b.won - a.won) || a.name.localeCompare(b.name); });
      P.uneven = uneven; return P;
    };
    var makeRound = function () {
      var h = history(), r = { matches: [], rest: [] };
      if (M.fmt === "mexicano" && M.rounds.length) {
        var order = standings().map(function (p) { return p.i; });
        r.rest = pickRest(h, order);
        var act = order.filter(function (i) { return r.rest.indexOf(i) < 0; });
        for (var c = 0; c < M.courts; c++) { var g = act.slice(c * 4, c * 4 + 4); r.matches.push({ a: [g[0], g[3]], b: [g[1], g[2]], sa: null, sb: null }); }
        M.rounds.push(r); return;
      }
      r.rest = pickRest(h);
      var active = M.names.map(function (_, i) { return i; }).filter(function (i) { return r.rest.indexOf(i) < 0; });
      var best = null, bestCost = Infinity;
      for (var t = 0; t < 300 && bestCost > 0; t++) {
        var pool = shuffle(active), pairs = [], cost = 0;
        while (pool.length) {
          var p = pool.shift(), bi = 0, bc = Infinity;
          pool.forEach(function (q, qi) { var cc = pairCount(h.part, p, q); if (cc < bc) { bc = cc; bi = qi; } });
          cost += bc * 100; pairs.push([p, pool.splice(bi, 1)[0]]);
        }
        var ms = [];
        while (pairs.length) {
          var A = pairs.shift(), bj = 0, oc = Infinity;
          pairs.forEach(function (B, k) { var s = 0; A.forEach(function (x) { B.forEach(function (y) { s += pairCount(h.opp, x, y); }); }); if (s < oc) { oc = s; bj = k; } });
          cost += oc * 10; ms.push({ a: A, b: pairs.splice(bj, 1)[0], sa: null, sb: null });
        }
        if (cost < bestCost) { bestCost = cost; best = ms; }
      }
      r.matches = best; M.rounds.push(r);
    };
    var save2 = function () { store.set("pp-mx", M); };
    var nm = function (i) { return esc(M.names[i]); };
    var roundDone = function (r) { return r.matches.every(function (m) { return m.sa !== null && m.sb !== null; }); };
    var drawBoard = function () {
      var P = standings(), any = P.some(function (p) { return p.played; });
      $("#mx-board").innerHTML = "<h2>Leaderboard</h2>" + (any ? "" : "<p>Enter the points after each match. The table updates as you type.</p>") +
        '<table><thead><tr><th>#</th><th>Player</th><th class="num">Points</th><th class="num">Played</th><th class="num">' + (P.uneven ? "Per match" : "Won") + "</th></tr></thead><tbody>" +
        P.map(function (p, k) { return '<tr class="' + (k === 0 && any ? "top" : "") + '"><td>' + (k + 1) + "</td><td>" + esc(p.name) + '</td><td class="num"><b>' + p.pts + '</b></td><td class="num">' + p.played + '</td><td class="num">' + (P.uneven ? p.avg.toFixed(1) : p.won) + "</td></tr>"; }).join("") + "</tbody></table>" +
        (P.uneven ? '<p style="margin:12px 0 0;font-size:.88rem">Players have played different numbers of matches, so the table is sorted by points per match.</p>' : "");
    };
    var drawRounds = function () {
      var html = "";
      M.rounds.forEach(function (r, ri) {
        html += '<div class="card round"><h3>Round ' + (ri + 1) + "<small>" + (roundDone(r) ? "Done" : M.pts + " points per match") + "</small></h3>";
        r.matches.forEach(function (m, mi) {
          var cls = m.sa !== null && m.sb !== null ? (m.sa > m.sb ? " won-a" : m.sb > m.sa ? " won-b" : "") : "";
          html += '<div class="match' + cls + '"><span class="ct">Court ' + (mi + 1) + '</span>' +
            '<div class="pair a"><input type="number" min="0" max="' + M.pts + '" inputmode="numeric" aria-label="Points for ' + nm(m.a[0]) + " and " + nm(m.a[1]) + '" data-r="' + ri + '" data-m="' + mi + '" data-s="a" value="' + (m.sa === null ? "" : m.sa) + '"><span>' + nm(m.a[0]) + " &amp; " + nm(m.a[1]) + "</span></div>" +
            '<span class="vs">vs</span><div class="pair b"><span>' + nm(m.b[0]) + " &amp; " + nm(m.b[1]) + '</span><input type="number" min="0" max="' + M.pts + '" inputmode="numeric" aria-label="Points for ' + nm(m.b[0]) + " and " + nm(m.b[1]) + '" data-r="' + ri + '" data-m="' + mi + '" data-s="b" value="' + (m.sb === null ? "" : m.sb) + '"></div></div>';
        });
        if (r.rest.length) html += '<p class="rest">Resting: ' + r.rest.map(nm).join(", ") + "</p>";
        html += "</div>";
      });
      $("#mx-rounds-list").innerHTML = html;
      var nx = $("#mx-next");
      nx.textContent = M.fmt === "mexicano" ? "Make the next round" : "Add another round";
      nx.disabled = M.fmt === "mexicano" && !roundDone(M.rounds[M.rounds.length - 1]);
      nx.style.opacity = nx.disabled ? ".5" : "1";
      $("#mx-sum").textContent = (M.fmt === "mexicano" ? "Mexicano" : "Americano") + " · " + M.names.length + " players · " + M.courts + " court" + (M.courts === 1 ? "" : "s") + " · " + M.pts + " points";
      drawBoard();
    };
    var show = function (live) { mx.hidden = live; $("#mx-live").hidden = !live; $(".gen").classList.toggle("live", live); };
    $("#mx-rounds-list").addEventListener("input", function (ev) {
      var t = ev.target; if (!t.dataset || t.dataset.s === undefined) return;
      var m = M.rounds[+t.dataset.r].matches[+t.dataset.m], v = t.value === "" ? null : Math.max(0, Math.min(M.pts, Math.round(+t.value)));
      var other = t.dataset.s === "a" ? "b" : "a", oEl = t.parentNode.parentNode.querySelector('input[data-s="' + other + '"]');
      m["s" + t.dataset.s] = v; m["s" + other] = v === null ? null : M.pts - v; oEl.value = v === null ? "" : M.pts - v;
      var row = t.parentNode.parentNode; row.classList.remove("won-a", "won-b");
      if (v !== null) { if (m.sa > m.sb) row.classList.add("won-a"); else if (m.sb > m.sa) row.classList.add("won-b"); }
      save2(); drawBoard();
      var r = M.rounds[+t.dataset.r], sm = row.parentNode.querySelector("h3 small"); if (sm) sm.textContent = roundDone(r) ? "Done" : M.pts + " points per match";
      var nx = $("#mx-next"); nx.disabled = M.fmt === "mexicano" && !roundDone(M.rounds[M.rounds.length - 1]); nx.style.opacity = nx.disabled ? ".5" : "1";
    });
    $("#mx-start").addEventListener("click", function () {
      var names = parseNames(), courts = Math.round(+courtsEl.value) || 1, rounds = Math.round(+roundsEl.value) || 1;
      err.textContent = "";
      if (names.length < 4) { err.textContent = "Add at least 4 players."; return; }
      if (names.length > 24) { err.textContent = "This tool handles up to 24 players."; return; }
      courts = Math.max(1, Math.min(courts, Math.floor(names.length / 4), 6)); rounds = Math.max(1, Math.min(rounds, 30));
      M = { fmt: cfg.fmt, pts: cfg.pts, names: names, courts: courts, rounds: [] };
      var k = M.fmt === "mexicano" ? 1 : rounds;
      for (var i = 0; i < k; i++) makeRound();
      save2(); show(true); drawRounds();
      $("#mx-live").scrollIntoView({ behavior: "smooth", block: "start" });
    });
    $("#mx-next").addEventListener("click", function () { if (this.disabled) return; makeRound(); save2(); drawRounds(); var c = $$(".round"); if (c.length) c[c.length - 1].scrollIntoView({ behavior: "smooth", block: "center" }); });
    $("#mx-new").addEventListener("click", function () {
      if (!confirm("Start a new session? The current scores will be cleared.")) return;
      namesEl.value = M.names.join("\n"); cfg.fmt = M.fmt; cfg.pts = M.pts; M = null; store.set("pp-mx", null); show(false); syncSetup(true);
    });
    $("#mx-copy").addEventListener("click", function () {
      var P = standings(), txt = (M.fmt === "mexicano" ? "Mexicano" : "Americano") + " results\n" + P.map(function (p, k) { return (k + 1) + ". " + p.name + ": " + p.pts + " points (" + p.played + " played)"; }).join("\n");
      navigator.clipboard.writeText(txt).then(function () { toast("Results copied"); }, function () { toast("Copy blocked here"); });
    });
    if (M && M.rounds && M.rounds.length) { show(true); drawRounds(); namesEl.value = M.names.join("\n"); }
    else { M = null; syncSetup(false); }
  }

  /* ---------- court dimensions ---------- */
  var dims = $("#dims");
  if (dims) {
    var unit = "m";
    var fmt = function (m) {
      if (unit === "m") return m < 1 ? Math.round(m * 100) + " cm" : (+m.toFixed(2)) + " m";
      var inch = m / 0.0254;
      if (m < 0.95) return (Math.round(inch * 10) / 10) + " in";
      var ft = Math.floor(inch / 12), r = Math.round(inch - ft * 12);
      if (r === 12) { ft++; r = 0; }
      return ft + " ft" + (r ? " " + r + " in" : "");
    };
    var paint = function () { $$("[data-m]").forEach(function (el) { el.textContent = fmt(+el.dataset.m); }); };
    var INFO = {
      len: ["Length", [20], "The court is 20 m long from back wall to back wall, measured inside the walls. The net splits it into two halves of 10 m."],
      wid: ["Width", [10], "A doubles court is 10 m wide. Each team covers 10 m by 10 m, so each player looks after about 5 m of width."],
      svc: ["Net to service line", [6.95], "The service line is 6.95 m from the net on both sides. The server stands behind it, and the serve must land between the net and this line in the diagonal box."],
      back: ["Service line to back wall", [3.05], "Only 3.05 m sits behind the service line. That short space is why the ball reaches the back glass so often."],
      box: ["Service box width", [5], "The centre line splits each half into two service boxes, each 5 m wide and 6.95 m deep."],
      ext: ["Centre line extension", [0.2], "The centre service line runs from the net to the service line and sticks out 0.2 m past it, so players can see where to stand to serve."],
      glassl: ["Side glass length", [4, 2, 2], "Along each side, glass runs for 4 m from each back wall: 2 m at full height, then 2 m at a lower height. The middle of the side is metal mesh."],
      glass3: ["Glass height", [3], "The back glass is 3 m high, and so is the first 2 m of side glass next to it."],
      step2: ["Side step height", [2], "After the first 2 m, the side glass steps down to 2 m high for another 2 m. Some courts use a variant with taller side glass instead."],
      back4: ["Back wall total", [4, 3, 1], "The back wall is 4 m high in total: 3 m of glass with 1 m of metal mesh on top. A ball that hits the mesh above the glass is treated differently, so check the rules."],
      neth: ["Net height", [0.88, 0.92], "The net is 0.88 m high in the middle and 0.92 m at the posts. It sags a little, so the centre is the lowest place to hit over."],
      netl: ["Net length", [10], "The net crosses the full 10 m width of the court, between posts at each side."]
    };
    var info = $("#dim-info"), cur = null;
    var showInfo = function () {
      if (!cur) { info.innerHTML = '<p class="muted">Pick a measurement above. It lights up on the drawings.</p>'; return; }
      var d = INFO[cur];
      info.innerHTML = '<span class="pill i">' + d[1].map(function (m) { return '<span data-m="' + m + '">' + fmt(m) + "</span>"; }).join(" · ") + "</span><h3 style=\"margin-top:10px;font-size:1.4rem\">" + d[0] + "</h3><p>" + d[2] + "</p>";
    };
    var pick = function (k) {
      cur = cur === k ? null : k;
      $$("#dim-btns button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.k === cur)); });
      $$(".dim", dims).forEach(function (g) { g.classList.toggle("on", g.dataset.k === cur); });
      dims.classList.toggle("focus", !!cur); showInfo();
    };
    $$("#dim-btns button").forEach(function (b) { b.addEventListener("click", function () { pick(b.dataset.k); }); });
    $$(".dim", dims).forEach(function (g) { g.addEventListener("click", function () { pick(g.dataset.k); }); });
    choose($("#unit"), function (u) { unit = u; paint(); });
    showInfo(); paint();
  }
  /* ---------- court size + square checker (/court-dimensions) ---------- */
  var sqc = $("#sqc-tool");
  if (sqc) {
    var sqU = "m", sqF = 0.3048;
    var sqIn = function (id) { var v = parseFloat($("#sqc-" + id).value); return isFinite(v) && v > 0 ? (sqU === "ft" ? v * sqF : v) : null; };
    var sqFmt = function (m) {
      if (sqU === "m") return (Math.abs(m) < 1 ? Math.round(m * 100) + " cm" : m.toFixed(2) + " m");
      var inch = m / 0.0254; return Math.abs(inch) < 24 ? (Math.round(inch * 10) / 10) + " in" : (m / sqF).toFixed(2) + " ft";
    };
    var sqRun = function () {
      var L = sqIn("l"), W = sqIn("w"), d1 = sqIn("d1"), d2 = sqIn("d2"), out = $("#sqc-out"), h = "", ok = true;
      if (!L || !W) { out.innerHTML = '<p class="muted">Enter the length and width.</p>'; return; }
      if (W > L) { var t = L; L = W; W = t; }
      var chk = function (name, v, target) {
        var lo = target * 0.995, hi = target * 1.005, good = v >= lo && v <= hi; if (!good) ok = false;
        var diff = v - target;
        return "<li><strong>" + name + ": " + sqFmt(v) + "</strong> " + (good ? "is inside the FIP tolerance" : "is outside the FIP tolerance") + " (" + sqFmt(lo) + " to " + sqFmt(hi) + "; " + (Math.abs(diff) < 0.005 ? "spot on" : (diff > 0 ? "+" : "-") + sqFmt(Math.abs(diff)) + " from " + sqFmt(target)) + ").</li>";
      };
      h += "<ul>" + chk("Length", L, 20) + chk("Width", W, 10);
      var ideal = Math.sqrt(L * L + W * W);
      if (d1 && d2) {
        var gap = Math.abs(d1 - d2);
        var sq = gap <= 0.02;
        if (!sq) ok = false;
        h += "<li><strong>Diagonals differ by " + sqFmt(gap) + ".</strong> " + (sq ? "That is square enough (our rule of thumb: within 2 cm)." : "The corners are not square. Adjust the corner marks until both diagonals match.") + " For your length and width, each should be " + sqFmt(ideal) + ".</li>";
      } else {
        h += "<li>For your length and width, each diagonal should be <strong>" + sqFmt(ideal) + "</strong>. Measure both: if they match, the corners are square.</li>";
      }
      h += "</ul>";
      var area = L * W;
      h = '<h3 style="margin-top:0">' + (ok ? "Looks like a correct padel court" : "Not quite official size") + "</h3>" + h + '<p class="muted">Area ' + (sqU === "m" ? area.toFixed(1) + " m²" : Math.round(area / (sqF * sqF)) + " sq ft") + " (official: 200 m², about 2,153 sq ft). Not a full survey: wall heights, the net and the floor matter too.</p>";
      out.innerHTML = h;
    };
    $$("input", sqc).forEach(function (i) { i.addEventListener("input", sqRun); });
    choose($("#sqc-unit"), function (u) {
      if (u === sqU) return;
      $$("input", sqc).forEach(function (i) { var v = parseFloat(i.value); if (isFinite(v)) i.value = (u === "ft" ? v / sqF : v * sqF).toFixed(2); i.placeholder = u === "ft" ? "e.g. 73.36" : "e.g. 22.36"; });
      sqU = u; sqRun();
    });
    sqRun();
  }
  /* ---------- court lighting + clear height checker (/court-dimensions #lighting) ---------- */
  var clx = $("#clx-tool");
  if (clx) {
    var clL = "rec", clI = "out";
    var clStd = function () {
      var r = [];
      r.push({ n: "LTA / SAPCA (UK)", lux: clL === "nat" ? 500 : 300, u: clL === "nat" ? 0.7 : 0.5, h: clL === "nat" ? 8 : 6, hn: clL === "nat" ? "8 m over the net for elite events, 6 m over the rest" : "6 m" });
      r.push({ n: "FFT (France)", lux: 300, u: 0.7, soft: true, h: clL === "nat" ? 9 : 7, hn: clL === "nat" ? "9 m for a centre court" : "7 m", note: clL === "nat" ? "350 to 400 lux advised for a centre court" : "uniformity 0.7 is advised, not required" });
      var en = clI === "in" ? { rec: [300, 0.5], reg: [500, 0.7], nat: [750, 0.7] } : { rec: [200, 0.5], reg: [300, 0.7], nat: [500, 0.7] };
      r.push({ n: "EN 12193 (as reported)", lux: en[clL][0], u: en[clL][1], h: null, note: "check the current standard" });
      return r;
    };
    var clNum = function (id) { var v = parseFloat($("#clx-" + id).value); return isFinite(v) && v >= 0 ? v : null; };
    var clRun = function () {
      var avg = clNum("avg"), mn = clNum("min"), ht = clNum("h"), hrs = clNum("hrs"), pr = clNum("kwh");
      var u = avg && mn !== null && avg > 0 ? mn / avg : null;
      var rows = "", pass = 0, tested = 0;
      clStd().forEach(function (d) {
        var bits = [];
        if (avg !== null) { tested++; var okL = avg >= d.lux; var okU = u === null || u >= d.u; if (okL && (okU || d.soft)) pass++; bits.push((okL ? "Light level OK" : "Too dark by " + Math.round(d.lux - avg) + " lux") + (u !== null ? "; uniformity " + u.toFixed(2) + (okU ? " OK" : (d.soft ? " below the advised " + d.u : " too uneven")) : "")); }
        if (ht !== null && d.h) bits.push(ht >= d.h ? "height OK" : "height short by " + (d.h - ht).toFixed(1) + " m");
        rows += "<tr><td>" + d.n + "</td><td>" + d.lux + " lux, " + d.u + (d.note ? " <span class=\"muted\">(" + d.note + ")</span>" : "") + "</td><td>" + (d.hn || "-") + "</td><td>" + (bits.length ? bits.join("; ") : '<span class="muted">enter a reading</span>') + "</td></tr>";
      });
      var h = '<h3 style="margin-top:0">' + (avg === null ? "Your targets" : (pass === tested ? "Your lights meet all three" : pass ? "You meet " + pass + " of 3 standards" : "Below every standard for this level")) + "</h3>";
      h += '<div style="overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">Standard</th><th scope="col">Target (average, uniformity)</th><th scope="col">Clear height</th><th scope="col">Your court</th></tr></thead><tbody>' + rows + "</tbody></table></div>";
      if (ht !== null && ht < 6) h += "<p><strong>Under 6 m:</strong> below the FIP minimum, so lobs will hit the roof or lights and the court cannot host official play.</p>";
      if (hrs !== null && pr !== null) {
        var k1 = 1.2 * hrs * 52, k2 = 2.4 * hrs * 52;
        h += "<p><strong>Running cost, one court:</strong> about " + Math.round(k1).toLocaleString() + " to " + Math.round(k2).toLocaleString() + " kWh a year, so roughly " + Math.round(k1 * pr).toLocaleString() + " to " + Math.round(k2 * pr).toLocaleString() + " a year at your price (LED at 1.2 to 2.4 kW, SAPCA).</p>";
      }
      $("#clx-out").innerHTML = h + '<p class="muted">A guide, not a survey. Uniformity = darkest spot ÷ average.</p>';
    };
    $$("input", clx).forEach(function (i) { i.addEventListener("input", clRun); });
    choose($("#clx-lvl"), function (v) { clL = v; clRun(); });
    choose($("#clx-in"), function (v) { clI = v; clRun(); });
    clRun();
  }
  /* ---------- court distance tool + racket check (/court-dimensions) ---------- */
  var cdd = $("#cdd");
  if (cdd) {
    var cdA = $("#cdd-a"), cdB = $("#cdd-b"), cdNext = "a";
    var cdFt = function (m) { var i = Math.round(m / 0.0254); return Math.floor(i / 12) + " ft" + (i % 12 ? " " + (i % 12) + " in" : ""); };
    var cdRun = function () {
      var a = cdA.options[cdA.selectedIndex], b = cdB.options[cdB.selectedIndex];
      var ax = +a.dataset.x, ay = +a.dataset.y, bx = +b.dataset.x, by = +b.dataset.y, d = Math.sqrt((ax - bx) * (ax - bx) + (ay - by) * (ay - by));
      $("#cdd-line").setAttribute("d", "M" + (40 + ax * 40) + " " + (40 + ay * 40) + "L" + (40 + bx * 40) + " " + (40 + by * 40));
      $$("#cdd-dots g").forEach(function (g) { g.querySelector(".pt").setAttribute("fill", g.dataset.k === cdA.value || g.dataset.k === cdB.value ? "#e8f84a" : "#0b1a4a"); });
      $("#cdd-out").innerHTML = d < 0.01 ? '<p class="muted">Pick two different spots.</p>' :
        '<h3 style="margin-top:0">' + d.toFixed(2) + " m (" + cdFt(d) + ")</h3><p>" + a.textContent + " to " + b.textContent.charAt(0).toLowerCase() + b.textContent.slice(1) + ", in a straight line.</p><p class=\"muted\">About " + Math.round(d / 0.75) + " walking steps, if one step is 75 cm." + ((ax - 10) * (bx - 10) < 0 ? " This line crosses the net." : "") + "</p>";
    };
    [cdA, cdB].forEach(function (s) { s.addEventListener("change", cdRun); });
    $$("#cdd-dots g").forEach(function (g) { g.addEventListener("click", function () { (cdNext === "a" ? cdA : cdB).value = g.dataset.k; cdNext = cdNext === "a" ? "b" : "a"; cdRun(); }); });
    cdRun();
  }
  var cdr = $("#cdr-l");
  if (cdr) {
    var crGap = function (net, two) { var g = Math.round((two - net) * 10) / 10; return Math.abs(g) < 0.05 ? "level with the top of the rackets" : Math.abs(g).toFixed(1) + " cm " + (g > 0 ? "below" : "above") + " the top of the rackets"; };
    var crRun = function () {
      var r = parseFloat(cdr.value), out = $("#cdr-out");
      if (!(r >= 30 && r <= 45.5)) { out.innerHTML = '<p class="muted">Enter a length from 30 to 45.5 cm. The FIP limit is 45.5 cm.</p>'; return; }
      var n = Math.floor(305 / r), left = Math.round(305 - n * r);
      out.innerHTML = '<h3 style="margin-top:0">Two rackets end to end: ' + (2 * r).toFixed(1) + " cm</h3><ul><li><strong>Middle of the net (88 cm):</strong> the tape should be " + crGap(88, 2 * r) + ".</li><li><strong>At the posts (92 cm):</strong> the tape should be " + crGap(92, 2 * r) + ".</li><li><strong>Back wall to service line (3.05 m):</strong> " + n + " racket lengths" + (left ? " plus " + left + " cm" : "") + ".</li></ul>";
    };
    cdr.addEventListener("input", crRun); crRun();
  }
  /* ---------- printable court plan (/court-dimensions, 27 Dec 2026) ---------- */
  var cpl = $("#cpl-out");
  if (cpl) {
    var cpU = "m", cpW = "stepped", cpD = $("#cpl-diag"), cpN = $("#cpl-notes");
    var cpFt = function (m) { var i = Math.round(m / 0.0254), f = Math.floor(i / 12), r = i % 12; return f ? f + " ft" + (r ? " " + r + " in" : "") : r + " in"; };
    var cpL = function (m) {
      var mt = m < 1 ? Math.round(m * 100) + " cm" : (Math.round(m * 100) / 100) + " m";
      return cpU === "m" ? mt : cpU === "ft" ? cpFt(m) : mt + " (" + cpFt(m) + ")";
    };
    var cpT = function (x, y, s, o) { o = o || {}; return '<text x="' + x + '" y="' + y + '" font-size="' + (o.fs || 3.2) + '"' + (o.rot ? ' transform="rotate(' + o.rot + " " + x + " " + y + ')"' : "") + ' text-anchor="' + (o.a || "middle") + '"' + (o.b ? ' font-weight="700"' : "") + ' fill="' + (o.c || "#0b1a46") + '">' + s + "</text>"; };
    // dimension line between two points with end ticks and a label
    var cpDim = function (x1, y1, x2, y2, m, lx, ly, rot) {
      var v = x1 === x2, t = 1.6;
      var tk = v ? "M" + (x1 - t) + " " + y1 + "h" + 2 * t + "M" + (x2 - t) + " " + y2 + "h" + 2 * t : "M" + x1 + " " + (y1 - t) + "v" + 2 * t + "M" + x2 + " " + (y2 - t) + "v" + 2 * t;
      return '<path d="M' + x1 + " " + y1 + "L" + x2 + " " + y2 + tk + '" stroke="#1e46c8" stroke-width=".35" fill="none"/>' + cpT(lx, ly, cpL(m), { rot: rot, c: "#1e46c8" });
    };
    var cpSvg = function () {
      var X = 40, Y = 30, S = 10, s = []; // top view: 1 m = 10 units = 1 cm on paper at 1:100
      s.push('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 277 190" width="277mm" height="190mm" font-family="Arial, Helvetica, sans-serif" role="img" aria-label="Padel court plan with measurements">');
      s.push('<rect width="277" height="190" fill="#fff"/>');
      s.push(cpT(X, 9, "Padel court plan (FIP Rules of Padel 2026)", { a: "start", fs: 4.4, b: 1 }));
      s.push(cpT(X, 14.5, "Top view at 1:100 and side view at 1:200 when printed on A4 landscape at 100%. Inside measurements.", { a: "start", fs: 2.8, c: "#4d5d80" }));
      // court
      s.push('<rect x="' + X + '" y="' + Y + '" width="200" height="100" fill="#e8efff"/>');
      // walls: back walls glass, side glass 4 m at each end, mesh in the middle
      s.push('<g stroke-linecap="butt"><path d="M' + X + " " + (Y - 1) + "v102M" + (X + 200) + " " + (Y - 1) + 'v102" stroke="#6fa8dc" stroke-width="2"/>');
      s.push('<path d="M' + X + " " + (Y - 1) + "h40M" + (X + 160) + " " + (Y - 1) + "h40M" + X + " " + (Y + 101) + "h40M" + (X + 160) + " " + (Y + 101) + 'h40" stroke="#6fa8dc" stroke-width="2"/>');
      s.push('<path d="M' + (X + 40) + " " + (Y - 1) + "h120M" + (X + 40) + " " + (Y + 101) + 'h120" stroke="#7a8ba8" stroke-width="1.4" stroke-dasharray="1.2 1"/></g>');
      // lines (drawn 0.5 units = 5 cm at 1:100)
      s.push('<g stroke="#0b1a46" stroke-width=".5" fill="none"><path d="M' + (X + 30.5) + " " + Y + "v100M" + (X + 169.5) + " " + Y + "v100M" + (X + 28.5) + " " + (Y + 50) + 'h143"/></g>');
      s.push('<path d="M' + (X + 100) + " " + (Y - 3) + 'v106" stroke="#0b1a46" stroke-width="1"/><circle cx="' + (X + 100) + '" cy="' + (Y - 3) + '" r="1" fill="#0b1a46"/><circle cx="' + (X + 100) + '" cy="' + (Y + 103) + '" r="1" fill="#0b1a46"/>');
      if (cpD.checked) s.push('<path d="M' + X + " " + Y + "L" + (X + 200) + " " + (Y + 100) + '" stroke="#c0392b" stroke-width=".35" stroke-dasharray="2 1.5"/>' + cpT(X + 62, Y + 27, "Diagonal " + cpL(Math.sqrt(500)), { rot: 26.57, c: "#c0392b" }));
      s.push(cpT(X + 102, Y + 5, "net", { a: "start", fs: 2.8, c: "#4d5d80" }) + cpT(X + 15, Y + 52, "back area", { fs: 2.6, c: "#4d5d80" }) + cpT(X + 65, Y + 80, "service box", { fs: 2.6, c: "#4d5d80" }));
      // dimensions
      s.push(cpDim(X, Y + 114, X + 200, Y + 114, 20, X + 100, Y + 119.5));
      s.push(cpDim(X - 9, Y, X - 9, Y + 100, 10, X - 11, Y + 50, -90));
      s.push(cpDim(X, Y - 7, X + 30.5, Y - 7, 3.05, X + 15, Y - 9) + cpDim(X + 30.5, Y - 7, X + 100, Y - 7, 6.95, X + 65, Y - 9) + cpDim(X + 100, Y - 7, X + 169.5, Y - 7, 6.95, X + 135, Y - 9) + cpDim(X + 169.5, Y - 7, X + 200, Y - 7, 3.05, X + 185, Y - 9));
      s.push(cpDim(X + 209, Y, X + 209, Y + 50, 5, X + 214, Y + 25, -90) + cpDim(X + 209, Y + 50, X + 209, Y + 100, 5, X + 214, Y + 75, -90));
      s.push(cpDim(X, Y + 108, X + 40, Y + 108, 4, X + 20, Y + 106.5) + cpT(X + 60, Y + 106.5, "side glass", { fs: 2.6, c: "#4d5d80" }));
      // side view at 1:200: 1 m = 5 units
      var SX = 40, SY = 180, k = 5, g = [];
      g.push(cpT(SX, 155, "Side wall from the outside (" + (cpW === "stepped" ? "stepped court" : "crystal court") + ")", { a: "start", fs: 3, b: 1 }));
      var glass = cpW === "stepped" ? "M" + SX + " " + SY + "v-15h10v-5h10v20zM" + (SX + 100) + " " + SY + "v-15h-10v-5h-10v20z" : "M" + SX + " " + SY + "v-15h20v15zM" + (SX + 100) + " " + SY + "v-15h-20v15z";
      g.push('<path d="' + glass + '" fill="#cfe3f5" stroke="#6fa8dc" stroke-width=".5"/>');
      // mesh: 4 m high over the outer 2 m at each end, 3 m elsewhere
      var mm = "M" + SX + " " + (SY - 15) + "v-5h10v5zM" + (SX + 90) + " " + (SY - 15) + "v-5h10v5z";
      mm += cpW === "stepped" ? "M" + (SX + 10) + " " + (SY - 10) + "v-5h10v5zM" + (SX + 80) + " " + (SY - 10) + "v-5h10v5zM" + (SX + 20) + " " + SY + "v-15h60v15z" : "M" + (SX + 20) + " " + SY + "v-15h60v15z";
      g.push('<path d="' + mm + '" fill="#f1f3f7" stroke="#7a8ba8" stroke-width=".4" stroke-dasharray=".8 .6"/>');
      g.push('<path d="M' + (SX - 4) + " " + SY + "h108" + '" stroke="#0b1a46" stroke-width=".4"/><path d="M' + (SX + 50) + " " + SY + "v-4.4" + '" stroke="#0b1a46" stroke-width=".8"/>');
      // heights as level marks to the right of the sketch
      (cpW === "stepped" ? [4, 3, 2] : [4, 3]).forEach(function (hm) { var yy = SY - hm * k; g.push('<path d="M' + (SX + 100) + " " + yy + "h6" + '" stroke="#1e46c8" stroke-width=".3"/>' + cpT(SX + 107, yy + 1, cpL(hm) + (hm === 4 ? " back wall" : hm === 3 ? " glass" : " step"), { a: "start", fs: 2.4, c: "#1e46c8" })); });
      s.push(g.join(""));
      // notes block
      if (cpN.checked) {
        var nx = 176, ny = 158, rows = [["Net height, middle", cpL(0.88)], ["Net height, posts", cpL(0.92)], ["Net posts, max height", cpL(1.05)], ["Line width", cpL(0.05)], ["Centre line past service line", "at least " + cpL(0.2)], ["Size tolerance", "± 0.5%"], ["Clear height indoors", "at least " + cpL(6)], ["Area", cpU === "ft" ? "about 2,153 sq ft" : cpU === "m" ? "200 m²" : "200 m² (2,153 sq ft)"]];
        rows.forEach(function (r, i) { s.push(cpT(nx, ny + i * 3.8, r[0], { a: "start", fs: 2.5, c: "#4d5d80" }) + cpT(nx + 96, ny + i * 3.8, r[1], { a: "end", fs: 2.5, b: 1 })); });
      }
      s.push(cpT(40, 188.5, "padelglassbox.com/court-dimensions", { a: "start", fs: 2.4, c: "#7a8ba8" }));
      s.push("</svg>");
      return s.join("");
    };
    var cpRun = function () { $("#cpl-out").innerHTML = cpSvg(); };
    choose($("#cpl-unit"), function (u) { cpU = u; cpRun(); });
    choose($("#cpl-wall"), function (w) { cpW = w; cpRun(); });
    [cpD, cpN].forEach(function (c) { c.addEventListener("change", cpRun); });
    var cpGet = function (blob, name) { var a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500); };
    $("#cpl-svg").addEventListener("click", function () { cpGet(new Blob([cpSvg()], { type: "image/svg+xml" }), "padel-court-plan.svg"); toast("Plan downloaded"); });
    $("#cpl-png").addEventListener("click", function () {
      var img = new Image(), url = URL.createObjectURL(new Blob([cpSvg()], { type: "image/svg+xml" }));
      img.onload = function () { var c = document.createElement("canvas"); c.width = 2770; c.height = 1900; c.getContext("2d").drawImage(img, 0, 0, 2770, 1900); URL.revokeObjectURL(url); c.toBlob(function (b) { if (b) { cpGet(b, "padel-court-plan.png"); toast("Plan downloaded"); } }); };
      img.src = url;
    });
    $("#cpl-print").addEventListener("click", function () {
      var w = window.open("", "_blank");
      if (!w) { toast("Allow pop-ups to print the plan"); return; }
      w.document.write('<!doctype html><html><head><title>Padel court plan</title><style>@page{size:A4 landscape;margin:10mm}html,body{margin:0}svg{display:block}</style></head><body>' + cpSvg() + "<script>window.onload=function(){window.print()}<\/script></body></html>");
      w.document.close();
    });
    cpRun();
  }
  /* ---------- level calculator ---------- */
  var lq = $("#lvquiz");
  if (lq) {
    var LA = store.get("pp-level", {}) || {};
    var lres = $("#lv-result");
    var groups = $$("[data-lv]", lq);
    var CAP = { social: 3.5, club: 4.5, tour: 5.5, nat: 6, pro: 7 };
    var AREA = {
      rally: ["Consistency", "Rally with a friend at slow pace and count shots. Aim for 20 without a miss before you add speed."],
      serve: ["Serve and return", "Practise the serve to the glass corner and the return low to the feet of the net player. Ten minutes before each game is enough."],
      glass: ["Playing off the glass", "Let the ball pass you, turn sideways and wait for it to come off the back glass. Start with easy feeds and short swings."],
      net: ["Volleys", "Keep the racket up in front of you and block the ball deep. Short, firm volleys beat big swings."],
      over: ["Overheads", "Learn the bandeja: a controlled, sliced overhead that keeps you at the net. Our shot library shows the path."],
      tact: ["Tactics", "Move up and back with your partner, and use the lob to take the net. Play the middle when in doubt."]
    };
    var BAND = function (l) {
      if (l < 3) return ["Beginner", "You are learning the basics: the serve, the score and how the walls work. Short rallies are normal. Play often and you will move up quickly."];
      if (l < 4) return ["Improver", "You can rally and use the glass on easy balls. Now it's about fewer mistakes and moving well with your partner."];
      if (l < 5) return ["Intermediate", "A solid club player. You control the court and know the main shots. Small gains now come from tactics and choosing the right shot."];
      if (l < 6) return ["Advanced", "A tournament player who builds points with a plan. Match play and coaching make the biggest difference from here."];
      return ["Elite", "Semi-professional or professional level. Your ranking says more than any quiz."];
    };
    var lrender = function () {
      groups.forEach(function (g) { $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", String(LA[g.dataset.lv] === b.dataset.v)); }); });
      var keys = groups.map(function (g) { return g.dataset.lv; });
      var done = keys.filter(function (k) { return LA[k] !== undefined; }).length;
      if (done < keys.length) {
        lres.innerHTML = '<span class="pill b">' + done + " of " + keys.length + ' answered</span><h2 style="margin-top:10px">Your level</h2><div class="meter" style="margin:6px 0 14px"><i style="width:' + Math.round(done / keys.length * 100) + '%"></i></div><p>Pick the answer that sounds most like you on a normal day, not your best day. Your result appears when all seven are answered.</p>';
        return;
      }
      var skill = keys.filter(function (k) { return k !== "comp"; });
      var sum = 0, low = skill[0], high = skill[0];
      skill.forEach(function (k) { var x = +LA[k]; sum += x; if (x < +LA[low]) low = k; if (x > +LA[high]) high = k; });
      var lv = Math.round(sum / skill.length * 2) / 2;
      lv = Math.max(1, Math.min(lv, CAP[LA.comp]));
      if (LA.comp === "nat") lv = Math.max(lv, 5.5);
      if (LA.comp === "pro") lv = Math.max(lv, 6.5);
      var bd = BAND(lv), lvTxt = lv.toFixed(1);
      var tip = lv >= 6 ? ["Keep competing", "At this level, rated tournament results are your best guide."] : AREA[low];
      lres.innerHTML = '<span class="pill b">Your estimated level</span><div class="lv-num">' + lvTxt + '<small> / 7</small></div><h2>' + bd[0] + '</h2>' +
        '<div class="lv-scale" aria-hidden="true"><i style="left:' + ((lv - 1) / 6 * 100) + '%"></i><span>1</span><span>4</span><span>7</span></div>' +
        "<p>" + bd[1] + "</p>" +
        '<dl class="spec"><dt>Strongest area</dt><dd>' + AREA[high][0] + "</dd><dt>Work on next</dt><dd>" + tip[0] + "</dd></dl>" +
        "<p>" + tip[1] + "</p>" +
        "<p style=\"font-size:.92rem\">Look for games with players around " + Math.max(1, lv - 0.5).toFixed(1) + " to " + Math.min(7, lv + 0.5).toFixed(1) + ". This is an estimate, not an official rating.</p>" +
        '<div class="btns"><button class="btn lime sm" type="button" id="lv-copy">Copy my level</button></div>';
      $("#lv-copy").addEventListener("click", function () {
        var txt = "My estimated padel level: " + lvTxt + " out of 7 (" + bd[0] + "). Working on: " + tip[0].toLowerCase() + ".";
        navigator.clipboard.writeText(txt).then(function () { toast("Level copied"); }, function () { toast("Copy blocked here"); });
      });
    };
    groups.forEach(function (g) { $$("button", g).forEach(function (b) { b.addEventListener("click", function () { LA[g.dataset.lv] = b.dataset.v; store.set("pp-level", LA); lrender(); }); }); });
    $("#lv-reset").addEventListener("click", function () { LA = {}; store.set("pp-level", LA); lrender(); toast("Answers cleared"); });
    lrender();
  }
  /* ---------- match level checker (28 Dec 2026) ---------- */
  var lvm = $("#lvm");
  if (lvm) {
    var mIds = ["a", "b", "c", "d"], mNames = ["You", "your partner", "opponent 1", "opponent 2"];
    var mIn = mIds.map(function (k) { return $("#lvm-" + k); });
    var mOut = $("#lvm-out");
    var mSaved = store.get("pp-lvm", null);
    if (mSaved && mSaved.length === 4) mIn.forEach(function (el, i) { el.value = mSaved[i]; });
    var mVerdict = function (g) {
      if (g <= 0.25) return ["Even match", "Either pair can win. Good for a rated or competitive game."];
      if (g <= 0.5) return ["Close match", "The higher pair is a small favourite. Still a fair game."];
      if (g <= 1) return ["A stretch", "The lower pair needs a good day. Fine for a friendly game or to learn from stronger players."];
      return ["Likely one-sided", "The gap is big. For a friendly game, swap partners so the teams are closer."];
    };
    var mRender = function () {
      var v = mIn.map(function (el) { var x = parseFloat(el.value); return isNaN(x) ? null : Math.max(0, Math.min(7, x)); });
      if (v.some(function (x) { return x === null; })) { mOut.innerHTML = '<span class="pill b">Match check</span><h2 style="margin-top:10px">Enter all four levels</h2><p>Use numbers from 0 to 7.</p>'; return; }
      store.set("pp-lvm", v);
      var t1 = (v[0] + v[1]) / 2, t2 = (v[2] + v[3]) / 2, gap = Math.abs(t1 - t2);
      gap = Math.round(gap * 100) / 100;
      var spread = Math.max.apply(null, v) - Math.min.apply(null, v);
      var vd = mVerdict(gap);
      var fav = gap < 0.05 ? "Neither pair is favourite." : (t1 > t2 ? "Your pair is the favourite." : "The other pair is the favourite.");
      var pairs = [[[0, 1], [2, 3]], [[0, 2], [1, 3]], [[0, 3], [1, 2]]];
      var best = pairs.map(function (p) { var g = Math.abs((v[p[0][0]] + v[p[0][1]]) / 2 - (v[p[1][0]] + v[p[1][1]]) / 2); return { p: p, g: Math.round(g * 100) / 100 }; }).sort(function (x, y) { return x.g - y.g; })[0];
      var bestTxt = best.p[0][1] === 1 ? "Your current pairs are already the most even split." : "Most even split: " + mNames[best.p[0][0]] + " with " + mNames[best.p[0][1]] + " against " + mNames[best.p[1][0]] + " and " + mNames[best.p[1][1]] + " (gap " + best.g.toFixed(2) + ").";
      var html = '<span class="pill b">Match check</span><h2 style="margin-top:10px">' + vd[0] + '</h2>' +
        '<dl class="spec"><dt>Your pair\'s average</dt><dd>' + t1.toFixed(2) + '</dd><dt>Their average</dt><dd>' + t2.toFixed(2) + '</dd><dt>Gap</dt><dd>' + gap.toFixed(2) + '</dd><dt>Spread of all four</dt><dd>' + spread.toFixed(1) + '</dd></dl>' +
        '<p>' + vd[1] + ' ' + fav + '</p>';
      if (spread > 1.5) html += '<p>The four levels are spread out (' + spread.toFixed(1) + '), so the stronger pair may aim most balls at the lowest-rated player.</p>';
      if (gap > 0.25) html += '<p>' + bestTxt + '</p>';
      if (gap > 0.25 && t1 < t2) html += '<p style="font-size:.92rem">On Playtomic, beating a higher-rated pair in a competitive match moves your level up more than a normal win.</p>';
      html += '<p class="wr-src">Our own guide, not a Playtomic, LTA or MATCHi rule.</p>';
      mOut.innerHTML = html;
    };
    mIn.forEach(function (el) { el.addEventListener("input", mRender); });
    mRender();
  }

  /* ---------- deuce simulator ---------- */
  var dz = $("#deuce");
  if (dz) {
    var seq = [];
    var TN = ["A", "B"];
    var sim = function (f) {
      var a = 0, b = 0, deuces = 1, i, w;
      for (i = 0; i < seq.length; i++) {
        w = seq[i];
        if (f === "golden" || (f === "star" && deuces >= 3)) return { win: w, n: i + 1 };
        if (a === b) { if (w === 0) a++; else b++; }
        else if ((a > b) === (w === 0)) return { win: w, n: i + 1 };
        else { a = b = 0; deuces++; }
      }
      return { a: a, b: b, deuces: deuces };
    };
    var drender = function () {
      var all = true;
      $$(".dz", dz).forEach(function (c) {
        var f = c.dataset.f, r = sim(f), s = $(".dz-s", c), m = $(".dz-m", c);
        c.classList.toggle("over", r.win !== undefined);
        if (r.win !== undefined) { s.textContent = "Game " + TN[r.win]; m.textContent = "Decided after " + r.n + (r.n === 1 ? " point" : " points") + " from 40-40"; return; }
        all = false;
        if (r.a !== r.b) { s.textContent = "Ad " + TN[r.a > r.b ? 0 : 1]; m.textContent = f === "star" ? "Advantage " + Math.min(r.deuces, 2) + " of 2" : "Advantage"; }
        else {
          s.textContent = "40-40";
          if (f === "golden") m.textContent = "Next point wins";
          else if (f === "star") m.textContent = r.deuces >= 3 ? "Star Point: next point wins" : r.deuces === 2 ? "Second deuce" : "First deuce";
          else m.textContent = r.deuces > 1 ? "Deuce number " + r.deuces : "Deuce";
        }
      });
      $("#dz-log").textContent = seq.length ? "Points after 40-40: " + seq.map(function (w) { return TN[w]; }).join(" ") : "No points played yet.";
      $$(".dz-btns button", dz).forEach(function (b) { b.disabled = all; });
      return all;
    };
    $$(".dz-btns button", dz).forEach(function (b) { b.addEventListener("click", function () { seq.push(+b.dataset.w); drender(); }); });
    $("#dz-reset").addEventListener("click", function () { seq = []; drender(); });
    $("#dz-rand").addEventListener("click", function () { seq = []; var guard = 0; while (!drender() && guard++ < 40) seq.push(Math.random() < 0.5 ? 0 : 1); drender(); });
    drender();
  }

  /* ---------- positioning court ---------- */
  var pc = $("#pos-court");
  if (pc) {
    var NS = "http://www.w3.org/2000/svg";
    var px = function (x) { return 20 + x * 30; }, py = function (y) { return 20 + y * 30; };
    var el = function (tag, a) { var n = document.createElementNS(NS, tag); for (var k in a) n.setAttribute(k, a[k]); return n; };
    // Positions in metres: x 0-10 (left to right), y 0-20 (opponents' glass to yours). Net at y 10.
    // p: [you, partner, opponent left, opponent right]; ball: [x, y]; ar: arrows [x1,y1,x2,y2]
    var SC = {
      serve: { t: "Your team serves", p: [[3, 12.4], [7, 18.1], [2.6, 1.2], [7.2, 4.2]], ball: [3, 2.2], ar: [[7, 18.1, 7.2, 13.2]],
        d: "Your partner serves from the right, behind the service line, aimed diagonally at the opponent on the left. You wait at the net on the other half.",
        tips: ["The server bounces the ball, serves, then moves forward to join the partner at the net.", "The partner at the net stands about 2 metres from it, ready to volley the return.", "Aim the serve deep, so the ball comes off the back glass and the return is harder."], warn: "" },
      receive: { t: "You receive", p: [[2.8, 19], [7.2, 16.2], [7.2, 1.9], [2.6, 7.6]], ball: [2.8, 18.2], ar: [],
        d: "The server on the far side serves diagonally to you, and their partner waits at the net. You stand about 1 metre in front of your back glass. Your partner waits further forward on the other half.",
        tips: ["Stand about 1 metre off the glass so a deep serve can come off the glass and you still have room.", "Let the serve bounce. You may not volley it.", "A good return is a low ball at the feet of the player coming to the net, or a lob over the net player."], warn: "" },
      net: { t: "Both at the net", p: [[2.8, 12.2], [7.2, 12.6], [2.8, 1.2], [7.2, 1.1]], ball: [2.6, 1.6], ar: [], side: true,
        d: "You and your partner both stand about 2 to 2.5 metres from the net. This is the strongest place to be: most points are won from here.",
        tips: ["The player on the ball's side stays a little closer and covers the line.", "The other player is half a step back and closer to the middle, watching for the lob.", "Keep your racket up and in front of you, ready for a volley."], warn: "" },
      back: { t: "Both at the back", p: [[2.8, 18.9], [7.2, 18.6], [2.9, 7.7], [7.1, 7.9]], ball: [3.3, 8.2], ar: [], side: true,
        d: "The opponents hold the net, so you both defend about 1 metre in front of your back glass, side by side.",
        tips: ["Give the ball room to come off the glass rather than rushing it.", "The player on the ball's side covers the line, the other covers the middle.", "Look for a good lob or a low chiquita, then move up together."], warn: "" },
      lob: { t: "Lobbed at the net", p: [[2.8, 12.3], [7.2, 12.5], [2.8, 1.2], [7.2, 1.3]], ball: [3.3, 17.6], ar: [[2.8, 12.3, 3.1, 17.4], [7.2, 12.5, 6.8, 17.6]],
        d: "A lob has gone over you. Both of you turn and go back together, so you can defend side by side.",
        tips: ["Turn side-on and run back, don't back-pedal facing the net.", "Let the ball come off the glass if you can't reach it before it bounces.", "Play a safe ball, then move back up to the net as a pair."], warn: "" },
      split: { t: "One up, one back", p: [[2.8, 12.3], [7.2, 18.9], [2.8, 1.2], [7.2, 7.7]], ball: [7, 8.1], ar: [], gap: true,
        d: "One player at the net and one at the back leaves a big diagonal gap between you. Good opponents hit the ball straight through it or at the net player's feet.",
        tips: ["If your partner goes up, go up with them.", "If one of you is pushed back, both go back.", "Think of an invisible rope of about 3 metres joining you."], warn: "Avoid this formation." }
    };
    var cur = "serve", side = "L", gZ = $("#pos-zones"), gA = $("#pos-arrows"), gP = $("#pos-players"), panel = $("#pos-panel"), sideBar = $("#pos-side-bar");
    var COL = ["#e8f84a", "#ffffff", "#ff8a5c", "#ff8a5c"], LAB = ["You", "Partner", "", ""], nodes = [];
    for (var i = 0; i < 4; i++) {
      var g = el("g", { "class": "pl" });
      g.appendChild(el("circle", { r: 13, fill: COL[i], stroke: "#0b1530", "stroke-width": 2.5 }));
      if (LAB[i]) { var tx = el("text", { y: 30, "text-anchor": "middle", fill: "#fff", "font-family": "sans-serif", "font-size": 12, "font-weight": 700 }); tx.textContent = LAB[i]; g.appendChild(tx); }
      gP.appendChild(g); nodes.push(g);
    }
    var ballN = el("circle", { r: 6, fill: "#e8f84a", stroke: "#fff", "stroke-width": 2, "class": "pl" }); gP.appendChild(ballN);
    var prender = function () {
      var s = SC[cur], pts = s.p.map(function (q) { return q.slice(); }), b = s.ball.slice();
      if (s.side && side === "R") {
        // mirror the scene left-right so the ball is on your partner's side
        pts = [[10 - pts[1][0], pts[1][1]], [10 - pts[0][0], pts[0][1]], [10 - pts[3][0], pts[3][1]], [10 - pts[2][0], pts[2][1]]];
        b[0] = 10 - b[0];
      }
      pts.forEach(function (q, i) { nodes[i].setAttribute("transform", "translate(" + px(q[0]) + " " + py(q[1]) + ")"); });
      ballN.setAttribute("transform", "translate(" + px(b[0]) + " " + py(b[1]) + ")");
      gA.textContent = ""; gZ.textContent = "";
      (s.ar || []).forEach(function (a) { gA.appendChild(el("line", { x1: px(a[0]), y1: py(a[1]), x2: px(a[2]), y2: py(a[3]), stroke: "#e8f84a", "stroke-width": 3, "stroke-dasharray": "6 6", "marker-end": "url(#pos-ar)" })); });
      if (s.gap) [[4.6, 11.6, 5.1, 5.4], [0.3, 15.2, 4.4, 4.5]].forEach(function (r) { gZ.appendChild(el("rect", { x: px(r[0]), y: py(r[1]), width: r[2] * 30, height: r[3] * 30, rx: 10, fill: "rgba(255,138,92,0.28)", stroke: "#ff8a5c", "stroke-width": 2, "stroke-dasharray": "5 5" })); });
      else if (cur !== "serve" && cur !== "receive") {
        var near = pts[0][1] > 15;
        gZ.appendChild(el("rect", { x: px(0.3), y: py(near ? 17.6 : 11.3), width: 9.4 * 30, height: (near ? 2.1 : 2.2) * 30, rx: 10, fill: "rgba(232,248,74,0.12)", stroke: "rgba(232,248,74,0.5)", "stroke-dasharray": "4 6" }));
      }
      sideBar.hidden = !s.side;
      panel.innerHTML = "<h3>" + s.t + "</h3><p>" + s.d + "</p><ul class=\"pos-tips\">" + s.tips.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>" + (s.warn ? "<p class=\"pos-warn\">" + s.warn + "</p>" : "");
      $$("#pos-pick .opt").forEach(function (o) { o.setAttribute("aria-pressed", o.dataset.s === cur ? "true" : "false"); });
      $$("#pos-side button").forEach(function (o) { o.setAttribute("aria-pressed", o.dataset.v === side ? "true" : "false"); });
    };
    $$("#pos-pick .opt").forEach(function (o) { o.addEventListener("click", function () { cur = o.dataset.s; prender(); }); });
    $$("#pos-side button").forEach(function (o) { o.addEventListener("click", function () { side = o.dataset.v; prender(); }); });
    prender();
  }

  /* ---------- serve checker ---------- */
  var svc = $("#svc");
  if (svc) {
    var A = {}, out = $("#sv-out"), aft = $("#sv-after");
    var ORDER = ["try", "bounce", "feet", "ground", "waist", "own", "land", "after"];
    var verdict = function () {
      var second = A["try"] === "2", F = function (why) { return { c: "fault", h: second ? "Double fault" : "Fault", p: why + (second ? " That was the second serve, so the receiving pair wins the point." : " The server has one more try: the second serve.") }; };
      if (A.land === "miss") return F("Swinging and missing counts as a serve.");
      if (A.bounce === "n") return F("The ball must bounce behind the service line, in the server's own half, before it is hit.");
      if (A.feet === "n") return F("The server's feet may not touch the service line or the centre line extension.");
      if (A.ground === "n") return F("At least one foot must be on the ground when the ball is hit. No jump serves.");
      if (A.waist === "n") return F("Contact must be at or below waist height.");
      if (A.own === "y") return F("The serve may not touch the server, their partner or anything on their side before crossing the net.");
      if (!A.land) return null;
      if (A.land === "out") return F("The ball must land in the service box diagonally opposite. Lines count as in.");
      if (A.land === "netout") return F("A net touch is only a let if the ball still lands in the correct box.");
      if (A.land === "body") return { c: "good", h: "Point to the server", p: "The serve hit the receiver before it bounced, so the serving pair wins the point." };
      if (!A.after) return null;
      if (A.after === "fence") return F("After bouncing in the box, the serve hit the metal fence before a second bounce.");
      if (A.land === "netin") return { c: "let", h: "Let: replay the serve", p: "The ball touched the net and landed in the right box without touching the fence. Replay " + (second ? "the second serve only." : "the first serve.") };
      return { c: "good", h: "Good serve", p: A.after === "glass" ? "It bounced in the box and then hit the glass, which is fine. Play on: the receiver can play it off the glass." : "A legal serve. Play on." };
    };
    var srender = function () {
      var needAfter = A.land === "in" || A.land === "netin";
      aft.classList.toggle("off", !needAfter);
      $$(".sv-q", svc).forEach(function (q) { $$(".opt", q).forEach(function (o) { o.setAttribute("aria-pressed", A[q.dataset.q] === o.dataset.v ? "true" : "false"); }); });
      var r = verdict();
      out.className = "result" + (r ? " " + r.c : "");
      out.innerHTML = r ? "<h2>" + r.h + "</h2><p>" + r.p + "</p>" : "<h2>Make the call</h2><p>" + (A.land && needAfter && !A.after ? "One more: what did the ball hit after bouncing in the box?" : "Answer the questions and the verdict appears here.") + "</p>";
    };
    $$(".sv-q", svc).forEach(function (q) { $$(".opt", q).forEach(function (o) { o.addEventListener("click", function () { A[q.dataset.q] = o.dataset.v; if (q.dataset.q === "land" && o.dataset.v !== "in" && o.dataset.v !== "netin") delete A.after; srender(); }); }); });
    $("#sv-reset").addEventListener("click", function () { A = {}; srender(); });
    srender();
  }

  /* ---------- warm-up timer ---------- */
  var wu = $("#wu");
  if (wu && window.WU) {
    var W = { len: store.get("pp-wu-len", "q"), snd: store.get("pp-wu-snd", "on"), i: 0, left: 0, run: false }, tick = null, ac = null, lock = null;
    var steps = function () { return window.WU[W.len] || window.WU.q; };
    var fmt = function (s) { s = Math.max(0, Math.ceil(s)); return Math.floor(s / 60) + ":" + ("0" + (s % 60)).slice(-2); };
    var beep = function (f, d) {
      if (W.snd !== "on") return;
      try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); var o = ac.createOscillator(), g = ac.createGain(); o.frequency.value = f; o.connect(g); g.connect(ac.destination); g.gain.setValueAtTime(0.18, ac.currentTime); g.gain.exponentialRampToValueAtTime(0.001, ac.currentTime + d); o.start(); o.stop(ac.currentTime + d); } catch (e) {}
    };
    var wake = function (on) {
      try { if (on && navigator.wakeLock && !lock) navigator.wakeLock.request("screen").then(function (l) { lock = l; l.addEventListener("release", function () { lock = null; }); }, function () {}); else if (!on && lock) { lock.release(); lock = null; } } catch (e) {}
    };
    var list = $("#wu-list");
    var buildList = function () {
      list.innerHTML = steps().map(function (s, n) { return '<li data-n="' + n + '"><b>' + (n + 1) + ". " + s.n + '</b><span class="pill">' + s.ph + '</span><span class="wu-t">' + fmt(s.t) + "</span><p>" + s.d + "</p></li>"; }).join("");
      $$("li", list).forEach(function (li) { li.addEventListener("click", function () { go(+li.dataset.n); }); });
    };
    var total = function () { return steps().reduce(function (a, s) { return a + s.t; }, 0); };
    var wrender = function () {
      var S = steps(), s = S[W.i], done = 0;
      for (var k = 0; k < W.i; k++) done += S[k].t;
      done += s.t - W.left;
      $("#wu-clock").textContent = fmt(W.left);
      $("#wu-of").textContent = "Step " + (W.i + 1) + " of " + S.length;
      $("#wu-ph").textContent = s.ph; $("#wu-name").textContent = s.n; $("#wu-how").textContent = s.d;
      $("#wu-next").textContent = W.i + 1 < S.length ? "Next: " + S[W.i + 1].n : "Last step. Then play!";
      $("#wu-arc").setAttribute("stroke-dashoffset", (326.7 * (1 - W.left / s.t)).toFixed(1));
      $("#wu-prog").style.width = (done / total() * 100) + "%";
      $("#wu-left").textContent = fmt(total() - done) + " left in total";
      $("#wu-go").textContent = W.run ? "Pause" : (W.left < s.t || W.i ? "Resume" : "Start");
      $$("li", list).forEach(function (li, n) { li.classList.toggle("on", n === W.i); li.classList.toggle("done", n < W.i); });
      $$("#wu-len button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === W.len ? "true" : "false"); });
      $$("#wu-snd button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === W.snd ? "true" : "false"); });
    };
    var stop = function () { W.run = false; clearInterval(tick); tick = null; wake(false); };
    var finish = function () {
      stop(); beep(880, 0.6);
      $("#wu-clock").textContent = "0:00"; $("#wu-name").textContent = "Warm-up done. Enjoy the match!"; $("#wu-how").textContent = "Remember your three goals, and save the long, held stretches for after you play.";
      $("#wu-next").textContent = ""; $("#wu-prog").style.width = "100%"; $("#wu-left").textContent = ""; $("#wu-go").textContent = "Start again";
      $$("li", list).forEach(function (li) { li.classList.remove("on"); li.classList.add("done"); });
      W.i = 0; W.left = steps()[0].t; W.end = true;
    };
    var go = function (n) { var S = steps(); W.end = false; W.i = Math.max(0, Math.min(S.length - 1, n)); W.left = S[W.i].t; W.last = Date.now(); wrender(); };
    var step = function () {
      var now = Date.now(); W.left -= (now - W.last) / 1000; W.last = now;
      var c = Math.ceil(W.left);
      if (c !== W.shown && c <= 3 && c > 0) beep(660, 0.12);
      W.shown = c;
      if (W.left <= 0) { if (W.i + 1 >= steps().length) return finish(); beep(990, 0.35); go(W.i + 1); return; }
      wrender();
    };
    $("#wu-go").addEventListener("click", function () {
      if (W.run) { stop(); wrender(); return; }
      if (W.end) go(0);
      W.run = true; W.last = Date.now(); beep(990, 0.2); wake(true); tick = setInterval(step, 250); wrender();
    });
    $("#wu-skip").addEventListener("click", function () { if (W.i + 1 >= steps().length) finish(); else go(W.i + 1); });
    $("#wu-back").addEventListener("click", function () { go(W.left < steps()[W.i].t - 2 ? W.i : W.i - 1); });
    $$("#wu-len button").forEach(function (b) { b.addEventListener("click", function () { if (b.dataset.v === W.len) return; stop(); W.len = b.dataset.v; store.set("pp-wu-len", W.len); buildList(); go(0); }); });
    $$("#wu-snd button").forEach(function (b) { b.addEventListener("click", function () { W.snd = b.dataset.v; store.set("pp-wu-snd", W.snd); wrender(); }); });
    document.addEventListener("visibilitychange", function () { if (!document.hidden && W.run) wake(true); });
    buildList(); go(0);
  }

  /* ---------- cool-down timer (copy of warm-up) ---------- */
  var cdx = $("#cd");
  if (cdx && window.CD) (function () {
    var W = { len: store.get("pp-cd-len", "q"), snd: store.get("pp-cd-snd", "on"), i: 0, left: 0, run: false }, tick = null, ac = null, lock = null;
    var steps = function () { return window.CD[W.len] || window.CD.q; };
    var fmt = function (s) { s = Math.max(0, Math.ceil(s)); return Math.floor(s / 60) + ":" + ("0" + (s % 60)).slice(-2); };
    var beep = function (f, d) {
      if (W.snd !== "on") return;
      try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); var o = ac.createOscillator(), g = ac.createGain(); o.frequency.value = f; o.connect(g); g.connect(ac.destination); g.gain.setValueAtTime(0.18, ac.currentTime); g.gain.exponentialRampToValueAtTime(0.001, ac.currentTime + d); o.start(); o.stop(ac.currentTime + d); } catch (e) {}
    };
    var wake = function (on) {
      try { if (on && navigator.wakeLock && !lock) navigator.wakeLock.request("screen").then(function (l) { lock = l; l.addEventListener("release", function () { lock = null; }); }, function () {}); else if (!on && lock) { lock.release(); lock = null; } } catch (e) {}
    };
    var list = $("#cd-list");
    var buildList = function () {
      list.innerHTML = steps().map(function (s, n) { return '<li data-n="' + n + '"><b>' + (n + 1) + ". " + s.n + '</b><span class="pill">' + s.ph + '</span><span class="wu-t">' + fmt(s.t) + "</span><p>" + s.d + "</p></li>"; }).join("");
      $$("li", list).forEach(function (li) { li.addEventListener("click", function () { go(+li.dataset.n); }); });
    };
    var total = function () { return steps().reduce(function (a, s) { return a + s.t; }, 0); };
    var wrender = function () {
      var S = steps(), s = S[W.i], done = 0;
      for (var k = 0; k < W.i; k++) done += S[k].t;
      done += s.t - W.left;
      $("#cd-clock").textContent = fmt(W.left);
      $("#cd-of").textContent = "Step " + (W.i + 1) + " of " + S.length;
      $("#cd-ph").textContent = s.ph; $("#cd-name").textContent = s.n; $("#cd-how").textContent = s.d;
      $("#cd-next").textContent = W.i + 1 < S.length ? "Next: " + S[W.i + 1].n : "Last stretch. Well done!";
      $("#cd-arc").setAttribute("stroke-dashoffset", (326.7 * (1 - W.left / s.t)).toFixed(1));
      $("#cd-prog").style.width = (done / total() * 100) + "%";
      $("#cd-left").textContent = fmt(total() - done) + " left in total";
      $("#cd-go").textContent = W.run ? "Pause" : (W.left < s.t || W.i ? "Resume" : "Start");
      $$("li", list).forEach(function (li, n) { li.classList.toggle("on", n === W.i); li.classList.toggle("done", n < W.i); });
      $$("#cd-len button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === W.len ? "true" : "false"); });
      $$("#cd-snd button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === W.snd ? "true" : "false"); });
    };
    var stop = function () { W.run = false; clearInterval(tick); tick = null; wake(false); };
    var finish = function () {
      stop(); beep(880, 0.6);
      $("#cd-clock").textContent = "0:00"; $("#cd-name").textContent = "Cool-down done. Drink some water!"; $("#cd-how").textContent = "Next time: warm up first with the warm-up timer, and keep moving gently tomorrow if you feel sore.";
      $("#cd-next").textContent = ""; $("#cd-prog").style.width = "100%"; $("#cd-left").textContent = ""; $("#cd-go").textContent = "Start again";
      $$("li", list).forEach(function (li) { li.classList.remove("on"); li.classList.add("done"); });
      W.i = 0; W.left = steps()[0].t; W.end = true;
    };
    var go = function (n) { var S = steps(); W.end = false; W.i = Math.max(0, Math.min(S.length - 1, n)); W.left = S[W.i].t; W.last = Date.now(); wrender(); };
    var step = function () {
      var now = Date.now(); W.left -= (now - W.last) / 1000; W.last = now;
      var c = Math.ceil(W.left);
      if (c !== W.shown && c <= 3 && c > 0) beep(660, 0.12);
      W.shown = c;
      if (W.left <= 0) { if (W.i + 1 >= steps().length) return finish(); beep(990, 0.35); go(W.i + 1); return; }
      wrender();
    };
    $("#cd-go").addEventListener("click", function () {
      if (W.run) { stop(); wrender(); return; }
      if (W.end) go(0);
      W.run = true; W.last = Date.now(); beep(990, 0.2); wake(true); tick = setInterval(step, 250); wrender();
    });
    $("#cd-skip").addEventListener("click", function () { if (W.i + 1 >= steps().length) finish(); else go(W.i + 1); });
    $("#cd-back").addEventListener("click", function () { go(W.left < steps()[W.i].t - 2 ? W.i : W.i - 1); });
    $$("#cd-len button").forEach(function (b) { b.addEventListener("click", function () { if (b.dataset.v === W.len) return; stop(); W.len = b.dataset.v; store.set("pp-cd-len", W.len); buildList(); go(0); }); });
    $$("#cd-snd button").forEach(function (b) { b.addEventListener("click", function () { W.snd = b.dataset.v; store.set("pp-cd-snd", W.snd); wrender(); }); });
    document.addEventListener("visibilitychange", function () { if (!document.hidden && W.run) wake(true); });
    buildList(); go(0);
  })();

  /* ---------- padel pronunciation (glossary) ---------- */
  var prn = $("#pron");
  if (prn) {
    $$("[data-say]", prn).forEach(function (b) {
      b.addEventListener("click", function () {
        try { var u = new SpeechSynthesisUtterance(b.dataset.say); u.lang = b.dataset.lang; u.rate = 0.8; window.speechSynthesis.cancel(); window.speechSynthesis.speak(u); }
        catch (e) { $("#pron-note").textContent = "Your browser can't play speech. Say it: " + b.textContent; }
      });
    });
  }

  /* ---------- racket weight calculator ---------- */
  var rwb = $("#rw-out");
  if (rwb) {
    var rlk = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var rv = store.get("pgb-rw", { lvl: "new", str: "avg", arm: "no", sty: "all", age: "ad", freq: "1" });
    var rwrender = function () {
      var lo = { "new": 345, mid: 355, adv: 360 }[rv.lvl], hi = lo + 15;
      if (rv.str === "light") { lo -= 10; hi -= 10; } else if (rv.str === "strong") { lo += 5; hi += 5; }
      if (rv.sty === "ctrl") { lo -= 5; hi -= 5; } else if (rv.sty === "pow") { lo += 5; hi += 5; }
      if (rv.age === "55") { lo -= 5; hi -= 5; }
      if (rv.freq === "4" && rv.lvl === "new") { lo -= 0; hi -= 5; }
      if (rv.arm === "some") { hi = Math.min(hi, 365); lo = Math.min(lo, hi - 10); }
      if (rv.arm === "yes") { hi = Math.min(hi, 360); lo = Math.min(lo, 345); }
      lo = Math.max(335, lo); hi = Math.min(385, Math.max(hi, lo + 10));
      var bal = (rv.arm !== "no" || rv.lvl === "new" || rv.sty === "ctrl") ? "Low or even balance (head-light, about 255 to 265 mm)" : (rv.sty === "pow" && rv.lvl !== "new" ? "Higher balance (head-heavy, about 265 mm or more)" : "Even balance (about 260 to 270 mm)");
      var shape = (rv.lvl === "new" || rv.arm === "yes" || rv.sty === "ctrl") ? "Round" : (rv.sty === "pow" && rv.lvl === "adv" ? "Diamond or teardrop" : "Teardrop");
      var feel = (rv.arm !== "no" || rv.lvl === "new") ? "Soft core (soft EVA or foam)" : (rv.lvl === "adv" && rv.sty === "pow" ? "Medium to hard" : "Medium");
      if (rv.age === "jr") {
        $("#rw-h").textContent = "Junior racket";
        $("#rw-p").innerHTML = "Under 14s need a lighter junior racket picked by height and age, not an adult weight. Use the " + rlk("padel-racket-for-kids", "junior racket finder") + ".";
        $("#rw-spec").innerHTML = ""; $("#rw-t").innerHTML = "";
        store.set("pgb-rw", rv); return;
      }
      $("#rw-h").textContent = lo + " to " + hi + " g";
      var why = rv.arm === "yes" ? "With arm pain, stay light and head-light, and get the pain checked. " : (rv.arm === "some" ? "Because your arm sometimes hurts, we cap the range on the light side. " : "");
      why += { "new": "New players learn faster with a racket that is easy to swing.", mid: "You can handle a little more weight for depth and stability.", adv: "Experienced players can use extra weight for power, if their arm is happy." }[rv.lvl];
      if (rv.freq === "4") why += " Playing 4+ times a week adds up: lean to the lighter end if you feel tired.";
      $("#rw-p").textContent = why;
      var rows = [["Weight", lo + " to " + hi + " g on the label"], ["Balance", bal], ["Shape", shape], ["Feel", feel], ["Too heavy if", "you're late at the net or your arm is tired by set two"]];
      $("#rw-spec").innerHTML = rows.map(function (r) { return "<dt>" + r[0] + "</dt><dd>" + r[1] + "</dd>"; }).join("");
      $("#rw-t").innerHTML = "Pick a shape: " + rlk("racket-finder", "racket finder") + " · Check balance: " + rlk("racket-balance", "balance explained") + " · Sore arm: " + rlk("padel-elbow", "padel elbow check");
      store.set("pgb-rw", rv);
    };
    $$("[data-rw]").forEach(function (g) {
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === rv[g.dataset.rw] ? "true" : "false"); });
      choose(g, function (v) { rv[g.dataset.rw] = v; rwrender(); });
    });
    $("#rw-copy").addEventListener("click", function () {
      var txt = "My padel racket weight: " + $("#rw-h").textContent + "\n" + $$("#rw-spec dt").map(function (d) { return d.textContent + ": " + d.nextSibling.textContent; }).join("\n");
      try { navigator.clipboard.writeText(txt).then(function () { toast("Result copied"); }, function () { toast("Copy failed"); }); } catch (e) { toast("Copy failed"); }
    });
    rwrender();
  }

  /* ---------- run 17: shared picker helper ---------- */
  var pgbPicker = function (px, key, def, render) {
    var st = store.get(key, def);
    $$("[data-" + px + "]").forEach(function (g) {
      var k = g.getAttribute("data-" + px);
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === st[k] ? "true" : "false"); });
      choose(g, function (v) { st[k] = v; render(st); store.set(key, st); });
    });
    var cpy = $("#" + px + "-copy");
    if (cpy) cpy.addEventListener("click", function () {
      var txt = $("#" + px + "-h").textContent + "\n" + $$("#" + px + "-spec dt").map(function (d) { return d.textContent + ": " + d.nextSibling.textContent; }).join("\n");
      try { navigator.clipboard.writeText(txt).then(function () { toast("Result copied"); }, function () { toast("Copy failed"); }); } catch (e) { toast("Copy failed"); }
    });
    render(st);
  };
  var pgbLk = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
  var pgbSpec = function (id, rows) { $(id).innerHTML = rows.map(function (r) { return "<dt>" + r[0] + "</dt><dd>" + r[1] + "</dd>"; }).join(""); };

  /* ---------- pickleball paddle spec finder (30 Nov 2026) ---------- */
  if ($("#pp-out")) pgbPicker("pp", "pgb-pp", { lvl: "new", sty: "all", arm: "no", hand: "m", bud: "md" }, function (v) {
    var sty = v.lvl === "new" ? "ctl" : v.sty;
    var wt = v.arm === "yes" ? "Mid-weight, 7.5 to 8.0 oz (213 to 227 g)" : (sty === "pow" && v.lvl !== "new" ? "Mid to heavy, 7.8 to 8.4 oz (221 to 238 g)" : (sty === "ctl" ? "Light to mid, 7.2 to 7.8 oz (204 to 221 g)" : "Mid-weight, 7.3 to 8.0 oz (207 to 227 g)"));
    var core = v.lvl === "new" || sty === "ctl" || v.arm === "yes" ? "16 mm (softer, more control)" : (sty === "pow" ? "14 mm or a 16 mm foam core (more pop)" : "16 mm, or 14 mm if you want more pop");
    var shape = v.lvl === "new" || sty === "ctl" ? "Standard (wide), about 8 in wide: biggest sweet spot" : (sty === "pow" ? "Elongated or hybrid, 16.5 to 17 in long: more reach and power" : "Hybrid: a mix of reach and sweet spot");
    var face = v.bud === "lo" ? "Fibreglass or graphite" : (sty === "pow" ? "Carbon fibre, or carbon with a foam core" : "Raw carbon fibre for control and spin");
    var grip = v.hand === "s" ? "Small, 4 to 4.125 in" : (v.hand === "l" ? "Large, 4.5 in" : "Medium, 4.25 in");
    var price = v.bud === "lo" ? "About $60 to $100" : (v.bud === "md" ? "About $100 to $200" : "About $200 to $333");
    var names = { ctl: "Control paddle", all: "All-court paddle", pow: "Power paddle" };
    $("#pp-h").textContent = (v.lvl === "new" ? "Beginner " + (v.sty === "pow" ? "all-round" : "control") + " paddle" : names[sty]);
    $("#pp-p").textContent = v.lvl === "new" ? "While you learn, control and a big sweet spot win more points than power. Most new players do best with a forgiving, mid-weight, 16 mm paddle." : (sty === "ctl" ? "You win with dinks and resets, so you want a soft feel and quick hands." : (sty === "pow" ? "You like to drive and finish points, so a thinner or foam core and a longer face add pop." : "You do a bit of everything, so a balanced paddle that is not too light or too heavy fits best."));
    pgbSpec("#pp-spec", [["Weight", wt], ["Core", core], ["Shape", shape], ["Face", face], ["Grip", grip], ["Price", price]].concat(v.arm === "yes" ? [["Arm", "Avoid very light, very stiff paddles. If pain lasts, see a doctor or physio"]] : []));
    var key = v.lvl === "new" ? "" : sty, n = 0;
    $$("#agreed tr[data-pps]").forEach(function (tr) { var on = key && tr.getAttribute("data-pps") === key; tr.style.background = on ? "rgba(232,248,74,.28)" : ""; if (on) n++; });
    $("#pp-m").innerHTML = v.lvl === "new" ? "Models: you do not need a $200+ paddle yet. See the " + '<a href="#beginner" style="color:#e8f84a">beginner picks</a>.' : (v.bud === "lo" ? "Models: the agreed 2026 picks start at about $170, so look at the " + '<a href="#beginner" style="color:#e8f84a">budget picks</a>.' : "Models: " + n + " agreed 2026 picks match your style, marked in the " + '<a href="#agreed" style="color:#e8f84a">table below</a>.');
    $("#pp-t").innerHTML = "Next: " + pgbLk("pickleball-rules", "pickleball rules") + " · " + pgbLk("pickleball-score", "score keeper") + " · " + pgbLk("dupr-rating", "get a DUPR rating");
  });

  /* ---------- pickleball shoe finder (30 Nov 2026, run 36) ---------- */
  if ($("#ps-out")) pgbPicker("ps", "pgb-ps", { surf: "out", freq: "mid", pri: "all", wid: "m", jt: "no", bud: "md" }, function (v) {
    var pri = v.jt === "yes" && v.pri !== "stab" ? "cush" : v.pri;
    var where = { out: "outdoor", "in": "indoor", both: "all-court" }[v.surf];
    var names = { all: "All-round " + where + " court shoe", cush: "Cushioned " + where + " court shoe", stab: "Stable " + where + " court shoe", light: "Light, quick " + where + " court shoe" };
    $("#ps-h").textContent = names[pri];
    $("#ps-p").textContent = (v.jt === "yes" ? "With aches in your joints, cushioning and a stable base come first, and a light, minimal shoe is the wrong trade. " : "") +
      (pri === "light" ? "Light shoes feel fast at the kitchen line, but they usually give less support, so they suit players with healthy ankles." : (pri === "stab" ? "A firm, wide base and a snug heel help on hard stops and side steps." : (pri === "cush" ? "Extra midsole foam takes the sting out of hard courts on long sessions." : "A court shoe that does everything well: side support, a grippy flat sole and enough cushioning.")));
    var sole = v.surf === "in" ? "Non-marking gum rubber for gym floors. Keep these shoes for indoors" : (v.surf === "out" ? "Hard, deep-tread outdoor rubber (herringbone or multi-direction); an outsole warranty is a plus" : "All-court outsole" + (v.freq === "hi" ? "; at 4+ times a week, think about one indoor and one outdoor pair" : ""));
    var sup = pri === "stab" || v.jt === "yes" ? "Firm heel counter and wide base; avoid soft, tall running-style heels" : (pri === "light" ? "Lighter upper; check the ankle still feels locked in on side steps" : "Firm sides and toe guard");
    var cush = pri === "cush" || v.jt === "yes" ? "Plenty of midsole cushioning" : (pri === "light" ? "Light, lower cushioning" : "Medium cushioning");
    var fit = v.wid === "w" ? "Buy a wide (2E) model, don't just size up" : (v.wid === "n" ? "Look for a snug heel; roomy models (some with wide toe boxes) may feel loose" : "True to size, about a thumbnail of room at the toe");
    var price = v.bud === "lo" ? "Under $100: older models on sale" : (v.bud === "md" ? "About $100 to $150" : "About $150 to $180");
    var life = v.freq === "lo" ? "About a year or more" : (v.freq === "mid" ? "About 6 to 10 months" : "About 4 to 6 months");
    pgbSpec("#ps-spec", [["Sole", sole], ["Support", sup], ["Cushioning", cush], ["Fit", fit], ["Price", price], ["New pair in", life + ". Check the tread first"]].concat(v.jt === "yes" ? [["Pain", "If it keeps coming back, see a doctor or physio"]] : []));
    var n = 0;
    $$("#agreed tr[data-pss]").forEach(function (tr) {
      var p = tr.getAttribute("data-pss"), w = tr.getAttribute("data-psw") === "w";
      var on = v.wid === "w" ? w && (pri === "all" || p === pri || pri === "stab") : (p === pri || (pri === "all" && p === "all"));
      if (v.jt === "yes" && p === "light") on = false;
      tr.style.background = on ? "rgba(232,248,74,.28)" : ""; if (on) n++;
    });
    $("#ps-m").innerHTML = v.bud === "lo" ? "Models: the agreed 2026 picks list at about $115 to $180, so look for last year's version of a " + '<a href="#agreed" style="color:#e8f84a">table pick</a> on sale.' : (n ? "Models: " + n + " agreed 2026 pick" + (n > 1 ? "s match" : " matches") + " your answers, marked in the " + '<a href="#agreed" style="color:#e8f84a">table below</a>.' : "Models: no agreed pick fits all your answers; start with the " + '<a href="#agreed" style="color:#e8f84a">all-round picks</a> and try them on.');
    $("#ps-t").innerHTML = "Next: " + pgbLk("best-pickleball-paddles", "paddle finder") + " · " + pgbLk("pickleball-rules", "pickleball rules") + " · " + pgbLk("pickleball-score", "score keeper");
  });

  /* ---------- padel racket sale deal checker (30 Nov 2026) ---------- */
  if ($("#rs-out")) (function () {
    var cur = store.get("pgb-rs", { yr: "25", sh: "r", lv: "b" });
    var calc = function (v) {
      cur = v;
      var was = parseFloat($("#rs-was").value), now = parseFloat($("#rs-now").value);
      if (!(was > 0) || !(now > 0)) { $("#rs-h").textContent = "Type both prices"; $("#rs-p").textContent = ""; pgbSpec("#rs-spec", []); return; }
      var off = Math.round((1 - now / was) * 100), save = Math.max(0, was - now);
      var bad = [], verdict, why;
      if (v.lv === "b" && v.sh === "d") bad.push("a diamond racket is hard to control for a beginner: look for a round one");
      if (v.lv === "b" && v.sh === "t") bad.push("a teardrop is fine, but round is the most forgiving first shape");
      if (v.lv === "a" && v.sh === "r") bad.push("round rackets give less power than you may want");
      if (now >= was) { verdict = "Not a discount"; why = "The sale price is not below the normal price."; }
      else if (off > 55 && v.yr === "24") { verdict = "Cheap, but old stock"; why = "Big cuts like this are usually on rackets two or more seasons old. Fine for a casual player if it suits you."; }
      else if (off >= 25) { verdict = bad.length && v.sh === "d" && v.lv === "b" ? "Good price, wrong racket" : "Good deal"; why = off + "% off is in the normal range for a real padel racket sale (about 25% to 50%)."; }
      else if (off >= 15) { verdict = "Fair deal"; why = "A 15% to 25% cut is a fair saving, often a code on top of a normal price."; }
      else { verdict = "Small discount"; why = "Under 15% off: you may find it cheaper in the January sales."; }
      $("#rs-h").textContent = verdict; $("#rs-p").textContent = why;
      pgbSpec("#rs-spec", [["Discount", off + "%"], ["You save", save.toFixed(save % 1 ? 2 : 0)], ["Model year", v.yr === "26" ? "Current: discounts are smaller" : (v.yr === "25" ? "Last season: often the best value" : "Older: check it has been stored well")], ["Fit for you", bad.length ? bad.join("; ") : "Shape suits your level"]]);
      $("#rs-t").innerHTML = "Next: " + pgbLk("racket-finder", "racket finder") + " · " + pgbLk("best-padel-racket-for-beginners", "beginner racket checker") + " · " + pgbLk("compare-padel-rackets", "compare two rackets");
    };
    pgbPicker("rs", "pgb-rs", cur, calc);
    ["#rs-was", "#rs-now"].forEach(function (id) { $(id).addEventListener("input", function () { calc(cur); }); });
  })();

  /* ---------- padel bag picker ---------- */
  if ($("#bg-out")) pgbPicker("bg", "pgb-bg", { rk: "1", go: "walk", kit: "shoe", lvl: "1" }, function (v) {
    var type, size, why;
    if (v.rk === "4" || v.lvl === "4") {
      type = v.go === "fly" || v.rk === "4" && v.kit === "full" ? "Large racket bag or wheeled bag" : "Large racket bag";
      size = "Up to about 6 rackets, about 45 to 55+ litres"; why = "You carry several rackets and play a lot, so you need the big racket section and room for full kit.";
    } else if (v.rk === "2" || v.kit === "full") {
      type = "Medium racket bag"; size = "2 to 3 rackets, about 35 to 45 litres";
      why = v.rk === "2" ? "Two or three rackets plus shoes is too tight for a backpack." : "A full change of clothes, shoes and a towel need more room than a backpack.";
      if (v.go === "walk" && v.rk === "1") { type = "Large padel backpack or medium racket bag"; size = "About 30 to 40 litres"; why = "One racket but full kit: a bigger backpack works if you walk or cycle; a racket bag if you drive."; }
    } else if (v.kit === "min" && v.go !== "car") {
      type = "Padel backpack (small)"; size = "1 racket, about 20 litres"; why = "One racket and a few small things: a light backpack keeps your hands free.";
    } else {
      type = "Padel backpack"; size = "1 racket (2 is tight), about 25 to 30 litres"; why = "One racket, balls and shoes fit well, and a backpack is easy to carry to the court.";
    }
    var th = v.go === "car" ? "Yes: your bag stays in the car, where heat and cold can harm the racket's core" : (v.go === "fly" ? "Recommended: car boots, hotel rooms and outdoor courts on trips swing in temperature" : (v.lvl !== "1" ? "Useful: worth it for regular players and outdoor play" : "Nice to have, not essential if you go straight to the court"));
    var shoe = v.kit === "min" ? "Not needed if you wear your court shoes there" : "Yes, a separate, ideally vented shoe pocket";
    var more = [];
    if (v.go === "walk") more.push("padded straps, bottle holder");
    if (v.go === "fly") more.push("check the airline cabin-bag size, sturdy padded racket pocket");
    if (v.go === "car") more.push("take the bag inside after you play");
    if (v.kit === "full") more.push("separate pocket for damp clothes");
    $("#bg-h").textContent = type; $("#bg-p").textContent = why;
    pgbSpec("#bg-spec", [["Size", size], ["Thermal pocket", th], ["Shoe pocket", shoe], ["Also look for", more.length ? more.join("; ") : "padded racket pocket, valuables pocket"]]);
    $("#bg-t").innerHTML = "Pack list: " + pgbLk("padel-equipment", "equipment checklist") + " · Shoes: " + pgbLk("padel-shoes", "shoe finder") + " · Racket care: " + pgbLk("racket-care", "keep it in shape");
  });

  /* ---------- control vs power test ---------- */
  if ($("#cp-out")) pgbPicker("cp", "pgb-cp", { lvl: "0", win: "1", side: "1", ovh: "0", miss: "1", arm: "2", freq: "0" }, function (v) {
    var ks = ["lvl", "win", "side", "ovh", "miss", "arm", "freq"], sc = 0, painYes = v.arm === "x";
    ks.forEach(function (k) { sc += v[k] === "x" ? 0 : +v[k]; });
    var pct = Math.round(sc / 14 * 100);
    if (v.lvl === "0") pct = Math.min(pct, 45);
    if (painYes) pct = Math.min(pct, 20);
    var t, rows, why;
    if (pct < 40) {
      t = "Control"; why = "A forgiving racket will win you more points right now.";
      rows = [["Shape", "Round"], ["Balance", "Low, head-light"], ["Weight", "About 340 to 360 g"], ["Core", "Soft EVA or foam"], ["Face", "Fibreglass or soft carbon mix"], ["Sweet spot", "Large and central"]];
    } else if (pct < 70) {
      t = "Hybrid (all-round)"; why = "You have some attack in your game but still need forgiveness: a teardrop gives a bit of both.";
      rows = [["Shape", "Teardrop or hybrid"], ["Balance", "Medium, even"], ["Weight", "About 355 to 370 g"], ["Core", "Medium"], ["Face", "Carbon or carbon mix"], ["Sweet spot", "Medium"]];
    } else {
      t = "Power"; why = "Your overheads are reliable and you finish points: a power racket rewards that.";
      rows = [["Shape", "Diamond (or a head-heavy teardrop)"], ["Balance", "High, head-heavy"], ["Weight", "About 360 to 375 g"], ["Core", "Firmer, high-density EVA"], ["Face", "Carbon, rough face for spin"], ["Sweet spot", "Smaller and higher"]];
    }
    if (painYes) why = "With arm pain, stay with a light, head-light, soft racket and get the pain checked. " + why;
    else if (v.lvl === "0" && sc >= 7) why = "You lean towards attack, but in your first year a control racket helps you build technique. Re-take the test in a few months.";
    $("#cp-h").textContent = t; $("#cp-p").textContent = why;
    $("#cp-dot").style.left = Math.max(3, Math.min(97, pct)) + "%";
    pgbSpec("#cp-spec", rows);
    $("#cp-t").innerHTML = "Weight: " + pgbLk("padel-racket-weight", "weight calculator") + " · Full match: " + pgbLk("racket-finder", "racket finder") + (painYes || v.arm === "0" ? " · Sore arm: " + pgbLk("padel-elbow", "padel elbow check") : " · Side: " + pgbLk("which-side-padel", "which side quiz"));
  });

  /* ---------- women's racket spec picker ---------- */
  if ($("#wr-h")) pgbPicker("wr", "pgb-wr", { lvl: "new", str: "avg", arm: "no", sty: "all", hand: "m" }, function (v) {
    var lo = { "new": 340, mid: 345, adv: 355 }[v.lvl], hi = lo + 15;
    if (v.str === "light") { lo -= 5; hi -= 5; } else if (v.str === "strong") { lo += 5; hi += 5; }
    if (v.sty === "pow" && v.lvl !== "new") { lo += 5; hi += 5; } else if (v.sty === "ctrl") { hi -= 5; }
    if (v.arm === "yes") { lo = Math.min(lo, 340); hi = Math.min(hi, 355); } else if (v.arm === "some") { hi = Math.min(hi, 360); }
    lo = Math.max(335, lo); hi = Math.min(370, Math.max(hi, lo + 10));
    var shape = (v.lvl === "new" || v.arm === "yes" || v.sty === "ctrl" && v.lvl !== "adv") ? "Round" : (v.lvl === "adv" && v.sty === "pow" && v.arm === "no" ? "Diamond or head-heavy teardrop" : "Teardrop or hybrid");
    var bal = (v.arm !== "no" || v.lvl === "new" || v.sty === "ctrl") ? "Low (head-light)" : (v.sty === "pow" && v.lvl === "adv" ? "Medium to high" : "Medium");
    var core = (v.arm !== "no" || v.lvl === "new") ? "Soft EVA or foam" : (v.lvl === "adv" && v.sty === "pow" ? "Medium to firm" : "Soft to medium");
    var face = (v.arm !== "no" || v.lvl === "new") ? "Fibreglass or soft mix" : "Carbon or carbon mix";
    var grip = { s: "Standard handle + 1 thin overgrip", m: "Standard handle + 1 overgrip", l: "Standard handle + 2 overgrips" }[v.hand];
    var label = (hi <= 360) ? "A women's (lighter) version often fits this range" : "Regular versions usually fit this range";
    $("#wr-h").textContent = lo + " to " + hi + " g, " + shape.split(" ")[0].toLowerCase();
    $("#wr-p").textContent = (v.arm === "yes" ? "With arm pain, stay light and soft, and get it checked by a doctor or physio. " : "") + { "new": "Easy to swing and forgiving while you learn.", mid: "A little more weight and a teardrop add depth without losing control.", adv: "You can handle more weight and balance for power, if your arm is happy." }[v.lvl];
    pgbSpec("#wr-spec", [["Weight", lo + " to " + hi + " g"], ["Balance", bal], ["Shape", shape], ["Core", core], ["Face", face], ["Grip", grip], ["Label", label]]);
    $("#wr-t").innerHTML = "Control or power: " + pgbLk("control-vs-power-padel-racket", "7-question test") + " · Exact weight: " + pgbLk("padel-racket-weight", "weight calculator") + " · Grips: " + pgbLk("padel-overgrip", "overgrip guide");
  });

  /* ---------- tennis players racket picker ---------- */
  if ($("#tp-out") && $("#tp-spec")) pgbPicker("tp", "pgb-tp", { tl: "rec", st: "base", arm: "no", pd: "0" }, function (v) {
    var lo = { rec: 350, comp: 355, ex: 360 }[v.tl], hi = lo + 10;
    if (v.tl === "rec") hi = 360;
    if (v.arm === "yes") { lo = 345; hi = 355; } else if (v.arm === "some") { hi = Math.min(hi, 360); lo = Math.min(lo, 350); }
    var adv = v.pd === "season" && v.tl !== "rec" && v.arm === "no";
    var shape = v.arm === "yes" || (v.tl === "rec" && v.pd === "0") ? "Round (or a soft teardrop)" : (adv ? "Teardrop, or a diamond if your bandeja lands deep" : "Teardrop");
    var bal = v.arm !== "no" ? "Low (head-light)" : (v.tl === "rec" ? "Low to medium" : (adv ? "Medium, medium-high if you attack" : "Medium"));
    var core = v.arm !== "no" ? "Soft EVA or foam" : (adv ? "Medium" : "Soft to medium");
    var face = v.arm !== "no" ? "Fibreglass (flexes more, kinder to the arm)" : (adv ? "Carbon or carbon mix" : "Fibreglass or soft carbon mix");
    var avoid = adv ? "Anything over about 375 g" : "Diamonds and anything 370 g or over, for now";
    var H = {
      base: ["Big topspin swings: shorten the backswing and hit flatter or with slice", "Staying back: follow your partner to the net", "Taking the ball early: let it come off the back glass first"],
      srv: ["The overhead serve: in padel you serve underarm, after a bounce, below the waist", "Smashing every high ball: use the bandeja to keep the net", "Going for power: placement and lobs win the point"],
      net: ["Punching volleys hard: block and place them, low at the feet", "Covering the court alone: share the middle with your partner and call it", "Poaching everything: hold your side, the walls give second chances"]
    }[v.st];
    $("#tp-h").textContent = lo + " to " + hi + " g, " + shape.split(" ")[0].toLowerCase();
    $("#tp-p").textContent = (v.arm === "yes" ? "Comfort first: light, head-light and soft. Get lasting elbow pain checked by a doctor or physio. " : "") +
      (adv ? "You have a season behind you, so you can add a little weight and attack." : "Your tennis arm is fast, but padel is short and close: a forgiving racket helps you build the padel swing.");
    pgbSpec("#tp-spec", [["Weight", lo + " to " + hi + " g"], ["Balance", bal], ["Shape", shape], ["Core", core], ["Face", face], ["Avoid", avoid], ["Grip", "Continental, with 1 overgrip"]]);
    $("#tp-hab").innerHTML = H.map(function (h) { return "<li>" + h + "</li>"; }).join("");
    $("#tp-t").innerHTML = "Exact weight: " + pgbLk("padel-racket-weight", "weight calculator") + " · Serve: " + pgbLk("serve-rules", "serve rules") + " · Walls: " + pgbLk("padel-back-glass", "back glass guide");
  });

  /* ---------- spin checker ---------- */
  if ($("#sn-out")) pgbPicker("sn", "pgb-sn", { tech: "1", face: "0", wear: "2", ball: "1", clean: "0", shape: "1" }, function (v) {
    var W = { tech: 4, face: 1.5, wear: 1, ball: 1.5, clean: 0.5, shape: 1 }, sc = 0, mx = 0;
    Object.keys(W).forEach(function (k) { sc += (+v[k]) * W[k]; mx += 2 * W[k]; });
    var pct = Math.round(sc / mx * 100);
    if (v.tech === "0") pct = Math.min(pct, 45);
    var h = pct < 40 ? "Little spin" : (pct < 70 ? "Some spin" : "Lots of spin");
    var F = [];
    if (v.tech !== "2") F.push([0, "Brush across the ball: swing high to low with an open face on bandejas and slices. This matters more than any racket."]);
    if (v.ball === "0") F.push([1, "Open a new can: old, soft balls grip the face less."]); else if (v.ball === "1") F.push([3, "Use fresher balls for matches."]);
    if (v.wear === "0") F.push([2, "Your face is worn smooth: a new textured face will feel different, but only on brushing shots."]);
    if (v.clean !== "2") F.push([4, "Wipe sand and dust off the face every few games."]);
    if (v.face === "0" && v.tech !== "0") F.push([5, "Next racket: a sand or 3D textured face will help your slices a little."]);
    if (v.face === "1" && v.wear !== "2") F.push([5, "Painted grit wears quickly: a sand or moulded 3D finish lasts longer."]);
    if (v.shape === "0" && v.tech === "2") F.push([6, "Head speed: a teardrop moves faster than a round racket, without the diamond's small sweet spot."]);
    F.sort(function (a, b) { return a[0] - b[0]; });
    if (!F.length) F.push([0, "You have it covered. Keep the face clean and the balls fresh."]);
    var buy = v.tech === "0" ? "Not yet: technique first" : (v.face === "0" || v.wear === "0" ? "Maybe, when you next change racket" : "No need: your racket is not the limit");
    $("#sn-h").textContent = h;
    $("#sn-dot").style.left = Math.max(3, Math.min(97, pct)) + "%";
    $("#sn-p").textContent = v.tech === "0" ? "With a flat swing, no face texture adds much spin. Start with the swing." : (pct >= 70 ? "Your swing, face and balls are all working for you." : "Your swing is there; small kit changes will add a bit more bite.");
    $("#sn-fix").innerHTML = F.slice(0, 3).map(function (f) { return "<li>" + f[1] + "</li>"; }).join("");
    pgbSpec("#sn-spec", [["Spin racket worth it?", buy], ["Best face for spin", "Sand or 3D texture on carbon"], ["Shape", "Teardrop for most; diamond for strong attackers"]]);
    $("#sn-t").innerHTML = "Shots: " + pgbLk("bandeja-vs-vibora", "bandeja vs víbora") + " · Balls: " + pgbLk("padel-balls", "dead ball checker") + " · Type: " + pgbLk("control-vs-power-padel-racket", "control vs power test");
  });

  /* ---------- forehand fault fixer ---------- */
  if ($("#pf-out")) pgbPicker("pf", "pgb-pf", { prob: "net", where: "bounce", bg: "new" }, function (v) {
    var P = {
      net: ["Into the net", "Most forehands in the net come from chopping down with too much slice or letting the ball drop too low.", ["Meet the ball in front of you at about hip height, not by your feet.", "Push through the back of the ball on a flat path; slice only a little.", "Aim over the net with a small safety margin, then let the ball drop at their feet."], "Contact at hip height, in front"],
      long: ["Too long or into the glass", "Long forehands are almost always pace errors: the forehand feels like your strongest shot, so you swing too hard.", ["Take some pace off and aim for the feet of the net player.", "Keep the finish short, towards the target, not over your shoulder.", "Close the face a little so the ball goes forward, not up."], "Control before pace"],
      late: ["Late or rushed", "If the racket only goes back when the ball arrives, the whole shot is rushed.", ["Take the racket back as soon as you know it is a forehand.", "Keep the backswing short, so you are ready sooner.", "Do a split step as they hit, then move with small steps."], "Early, short backswing"],
      ctrl: ["No control", "Spraying the ball wide usually means an arm-only hit from an open stance, or a contact too close or too far from the body.", ["Turn your shoulders and stand side-on before you hit.", "Take small adjusting steps until the ball is at the side of your body.", "Keep the face pointing at your target through contact."], "Sideways, face to target"],
      weak: ["No depth, ball sits up", "A ball that sits up in the middle gives the net pair an easy volley.", ["Move your weight from the back foot to the front foot through the shot.", "Hit through the ball, not under it, so it stays low.", "When they are at the net, use a lob instead of trying to hit past them."], "Weight back to front"],
      arm: ["Sore arm or wrist", "Pain often comes from a tight grip, a whippy wrist or a racket that is too heavy or head-heavy.", ["Hold the racket more loosely and let your body turn make the swing.", "Keep the wrist firm and quiet; no tennis-style brushing up.", "Check your racket weight and balance, and see a doctor or physio if pain lasts."], "Relaxed grip, quiet wrist"]
    };
    var W = { bounce: "Off the bounce: only if it bounced before the service line. If it bounced after it, let the glass play it.", glass: "Off the glass: wait for the ball to come back towards you, turn early and hit it at the side of your body as it drops.", mid: "Low ball in mid-court: bend your knees, get low and play a soft, low ball or a chiquita instead of a hard drive." };
    var B = { new: "New to racket sports: drop-feed balls to yourself and rally slowly before you add pace.", ten: "From tennis: drop the big loop and the topspin brush. Shorter, flatter and calmer wins more padel points.", pad: "Experienced: vary the pace and height on purpose, and practise the yellow card, red card drill." };
    var p = P[v.prob] || P.net;
    $("#pf-h").textContent = p[0];
    $("#pf-p").textContent = p[1];
    $("#pf-fix").innerHTML = p[2].concat([W[v.where] || W.bounce]).map(function (f) { return "<li>" + f + "</li>"; }).join("");
    pgbSpec("#pf-spec", [["Key idea", p[3]], ["Grip", "Continental"], ["For you", B[v.bg] || B.new]]);
    $("#pf-t").innerHTML = (v.prob === "arm" ? "Arm: " + pgbLk("padel-elbow", "padel elbow check") + " · Weight: " + pgbLk("padel-racket-weight", "weight calculator") : "Glass: " + pgbLk("padel-back-glass", "back glass guide") + " · Grip: " + pgbLk("padel-grip", "grip guide")) + " · More: " + pgbLk("fix-my-padel", "fix my padel");
  });

  /* ---------- racket shape picker ---------- */
  if ($("#rsh-out")) pgbPicker("rsh", "pgb-rsh", { lvl: "0", sty: "1", fq: "0", side: "1", arm: "0" }, function (v) {
    var sc = (+v.lvl) * 2 + (+v.sty) * 2 + (+v.fq) + (+v.side) * 0.5;
    var pct = Math.round(sc / 11 * 100);
    if (v.lvl === "0") pct = Math.min(pct, 38);
    if (v.arm === "2") pct = Math.min(pct, 45); else if (v.arm === "1") pct = Math.min(pct, 60);
    var k = pct < 34 ? 0 : (pct < 68 ? 1 : 2);
    var S = [
      ["Round", "A round racket gives you the biggest sweet spot and the most control while you build your game.", "Low, about 250 to 260 mm", "About 340 to 360 g"],
      ["Teardrop", "A teardrop gives you a little more power on overheads without losing much control.", "Medium, about 265 to 270 mm", v.lvl === "2" ? "About 355 to 375 g" : "About 345 to 365 g"],
      ["Diamond", "A diamond puts the weight and sweet spot high for maximum power on smashes. It punishes mis-hits, so only go diamond if you hit cleanly.", "High, about 270 to 280 mm", "About 360 to 375 g"]
    ][k];
    var note = v.arm === "2" ? " With frequent pain, choose the lowest balance you can find and a soft core, and see a doctor or physio." : (v.arm === "1" ? " Because of some arm pain, look for the lower end of the balance range." : "");
    if (k === 1 && pct >= 58 && v.arm === "0") note += " You are close to diamond: a teardrop with a slightly higher balance is a good bridge.";
    if (k === 1 && pct < 42) note += " You are close to round: a low-balance teardrop is a safe step up.";
    $("#rsh-h").textContent = S[0];
    $("#rsh-dot").style.left = Math.max(3, Math.min(97, pct)) + "%";
    $("#rsh-p").textContent = S[1] + note;
    pgbSpec("#rsh-spec", [["Shape", S[0]], ["Balance", S[2]], ["Weight", v.arm === "2" ? "Lighter end of " + S[3].replace("About ", "") : S[3]], ["Core", v.arm !== "0" || v.lvl === "0" ? "Soft EVA or foam" : "Medium to hard EVA"]]);
    $("#rsh-t").innerHTML = "Exact weight: " + pgbLk("padel-racket-weight", "weight calculator") + " · Full spec: " + pgbLk("racket-finder", "racket finder") + " · Compare: " + pgbLk("compare-padel-rackets", "two rackets");
  });

  /* ---------- dead ball checker ---------- */
  var bchk = $("#bchk");
  if (bchk) {
    var B = {}, bout = $("#b-out"), BQ = ["use", "squeeze", "drop", "glass", "felt", "sound"];
    var WHY = { use: ["", "It has been used once or twice.", "The can has had several sessions.", "The can has had a lot of use."], squeeze: ["", "It feels a little soft.", "", "It squashes easily: the air is going."], drop: ["", "It bounces a bit lower than a new ball.", "", "It bounces much lower than a new ball."], glass: ["", "It comes back short off the glass.", "", "It dies in the corner off the glass."], felt: ["", "The felt is flat in places.", "The felt is bald, dirty or heavy."], sound: ["", "It sounds duller than a new ball."] };
    var brender = function () {
      $$(".bq", bchk).forEach(function (q) { $$(".opt", q).forEach(function (o) { o.setAttribute("aria-pressed", B[q.dataset.q] === o.dataset.v ? "true" : "false"); }); });
      var n = BQ.filter(function (k) { return B[k] !== undefined; }).length;
      if (n < BQ.length) { bout.className = "result"; bout.innerHTML = "<h2>Check your ball</h2><p>" + (n ? (BQ.length - n) + " more to go." : "Answer the questions and the verdict appears here.") + "</p>"; return; }
      var sc = 0, max = 0, why = [];
      BQ.forEach(function (k) { var v = B[k]; if (v === "x") return; v = +v; sc += v; if (WHY[k][v]) why.push(WHY[k][v]); if (v > max) max = v; });
      var r;
      if (sc <= 2 && max <= 1) r = { c: "good", h: "Good for a match", p: "This ball still has its bounce. Use it for your next game." };
      else if (sc <= 6 && max < 3) r = { c: "mid", h: "Fine for practice", p: "It's losing pressure. Keep it for drills, warm-ups and practice serves, and open a new can for matches." };
      else r = { c: "fault", h: "Time for new balls", p: "This ball is dead or close to it. It will make rallies off the glass short and frustrating." };
      bout.className = "result " + r.c;
      bout.innerHTML = "<h2>" + r.h + "</h2><p>" + r.p + "</p>" + (why.length ? '<ul class="b-why">' + why.map(function (w) { return "<li>" + w + "</li>"; }).join("") + "</ul>" : "");
    };
    $$(".bq", bchk).forEach(function (q) { $$(".opt", q).forEach(function (o) { o.addEventListener("click", function () { B[q.dataset.q] = o.dataset.v; brender(); }); }); });
    $("#b-reset").addEventListener("click", function () { B = {}; brender(); });
    brender();
  }

  /* ---------- padel ball bounce test (29 Dec 2026) ---------- */
  var pbt = $("#pbt");
  if (pbt) {
    var pbType = "std", pbOut = $("#pbt-out"), pbNote = $("#pbt-note");
    var pbRender = function () {
      var d = +$("#pbt-d").value, b = +$("#pbt-b").value;
      $$("#pbt-t .opt").forEach(function (o) { o.setAttribute("aria-pressed", o.dataset.v === pbType ? "true" : "false"); });
      if (!(d >= 50 && d <= 400) || !(b > 0 && b < d)) { pbOut.innerHTML = ""; pbNote.textContent = "Enter a drop height of 50 to 400 cm and a bounce lower than the drop."; return; }
      var lo = pbType === "std" ? 135 : 121.92, hi = pbType === "std" ? 145 : 135;
      var nLo = d * lo / 254, nHi = d * hi / 254, pl = nLo * 0.89, pct = b / d * 100;
      var v;
      if (b > nHi * 1.03) v = "Higher than a new ball should go. Check you measured to the bottom of the ball, and that this is a padel ball, not a tennis ball.";
      else if (b >= nLo) v = "Like new: inside the FIP new-ball range. Good for a match.";
      else if (b >= pl) v = "Played: a little below a new ball. Fine for social games and practice.";
      else v = "Tired: well below a new ball. Keep it for drills and open a new can for matches.";
      var row = function (k, x) { return "<tr><th scope=\"row\">" + k + "</th><td>" + x + "</td></tr>"; };
      pbOut.innerHTML = row("Your ball comes back", Math.round(pct) + "% of the drop") +
        row("A new ball should bounce", Math.ceil(nLo - 1e-9) + " to " + Math.floor(nHi + 1e-9) + " cm from " + d + " cm") +
        row("Below the new-ball minimum", b >= nLo ? "0 cm" : (Math.round((nLo - b) * 10) / 10) + " cm") +
        row("Verdict", v);
      pbNote.textContent = "Hard floor only: on artificial grass every ball bounces lower. Verdict bands are our own guide built from the FIP range.";
    };
    $$("#pbt-t .opt").forEach(function (o) { o.addEventListener("click", function () { pbType = o.dataset.v; pbRender(); }); });
    ["#pbt-d", "#pbt-b"].forEach(function (id) { $(id).addEventListener("input", pbRender); });
    pbRender();
  }

  /* ---------- wall and fence checker ---------- */
  var wr = $("#wr");
  if (wr && window.WR) {
    var WA = {}, wtxt = $("#wr-txt"), wout = $("#wr-out"), wpath = $("#wr-path"), wball = $("#wr-ball"), wmarks = $("#wr-marks"), wraf = null;
    var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var NEED2 = { a: 1, c: 1, e: 1 };
    var draw = function (pts) {
      if (wraf) cancelAnimationFrame(wraf);
      wmarks.innerHTML = "";
      if (!pts) { wpath.setAttribute("points", ""); wball.setAttribute("cx", 70); wball.setAttribute("cy", 110); return; }
      pts.slice(1, -1).forEach(function (p) { var c = document.createElementNS("http://www.w3.org/2000/svg", "circle"); c.setAttribute("cx", p[0]); c.setAttribute("cy", p[1]); c.setAttribute("r", 3.5); c.setAttribute("fill", "none"); c.setAttribute("stroke", "#fff"); c.setAttribute("stroke-width", 1.5); wmarks.appendChild(c); });
      var lens = [], tot = 0;
      for (var i = 1; i < pts.length; i++) { var l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); lens.push(l); tot += l; }
      var at = function (d) {
        var shown = [pts[0]];
        for (var j = 0; j < lens.length; j++) {
          if (d >= lens[j]) { d -= lens[j]; shown.push(pts[j + 1]); continue; }
          var f = d / lens[j]; shown.push([pts[j][0] + (pts[j + 1][0] - pts[j][0]) * f, pts[j][1] + (pts[j + 1][1] - pts[j][1]) * f]); break;
        }
        var last = shown[shown.length - 1];
        wpath.setAttribute("points", shown.map(function (p) { return p[0].toFixed(1) + "," + p[1].toFixed(1); }).join(" "));
        wball.setAttribute("cx", last[0]); wball.setAttribute("cy", last[1]);
      };
      if (still) { at(tot); return; }
      var t0 = null, dur = Math.min(2200, 500 + tot * 2.6);
      var step = function (t) { if (t0 === null) t0 = t; var k = Math.min(1, (t - t0) / dur); at(tot * k); if (k < 1) wraf = requestAnimationFrame(step); };
      wraf = requestAnimationFrame(step);
    };
    var wrender = function (animate) {
      $$(".wr-q", wr).forEach(function (q) {
        var id = q.dataset.q;
        if (id !== "first") q.classList.toggle("off", WA.first !== id);
        q.hidden = id !== "first" && NEED2[WA.first] && WA.first !== id;
        $$(".opt", q).forEach(function (o) { o.setAttribute("aria-pressed", WA[id] === o.dataset.v ? "true" : "false"); });
      });
      var key = null;
      if (WA.first) key = NEED2[WA.first] ? (WA[WA.first] ? WA.first + "_" + WA[WA.first] : null) : WA.first;
      var r = key && window.WR[key];
      var cls = r ? (r[0] === "lose" ? "fault" : r[0] === "win" ? "good" : "let") : "";
      wout.className = "result" + (cls ? " " + cls : "");
      if (r) {
        wtxt.innerHTML = "<h2>" + r[1] + "</h2><p>" + r[2] + "</p><p class=\"wr-src\">Based on " + r[3] + ".</p>";
        if (animate) draw(r[4]);
      } else {
        if (animate) draw(null);
        if (WA.first) wtxt.innerHTML = "<h2>One more</h2><p>What happened next? Pick an answer in step 2.</p>";
      }
    };
    $$(".wr-q", wr).forEach(function (q) { $$(".opt", q).forEach(function (o) { o.addEventListener("click", function () {
      var id = q.dataset.q;
      if (id === "first") { WA = { first: o.dataset.v }; } else { WA[id] = o.dataset.v; }
      wrender(true);
    }); }); });
    $("#wr-reset").addEventListener("click", function () { WA = {}; wrender(true); wtxt.innerHTML = "<h2>Make the call</h2><p>Tap what the ball touched and the verdict appears here.</p>"; });
    wrender(false);
  }

  /* ---------- padel vs tennis vs pickleball ---------- */
  var vsb = $("#vs");
  if (vsb && window.VS) {
    var VC = window.VS.c, vsShow = "all", vsUnit = "m", vinfo = $("#vs-info");
    var fmt = function (n) { return (+n.toFixed(2)) + (vsUnit === "m" ? " m" : " ft"); };
    var area = function (k) { var d = VC[k][vsUnit]; return Math.round(d[0] * d[1]).toLocaleString("en-GB") + (vsUnit === "m" ? " m²" : " sq ft"); };
    var share = function (k) { var a = VC[k].m[0] * VC[k].m[1], t = VC.t.m[0] * VC.t.m[1]; return Math.round(a / t * 100); };
    var vpaint = function () {
      $$(".vs-g", vsb).forEach(function (g) { g.classList.toggle("dim", vsShow !== "all" && g.dataset.s !== vsShow); g.classList.toggle("on", g.dataset.s === vsShow); });
      if (vsShow === "all") {
        vinfo.innerHTML = "<h2 style=\"font-size:1.4rem\">Three courts, one scale</h2><dl class=\"vs-dl\">" + ["t", "p", "k"].map(function (k) {
          var d = VC[k][vsUnit]; return "<dt>" + VC[k].name + "</dt><dd>" + fmt(d[0]) + " × " + fmt(d[1]) + "<span>" + area(k) + "</span></dd>";
        }).join("") + "</dl><p class=\"muted\" style=\"margin:0\">A padel court covers about " + share("p") + "% of a tennis doubles court, and a pickleball court about " + share("k") + "%. Tap a sport to see its court on its own.</p>";
        return;
      }
      var c = VC[vsShow], d = c[vsUnit];
      vinfo.innerHTML = "<h2 style=\"font-size:1.4rem\">" + c.name + "</h2><dl class=\"vs-dl\"><dt>Size</dt><dd>" + fmt(d[0]) + " × " + fmt(d[1]) + "</dd><dt>Area</dt><dd>" + area(vsShow) + (vsShow !== "t" ? "<span>About " + share(vsShow) + "% of a tennis doubles court</span>" : "") + "</dd><dt>Net</dt><dd>" + c.net + "</dd><dt>Walls</dt><dd>" + c.walls + "</dd></dl><p class=\"muted\" style=\"margin:0\">" + c.note + "</p>";
    };
    choose($("#vs-show"), function (v) { vsShow = v; vpaint(); });
    choose($("#vs-unit"), function (v) { vsUnit = v; vpaint(); });
    vpaint();
  }
  var vsq = $("#vsq");
  if (vsq && window.VS) {
    var VQ = window.VS.q, VA = {}, vout = $("#vsq-out"), NAMES = { t: "Tennis", p: "Padel", k: "Pickleball" };
    var vqrender = function () {
      $$(".vsq", vsq).forEach(function (q) { $$(".opt", q).forEach(function (o) { o.setAttribute("aria-pressed", VA[q.dataset.q] === o.dataset.v ? "true" : "false"); }); });
      var keys = Object.keys(VA), tot = { t: 0, p: 0, k: 0 };
      if (!keys.length) { vout.innerHTML = "<h2>Your match</h2><p>Answer the questions and your best fit appears here. You can change any answer.</p>"; return; }
      keys.forEach(function (q) { var s = VQ[q][VA[q]]; tot.t += s[0]; tot.p += s[1]; tot.k += s[2]; });
      var order = ["p", "k", "t"].sort(function (a, b) { return tot[b] - tot[a]; });
      var max = Math.max(1, tot[order[0]]), left = 5 - keys.length;
      var tie = tot[order[0]] === tot[order[1]];
      vout.innerHTML = "<h2>" + (tie ? NAMES[order[0]] + " or " + NAMES[order[1]] : NAMES[order[0]]) + "</h2><p>" + window.VS.why[order[0]] + "</p><ul class=\"vs-bars\">" + order.map(function (k) {
        return "<li><span>" + NAMES[k] + "</span><i><b style=\"width:" + Math.round(tot[k] / max * 100) + "%\"></b></i><em>" + tot[k] + "</em></li>";
      }).join("") + "</ul><p style=\"margin-bottom:0\">" + (left ? left + (left === 1 ? " question" : " questions") + " left for a better match." : (tie ? "A tie: try a session of each and see which you enjoy most." : "Just for fun, not a test. The best sport is the one you'll keep playing.")) + "</p>";
    };
    $$(".vsq", vsq).forEach(function (q) { $$(".opt", q).forEach(function (o) { o.addEventListener("click", function () { VA[q.dataset.q] = o.dataset.v; vqrender(); }); }); });
    $("#vsq-reset").addEventListener("click", function () { VA = {}; vqrender(); });
  }
  /* ---------- racket weight and balance decoder ---------- */
  var rbEl = $("#rb");
  if (rbEl && window.RB) {
    var RBP = window.RB, rbSvg = $("#rb-svg"), rbTxt = $("#rb-txt");
    var RBS = store.get("pp-rb", { A: { w: 355, b: 255, s: "round" }, B: { w: 368, b: 275, s: "diamond" } });
    var rbClamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };
    var rbHead = {
      round: function (c) { return "M" + c + " 20 C" + (c + 70) + " 20 " + (c + 126) + " 70 " + (c + 126) + " 160 C" + (c + 126) + " 240 " + (c + 80) + " 300 " + c + " 305 C" + (c - 80) + " 300 " + (c - 126) + " 240 " + (c - 126) + " 160 C" + (c - 126) + " 70 " + (c - 70) + " 20 " + c + " 20Z"; },
      teardrop: function (c) { return "M" + c + " 20 C" + (c + 112) + " 20 " + (c + 130) + " 90 " + (c + 124) + " 160 C" + (c + 114) + " 245 " + (c + 54) + " 298 " + c + " 305 C" + (c - 54) + " 298 " + (c - 114) + " 245 " + (c - 124) + " 160 C" + (c - 130) + " 90 " + (c - 112) + " 20 " + c + " 20Z"; },
      diamond: function (c) { return "M" + c + " 20 C" + (c + 84) + " 20 " + (c + 130) + " 44 " + (c + 130) + " 96 L" + (c + 114) + " 178 C" + (c + 96) + " 250 " + (c + 50) + " 298 " + c + " 305 C" + (c - 50) + " 298 " + (c - 96) + " 250 " + (c - 114) + " 178 L" + (c - 130) + " 96 C" + (c - 130) + " 44 " + (c - 84) + " 20 " + c + " 20Z"; }
    };
    var RBSS = { round: [165, 70, 74], teardrop: [140, 62, 62], diamond: [108, 50, 48] };
    var bBand = function (b) { return b < 260 ? ["Low balance", "head-light"] : b <= 270 ? ["Medium balance", "even"] : ["High balance", "head-heavy"]; };
    var wBand = function (w) { return w < 355 ? "light" : w < 370 ? "medium weight" : "heavy"; };
    function rbFeel(r) {
      var wx = (r.w - 330) / 60, bx = (r.b - 248) / 34;
      return { power: Math.round(rbClamp(10 + wx * 45 + bx * 45, 5, 98)), speed: Math.round(rbClamp(95 - wx * 50 - bx * 40, 5, 98)), arm: Math.round(rbClamp(8 + wx * 40 + bx * 52, 5, 98)) };
    }
    function rbSuits(r) {
      var lo = r.b < 260, hi = r.b > 270, lt = r.w < 355, hv = r.w >= 370;
      if (lo && !hv) return "Beginners, players with sore elbows or shoulders, and anyone who wants control and fast hands at the net.";
      if (hi && !lt) return "Experienced attackers who hit hard and want power on smashes, and have the technique and fitness to handle it.";
      if (hi && lt) return "Players who want some extra head weight for power but still want a light racket overall.";
      if (lo && hv) return "Strong players who want a solid, stable feel but still like the weight close to the hand.";
      return "Improving players who want a mix of control and power: an all-round set-up.";
    }
    function rbRacket(c, r, col, key) {
      var y = 475 - r.b, ss = RBSS[r.s], o = "";
      o += '<rect x="' + (c - 18) + '" y="300" width="36" height="175" rx="12" fill="' + col + '"/>';
      o += '<path d="' + rbHead[r.s](c) + '" fill="' + col + '"/>';
      o += '<ellipse cx="' + c + '" cy="' + ss[0] + '" rx="' + ss[1] + '" ry="' + ss[2] + '" fill="#1e46c8" fill-opacity=".28" stroke="#0e2468" stroke-width="2" stroke-dasharray="6 5"/>';
      o += '<text x="' + c + '" y="' + (ss[0] + 6) + '" text-anchor="middle" font-size="17" font-weight="700" fill="#0e2468" font-family="Onest, sans-serif">Sweet spot</text>';
      o += '<path d="M' + (c - 140) + ' ' + y + 'h280" stroke="#ff6b4a" stroke-width="4"/>';
      o += '<circle cx="' + c + '" cy="' + y + '" r="11" fill="#ff6b4a" stroke="#fff" stroke-width="3"/>';
      o += '<text x="' + c + '" y="' + (y - 20) + '" text-anchor="middle" font-size="20" font-weight="800" fill="#fff" stroke="#0b1530" stroke-width="5" paint-order="stroke" font-family="Unbounded, sans-serif">' + key + " " + r.b + " mm</text>";
      return o;
    }
    function rbDraw() {
      var o = '<rect width="600" height="520" rx="16" fill="#0b1c55"/>';
      var my = 475 - 227.5;
      o += rbRacket(150, RBS.A, "#e8f84a", "A") + rbRacket(450, RBS.B, "#f4f6f1", "B");
      o += '<path d="M8 ' + my + 'h584" stroke="#9cc4ea" stroke-width="2" stroke-dasharray="8 7"/>';
      for (var m = 0; m <= 450; m += 50) {
        var ty = 475 - m;
        o += '<path d="M292 ' + ty + 'h16" stroke="#9fb0e0" stroke-width="2"/><text x="300" y="' + (ty - 5) + '" text-anchor="middle" font-size="13" fill="#9fb0e0" font-family="Onest, sans-serif">' + m + "</text>";
      }
      o += '<path d="M300 25V475" stroke="#9fb0e0" stroke-width="1.5" opacity=".5"/><text x="300" y="505" text-anchor="middle" font-size="14" fill="#c9d6fb" font-family="Onest, sans-serif">mm from the bottom of the handle</text>';
      rbSvg.innerHTML = o;
    }
    function rbBars(f) {
      return '<ul class="vs-bars">' + [["Power", f.power], ["Speed at the net", f.speed], ["Load on the arm", f.arm]].map(function (x) {
        return "<li><span>" + x[0] + '</span><i><b style="width:' + x[1] + '%"></b></i><em>' + x[1] + "</em></li>";
      }).join("") + "</ul>";
    }
    function rbCmp() {
      var A = RBS.A, B = RBS.B, dw = B.w - A.w, db = B.b - A.b, parts = [];
      if (dw === 0 && db === 0) return "Both rackets have the same weight and balance, so any difference you feel comes from the shape, core, face and stiffness.";
      if (dw) parts.push(Math.abs(dw) + " g " + (dw > 0 ? "heavier" : "lighter"));
      if (db) parts.push(Math.abs(db) + " mm " + (db > 0 ? "more head-heavy" : "more head-light"));
      var p = dw * 1 + db * 1.4, s = "Racket B is " + parts.join(" and ") + " than racket A. ";
      if (Math.abs(p) < 4) s += "That is a small change: they should feel quite similar to swing.";
      else if (p > 0) s += "Expect B to hit a little harder on smashes and feel more solid, but slower in fast exchanges at the net and harder on the arm.";
      else s += "Expect B to feel quicker and easier to control at the net, with a little less free power on smashes.";
      return s;
    }
    function rbRender() {
      ["A", "B"].forEach(function (k) {
        var r = RBS[k], box = $('.rb-r[data-r="' + k + '"]', rbEl);
        $$("input", box).forEach(function (i) { if (document.activeElement !== i) i.value = r[i.dataset.f]; });
        $("#rb-wo-" + k).textContent = r.w + " g"; $("#rb-bo-" + k).textContent = r.b + " mm";
        $$(".rb-shape .opt", box).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === r.s ? "true" : "false"); });
      });
      rbDraw();
      rbTxt.innerHTML = ["A", "B"].map(function (k) {
        var r = RBS[k], bb = bBand(r.b);
        return '<div class="rb-res"><h3><i class="rb-dot rb-' + k.toLowerCase() + '"></i>Racket ' + k + ": " + bb[0] + ", " + wBand(r.w) + "</h3><p>" + r.w + " g, balance " + r.b + " mm (" + bb[1] + "), " + r.s + " shape. Suits: " + rbSuits(r) + "</p>" + rbBars(rbFeel(r)) + "</div>";
      }).join("") + '<p class="rb-cmp">' + rbCmp() + "</p>";
      store.set("pp-rb", RBS);
    }
    $$(".rb-r", rbEl).forEach(function (box) {
      var k = box.dataset.r;
      $$("input", box).forEach(function (i) {
        i.addEventListener("input", function () {
          var v = parseInt(i.value, 10); if (isNaN(v)) return;
          RBS[k][i.dataset.f] = rbClamp(v, parseInt(i.min, 10), parseInt(i.max, 10)); rbRender();
        });
        i.addEventListener("change", function () { rbRender(); i.value = RBS[k][i.dataset.f]; });
      });
      $$(".rb-shape .opt", box).forEach(function (b) { b.addEventListener("click", function () { RBS[k].s = b.dataset.v; rbRender(); }); });
      $$("[data-p]", box).forEach(function (b) { b.addEventListener("click", function () { var p = RBP[b.dataset.p]; RBS[k] = { w: p[0], b: p[1], s: p[2] }; rbRender(); }); });
    });
    $("#rb-copy").addEventListener("click", function () {
      var t = ["A", "B"].map(function (k) { var r = RBS[k]; return "Racket " + k + ": " + r.w + " g, " + r.b + " mm (" + bBand(r.b)[1] + "), " + r.s; }).join("\n") + "\n" + rbCmp() + "\nhttps://padelglassbox.com/racket-balance";
      if (navigator.clipboard) navigator.clipboard.writeText(t).then(function () { toast("Copied"); }, function () { toast("Couldn't copy"); }); else toast("Couldn't copy");
    });
    rbRender();
  }

  /* ---------- round robin (fixed pairs) ---------- */
  var rr = $("#rr-setup");
  if (rr) (function () {
    var esc = function (x) { return String(x).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
    var FMT = { set: { max: 7, note: "Enter games won, for example 6-3 or 7-6. Draws aren't possible." }, race: { max: 4, note: "First pair to 4 games wins, for example 4-2. Quick enough for big groups." }, free: { max: 99, note: "Play for a set time and enter the games or points each pair won. Draws count." } };
    var cfg = store.get("pp-rr-cfg", { fmt: "set", pts: "w" }), R = store.get("pp-rr", null);
    var namesEl = $("#rr-names"), courtsEl = $("#rr-courts"), legsEl = $("#rr-legs"), err = $("#rr-err");
    var parse = function () { return namesEl.value.split(/\n/).map(function (x) { return x.trim(); }).filter(Boolean).slice(0, 40); };
    var sync = function () {
      $$("[data-rr] button", rr).forEach(function (b) { var g = b.parentNode.dataset.rr; b.setAttribute("aria-pressed", String(cfg[g] === b.dataset.v)); });
      $("#rr-fmt-note").textContent = FMT[cfg.fmt].note;
      var n = parse().length, m = n * (n - 1) / 2;
      $("#rr-count").textContent = n ? n + " pair" + (n === 1 ? "" : "s") + (n >= 3 ? ": " + m + " matches over " + (n % 2 ? n : n - 1) + " rounds" + (legsEl.value === "2" ? " (twice that if you play each pair twice)" : "") : ", add at least 3") : "";
    };
    $$("[data-rr]", rr).forEach(function (g) { choose(g, function (v) { cfg[g.dataset.rr] = v; store.set("pp-rr-cfg", cfg); sync(); }); });
    namesEl.addEventListener("input", sync); legsEl.addEventListener("change", sync);
    $("#rr-demo").addEventListener("click", function () { namesEl.value = ["Sam & Priya", "Omar & Lucia", "Ben & Aisha", "Marta & Jon", "Leo & Fatima", "Chris & Noor"].join("\n"); sync(); });
    // circle method: fix team 0, rotate the rest
    var schedule = function (n, legs) {
      var ids = []; for (var i = 0; i < n; i++) ids.push(i);
      if (n % 2) ids.push(-1);
      var k = ids.length, rounds = [];
      for (var r = 0; r < k - 1; r++) {
        var ms = [], rest = [];
        for (var j = 0; j < k / 2; j++) {
          var a = ids[j], b = ids[k - 1 - j];
          if (a < 0 || b < 0) { rest.push(a < 0 ? b : a); continue; }
          ms.push(r % 2 && j === 0 ? { a: b, b: a, sa: null, sb: null } : { a: a, b: b, sa: null, sb: null });
        }
        rounds.push({ m: ms, rest: rest });
        ids = [ids[0]].concat([ids[k - 1]], ids.slice(1, k - 1));
      }
      if (legs === 2) rounds = rounds.concat(rounds.map(function (x) { return { m: x.m.map(function (y) { return { a: y.b, b: y.a, sa: null, sb: null }; }), rest: x.rest.slice() }; }));
      return rounds;
    };
    var done = function (m) { return m.sa !== null && m.sb !== null; };
    var table = function () {
      var P = R.names.map(function (n, i) { return { i: i, name: n, p: 0, w: 0, d: 0, l: 0, gf: 0, ga: 0 }; });
      R.rounds.forEach(function (r) { r.m.forEach(function (m) {
        if (!done(m)) return; var A = P[m.a], B = P[m.b]; A.p++; B.p++; A.gf += m.sa; A.ga += m.sb; B.gf += m.sb; B.ga += m.sa;
        if (m.sa > m.sb) { A.w++; B.l++; } else if (m.sb > m.sa) { B.w++; A.l++; } else { A.d++; B.d++; }
      }); });
      var key = function (x) { return R.pts === "3" ? x.w * 3 + x.d : x.w + x.d * 0.5; };
      var h2h = function (x, y) { var s = 0; R.rounds.forEach(function (r) { r.m.forEach(function (m) { if (!done(m)) return; if (m.a === x.i && m.b === y.i) s += m.sa - m.sb; if (m.a === y.i && m.b === x.i) s += m.sb - m.sa; }); }); return s; };
      P.sort(function (x, y) { return key(y) - key(x) || (y.gf - y.ga) - (x.gf - x.ga) || y.gf - x.gf || h2h(y, x) || x.i - y.i; });
      P.key = key; return P;
    };
    var draw = function () {
      var P = table(), any = P.some(function (x) { return x.p; }), total = 0, played = 0;
      R.rounds.forEach(function (r) { r.m.forEach(function (m) { total++; if (done(m)) played++; }); });
      $("#rr-board").innerHTML = "<h2>Standings</h2>" + (any ? "" : "<p>Enter the games after each match. The table updates as you type.</p>") +
        '<table><thead><tr><th>#</th><th>Pair</th><th class="num">P</th><th class="num">W</th>' + (R.fmt === "free" ? '<th class="num">D</th>' : "") + '<th class="num">L</th><th class="num">+/-</th>' + (R.pts === "3" ? '<th class="num">Pts</th>' : "") + "</tr></thead><tbody>" +
        P.map(function (x, k) { var gd = x.gf - x.ga; return '<tr class="' + (k === 0 && any ? "top" : "") + '"><td>' + (k + 1) + "</td><td>" + esc(x.name) + '</td><td class="num">' + x.p + '</td><td class="num">' + (R.pts === "3" ? x.w : "<b>" + x.w + "</b>") + "</td>" + (R.fmt === "free" ? '<td class="num">' + x.d + "</td>" : "") + '<td class="num">' + x.l + '</td><td class="num">' + (gd > 0 ? "+" : "") + gd + "</td>" + (R.pts === "3" ? '<td class="num"><b>' + P.key(x) + "</b></td>" : "") + "</tr>"; }).join("") + "</tbody></table>" +
        '<p style="margin:12px 0 0;font-size:.88rem">' + played + " of " + total + " matches played. " + (played === total && any ? "<b>" + esc(P[0].name) + "</b> top the table. Play a final with the <a href=\"score.html\" style=\"color:#e8f84a\">score keeper</a>?" : "Sorted by " + (R.pts === "3" ? "points" : "wins") + ", then game difference, then games won, then head-to-head.") + "</p>";
      var a = $("#rr-board a"); if (a && location.protocol !== "file:") a.setAttribute("href", "/score");
    };
    var nm = function (i) { return esc(R.names[i]); };
    var drawList = function () {
      var html = "", mx = FMT[R.fmt].max;
      R.rounds.forEach(function (r, ri) {
        var all = r.m.every(done);
        html += '<div class="card round"><h3>Round ' + (ri + 1) + "<small>" + (all ? "Done" : r.m.length + " match" + (r.m.length === 1 ? "" : "es")) + "</small></h3>";
        r.m.forEach(function (m, mi) {
          var slot = Math.floor(mi / R.courts), ct = (mi % R.courts) + 1;
          var lab = R.courts < r.m.length ? "Slot " + (slot + 1) + " · Court " + ct : "Court " + ct;
          var cls = done(m) ? (m.sa > m.sb ? " won-a" : m.sb > m.sa ? " won-b" : "") : "";
          html += '<div class="match' + cls + '"><span class="ct">' + lab + "</span>" +
            '<div class="pair a"><input type="number" min="0" max="' + mx + '" inputmode="numeric" aria-label="Games for ' + nm(m.a) + '" data-r="' + ri + '" data-m="' + mi + '" data-s="a" value="' + (m.sa === null ? "" : m.sa) + '"><span>' + nm(m.a) + "</span></div>" +
            '<span class="vs">vs</span><div class="pair b"><span>' + nm(m.b) + '</span><input type="number" min="0" max="' + mx + '" inputmode="numeric" aria-label="Games for ' + nm(m.b) + '" data-r="' + ri + '" data-m="' + mi + '" data-s="b" value="' + (m.sb === null ? "" : m.sb) + '"></div></div>';
        });
        if (r.rest.length) html += '<p class="rest">Resting: ' + r.rest.map(nm).join(", ") + "</p>";
        html += "</div>";
      });
      $("#rr-list").innerHTML = html;
      var tm = 0; R.rounds.forEach(function (r) { tm += r.m.length; });
      $("#rr-sum").textContent = R.names.length + " pairs · " + R.rounds.length + " rounds · " + tm + " matches · " + R.courts + " court" + (R.courts === 1 ? "" : "s");
      draw();
    };
    var show = function (live) { rr.hidden = live; $("#rr-live").hidden = !live; $(".gen").classList.toggle("live", live); };
    $("#rr-list").addEventListener("input", function (ev) {
      var t = ev.target; if (!t.dataset || t.dataset.s === undefined) return;
      var m = R.rounds[+t.dataset.r].m[+t.dataset.m], v = t.value === "" ? null : Math.max(0, Math.min(FMT[R.fmt].max, Math.round(+t.value)));
      m["s" + t.dataset.s] = v;
      var row = t.parentNode.parentNode; row.classList.remove("won-a", "won-b");
      if (done(m)) { if (m.sa > m.sb) row.classList.add("won-a"); else if (m.sb > m.sa) row.classList.add("won-b"); }
      var r = R.rounds[+t.dataset.r], sm = row.parentNode.querySelector("h3 small"); if (sm) sm.textContent = r.m.every(done) ? "Done" : r.m.length + " match" + (r.m.length === 1 ? "" : "es");
      store.set("pp-rr", R); draw();
    });
    $("#rr-start").addEventListener("click", function () {
      var names = parse(), courts = Math.round(+courtsEl.value) || 1; err.textContent = "";
      if (names.length < 3) { err.textContent = "Add at least 3 pairs, one per line."; return; }
      if (names.length > 16) { err.textContent = "This tool handles up to 16 pairs."; return; }
      courts = Math.max(1, Math.min(courts, 8, Math.floor(names.length / 2)));
      R = { names: names, courts: courts, fmt: cfg.fmt, pts: cfg.pts, rounds: schedule(names.length, +legsEl.value) };
      store.set("pp-rr", R); show(true); drawList();
      $("#rr-live").scrollIntoView({ behavior: "smooth", block: "start" });
    });
    $("#rr-new").addEventListener("click", function () {
      if (!confirm("Start a new round robin? The current scores will be cleared.")) return;
      namesEl.value = R.names.join("\n"); R = null; store.set("pp-rr", null); show(false); sync();
    });
    $("#rr-copy").addEventListener("click", function () {
      var P = table(), txt = "Round robin standings\n" + P.map(function (x, k) { return (k + 1) + ". " + x.name + "  W" + x.w + (R.fmt === "free" ? " D" + x.d : "") + " L" + x.l + "  games " + x.gf + "-" + x.ga + (R.pts === "3" ? "  " + P.key(x) + " pts" : ""); }).join("\n") + "\n\nResults\n";
      R.rounds.forEach(function (r, ri) { r.m.forEach(function (m) { if (done(m)) txt += "R" + (ri + 1) + ": " + R.names[m.a] + " " + m.sa + "-" + m.sb + " " + R.names[m.b] + "\n"; }); });
      txt += "\nMade with padelglassbox.com/round-robin";
      if (navigator.clipboard) navigator.clipboard.writeText(txt).then(function () { toast("Copied"); }, function () { toast("Couldn't copy"); }); else toast("Couldn't copy");
    });
    sync();
    if (R && R.rounds) { show(true); drawList(); }
  })();

  /* ---------- padel shoes finder ---------- */
  var sh = $("#shoe");
  if (sh) (function () {
    var A = store.get("pp-shoe", {}), out = $("#shoe-out");
    var SOLE = {
      sand: ["Herringbone", "Your courts are sandy, so look for a full zig-zag (herringbone) sole. The grooves let the sand through, so you can stop and turn without sliding too far."],
      low: ["Omni or hybrid", "On courts with little sand, a herringbone sole can feel too sticky or skate on the turf. An omni sole (small studs) or a hybrid grips better here."],
      mix: ["Hybrid", "You play on different courts, so a hybrid sole (zig-zag on the outside, studs in the middle) is the safest all-round choice."],
      dk: ["Herringbone or hybrid", "Most padel courts are artificial grass with sand, so herringbone is the usual pick. If you aren't sure, a hybrid sole copes with most courts. Look at the court surface next time you play."]
    };
    var render = function () {
      $$(".sh-q", sh).forEach(function (q) { $$("button", q).forEach(function (b) { b.setAttribute("aria-pressed", String(A[q.dataset.q] === b.dataset.v)); }); });
      var left = ["court", "often", "now", "feel"].filter(function (k) { return !A[k]; }).length;
      if (!A.court) { out.innerHTML = "<h2>Your shoe match</h2><p>Start with your courts: the surface decides the sole.</p>"; return; }
      var s = SOLE[A.court], tips = [];
      if (A.now === "run") tips.push("Swap your running shoes before your next game. They are made for going forward, with little side support, so it is easy to slip or roll an ankle.");
      if (A.now === "ten") tips.push("Tennis shoes are OK to start. If you play every week, padel shoes will grip the turf better.");
      if (A.now === "none") tips.push("For a first try, tennis shoes are fine. Buy padel shoes once you know you'll keep playing.");
      if (A.feel === "grip") tips.push(A.now === "pad" ? "Slipping in padel shoes often means a worn sole, or a sole that doesn't match the court. Check the wear list below." : "More grip is the main reason to buy padel shoes. Match the sole to the court.");
      if (A.feel === "soft" || A.often === "3") tips.push("Look for more cushioning in the heel and forefoot. The more you play, the more it matters.");
      if (A.feel === "stab") tips.push("Choose a shoe that feels stable through the middle of the foot, with a firm heel. If your ankle keeps rolling, see a physio.");
      var life = A.often === "3" ? "about every 4 months" : A.often === "2" ? "about every 4 to 6 months" : A.often === "1" ? "after a year or more" : "about every 4 to 6 months if you play weekly";
      out.innerHTML = '<span class="pill b">Look for</span><h2 style="margin-top:8px">' + s[0] + "</h2>" + '<div class="sole-mini">' + (A.court === "sand" ? window.SOLES.herring : A.court === "low" ? window.SOLES.omni : window.SOLES.hybrid) + "</div><p>" + s[1] + "</p>" +
        (tips.length ? '<ul class="b-why">' + tips.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>" : "") +
        "<p><b>Replace them:</b> " + life + ", or sooner if the sole is worn smooth.</p>" +
        (left ? '<p class="wr-src">' + left + " more question" + (left === 1 ? "" : "s") + " for better tips.</p>" : '<p class="wr-src">General guidance from padel shoe guides, not medical advice.</p>');
    };
    $$(".sh-q", sh).forEach(function (q) { $$("button", q).forEach(function (b) { b.addEventListener("click", function () { A[q.dataset.q] = b.dataset.v; store.set("pp-shoe", A); render(); }); }); });
    $("#shoe-reset").addEventListener("click", function () { A = {}; store.set("pp-shoe", A); render(); });
    render();
    var wl = $("#shoe-wear"), wv = $("#shoe-wv");
    if (wl) wl.addEventListener("change", function () {
      var sc = 0, n = 0; $$("input", wl).forEach(function (c) { if (c.checked) { sc += +c.dataset.w; n++; } });
      wv.className = "shoe-wv" + (sc >= 3 ? " bad" : sc ? " mid" : "");
      wv.textContent = !n ? "Tick anything that sounds like your shoes." : sc >= 3 ? "Time for new shoes. Worn soles and flat cushioning make slips and sore legs more likely." : "Not yet, but keep an eye on them. Check again in a few weeks.";
    });
  })();
  /* ---------- padel calories calculator ---------- */
  var cal = $("#cal");
  if (cal) (function () {
    var C = window.CAL || {}, S = store.get("pp-cal", { w: 75, unit: "kg", t: 90, lv: "club", s: 2 });
    var wEl = $("#cal-w"), tEl = $("#cal-t"), sEl = $("#cal-s"), out = $("#cal-out");
    wEl.value = S.w; tEl.value = S.t; sEl.value = S.s;
    var kcal = function (met, kg, min) { return met * 3.5 * kg / 200 * min; };
    var r10 = function (x) { return Math.round(x / 5) * 5; };
    var render = function () {
      $$("[data-cal] button", cal).forEach(function (b) { b.setAttribute("aria-pressed", String(S[b.parentNode.dataset.cal] === b.dataset.v)); });
      $("#cal-tv").textContent = S.t + " min"; $("#cal-sv").textContent = S.s;
      $("#cal-lv-note").textContent = "Uses " + C[S.lv][1] + " METs. " + C[S.lv][2] + ".";
      var w = +S.w, kg = S.unit === "lb" ? w / 2.20462 : w;
      if (!(kg >= 25 && kg <= 200)) { out.innerHTML = "<h2>Your estimate</h2><p>Enter a body weight between " + (S.unit === "lb" ? "55 and 440 lb" : "25 and 200 kg") + ".</p>"; return; }
      var met = C[S.lv][1], one = kcal(met, kg, S.t), hr = kcal(met, kg, 60), wk = one * S.s;
      var age = +S.age, ht = +S.h, rmr = 0;
      if ((S.sex === "m" || S.sex === "f") && age >= 18 && age <= 95 && ht >= 120 && ht <= 220)
        rmr = S.sex === "m" ? 66.473 + 5.0033 * ht + 13.7516 * kg - 6.755 * age : 655.0955 + 1.8496 * ht + 9.5634 * kg - 4.6756 * age;
      var rest = rmr ? rmr / 1440 * S.t : kcal(1, kg, S.t), act = Math.max(0, one - rest);
      var rml = rmr ? rmr / 1440 / 5 / kg * 1000 : 3.5, cmet = met * 3.5 / rml;
      var personal = rmr ? "<p><b>For you:</b> your estimated resting rate is about " + (Math.round(rmr / 10) * 10).toLocaleString("en-GB") + " kcal a day, so this game is about <b>" + cmet.toFixed(1) + " corrected METs</b>: " + (cmet >= 6 ? "vigorous" : cmet >= 3 ? "moderate" : "light") + " exercise for your body" + (Math.abs(cmet - met) >= 0.3 ? " (standard value " + met + ")" : "") + ".</p>" : '<p class="muted">Add sex, age and height (optional, above) for a personal resting rate and intensity.</p>';
      var vig = met >= 6, mins = S.t * S.s, eq = vig ? mins * 2 : mins, pct = Math.round(eq / 150 * 100);
      var bars = ["easy", "club", "hard"].map(function (k) { var v = kcal(C[k][1], kg, S.t), mx = kcal(C.hard[1], kg, S.t); return "<dt>" + C[k][0] + "</dt><dd>" + r10(v) + ' kcal<div class="meter"><i style="width:' + Math.round(v / mx * 100) + '%"></i></div></dd>'; }).join("");
      out.innerHTML = '<span class="pill b">' + C[S.lv][0] + " · " + S.t + " min</span>" +
        '<p class="cal-big"><b>' + r10(one) + "</b> kcal total</p><p><b>Active calories (what most watches show):</b> about " + r10(act) + " kcal.</p><p>About " + r10(hr * 0.85) + " to " + r10(hr * 1.15) + " kcal per hour for you at this effort, give or take.</p>" +
        personal + '<dl class="spec">' + bars + "</dl>" +
        (window.CAL_VS ? "<p><b>Same time in other sports:</b> " + window.CAL_VS.map(function (x) { return x[0].toLowerCase() + " about " + r10(kcal(x[1], kg, S.t)) + " kcal"; }).join(", ") + '. <a href="#vs-sports">See the table</a>.</p>' : "") +
        "<p><b>Each week:</b> about " + (Math.round(wk / 50) * 50).toLocaleString("en-GB") + " kcal from " + S.s + " session" + (S.s > 1 ? "s" : "") + " (" + mins + " min, " + (vig ? "vigorous" : "moderate") + ").</p>" +
        "<p><b>Weekly activity target:</b> " + pct + "% of the NHS and WHO minimum" + (vig ? " (vigorous minutes count double)" : "") + ".</p>" +
        '<div class="meter"><i style="width:' + Math.min(100, pct) + '%"></i></div>' +
        '<div class="btns" style="margin-top:16px"><button class="btn lime sm" type="button" id="cal-copy">Copy result</button></div>' +
        '<p class="wr-src">Estimate based on tennis METs from the Compendium of Physical Activities. Not medical advice.</p>';
      $("#cal-copy").addEventListener("click", function () {
        var txt = "Padel calories: about " + r10(one) + " kcal for " + S.t + " min (" + C[S.lv][0].toLowerCase() + "), about " + (Math.round(wk / 50) * 50) + " kcal a week. padelglassbox.com/padel-calories";
        if (navigator.clipboard) navigator.clipboard.writeText(txt).then(function () { toast("Copied"); }, function () { toast("Couldn't copy"); }); else toast("Couldn't copy");
      });
    };
    var goal = $("#cal-goal"), gout = $("#cal-goal-out");
    var goalR = function () {
      if (!goal || !gout) return;
      var w = +S.w, kg = S.unit === "lb" ? w / 2.20462 : w, g = +goal.value;
      $$("#cal-goal-q button").forEach(function (b) { b.setAttribute("aria-pressed", String(+b.dataset.v === g)); });
      if (!(kg >= 25 && kg <= 200) || !(g >= 50 && g <= 3000)) { gout.innerHTML = "<p>Enter a weight above and a number from 50 to 3,000 kcal.</p>"; return; }
      var fm = function (m) { m = Math.round(m / 5) * 5; return m >= 60 ? Math.floor(m / 60) + " h" + (m % 60 ? " " + (m % 60) + " min" : "") : m + " min"; };
      gout.innerHTML = '<h2>' + g.toLocaleString("en-GB") + " kcal at " + Math.round(kg) + ' kg</h2><dl class="spec">' + ["easy", "club", "hard"].map(function (k) {
        return "<dt>" + C[k][0] + "</dt><dd>about " + fm(g / kcal(C[k][1], kg, 1)) + " (" + fm(g / kcal(C[k][1] - 1, kg, 1)) + " for active calories)</dd>"; }).join("") + "</dl>";
    };
    if (goal) {
      if (S.goal) goal.value = S.goal;
      goal.addEventListener("input", function () { S.goal = goal.value; store.set("pp-cal", S); goalR(); });
      $$("#cal-goal-q button").forEach(function (b) { b.addEventListener("click", function () { goal.value = b.dataset.v; S.goal = goal.value; store.set("pp-cal", S); goalR(); }); });
    }
    var swOut = $("#cal-swap-out"), swG = "all";
    var swapR = function () {
      if (!swOut || !window.CAL_EV) return;
      var w = +S.w, kg = S.unit === "lb" ? w / 2.20462 : w, met = C[S.lv][1];
      $$("#cal-swap-g button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.v === swG)); });
      if (!(kg >= 25 && kg <= 200)) { swOut.innerHTML = "<p>Enter your weight in the calculator above.</p>"; return; }
      var fm = function (m) { m = Math.round(m / 5) * 5; return m >= 60 ? Math.floor(m / 60) + " h" + (m % 60 ? " " + (m % 60) + " min" : "") : m + " min"; };
      var one = kcal(met, kg, S.t), list = window.CAL_EV.filter(function (x) { return swG === "all" || x[2] === swG; });
      var mx = Math.max.apply(null, list.map(function (x) { return met / x[1] * S.t; }));
      swOut.innerHTML = "<h2>" + S.t + " min of padel (" + C[S.lv][0].toLowerCase() + ") = about " + r10(one) + " kcal</h2><p class=\"muted\">To burn the same at " + Math.round(kg) + " kg you would need:</p><dl class=\"spec\">" +
        list.map(function (x) { var m = met / x[1] * S.t; return "<dt>" + x[0] + "</dt><dd>" + fm(m) + (m < S.t ? " (shorter)" : m > S.t ? " (longer)" : "") + '<div class="meter"><i style="width:' + Math.round(m / mx * 100) + '%"></i></div></dd>'; }).join("") + "</dl>" +
        '<p class="wr-src">Total calories, 2024 Compendium of Physical Activities METs; padel uses our tennis-based estimate. Rounded to 5 minutes.</p>';
    };
    $$("#cal-swap-g button").forEach(function (b) { b.addEventListener("click", function () { swG = b.dataset.v; swapR(); }); });
    var wlOut = $("#cal-wl-out"), wlF = +(S.wlf || 0);
    var wlR = function () {
      if (!wlOut) return;
      var w = +S.w, kg = S.unit === "lb" ? w / 2.20462 : w, met = C[S.lv][1];
      $$("#cal-wl-f button").forEach(function (b) { b.setAttribute("aria-pressed", String(+b.dataset.v === wlF)); });
      if (!(kg >= 25 && kg <= 200)) { wlOut.innerHTML = "<p>Enter your weight in the calculator above.</p>"; return; }
      var r50 = function (x) { return (Math.round(x / 50) * 50).toLocaleString("en-GB"); };
      var one = kcal(met - 1, kg, S.t), pad = one * S.s, food = wlF * 7, tot = pad + food, plan = 4200;
      var pct = Math.round(tot / plan * 100), padPct = Math.round(pad / plan * 100), need = Math.ceil(plan / one);
      var mins = S.t * S.s, vig = met >= 6, eq = vig ? mins * 2 : mins;
      wlOut.innerHTML = "<h2>About " + r50(tot) + " kcal a week</h2>" +
        '<dl class="spec"><dt>From padel (' + S.s + " × " + S.t + " min, " + C[S.lv][0].toLowerCase() + ")</dt><dd>about " + r50(pad) + ' extra kcal<div class="meter"><i style="width:' + Math.min(100, padPct) + '%"></i></div></dd>' +
        "<dt>From eating less</dt><dd>" + (food ? "about " + food.toLocaleString("en-GB") + " kcal" : "nothing yet: pick an option above") + '<div class="meter"><i style="width:' + Math.min(100, Math.round(food / plan * 100)) + '%"></i></div></dd></dl>' +
        "<p><b>Against the NHS plan</b> of about 600 kcal a day less (4,200 a week): you cover about <b>" + pct + "%</b>" + (pct >= 100 ? ", the full gap." : ". Padel alone covers " + padPct + "%.") + "</p>" +
        "<p>To cover the whole gap with padel alone you would need about <b>" + need + " sessions a week</b> like this one" + (need > 7 ? ", which is more than one a day: eating a little less is the realistic part" : "") + ".</p>" +
        "<p><b>Activity target:</b> " + mins + " min a week = " + Math.round(eq / 150 * 100) + "% of the NHS and WHO minimum" + (vig ? " (vigorous minutes count double)" : "") + ".</p>" +
        '<p class="wr-src">Active calories (total minus resting), padel at our tennis-based METs. General NHS advice: a safe pace is 0.5 to 1 kg a week. An estimate, not medical advice.</p>';
    };
    $$("#cal-wl-f button").forEach(function (b) { b.addEventListener("click", function () { wlF = +b.dataset.v; S.wlf = wlF; store.set("pp-cal", S); wlR(); }); });
    var ageEl = $("#cal-age"), hEl = $("#cal-h");
    if (ageEl) { if (S.age) ageEl.value = S.age; ageEl.addEventListener("input", function () { S.age = ageEl.value; save(); }); }
    if (hEl) { if (S.h) hEl.value = S.h; hEl.addEventListener("input", function () { S.h = hEl.value; save(); }); }
    var save = function () { store.set("pp-cal", S); render(); goalR(); swapR(); wlR(); };
    $$("[data-cal]", cal).forEach(function (g) { $$("button", g).forEach(function (b) { b.addEventListener("click", function () {
      var k = g.dataset.cal, v = b.dataset.v;
      if (k === "unit" && v !== S.unit && +S.w) { S.w = Math.round(v === "lb" ? S.w * 2.20462 : S.w / 2.20462); wEl.value = S.w; }
      S[k] = v; save(); }); }); });
    wEl.addEventListener("input", function () { S.w = wEl.value; save(); });
    tEl.addEventListener("input", function () { S.t = +tEl.value; save(); });
    sEl.addEventListener("input", function () { S.s = +sEl.value; save(); });
    if (S.sex === undefined) S.sex = "";
    render(); goalR(); swapR(); wlR();
  })();

  /* ---------- padel ladder tracker ---------- */
  var ld = $("#ld-setup");
  if (ld) (function () {
    var esc = function (x) { return String(x).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
    var cfg = store.get("pp-ld-cfg", { who: "pairs", range: "3", move: "swap" }), L = store.get("pp-ld", null), win = null;
    var namesEl = $("#ld-names"), err = $("#ld-err"), chEl = $("#ld-ch"), dfEl = $("#ld-df");
    var MOVE = { swap: "The winner and the loser swap places. Nobody else moves.", jump: "The winner takes the loser's place. The loser and everyone in between move down one." };
    var parse = function () { var seen = {}; return namesEl.value.split("\n").map(function (x) { return x.trim().slice(0, 60); }).filter(function (x) { if (!x || seen[x.toLowerCase()]) return false; seen[x.toLowerCase()] = 1; return true; }); };
    var sync = function () {
      $$("[data-ld] button", ld).forEach(function (b) { b.setAttribute("aria-pressed", String(cfg[b.parentNode.dataset.ld] === b.dataset.v)); });
      $("#ld-move-note").textContent = MOVE[cfg.move];
      var n = parse().length, w = cfg.who === "pairs" ? "pair" : "player";
      $("#ld-count").textContent = n ? n + " " + w + (n === 1 ? "" : "s") + (n < 4 ? ", add at least 4" : "") : "";
      namesEl.placeholder = cfg.who === "pairs" ? "Sam & Priya\nOmar & Lucia\nBen & Aisha\n..." : "Sam\nPriya\nOmar\n...";
    };
    $$("[data-ld]", ld).forEach(function (g) { choose(g, function (v) { cfg[g.dataset.ld] = v; store.set("pp-ld-cfg", cfg); sync(); }); });
    namesEl.addEventListener("input", sync);
    $("#ld-demo").addEventListener("click", function () { namesEl.value = (cfg.who === "pairs" ? ["Sam & Priya", "Omar & Lucia", "Ben & Aisha", "Marta & Jon", "Leo & Fatima", "Chris & Noor", "Ana & Raj", "Tom & Mei"] : ["Sam", "Priya", "Omar", "Lucia", "Ben", "Aisha", "Marta", "Jon"]).join("\n"); sync(); });
    var byId = function (id) { for (var i = 0; i < L.p.length; i++) if (L.p[i].id === id) return L.p[i]; };
    var pos = function (id) { return L.order.indexOf(id); };
    var fillSel = function () {
      var keep = chEl.value;
      chEl.innerHTML = L.order.slice(1).map(function (id) { return '<option value="' + id + '">' + (pos(id) + 1) + ". " + esc(byId(id).n) + "</option>"; }).join("");
      if (keep && pos(+keep) > 0) chEl.value = keep;
      fillDf();
    };
    var fillDf = function () {
      var c = pos(+chEl.value), rg = +L.range, keep = dfEl.value, opts = [];
      for (var i = Math.max(0, c - rg); i < c; i++) opts.push('<option value="' + L.order[i] + '">' + (i + 1) + ". " + esc(byId(L.order[i]).n) + "</option>");
      dfEl.innerHTML = opts.reverse().join("");
      if (keep && opts.join("").indexOf('value="' + keep + '"') > -1) dfEl.value = keep;
    };
    chEl.addEventListener("change", fillDf);
    var draw = function () {
      var w = L.who === "pairs" ? "pairs" : "players";
      $("#ld-sum").textContent = L.order.length + " " + w + " · challenge up to " + (L.range === "99" ? "anyone above" : L.range + " places") + " · " + L.h.length + " match" + (L.h.length === 1 ? "" : "es");
      $("#ld-board").innerHTML = "<h2>The ladder</h2><table><thead><tr><th>#</th><th>" + (L.who === "pairs" ? "Pair" : "Player") + '</th><th class="num">W-L</th><th class="num">Last move</th></tr></thead><tbody>' +
        L.order.map(function (id, i) { var x = byId(id), mv = x.mv || 0; return "<tr" + (i === 0 ? ' class="top"' : "") + "><td>" + (i + 1) + "</td><td>" + esc(x.n) + '</td><td class="num">' + x.w + "-" + x.l + '</td><td class="num ld-mv' + (mv > 0 ? " up" : mv < 0 ? " dn" : "") + '">' + (mv > 0 ? "▲" + mv : mv < 0 ? "▼" + (-mv) : "–") + "</td></tr>"; }).join("") + "</tbody></table>" +
        (L.h.length ? "" : "<p style=\"margin-top:12px\">Record the first challenge to start moving the ladder.</p>");
      $("#ld-hist").innerHTML = L.h.length ? L.h.slice().reverse().map(function (m) { return "<li><b>" + esc(m.wn) + "</b> beat " + esc(m.ln) + (m.sc ? " (" + esc(m.sc) + ")" : "") + '<span class="muted"> · ' + (m.up ? "moved up to #" + (m.to + 1) : "no change") + " · " + m.d + "</span></li>"; }).join("") : '<li class="muted">No matches yet.</li>';
      fillSel();
    };
    var show = function (live) { ld.hidden = live; $("#ld-live").hidden = !live; $(".gen").classList.toggle("live", live); };
    var save = function () { store.set("pp-ld", L); draw(); };
    $("#ld-start").addEventListener("click", function () {
      var names = parse(); err.textContent = "";
      if (names.length < 4) { err.textContent = "Add at least 4 names, one per line."; return; }
      if (names.length > 40) { err.textContent = "This tool handles up to 40 names."; return; }
      L = { who: cfg.who, range: cfg.range, move: cfg.move, p: names.map(function (n, i) { return { id: i + 1, n: n, w: 0, l: 0, mv: 0 }; }), h: [], snap: [] };
      L.order = L.p.map(function (x) { return x.id; }); L.next = names.length + 1;
      show(true); save();
      $("#ld-live").scrollIntoView({ behavior: "smooth", block: "start" });
    });
    choose($("#ld-win"), function (v) { win = v; });
    $("#ld-save").addEventListener("click", function () {
      var re = $("#ld-rerr"), c = +chEl.value, d = +dfEl.value; re.textContent = "";
      if (!c || !d) { re.textContent = "Pick the challenger and who they challenged."; return; }
      if (!win) { re.textContent = "Pick who won."; return; }
      L.snap.push(JSON.stringify({ order: L.order, p: L.p })); if (L.snap.length > 30) L.snap.shift();
      var pc = pos(c), pd = pos(d), C = byId(c), Dd = byId(d), up = win === "c";
      var before = L.order.slice();
      if (up) {
        if (L.move === "swap") { L.order[pd] = c; L.order[pc] = d; }
        else { L.order.splice(pc, 1); L.order.splice(pd, 0, c); }
        C.w++; Dd.l++;
      } else { Dd.w++; C.l++; }
      L.p.forEach(function (x) { var b0 = before.indexOf(x.id), a0 = pos(x.id); if (b0 !== a0) x.mv = b0 - a0; });
      var dt = new Date();
      L.h.push({ wn: up ? C.n : Dd.n, ln: up ? Dd.n : C.n, sc: $("#ld-sc").value.trim().slice(0, 40), up: up, to: up ? pd : pd, d: dt.getDate() + " " + ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][dt.getMonth()] });
      $("#ld-sc").value = ""; win = null; $$("#ld-win button").forEach(function (b) { b.setAttribute("aria-pressed", "false"); });
      save(); toast(up ? C.n + " move up to #" + (pd + 1) : Dd.n + " hold their place");
    });
    $("#ld-undo").addEventListener("click", function () {
      if (!L.h.length || !L.snap.length) { toast("Nothing to undo"); return; }
      var s = JSON.parse(L.snap.pop()); L.order = s.order; L.p = s.p; L.h.pop(); save(); toast("Last result undone");
    });
    $("#ld-addb").addEventListener("click", function () {
      var a = $("#ld-add"), n = a.value.trim().slice(0, 60);
      if (!n) return;
      if (L.p.some(function (x) { return x.n.toLowerCase() === n.toLowerCase(); })) { toast("That name is already on the ladder"); return; }
      if (L.order.length >= 40) { toast("The ladder is full (40)"); return; }
      L.p.push({ id: L.next, n: n, w: 0, l: 0, mv: 0 }); L.order.push(L.next); L.next++; a.value = ""; save(); toast("Added at #" + L.order.length);
    });
    $("#ld-new").addEventListener("click", function () {
      if (!confirm("Start a new ladder? The current one will be cleared from this device.")) return;
      namesEl.value = L.order.map(function (id) { return byId(id).n; }).join("\n"); L = null; store.set("pp-ld", null); show(false); sync();
    });
    $("#ld-copy").addEventListener("click", function () {
      var txt = "Padel ladder\n" + L.order.map(function (id, i) { var x = byId(id); return (i + 1) + ". " + x.n + "  (" + x.w + "-" + x.l + ")"; }).join("\n") + "\n\nMade with padelglassbox.com/ladder";
      if (navigator.clipboard) navigator.clipboard.writeText(txt).then(function () { toast("Ladder copied"); }, function () { toast("Couldn't copy"); }); else toast("Couldn't copy");
    });
    sync();
    if (L && L.order) { show(true); draw(); }
  })();

  /* ---------- net rules checker ---------- */
  var nt = $("#nt");
  if (nt && window.NT) {
    var ntxt = $("#nt-txt"), nout = $("#nt-out"), nball = $("#nt-ball"), nring = $("#nt-ring");
    var nshow = function (k) {
      $$(".nt-q .opt", nt).forEach(function (o) { o.setAttribute("aria-pressed", o.dataset.v === k ? "true" : "false"); });
      var r = k && window.NT[k];
      nout.className = "result" + (r ? (r[0] === "lose" ? " fault" : r[0] === "let" ? " let" : " good") : "");
      if (!r) {
        nball.setAttribute("cx", 110); nball.setAttribute("cy", 132); nring.setAttribute("opacity", 0);
        ntxt.innerHTML = "<h2>Make the call</h2><p>Tap a situation and the verdict appears here.</p>"; return;
      }
      nball.setAttribute("cx", r[4][0]); nball.setAttribute("cy", r[4][1]);
      nring.setAttribute("cx", r[4][0]); nring.setAttribute("cy", r[4][1]); nring.setAttribute("opacity", 1);
      ntxt.innerHTML = "<h2>" + r[1] + "</h2><p>" + r[2] + "</p><p class=\"wr-src\">Based on " + r[3] + ".</p>";
    };
    $$(".nt-q .opt", nt).forEach(function (o) { o.addEventListener("click", function () { nshow(o.dataset.v); }); });
    $("#nt-reset").addEventListener("click", function () { nshow(null); });
  }

  /* ---------- reach over the net checker (/net-rules) ---------- */
  var ro = $("#ro");
  if (ro) {
    var rox = $("#ro-x"), rst = { b: "d", t: "n" };
    var rdraw = function () {
      var v = +rox.value, a = Math.abs(v), cx = 200 + v, c, h, p, s;
      $("#ro-xv").textContent = v === 0 ? "right above the net" : a + " cm " + (v < 0 ? "on your side" : "past the net");
      rox.setAttribute("aria-valuetext", $("#ro-xv").textContent);
      $("#ro-ball").setAttribute("cx", cx); $("#ro-arm").setAttribute("d", "M95 88L" + (cx - 6) + " 64");
      if (rst.t === "y") { c = "fault"; h = "You lose the point"; p = "Touching the net, a post or their court while the ball is in play loses the point, wherever you hit the ball."; s = "FIP rule 13.1(a)"; }
      else if (rst.b === "s") { c = "good"; h = "Legal shot"; p = v > 0 ? "The ball bounced on your side and went back over the net, so you may reach over to play it. You must hit it before it bounces again." : "The ball bounced on your side and you hit it there. Your swing may carry on over the net."; s = v > 0 ? "FIP rule 14.1(g)" : "FIP rules 13.1(a) and 13.1(f)"; }
      else if (v < 0) { c = "good"; h = "Legal shot"; p = "You hit the ball on your own side, so your swing may carry on over the net."; s = "FIP rules 13.1(a) and 13.1(f)"; }
      else if (v === 0) { c = "let"; h = "Too close to call"; p = "The ball must have crossed the net before you hit it. Right above the net, an umpire decides. In a friendly game, agree on the call or replay the point."; s = "FIP rule 13.1(f)"; }
      else { c = "fault"; h = "You lose the point"; p = "The ball had not crossed to your side yet. Wait for it, even if your racket can reach it."; s = "FIP rule 13.1(f)"; }
      if (rst.t === "a" && c === "good") { p += " Touching the net after the point has ended does not change the result."; s = s.replace("rule 14.1(g)", "rules 13.1(a) and 14.1(g)"); }
      $("#ro-out").className = "result " + c;
      $("#ro-txt").innerHTML = "<h2>" + h + "</h2><p>" + p + "</p><p class=\"wr-src\">Based on " + s + ".</p>";
    };
    rox.addEventListener("input", rdraw);
    $$("[data-ro]", ro).forEach(function (g) {
      $$(".opt", g).forEach(function (o) {
        o.addEventListener("click", function () {
          rst[g.dataset.ro] = o.dataset.v;
          $$(".opt", g).forEach(function (x) { x.setAttribute("aria-pressed", x === o ? "true" : "false"); });
          rdraw();
        });
      });
    });
    rdraw();
  }

  /* ---------- dropped racket / cap / ball checker (/net-rules) ---------- */
  var dr = $("#dr");
  if (dr && $("#dr-out")) {
    var dst = { w: "rs", p: "own" };
    var ddraw = function () {
      var w = dst.w, pl = dst.p, c, h, t, r;
      if (w === "rs") { c = "fault"; h = "You lose the point"; t = "If your racket leaves your hand or the wrist cord breaks during the point, your team loses the point at once, wherever the racket lands."; r = "FIP rule 13.1(r)"; }
      else if (w === "rt") { c = "fault"; h = "You lose the point"; t = "A ball hit with a thrown racket loses the point. Throwing the racket is also bad conduct under the FIP etiquette rules."; r = "FIP rule 13.1(m)"; if (pl !== "own") { t += " It also touched the net or their court, which loses the point on its own (13.1(a))."; r = "FIP rules 13.1(m) and 13.1(a)"; } }
      else if (w === "ob") {
        if (pl === "opp") { c = "good"; h = "Usually play on"; t = "A ball lying on their side does not stop the point. If your shot hits it, your shot still counts. Stop and replay only if that ball moves and gets in the way or is a danger."; r = "FIP rules 14.1(f) and 10.1(d)"; }
        else { c = "let"; h = "Let: replay the point"; t = "A ball from another court on your court is a let. Stop straight away: if you play on, you lose the right to the let."; r = "FIP rules 10.1(b) and 10.1(e)"; }
      }
      else if (pl === "own") {
        c = "good"; h = "Play on";
        t = (w === "pb" ? "A spare ball" : "Your cap or glasses") + " on your own side, touching nothing, has no FIP call, so keep playing and pick it up after the point. If it rolls across and puts an opponent off, it becomes a let (rule 11); a second time, the referee can give the point away.";
        r = "FIP rule 11 (no rule for an item that stays on your side: our fair call)";
      }
      else { c = "fault"; h = "You lose the point"; t = "Anything you wear or carry counts like your body. If it touches " + (pl === "net" ? "the net or a post" : "the other team's court") + " while the ball is in play, the point goes to them."; r = "FIP rule 13.1(a)"; }
      $("#dr-out").className = "result " + c;
      $("#dr-txt").innerHTML = "<h2>" + h + "</h2><p>" + t + "</p><p class=\"wr-src\">Based on " + r + ".</p>";
    };
    $$("[data-dr]", dr).forEach(function (g) {
      $$(".opt", g).forEach(function (o) {
        o.addEventListener("click", function () {
          dst[g.dataset.dr] = o.dataset.v;
          $$(".opt", g).forEach(function (x) { x.setAttribute("aria-pressed", x === o ? "true" : "false"); });
          ddraw();
        });
      });
    });
    ddraw();
  }

  /* ---------- out-of-court play checker ---------- */
  var oc = $("#oc");
  if (oc && window.OC) {
    var otxt = $("#oc-txt"), oout = $("#oc-out"), oball = $("#oc-ball"), oring = $("#oc-ring");
    var omode = store.get("pp-oc-mode", "y"), okey = null;
    if (omode !== "y" && omode !== "n") omode = "y";
    var orender = function () {
      $$("#oc-mode button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === omode ? "true" : "false"); });
      $$(".oc-q .opt", oc).forEach(function (o) { o.setAttribute("aria-pressed", o.dataset.v === okey ? "true" : "false"); });
      var d = okey && window.OC[okey], r = d && d[omode];
      oout.className = "result" + (r ? (r[0] === "lose" ? " fault" : r[0] === "let" ? " let" : " good") : "");
      if (!r) {
        oball.setAttribute("cx", 130); oball.setAttribute("cy", 130); oring.setAttribute("opacity", 0);
        otxt.innerHTML = "<h2>Make the call</h2><p>" + (omode === "y" ? "Court with out-of-court play. " : "Court without out-of-court play. ") + "Tap a situation and the verdict appears here.</p>"; return;
      }
      oball.setAttribute("cx", d.p[0]); oball.setAttribute("cy", d.p[1]);
      oring.setAttribute("cx", d.p[0]); oring.setAttribute("cy", d.p[1]); oring.setAttribute("opacity", 1);
      otxt.innerHTML = "<h2>" + r[1] + "</h2><p>" + r[2] + "</p><p class=\"wr-src\">Based on " + r[3] + ". Court: " + (omode === "y" ? "out-of-court play allowed" : "out-of-court play not allowed") + ".</p>";
    };
    $$("#oc-mode button").forEach(function (b) { b.addEventListener("click", function () { omode = b.dataset.v; store.set("pp-oc-mode", omode); orender(); }); });
    $$(".oc-q .opt", oc).forEach(function (o) { o.addEventListener("click", function () { okey = o.dataset.v; orender(); if (window.innerWidth < 860 && oout.scrollIntoView) oout.scrollIntoView({ behavior: "smooth", block: "center" }); }); });
    $("#oc-reset").addEventListener("click", function () { okey = null; orender(); });
    orender();
  }
  /* ---------- por 3 chase calculator (simple gravity model) ---------- */
  var rch = $("#rch");
  if (rch) {
    var RX = function (d) { return 260 - d * 24; }, RY = function (lat) { return 126 + lat * 24; };
    var rseg = function (id) { return +$("#" + id + " [aria-pressed='true']").dataset.v; };
    var rrun = function () {
      var d = +$("#rch-d").value, s = +$("#rch-s").value, p = +$("#rch-p").value, w = +$("#rch-w").value;
      var v = rseg("rch-v"), early = rseg("rch-t"), g = 9.81, L = 2, door = 0.6, reach = 1;
      var have = Math.sqrt(2 * p / g) + Math.sqrt(2 * (p - 0.5) / g) + early;
      var out = Math.hypot(w, L - door) - reach;
      var need = function (x) { return (Math.hypot(s, x - door) + out) / v; };
      var n = need(d), gap = have - n, far = 0, x;
      for (x = 1; x <= 9; x += 0.5) if (need(x) <= have) far = x;
      [["d", d], ["s", s], ["p", p], ["w", w]].forEach(function (a) { $("#rch-" + a[0] + "v").textContent = a[1] + " m"; });
      $("#rch-me").setAttribute("cx", RX(d)); $("#rch-me").setAttribute("cy", RY(s));
      $("#rch-ball").setAttribute("cx", RX(L)); $("#rch-ball").setAttribute("cy", RY(-w));
      $("#rch-path").setAttribute("d", "M" + RX(d) + " " + RY(s) + "L" + RX(door) + " 126L" + RX(L) + " " + RY(-w));
      $("#rch-out").className = "result " + (gap >= 0.25 ? "good" : gap >= 0 ? "let" : "fault");
      $("#rch-txt").innerHTML = "<h2>" + (gap >= 0.25 ? "You get there" : gap >= 0 ? "Only just" : "Too far this time") + "</h2><p>You have about <b>" + have.toFixed(1) + " s</b> and need about <b>" + n.toFixed(1) + " s</b>.</p><p>" +
        (far >= 9 ? "At this speed you could reach it from almost anywhere on your half." : far ? "From this far across, you can start up to <b>" + far + " m</b> from the net and still reach it." : "No start point this far from the side wall gets you there. Move closer to the wall, or start earlier.") + "</p>";
    };
    $$("input", rch).forEach(function (i) { i.addEventListener("input", rrun); });
    $$(".seg button", rch).forEach(function (b) { b.addEventListener("click", function () { $$("button", b.parentNode).forEach(function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); }); rrun(); }); });
    rrun();
  }
  var occ = $("#occ");
  if (occ) {
    var obox = $$("#occ-list input"), oco = $("#occ-out");
    var osaved = store.get("pp-occ", []);
    obox.forEach(function (b) { b.checked = osaved.indexOf(b.dataset.k) > -1; });
    var crender = function () {
      var on = obox.filter(function (b) { return b.checked; }).map(function (b) { return b.dataset.k; });
      store.set("pp-occ", on);
      var build = ["door", "zone", "high", "pad", "pole"], miss = build.filter(function (k) { return on.indexOf(k) < 0; });
      var club = on.indexOf("club") > -1, h, p, cls;
      if (!on.length) { cls = ""; h = "Court check"; p = "Tick what you can see at your court and the answer appears here."; }
      else if (!miss.length && club) { cls = " good"; h = "Out-of-court play is on"; p = "The court looks built for it and the club allows it. If the ball bounces in your court and goes out, chase it and hit it before the second bounce."; }
      else if (!miss.length) { cls = " let"; h = "Built for it: ask the club"; p = "The court looks right for out-of-court play. Check with the club or your opponents that it is allowed before you start."; }
      else if (club) { cls = " let"; h = "Allowed, but be careful"; p = "The club allows it, but " + miss.length + " of the FIP safety points " + (miss.length === 1 ? "is" : "are") + " not ticked. Only run out where the area is clear."; }
      else { cls = " fault"; h = "Probably not allowed"; p = miss.length + " of the 5 FIP court points " + (miss.length === 1 ? "is" : "are") + " missing. Treat it as a normal court: a ball that bounces in your court and leaves it wins the point for the other team."; }
      oco.className = "result" + cls;
      oco.innerHTML = "<h2>" + h + "</h2><p>" + p + "</p>" + (on.length ? "<p class=\"wr-src\">Next: try the call checker above with the matching court type.</p>" : "");
    };
    obox.forEach(function (b) { b.addEventListener("change", crender); });
    $("#occ-reset").addEventListener("click", function () { obox.forEach(function (b) { b.checked = false; }); crender(); });
    crender();
  }

  /* ---------- racket health check ---------- */
  var rc = $("#rc");
  if (rc) {
    var rcl = $("#rc-list"), rco = $("#rc-out"), rboxes = $$("input", rcl);
    var rsaved = store.get("pp-rc", []);
    rboxes.forEach(function (b, i) { b.checked = rsaved.indexOf(i) > -1; });
    var FIX = {
      tape: "Put on new protector tape: remove the old tape, clean and dry the frame, then apply the new strip from the middle outwards.",
      grip: "Fit a new overgrip. A slippery grip makes you squeeze harder, which tires your forearm.",
      cord: "Replace the wrist cord. If it breaks or you drop the racket during a point, your pair loses the point, and a flying racket can hurt someone.",
      heat: "Heat can soften the foam core. If it now feels different, that may not come back. From now on, keep it out of the car and the sun."
    };
    var rrender = function () {
      var on = rboxes.filter(function (b) { return b.checked; });
      store.set("pp-rc", rboxes.map(function (b, i) { return b.checked ? i : -1; }).filter(function (i) { return i > -1; }));
      var sc = 0, crack = false, inside = false, fixes = [];
      on.forEach(function (b) { sc += +b.dataset.w; if (b.dataset.c === "crack") crack = true; if (b.dataset.c === "in") inside = true; if (FIX[b.dataset.c] && fixes.indexOf(FIX[b.dataset.c]) < 0) fixes.push(FIX[b.dataset.c]); });
      var h, p, cls;
      if (!on.length) { cls = ""; h = "Your racket check"; p = "Tick what you notice and the verdict and fixes appear here. Nothing ticked? Your racket sounds healthy: keep up the care routine below."; }
      else if (crack || sc >= 4) { cls = " fault"; h = "Get it checked"; p = (crack ? "Cracks tend to grow, and they let water into the core. " : "Together these signs point to damage inside the racket. ") + "Play gently until a shop or the brand has looked at it, and check whether it is still under warranty. It may be time for a new racket."; }
      else if (inside || sc >= 2) { cls = " mid"; h = "Keep an eye on it"; p = "These can be early signs of wear inside the racket. Check the frame and faces closely for small cracks, and test it against a friend's racket. If it gets worse, have it checked."; }
      else { cls = " good"; h = "Quick fixes only"; p = "Nothing serious. A few small jobs will keep it in good shape."; }
      rco.className = "result" + cls;
      rco.innerHTML = "<h2>" + h + "</h2><p>" + p + "</p>" + (fixes.length ? '<ul class="b-why">' + fixes.map(function (f) { return "<li>" + f + "</li>"; }).join("") + "</ul>" : "") +
        (on.length ? '<p class="wr-src">General care guidance, not a substitute for a check by the shop or brand. Ready for a new one? Try the <a href="' + (location.protocol === "file:" ? "racket-finder.html" : "/racket-finder") + '" style="color:#e8f84a">racket finder</a>.</p>' : "");
    };
    rboxes.forEach(function (b) { b.addEventListener("change", rrender); });
    $("#rc-reset").addEventListener("click", function () { rboxes.forEach(function (b) { b.checked = false; }); rrender(); });
    rrender();
  }

  /* ---------- drills session planner ---------- */
  var drs = $("#dr-setup");
  if (drs && window.DRL) (function () {
    var esc = function (x) { return String(x).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
    var cfg = store.get("pp-dr-cfg", { who: "2", len: "30", lv: "b", focus: "mix" }), pb = store.get("pp-dr-pb", {});
    var by = {}; window.DRL.forEach(function (d) { by[d.id] = d; });
    var TIP = { b: "Keep it slow and steady. Aim for about 20 clean shots before you add movement.", i: "Add movement: get back to your spot after every shot.", a: "Add pressure: smaller targets, more pace, or no second chances." };
    var FN = { mix: "a bit of everything", cons: "keeping the ball in play", wall: "playing off the glass", net: "volleys at the net", over: "lobs and overheads", serve: "serve and return" };
    var fmt = function (s) { s = Math.max(0, Math.ceil(s)); return Math.floor(s / 60) + ":" + ("0" + (s % 60)).slice(-2); };
    var plan = [];
    var build = function () {
      var who = +cfg.who, len = +cfg.len, wu = len <= 30 ? 5 : 10;
      var ok = window.DRL.filter(function (d) { return d.who.indexOf(who) > -1 && d.f.indexOf("game") < 0; });
      var game = who > 1 && len >= 30 ? by.cards : null, gm = game ? (len >= 45 ? 10 : 6) : 0;
      var rest = len - wu - gm, bl = len <= 30 ? 5 : (cfg.lv === "a" ? 8 : 7), n = Math.max(1, Math.floor(rest / bl));
      var pri = ok.filter(function (d) { return cfg.focus !== "mix" && d.f.indexOf(cfg.focus) > -1; });
      var oth = ok.filter(function (d) { return pri.indexOf(d) < 0 && d.id !== "feet"; });
      var pick = [];
      if (cfg.focus === "mix") pick = oth.slice(0, n);
      else { var nf = Math.min(Math.ceil(n * 0.6), pri.length * 2), j = 0; for (var k = 0; k < nf; k++) pick.push(pri[k % pri.length]); while (pick.length < n && j < oth.length) pick.push(oth[j++]); }
      while (pick.length < n) pick.push(ok[pick.length % ok.length]);
      var mins = pick.map(function () { return Math.floor(rest / n); }), extra = rest - Math.floor(rest / n) * n;
      for (var x = 0; x < extra; x++) mins[x % n]++;
      plan = [{ id: "", n: "Warm-up", ph: "Warm up", t: wu * 60, d: "Easy jog, side steps and moving stretches, then soft mini rallies close to the net. Want a full routine? Use the warm-up timer." }];
      pick.forEach(function (d, i) { var again = pick.indexOf(d) < i; plan.push({ id: d.id, n: d.n + (again ? " (again)" : ""), ph: "Drill", t: mins[i] * 60, d: d.d + " " + TIP[cfg.lv], g: d.g }); });
      if (game) plan.push({ id: game.id, n: game.n, ph: "Game", t: gm * 60, d: game.d, g: game.g });
      var sum = { 1: "Just you", 2: "Two players", 4: "Four players" }[cfg.who] + ", " + len + " minutes, focus on " + FN[cfg.focus] + ".";
      $("#dr-sum").textContent = sum + (who === 4 ? " With four players, split into two pairs and use one half of the court each." : "");
      $("#dr-plan").innerHTML = "<h2>Your session</h2><p>" + esc(sum) + "</p><table><tbody>" + plan.map(function (b, i) { return '<tr><td>' + (i + 1) + "</td><td>" + esc(b.n) + '</td><td class="num"><b>' + Math.round(b.t / 60) + " min</b></td></tr>"; }).join("") + '</tbody></table><p style="margin-top:12px">Run it with the timer below.</p>';
      $("#dr-tot").textContent = len + " minute session";
      stop(); buildList(); go(0);
    };
    $$("[data-dr]", drs).forEach(function (g) {
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", String(cfg[g.dataset.dr] === b.dataset.v)); });
      choose(g, function (v) { cfg[g.dataset.dr] = v; store.set("pp-dr-cfg", cfg); build(); });
    });
    /* timer */
    var T = { i: 0, left: 0, run: false, snd: store.get("pp-dr-snd", "on") }, tick = null, ac = null, lock = null, list = $("#dr-list");
    var beep = function (f, d) {
      if (T.snd !== "on") return;
      try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); var o = ac.createOscillator(), g = ac.createGain(); o.frequency.value = f; o.connect(g); g.connect(ac.destination); g.gain.setValueAtTime(0.18, ac.currentTime); g.gain.exponentialRampToValueAtTime(0.001, ac.currentTime + d); o.start(); o.stop(ac.currentTime + d); } catch (e) {}
    };
    var wake = function (on) { try { if (on && navigator.wakeLock && !lock) navigator.wakeLock.request("screen").then(function (l) { lock = l; l.addEventListener("release", function () { lock = null; }); }, function () {}); else if (!on && lock) { lock.release(); lock = null; } } catch (e) {} };
    var total = function () { return plan.reduce(function (a, s) { return a + s.t; }, 0); };
    function buildList() {
      list.innerHTML = plan.map(function (s, n) { return '<li data-n="' + n + '"><b>' + (n + 1) + ". " + esc(s.n) + '</b><span class="pill">' + s.ph + '</span><span class="wu-t">' + fmt(s.t) + "</span><p>" + esc(s.d) + "</p></li>"; }).join("");
      $$("li", list).forEach(function (li) { li.addEventListener("click", function () { go(+li.dataset.n); }); });
    }
    function render() {
      var s = plan[T.i], done = 0;
      for (var k = 0; k < T.i; k++) done += plan[k].t;
      done += s.t - T.left;
      $("#dr-clock").textContent = fmt(T.left);
      $("#dr-of").textContent = "Block " + (T.i + 1) + " of " + plan.length;
      $("#dr-ph").textContent = s.ph; $("#dr-name").textContent = s.n; $("#dr-how").textContent = s.d;
      $("#dr-best").textContent = s.g ? "Count: " + s.g + (pb[s.id] ? " Your best: " + pb[s.id] + "." : "") : "";
      $("#dr-next").textContent = T.i + 1 < plan.length ? "Next: " + plan[T.i + 1].n : "Last block.";
      $("#dr-arc").setAttribute("stroke-dashoffset", (326.7 * (1 - T.left / s.t)).toFixed(1));
      $("#dr-prog").style.width = (done / total() * 100) + "%";
      $("#dr-left").textContent = fmt(total() - done) + " left in total";
      $("#dr-go").textContent = T.run ? "Pause" : (T.left < s.t || T.i ? "Resume" : "Start");
      $$("li", list).forEach(function (li, n) { li.classList.toggle("on", n === T.i); li.classList.toggle("done", n < T.i); });
      $$("#dr-snd button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.v === T.snd)); });
    }
    function stop() { T.run = false; clearInterval(tick); tick = null; wake(false); }
    function finish() {
      stop(); beep(880, 0.6);
      $("#dr-clock").textContent = "0:00"; $("#dr-name").textContent = "Session done. Nice work!"; $("#dr-how").textContent = "Log your best numbers in the drill list below, then stretch gently.";
      $("#dr-best").textContent = ""; $("#dr-next").textContent = ""; $("#dr-prog").style.width = "100%"; $("#dr-left").textContent = ""; $("#dr-go").textContent = "Start again";
      $$("li", list).forEach(function (li) { li.classList.remove("on"); li.classList.add("done"); });
      T.i = 0; T.left = plan[0].t; T.end = true;
    }
    function go(n) { T.end = false; T.i = Math.max(0, Math.min(plan.length - 1, n)); T.left = plan[T.i].t; T.last = Date.now(); render(); }
    var stepT = function () {
      var now = Date.now(); T.left -= (now - T.last) / 1000; T.last = now;
      var c = Math.ceil(T.left);
      if (c !== T.shown && c <= 3 && c > 0) beep(660, 0.12);
      T.shown = c;
      if (T.left <= 0) { if (T.i + 1 >= plan.length) return finish(); beep(990, 0.35); go(T.i + 1); return; }
      render();
    };
    $("#dr-go").addEventListener("click", function () {
      if (T.run) { stop(); render(); return; }
      if (T.end) go(0);
      T.run = true; T.last = Date.now(); beep(990, 0.2); wake(true); tick = setInterval(stepT, 250); render();
    });
    $("#dr-skip").addEventListener("click", function () { if (T.i + 1 >= plan.length) finish(); else go(T.i + 1); });
    $("#dr-back").addEventListener("click", function () { go(T.left < plan[T.i].t - 2 ? T.i : T.i - 1); });
    $$("#dr-snd button").forEach(function (b) { b.addEventListener("click", function () { T.snd = b.dataset.v; store.set("pp-dr-snd", T.snd); render(); }); });
    document.addEventListener("visibilitychange", function () { if (!document.hidden && T.run) wake(true); });
    /* library: filter and personal bests */
    $$("[data-pb]").forEach(function (inp) {
      if (pb[inp.dataset.pb]) inp.value = pb[inp.dataset.pb];
      inp.addEventListener("change", function () { var v = parseInt(inp.value, 10); if (v > 0) pb[inp.dataset.pb] = Math.min(v, 9999); else delete pb[inp.dataset.pb]; store.set("pp-dr-pb", pb); if (!T.run) render(); toast("Saved on this device"); });
    });
    var flt = $("#dr-filter");
    if (flt) choose(flt, function (v) { $$(".dr-card").forEach(function (c) { c.hidden = v !== "all" && c.dataset.who.split(" ").indexOf(v) < 0; }); });
    build();
  })();

  /* ---------- King of the Court ---------- */
  var kcs = $("#kc-setup");
  if (kcs) (function () {
    var esc = function (x) { return String(x).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
    var cfg = store.get("pp-kc-cfg", { mode: "split", champ: "top", len: "10" }), K = store.get("pp-kc", null);
    var namesEl = $("#kc-names"), err = $("#kc-err");
    var NOTE = { split: "The two pairs that arrive on a court split up, so you get a new partner every round.", fixed: "Pairs stay together all night. Type names in pairs: lines 1 and 2 are a pair, lines 3 and 4, and so on." };
    var parse = function () { var seen = {}; return namesEl.value.split("\n").map(function (x) { return x.trim().slice(0, 40); }).filter(function (x) { if (!x || seen[x.toLowerCase()]) return false; seen[x.toLowerCase()] = 1; return true; }); };
    var sync = function () {
      $$("[data-kc] button", kcs).forEach(function (b) { b.setAttribute("aria-pressed", String(cfg[b.parentNode.dataset.kc] === b.dataset.v)); });
      $("#kc-mode-note").textContent = NOTE[cfg.mode];
      var n = parse().length;
      $("#kc-count").textContent = n ? n + " player" + (n === 1 ? "" : "s") + (n < 8 ? ", add at least 8" : n % 4 ? ", needs a multiple of 4 (add " + (4 - n % 4) + " or remove " + (n % 4) + ")" : "") : "";
      $("#kc-courts").textContent = n >= 8 && n % 4 === 0 ? (n / 4) + " courts" : "Add players to see";
    };
    $$("[data-kc]", kcs).forEach(function (g) { choose(g, function (v) { cfg[g.dataset.kc] = v; store.set("pp-kc-cfg", cfg); sync(); if (K) { K.champ = cfg.champ; save(); draw(); } }); });
    namesEl.addEventListener("input", sync);
    $("#kc-demo").addEventListener("click", function () { namesEl.value = ["Sam", "Priya", "Omar", "Lucia", "Ben", "Aisha", "Marta", "Jon", "Leo", "Fatima", "Chris", "Noor"].join("\n"); sync(); });
    var save = function () { store.set("pp-kc", K); };
    var shuffle = function (a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = a[i]; a[i] = a[j]; a[j] = x; } return a; };
    var nm = function (i) { return K.p[i]; };
    var pairTxt = function (pr) { return esc(nm(pr[0])) + " &amp; " + esc(nm(pr[1])); };
    var stats = function () {
      var S = K.p.map(function (n, i) { return { i: i, n: n, pl: 0, w: 0, top: 0, pos: 99 }; });
      K.r.forEach(function (rd) { rd.forEach(function (m, c) {
        m.a.concat(m.b).forEach(function (i) { S[i].pl += m.w ? 1 : 0; if (c === 0 && m.w) S[i].top++; });
        if (m.w) (m.w === "a" ? m.a : m.b).forEach(function (i) { S[i].w++; });
      }); });
      var last = null; for (var r = K.r.length - 1; r >= 0; r--) { if (K.r[r].every(function (m) { return m.w; })) { last = K.r[r]; break; } }
      if (last) last.forEach(function (m, c) { (m.w === "a" ? m.a : m.b).forEach(function (i) { S[i].pos = c * 2; }); (m.w === "a" ? m.b : m.a).forEach(function (i) { S[i].pos = c * 2 + 1; }); });
      var key = { top: function (x, y) { return y.top - x.top || y.w - x.w || x.pos - y.pos; }, wins: function (x, y) { return y.w - x.w || y.top - x.top || x.pos - y.pos; }, last: function (x, y) { return x.pos - y.pos || y.w - x.w || y.top - x.top; } }[K.champ || "top"];
      return S.sort(function (x, y) { return key(x, y) || x.n.localeCompare(y.n); });
    };
    var next = function () {
      var rd = K.r[K.r.length - 1], C = rd.length, out = [], ri = K.r.length;
      var W = function (c) { return rd[c].w === "a" ? rd[c].a : rd[c].b; }, L = function (c) { return rd[c].w === "a" ? rd[c].b : rd[c].a; };
      for (var c = 0; c < C; c++) {
        var X = c === 0 ? W(0) : L(c - 1), Y = c === 0 ? W(1) : (c === C - 1 ? L(C - 1) : W(c + 1));
        if (K.mode === "fixed") out.push({ a: X.slice(), b: Y.slice(), w: null });
        else if (ri % 2) out.push({ a: [X[0], Y[1]], b: [X[1], Y[0]], w: null });
        else out.push({ a: [X[0], Y[0]], b: [X[1], Y[1]], w: null });
      }
      return out;
    };
    var show = function (on) { $("#kc-setup").hidden = on; $("#kc-live").hidden = !on; };
    var draw = function () {
      var rn = K.r.length, rd = K.r[rn - 1], done = rd.every(function (m) { return m.w; });
      $("#kc-sum").textContent = "Round " + rn + " of " + K.n + ", " + rd.length + " courts, " + K.p.length + " players";
      $("#kc-round").innerHTML = '<div class="card"><h2 style="font-size:1.4rem">Round ' + rn + ': tap the winning pair on each court</h2>' + rd.map(function (m, c) {
        return '<div class="match kc-m' + (m.w ? " won-" + m.w : "") + '"><span class="ct">' + (c === 0 ? "Court 1, king court" : "Court " + (c + 1)) + '</span><button type="button" class="kc-pick pair a" data-c="' + c + '" data-w="a" aria-pressed="' + (m.w === "a") + '">' + pairTxt(m.a) + '</button><span class="vs">vs</span><button type="button" class="kc-pick pair b" data-c="' + c + '" data-w="b" aria-pressed="' + (m.w === "b") + '">' + pairTxt(m.b) + "</button></div>";
      }).join("") + "</div>";
      $$(".kc-pick").forEach(function (b) { b.addEventListener("click", function () { var m = K.r[K.r.length - 1][+b.dataset.c]; m.w = m.w === b.dataset.w ? null : b.dataset.w; $("#kc-rerr").textContent = ""; save(); draw(); }); });
      $("#kc-next").textContent = rn >= K.n ? (done ? "Play an extra round" : "Tap the winners to finish") : "Make round " + (rn + 1);
      $("#kc-undo").hidden = rn < 2;
      $("#kc-hist").innerHTML = rn < 2 ? '<p class="muted">Finished rounds appear here.</p>' : K.r.slice(0, -1).map(function (r, i) { return "<p><b>Round " + (i + 1) + "</b><br>" + r.map(function (m, c) { var w = m.w === "a" ? m.a : m.b, l = m.w === "a" ? m.b : m.a; return "Court " + (c + 1) + ": " + pairTxt(w) + " beat " + pairTxt(l); }).join("<br>") + "</p>"; }).reverse().join("");
      var S = stats(), fin = rn >= K.n && done, lbl = { top: "Most rounds on court 1", last: "Court 1 winners in the last round", wins: "Most wins" }[K.champ || "top"];
      $("#kc-board").innerHTML = "<h2>" + (fin ? "King: " + esc(S[0].n) + (K.champ === "last" ? " &amp; " + esc(S[1].n) : "") : "The table") + "</h2><p>Ranked by: " + lbl + '.</p><table><thead><tr><th scope="col">#</th><th scope="col">Player</th><th scope="col" class="num">Court 1</th><th scope="col" class="num">Won</th><th scope="col" class="num">Played</th></tr></thead><tbody>' + S.map(function (x, i) { return '<tr class="' + (i < (K.champ === "last" ? 2 : 1) && x.pl ? "top" : "") + '"><td>' + (i + 1) + "</td><td>" + esc(x.n) + '</td><td class="num"><b>' + x.top + '</b></td><td class="num">' + x.w + '</td><td class="num">' + x.pl + "</td></tr>"; }).join("") + "</tbody></table>";
    };
    $("#kc-start").addEventListener("click", function () {
      var p = parse(), n = p.length, rounds = Math.max(2, Math.min(20, parseInt($("#kc-rounds").value, 10) || 8));
      if (n < 8) { err.textContent = "Add at least 8 players (2 courts)."; return; }
      if (n > 28) { err.textContent = "28 players (7 courts) is the most this tool handles."; return; }
      if (n % 4) { err.textContent = "You need a multiple of 4 players: 4 per court. With " + n + " players, try the Americano draw maker, which handles rests."; return; }
      err.textContent = "";
      var idx = p.map(function (x, i) { return i; }), r1 = [];
      if (cfg.mode === "fixed") { var prs = []; for (var i = 0; i < n; i += 2) prs.push([i, i + 1]); prs = shuffle(prs); for (var c = 0; c < n / 4; c++) r1.push({ a: prs[c * 2], b: prs[c * 2 + 1], w: null }); }
      else { idx = shuffle(idx); for (var c2 = 0; c2 < n / 4; c2++) r1.push({ a: [idx[c2 * 4], idx[c2 * 4 + 1]], b: [idx[c2 * 4 + 2], idx[c2 * 4 + 3]], w: null }); }
      K = { p: p, mode: cfg.mode, champ: cfg.champ, len: +cfg.len, n: rounds, r: [r1] }; save(); show(true); resetT(); draw();
    });
    $("#kc-next").addEventListener("click", function () {
      var rd = K.r[K.r.length - 1];
      if (!rd.every(function (m) { return m.w; })) { $("#kc-rerr").textContent = "Tap the winning pair on every court first."; return; }
      if (K.r.length >= K.n) K.n = K.r.length + 1;
      K.r.push(next()); save(); resetT(); draw(); window.scrollTo({ top: $("#kc-live").offsetTop - 80, behavior: "smooth" });
    });
    $("#kc-undo").addEventListener("click", function () { if (K.r.length < 2) return; if (!confirm("Remove the last round and go back?")) return; K.r.pop(); save(); draw(); });
    $("#kc-new").addEventListener("click", function () {
      if (!confirm("Start a new event? This one will be cleared from this device.")) return;
      namesEl.value = K.p.join("\n"); K = null; store.set("pp-kc", null); stopT(); show(false); sync();
    });
    $("#kc-copy").addEventListener("click", function () {
      var S = stats(), txt = "King of the Court, after round " + K.r.length + "\n" + S.map(function (x, i) { return (i + 1) + ". " + x.n + "  court 1: " + x.top + ", won " + x.w + "/" + x.pl; }).join("\n") + "\n\nMade with padelglassbox.com/king-of-the-court";
      if (navigator.clipboard) navigator.clipboard.writeText(txt).then(function () { toast("Table copied"); }, function () { toast("Couldn't copy"); }); else toast("Couldn't copy");
    });
    /* round timer */
    var TT = { left: 600, run: false }, tk = null, ac = null;
    var tfmt = function (s) { s = Math.max(0, Math.ceil(s)); return Math.floor(s / 60) + ":" + ("0" + (s % 60)).slice(-2); };
    var tb = function (f, d) { try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); var o = ac.createOscillator(), g = ac.createGain(); o.frequency.value = f; o.connect(g); g.connect(ac.destination); g.gain.setValueAtTime(0.2, ac.currentTime); g.gain.exponentialRampToValueAtTime(0.001, ac.currentTime + d); o.start(); o.stop(ac.currentTime + d); } catch (e) {} };
    var tdraw = function () { $("#kc-clock").textContent = tfmt(TT.left); $("#kc-tgo").textContent = TT.run ? "Pause" : (TT.left < (K ? K.len : 10) * 60 && TT.left > 0 ? "Resume" : "Start timer"); };
    function stopT() { TT.run = false; clearInterval(tk); tk = null; }
    function resetT() { stopT(); TT.left = (K ? K.len : +cfg.len) * 60; tdraw(); }
    $("#kc-tgo").addEventListener("click", function () {
      if (TT.run) { stopT(); tdraw(); return; }
      if (TT.left <= 0) TT.left = K.len * 60;
      TT.run = true; TT.last = Date.now(); tb(990, 0.2);
      tk = setInterval(function () { var now = Date.now(); TT.left -= (now - TT.last) / 1000; TT.last = now; if (TT.left <= 0) { TT.left = 0; stopT(); tb(880, 0.8); toast("Time! Tap the winners."); } tdraw(); }, 250); tdraw();
    });
    $("#kc-treset").addEventListener("click", resetT);
    sync();
    if (K && K.r) { show(true); resetT(); draw(); }
  })();

  /* ---------- tie-break tracker ---------- */
  var tbe = $("#tb");
  if (tbe) {
    var TS = store.get("pgb-tb", null) || {};
    if (!TS.t) TS.t = 7; if (!TS.n) TS.n = ["", "", "", ""]; if (!TS.p) TS.p = [];
    var tbSave = function () { store.set("pgb-tb", TS); };
    var nm = function (i) { return (TS.n[i] || "").trim() || "Player " + (i + 1); };
    var tname = function (k) { return "Team " + (k ? "B" : "A") + " (" + nm(k) + " & " + nm(k + 2) + ")"; };
    var tcount = function (p) {
      var a = 0, b = 0, i, end = -1;
      for (i = 0; i < p.length; i++) { if (p[i]) b++; else a++; if (end < 0 && Math.max(a, b) >= TS.t && Math.abs(a - b) >= 2) end = i; }
      return { a: a, b: b, done: end >= 0 };
    };
    var setAttr = function (el, o) { for (var k in o) el.setAttribute(k, o[k]); };
    var tbRender = function () {
      var c = tcount(TS.p), n = TS.p.length;
      $("#tb-a").textContent = c.a; $("#tb-b").textContent = c.b;
      $$("#tb-type button").forEach(function (b) { b.setAttribute("aria-pressed", String(+b.dataset.v === TS.t)); });
      for (var i = 0; i < 4; i++) { var inp = $("#tb-n" + i); if (document.activeElement !== inp) inp.value = TS.n[i] || ""; }
      $("#tb-wa").textContent = "Team A wins the point"; $("#tb-wb").textContent = "Team B wins the point";
      var aLeft = Math.floor(n / 6) % 2 === 0;
      $("#tb-lname").textContent = aLeft ? "Team A" : "Team B"; $("#tb-rname").textContent = aLeft ? "Team B" : "Team A";
      var alert = $("#tb-alert");
      if (c.done) {
        var w = c.a > c.b ? 0 : 1, hi = Math.max(c.a, c.b), lo = Math.min(c.a, c.b);
        $("#tb-who").textContent = "Tie-break over"; $("#tb-side").textContent = tname(w) + " wins " + hi + "-" + lo;
        alert.textContent = TS.t === 7 ? tname(w) + " wins the set 7-6. Next set: team B (" + nm(1) + " & " + nm(3) + ") serves first, as they did not serve first in the tie-break." : tname(w) + " wins the match tie-break " + hi + "-" + lo + " and the match.";
        $("#tb-srv").setAttribute("opacity", "0"); $("#tb-arrow").setAttribute("opacity", "0"); $("#tb-box").setAttribute("opacity", "0");
      } else {
        var rot = n === 0 ? 0 : Math.floor((n + 1) / 2) % 4, team = rot % 2, right = n % 2 === 0;
        $("#tb-who").textContent = nm(rot) + " (team " + (team ? "B" : "A") + ")";
        $("#tb-side").textContent = "serves point " + (n + 1) + " from the " + (right ? "right" : "left") + " side";
        var onLeft = (team === 0) === aLeft, sx, sy, bx, by;
        if (onLeft) { sx = 50; sy = right ? 170 : 70; bx = 220; by = right ? 20 : 120; }
        else { sx = 390; sy = right ? 70 : 170; bx = 81; by = right ? 120 : 20; }
        setAttr($("#tb-srv"), { cx: sx, cy: sy, opacity: 1 });
        setAttr($("#tb-box"), { x: bx, y: by, opacity: 0.28 });
        setAttr($("#tb-arrow"), { d: "M" + sx + " " + sy + " L" + (bx + 70) + " " + (by + 50), opacity: 1 });
        if (n > 0 && n % 6 === 0) alert.textContent = "Change ends now: " + n + " points played. Play on straight away (20 seconds at most).";
        else if (c.a === c.b && c.a >= TS.t - 1) alert.textContent = c.a + "-" + c.b + ": keep going, you need a 2-point lead.";
        else if (Math.max(c.a, c.b) >= TS.t - 1 && Math.abs(c.a - c.b) >= 1) alert.textContent = "Set point for team " + (c.a > c.b ? "A" : "B") + (TS.t === 10 ? " (match point)" : "") + ".";
        else alert.textContent = n === 0 ? "Point 1 is the only one served alone. After it, every player serves two points." : "";
      }
      $$(".tb-btns button", tbe).forEach(function (b) { b.disabled = c.done; });
      var a = 0, b = 0;
      $("#tb-log").innerHTML = TS.p.map(function (w, i) { if (w) b++; else a++; return '<span class="' + ((i + 1) % 6 === 0 ? "sw" : "") + '">' + (i + 1) + ". " + (w ? "B" : "A") + " " + a + "-" + b + ((i + 1) % 6 === 0 ? " · change ends" : "") + "</span>"; }).join("") || '<span>No points yet.</span>';
    };
    $$(".tb-btns button", tbe).forEach(function (b) { b.addEventListener("click", function () { if (tcount(TS.p).done) return; TS.p.push(+b.dataset.w); tbSave(); tbRender(); }); });
    $$("#tb-type button").forEach(function (b) { b.addEventListener("click", function () { var v = +b.dataset.v; if (v === TS.t) return; if (TS.p.length && !confirm("Switch tie-break type and clear the points?")) return; TS.t = v; TS.p = []; tbSave(); tbRender(); }); });
    for (var ti = 0; ti < 4; ti++) (function (i) { $("#tb-n" + i).addEventListener("input", function () { TS.n[i] = this.value; tbSave(); tbRender(); }); })(ti);
    $("#tb-undo").addEventListener("click", function () { TS.p.pop(); tbSave(); tbRender(); });
    $("#tb-reset").addEventListener("click", function () { TS.p = []; tbSave(); tbRender(); });
    $("#tb-rand").addEventListener("click", function () { TS.p = []; var g = 0; while (!tcount(TS.p).done && g++ < 80) TS.p.push(Math.random() < 0.5 ? 0 : 1); tbSave(); tbRender(); });
    $("#tb-copy").addEventListener("click", function () {
      var c = tcount(TS.p), txt = (TS.t === 7 ? "Set tie-break" : "Match tie-break") + ": " + tname(0) + " " + c.a + " - " + c.b + " " + tname(1) + (c.done ? "" : " (in progress)") + "\nPoints: " + TS.p.map(function (w) { return w ? "B" : "A"; }).join(" ") + "\nTracked with padelglassbox.com/tie-break";
      if (navigator.clipboard) navigator.clipboard.writeText(txt).then(function () { toast("Result copied"); }, function () { toast("Couldn't copy"); }); else toast("Couldn't copy");
    });
    tbRender();
  }
  /* ---------- tie-break: who serves at this score? ---------- */
  var tbc = $("#tbc"), tbcOut = $("#tbc-out");
  if (tbc && tbcOut) {
    var tbcT = 7;
    var tbcRun = function () {
      var a = Math.max(0, Math.floor(+$("#tbc-a").value || 0)), b = Math.max(0, Math.floor(+$("#tbc-b").value || 0));
      var hi = Math.max(a, b), lo = Math.min(a, b), n = a + b, h, p;
      $$("#tbc-t button").forEach(function (x) { x.setAttribute("aria-pressed", String(+x.dataset.v === tbcT)); });
      if (hi > tbcT && hi - lo > 2) {
        h = "Check the score"; p = "A " + (tbcT === 7 ? "set" : "match") + " tie-break can't reach " + a + "-" + b + ": it ends as soon as one pair has " + tbcT + " or more points and leads by 2.";
      } else if (hi >= tbcT && hi - lo >= 2) {
        h = "Tie-break over"; p = (a > b ? "The pair that served first" : "The other pair") + " won " + hi + "-" + lo + (tbcT === 7 ? ", so the set ends 7-6. The pair that did NOT serve first in the tie-break starts the next set." : " and wins the match.");
      } else {
        var srv = n === 0 ? 0 : ((n + 1) >> 1) % 4, right = n % 2 === 0;
        var names = ["Player 1 (pair that served first)", "Player 2 (other pair)", "Player 3 (partner of player 1)", "Player 4 (partner of player 2)"];
        h = "Player " + (srv + 1) + " serves";
        p = names[srv] + " serves point " + (n + 1) + " from the " + (right ? "right" : "left") + " side.";
        if (n > 0 && n % 6 === 0) p += " Change ends before this point: " + n + " points have been played.";
        else p += " Next change of ends after point " + (Math.floor(n / 6) + 1) * 6 + ".";
        var sa = a + 1 >= tbcT && a + 1 - b >= 2, sb = b + 1 >= tbcT && b + 1 - a >= 2;
        var what = tbcT === 7 ? "Set point" : "Match point";
        if (sa) p += " " + what + " for the pair that served first.";
        else if (sb) p += " " + what + " for the other pair.";
        if (a === b && a >= tbcT - 1) p += " Level: the next pair to lead by 2 wins.";
      }
      tbcOut.innerHTML = "<h2></h2><p></p>"; $("h2", tbcOut).textContent = h; $("p", tbcOut).textContent = p;
    };
    $$("#tbc-t button").forEach(function (x) { x.addEventListener("click", function () { tbcT = +x.dataset.v; tbcRun(); }); });
    $("#tbc-a").addEventListener("input", tbcRun); $("#tbc-b").addEventListener("input", tbcRun);
    tbcRun();
  }
  /* ---------- super tie-break: who serves first? (24 Dec 2026) ---------- */
  var stb = $("#stb"), stbOut = $("#stb-out");
  if (stb && stbOut) {
    var ST = { end: "game", who: "us", pts: 10 };
    var stbRun = function () {
      $$("#stb-end button").forEach(function (x) { x.setAttribute("aria-pressed", String(x.dataset.v === ST.end)); });
      $$("#stb-who button").forEach(function (x) { x.setAttribute("aria-pressed", String(x.dataset.v === ST.who)); });
      $$("#stb-pts button").forEach(function (x) { x.setAttribute("aria-pressed", String(+x.dataset.v === ST.pts)); });
      $("#stb-q2").textContent = ST.end === "tb" ? "Who served first in that tie-break?" : "Who served the last game of set 2?";
      var first = ST.who === "us" ? "They" : "You";
      var why = ST.end === "tb" ? (ST.who === "us" ? "You served first in the set 2 tie-break, so the other pair starts next." : "They served first in the set 2 tie-break, so your pair starts next.") : (ST.who === "us" ? "You served the last game of set 2, so it is their turn." : "They served the last game of set 2, so it is your turn.");
      stbOut.innerHTML = "<h2>" + first + " serve first</h2><p>" + why + "</p><ul class=\"tb-steps\" style=\"margin:8px 0 0;padding-left:18px\">" +
        "<li>Rest first: up to 120 seconds.</li>" +
        "<li>Point 1: a single point, served from the right. If you agreed to change orders, each pair first picks who serves and who receives first.</li>" +
        "<li>Then 2 points each, first from the left, then the right.</li>" +
        "<li>Change ends at 6, 12 and 18 points played.</li>" +
        "<li>First to " + ST.pts + " with a 2-point lead. No golden point or Star Point.</li></ul>" +
        "<p class=\"muted\" style=\"margin-top:8px\">Who serves first is not written for the match tie-break in the 2026 FIP rules: this is the usual way. Agree it before the first point.</p>";
    };
    $$("#stb-end button").forEach(function (x) { x.addEventListener("click", function () { ST.end = x.dataset.v; stbRun(); }); });
    $$("#stb-who button").forEach(function (x) { x.addEventListener("click", function () { ST.who = x.dataset.v; stbRun(); }); });
    $$("#stb-pts button").forEach(function (x) { x.addEventListener("click", function () { ST.pts = +x.dataset.v; stbRun(); }); });
    stbRun();
  }
  /* ---------- tie-break: win chance calculator (simple point model) ---------- */
  var tbw = $("#tbw"), tbwOut = $("#tbw-out");
  if (tbw && tbwOut) {
    var tbwT = 7;
    var tbwP = function (a, b, T, p) {
      var q = 1 - p, D = p * p / (p * p + q * q), memo = {};
      var f = function (x, y) {
        if (x >= T && x - y >= 2) return 1;
        if (y >= T && y - x >= 2) return 0;
        if (x >= T - 1 && y >= T - 1) { var d = x - y; return d === 0 ? D : (d > 0 ? p + q * D : p * D); }
        var k = x + "-" + y;
        if (!(k in memo)) memo[k] = p * f(x + 1, y) + q * f(x, y + 1);
        return memo[k];
      };
      return f(a, b);
    };
    var tbwFmt = function (v) { var r = v * 100; return r > 0 && r < 1 ? "under 1" : r > 99 && r < 100 ? "over 99" : String(Math.round(r)); };
    var tbwRun = function () {
      var a = Math.max(0, Math.min(40, Math.floor(+$("#tbw-a").value || 0))), b = Math.max(0, Math.min(40, Math.floor(+$("#tbw-b").value || 0)));
      var pc = +$("#tbw-p").value || 50, p = pc / 100, hi = Math.max(a, b), lo = Math.min(a, b), h, t;
      $("#tbw-pv").textContent = pc;
      $$("#tbw-t button").forEach(function (x) { x.setAttribute("aria-pressed", String(+x.dataset.v === tbwT)); });
      if (hi > tbwT && hi - lo > 2) { h = "Check the score"; t = "A tie-break to " + tbwT + " ends as soon as one pair has " + tbwT + " or more points and leads by 2, so " + a + "-" + b + " can't happen."; }
      else if (hi >= tbwT && hi - lo >= 2) { h = a > b ? "You won it" : "They won it"; t = "The tie-break is over at " + a + "-" + b + "."; }
      else {
        var w = tbwP(a, b, tbwT, p), even = tbwP(a, b, tbwT, 0.5);
        h = tbwFmt(w) + "% chance";
        t = "At " + a + "-" + b + ", winning " + pc + "% of points, you take this " + (tbwT === 7 ? "set" : "match") + " tie-break about " + tbwFmt(w) + "% of the time.";
        if (pc !== 50) t += " Between even pairs it would be " + tbwFmt(even) + "%.";
        var need = Math.max(tbwT - a, b + 2 - a, 1);
        t += " You need at least " + need + " more point" + (need === 1 ? "" : "s") + " to win it.";
      }
      tbwOut.innerHTML = "<h2></h2><p></p>"; $("h2", tbwOut).textContent = h; $("p", tbwOut).textContent = t;
    };
    $$("#tbw-t button").forEach(function (x) { x.addEventListener("click", function () { tbwT = +x.dataset.v; tbwRun(); }); });
    ["#tbw-a", "#tbw-b", "#tbw-p"].forEach(function (id) { $(id).addEventListener("input", tbwRun); });
    tbwRun();
  }
  /* ---------- tie-break: serve-aware win chance (30 Dec 2026, #serve-edge) ---------- */
  var tbs = $("#tbs"), tbsOut = $("#tbs-out");
  if (tbs && tbsOut) {
    var tbsT = 7, tbsF = 1;
    var tbsWin = function (a, b, T, ps, pr, youFirst) {
      var memo = {};
      var youSrv = function (n) { var first = n === 0 || Math.floor((n + 1) / 2) % 2 === 0; return first ? youFirst : !youFirst; };
      var f = function (x, y) {
        if (x >= T && x - y >= 2) return 1;
        if (y >= T && y - x >= 2) return 0;
        if (x + y > 300) return 0.5;
        var k = x + "-" + y;
        if (!(k in memo)) { var p = youSrv(x + y) ? ps : pr; memo[k] = p * f(x + 1, y) + (1 - p) * f(x, y + 1); }
        return memo[k];
      };
      return { w: f(a, b), next: youSrv(a + b) };
    };
    var tbsFmt = function (v) { var r = v * 100; return r > 0 && r < 1 ? "under 1" : r > 99 && r < 100 ? "over 99" : String(Math.round(r)); };
    var tbsRun = function () {
      var a = Math.max(0, Math.min(40, Math.floor(+$("#tbs-a").value || 0))), b = Math.max(0, Math.min(40, Math.floor(+$("#tbs-b").value || 0)));
      var sc = +$("#tbs-s").value || 60, rc = +$("#tbs-r").value || 40, hi = Math.max(a, b), lo = Math.min(a, b), h, t;
      $("#tbs-sv").textContent = sc; $("#tbs-rv").textContent = rc;
      $$("#tbs-t button").forEach(function (x) { x.setAttribute("aria-pressed", String(+x.dataset.v === tbsT)); });
      $$("#tbs-f button").forEach(function (x) { x.setAttribute("aria-pressed", String(+x.dataset.v === tbsF)); });
      if (hi > tbsT && hi - lo > 2) { h = "Check the score"; t = "A tie-break to " + tbsT + " ends as soon as one pair has " + tbsT + " or more points and leads by 2, so " + a + "-" + b + " can't happen."; }
      else if (hi >= tbsT && hi - lo >= 2) { h = a > b ? "You won it" : "They won it"; t = "The tie-break is over at " + a + "-" + b + "."; }
      else {
        var r = tbsWin(a, b, tbsT, sc / 100, rc / 100, tbsF === 1), n = a + b;
        var left = n === 0 ? 1 : (n % 2 === 1 ? 2 : 1);
        var ifWin = tbsWin(a + 1, b, tbsT, sc / 100, rc / 100, tbsF === 1).w, ifLose = tbsWin(a, b + 1, tbsT, sc / 100, rc / 100, tbsF === 1).w;
        h = tbsFmt(r.w) + "% chance";
        t = "At " + a + "-" + b + ", " + (r.next ? "you serve" : "they serve") + " the next point" + (left === 2 ? " (the first of two)" : "") + ". You take this " + (tbsT === 7 ? "set" : "match") + " tie-break about " + tbsFmt(r.w) + "% of the time. Win the next point: " + tbsFmt(ifWin) + "%. Lose it: " + tbsFmt(ifLose) + "%.";
        if (!r.next) t += " A point won here is a mini-break.";
        else if (sc > 50) t += " Hold your serve and you keep the edge.";
      }
      tbsOut.innerHTML = "<h2></h2><p></p>"; $("h2", tbsOut).textContent = h; $("p", tbsOut).textContent = t;
    };
    $$("#tbs-t button").forEach(function (x) { x.addEventListener("click", function () { tbsT = +x.dataset.v; tbsRun(); }); });
    $$("#tbs-f button").forEach(function (x) { x.addEventListener("click", function () { tbsF = +x.dataset.v; tbsRun(); }); });
    ["#tbs-a", "#tbs-b", "#tbs-s", "#tbs-r"].forEach(function (id) { $(id).addEventListener("input", tbsRun); });
    tbsRun();
  }
  /* ---------- tie-break: mistake fixer (18 Dec 2026, FIP rules 5.3, 6.7, 6.9, 8.3, 8.4) ---------- */
  var tbfix = $("#tbfix"), tbfixOut = $("#tbfix-out");
  if (tbfix && tbfixOut) {
    var tfM = "server", tfF = 0;
    var TF = {
      server: ["Switch to the right server now", "The player who should have served takes over from the next serve. Every point already played stands.", ["The right server gets two serves: a single fault made before you noticed is not counted.", "The right server takes over with two serves as normal."], "FIP rule 6.9"],
      side: ["Move to the correct side now", "Serve from the correct side as soon as you notice. Every point already played stands. In a tie-break, point 1 is served from the right; after that each player serves the first of their two points from the left and the second from the right.", ["The fault counts: the server has one serve left.", "No fault to carry over: two serves as normal."], "FIP rule 6.7"],
      ends: ["Change ends now", "Swap ends as soon as you notice, then carry on in the normal order. Every point already played stands. In a tie-break you change ends every 6 points: at 6, 12, 18 and so on.", ["The fault counts: the server has one serve left.", "No fault to carry over: two serves as normal."], "FIP rule 5.3"],
      recv: ["Keep the new order until the tie-break ends", "If the receiving pair swapped who receives, they carry on that way until the end of the tie-break. Every point already played stands. At the start of the next set they can choose their receiving order again.", ["A receiving mix-up doesn't change the serve: the fault stands as normal.", "No change to the serve."], "FIP rules 8.3 and 8.4"],
      score: ["Go back to the last score you all agree on", "The FIP rules don't cover score disputes. Our suggestion: replay from the last score both pairs agree on, then say the score out loud before every serve. In an event, call the umpire or organiser before you play on.", ["Replay the point in full: start with two serves.", "Replay from the agreed score."], "Not in the FIP rules: our suggestion"]
    };
    var tfRun = function () {
      var d = TF[tfM];
      $$("#tbfix-m button").forEach(function (x) { x.setAttribute("aria-pressed", String(x.dataset.v === tfM)); });
      $$("#tbfix-f button").forEach(function (x) { x.setAttribute("aria-pressed", String(+x.dataset.v === tfF)); });
      $("#tbfix-fq").hidden = (tfM === "score");
      tbfixOut.className = "result " + (tfM === "score" ? "let" : "good");
      tbfixOut.innerHTML = "<h2></h2><p></p><p></p><p class=\"muted\"></p>";
      var ps = $$("p", tbfixOut);
      $("h2", tbfixOut).textContent = d[0]; ps[0].textContent = d[1];
      ps[1].textContent = tfM === "score" ? d[2][0] : (tfF ? d[2][0] : d[2][1]);
      ps[2].textContent = d[3];
    };
    $$("#tbfix-m button").forEach(function (x) { x.addEventListener("click", function () { tfM = x.dataset.v; tfRun(); }); });
    $$("#tbfix-f button").forEach(function (x) { x.addEventListener("click", function () { tfF = +x.dataset.v; tfRun(); }); });
    tfRun();
  }
  /* ---------- score caller (score page, 8 Dec 2026) ---------- */
  var scall = $("#scall"), scOut = $("#scall-out");
  if (scall && scOut) {
    var scS = { f: "adv", s: 0, r: 0, d: 1 };
    var SAY = ["love", "15", "30", "40"];
    var scGroup = function (id, key, num) {
      $$("#" + id + " button").forEach(function (b) {
        b.addEventListener("click", function () { scS[key] = num ? +b.dataset.v : b.dataset.v; scRun(); });
      });
    };
    var scRun = function () {
      ["f", "s", "r", "d"].forEach(function (k) {
        $$("#scall-" + k + " button").forEach(function (b) { b.setAttribute("aria-pressed", String(String(scS[k]) === b.dataset.v)); });
      });
      var f = scS.f, s = scS.s, r = scS.r, d = f === "star" ? scS.d : 1;
      var sg = Math.max(0, Math.min(7, Math.floor(+$("#scall-sg").value || 0))), rg = Math.max(0, Math.min(7, Math.floor(+$("#scall-rg").value || 0)));
      var deuceLike = (s >= 3 && r >= 3);
      $("#scall-dq").hidden = !(f === "star" && deuceLike);
      var h, lines = [];
      var bad = null;
      if (s === 4 && r === 4) bad = "Only one pair can have the advantage.";
      else if ((s === 4 && r !== 3) || (r === 4 && s !== 3)) bad = "Advantage only comes after deuce, so the other pair must be on 40.";
      else if (f === "golden" && (s === 4 || r === 4)) bad = "With golden point there is no advantage: 40-40 is followed by one deciding point.";
      else if (f === "star" && (s === 4 || r === 4) && d === 3) bad = "At the third deuce Star Point is played, so there is no advantage.";
      else if (Math.max(sg, rg) >= 6 && Math.abs(sg - rg) >= 2 || Math.max(sg, rg) === 7) bad = "At " + sg + "-" + rg + " in games the set is already over. Start the next set at 0-0.";
      else if (sg === 6 && rg === 6) bad = "At 6-6 you play a tie-break, counted 1, 2, 3. Use the tie-break checker below to see who serves.";
      if (bad) { scOut.innerHTML = "<h2></h2><p></p>"; $("h2", scOut).textContent = "Check the score"; $("p", scOut).textContent = bad; return; }
      var deciding = (s === 3 && r === 3) && (f === "golden" || (f === "star" && d === 3));
      if (s === r && s < 3) h = (s === 0 ? "Love" : SAY[s]) + " all";
      else if (s === 3 && r === 3) h = f === "adv" ? "Deuce" : (deciding ? (f === "golden" ? "Deuce: golden point" : "Deuce: Star Point") : "Deuce (" + (d === 1 ? "1st" : "2nd") + ")");
      else if (s === 4) h = "Advantage servers";
      else if (r === 4) h = "Advantage receivers";
      else h = SAY[s] + "-" + SAY[r];
      var srvWin = s === 4 || (s === 3 && r < 3) || deciding;
      var rcvWin = r === 4 || (r === 3 && s < 3) || deciding;
      var after = function (g1, g2) {
        if (g1 >= 6 && g1 - g2 >= 2) return " and the set " + g1 + "-" + g2;
        if (g1 === 6 && g2 === 6) return " for 6-6: a tie-break comes next";
        return ": games now " + g1 + "-" + g2 + " to them";
      };
      var setS = srvWin && sg + 1 >= 6 && sg + 1 - rg >= 2, setR = rcvWin && rg + 1 >= 6 && rg + 1 - sg >= 2;
      if (deciding) lines.push("Deciding point: whoever wins it takes the game. The receiving pair chooses who receives, from the right or the left side." + (setS || setR ? " It is also set point for " + (setS && setR ? "both pairs" : setS ? "the servers" : "the receivers") + "." : ""));
      else if (srvWin) lines.push((setS ? "Game point and set point" : "Game point") + " for the serving pair.");
      else if (rcvWin) lines.push((setR ? "Break point and set point" : "Break point") + " for the receiving pair.");
      else lines.push("No game point yet.");
      var nextS, nextR;
      if (srvWin) nextS = "Game to the servers" + after(sg + 1, rg) + ".";
      else if (r === 4) nextS = "Back to deuce" + (f === "star" && d === 2 ? " (3rd deuce: Star Point next)." : ".");
      else if (s === 3 && r === 3) nextS = "Advantage servers.";
      else nextS = (s + 1 === r && s + 1 < 3 ? SAY[s + 1] + " all" : s + 1 === 3 && r === 3 ? "Deuce" : SAY[s + 1] + "-" + SAY[r]) + ".";
      if (rcvWin) nextR = "Game to the receivers" + after(rg + 1, sg) + ".";
      else if (s === 4) nextR = "Back to deuce" + (f === "star" && d === 2 ? " (3rd deuce: Star Point next)." : ".");
      else if (s === 3 && r === 3) nextR = "Advantage receivers.";
      else nextR = (r + 1 === s && r + 1 < 3 ? SAY[s] + " all" : r + 1 === 3 && s === 3 ? "Deuce" : SAY[s] + "-" + SAY[r + 1]) + ".";
      if (s === 3 && r === 3 && f === "golden") nextS = nextS.replace("Advantage servers.", "");
      lines.push("If the servers win the next point: " + nextS);
      lines.push("If the receivers win it: " + nextR);
      var gameNo = sg + rg + 1;
      lines.push("This is game " + gameNo + " of the set. " + (gameNo % 2 === 1 ? "Change ends when it finishes." : "No change of ends after it."));
      scOut.innerHTML = "<h2></h2>" + lines.map(function () { return "<p></p>"; }).join("");
      $("h2", scOut).textContent = h;
      $$("p", scOut).forEach(function (p, i) { p.textContent = lines[i]; });
    };
    scGroup("scall-f", "f", false); scGroup("scall-s", "s", true); scGroup("scall-r", "r", true); scGroup("scall-d", "d", true);
    $("#scall-sg").addEventListener("input", scRun); $("#scall-rg").addEventListener("input", scRun);
    scRun();
  }
  /* ---------- padel injuries: body area picker ---------- */
  var inj = $("#inj");
  if (inj && window.INJ) {
    var itxt = $("#inj-txt"), izb = $$("#inj-zones button"), idots = $$(".inj-dot", inj);
    var iz = store.get("pp-inj-z", null);
    var irender = function () {
      izb.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.z === iz ? "true" : "false"); });
      idots.forEach(function (d) { d.classList.toggle("on", d.dataset.z === iz); });
      var z = window.INJ[iz];
      if (!z) { itxt.innerHTML = "<h2>Pick an area</h2><p>Choose a body area to see what padel studies report and what helps.</p>"; return; }
      itxt.innerHTML = "<h2>" + z.t + "</h2><p>" + z.s + "</p><p><b>Padel moves that load it:</b> " + z.m + "</p><p><b>Habits that help:</b></p><ul class=\"b-why\">" + z.h.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul><p><b>Get it checked if:</b> " + z.r + "</p><p class=\"wr-src\">General information from a 2023 review of padel injury studies and NHS advice. Not a diagnosis: see a doctor or physiotherapist if pain lasts.</p>";
    };
    var ipick = function (z) { iz = z; store.set("pp-inj-z", iz); irender(); };
    izb.forEach(function (b) { b.addEventListener("click", function () { ipick(b.dataset.z); }); });
    idots.forEach(function (d) { d.style.cursor = "pointer"; d.addEventListener("click", function () { ipick(d.dataset.z); }); });
    irender();
  }

  /* ---------- padel injuries: prevention habits check ---------- */
  var injc = $("#injc");
  if (injc && window.INJH) {
    var hbox = $$("input", $("#injc-list")), hout = $("#injc-out");
    var hsaved = store.get("pp-injc", []);
    hbox.forEach(function (b) { b.checked = hsaved.indexOf(b.dataset.h) > -1; });
    var hrender = function () {
      var on = hbox.filter(function (b) { return b.checked; }).map(function (b) { return b.dataset.h; });
      store.set("pp-injc", on);
      var miss = hbox.filter(function (b) { return !b.checked; }).map(function (b) { return b.dataset.h; });
      var n = on.length, tot = hbox.length, h, p, cls;
      if (n === tot) { cls = " good"; h = "All " + tot + " habits: great"; p = "You do everything on the list. Keep it up, and still stop if something hurts."; }
      else if (n >= 6) { cls = " good"; h = n + " of " + tot + ": good habits"; p = "You're doing most of the right things. Add the last few:"; }
      else if (n >= 3) { cls = " mid"; h = n + " of " + tot + ": room to improve"; p = "Pick one or two of these to add first. The warm-up and shoes are the quickest wins."; }
      else { cls = " fault"; h = n + " of " + tot + ": start with the basics"; p = "Start with a proper warm-up and the right shoes, then add the rest over time:"; }
      hout.className = "result" + cls;
      hout.innerHTML = "<h2>" + h + "</h2><p>" + p + "</p>" + (miss.length ? '<ul class="b-why">' + miss.map(function (k) { var r = window.INJH[k]; return "<li>" + r[0] + (r[1] ? ' (<a href="' + r[1] + '" style="color:#e8f84a">' + r[2] + "</a>)" : "") + "</li>"; }).join("") + "</ul>" : "") + '<p class="wr-src">Based on general sports injury advice from NI Direct and the NHS. Habits lower the risk, they don\'t remove it.</p>';
    };
    hbox.forEach(function (b) { b.addEventListener("change", hrender); });
    $("#injc-reset").addEventListener("click", function () { hbox.forEach(function (b) { b.checked = false; }); hrender(); });
    hrender();
  }
  /* ---------- padel grip: shot grip finder ---------- */
  var gp = $("#gp");
  if (gp && window.GRIPS) {
    var gsh = $$("button", $("#gp-shots")), ghd = $$("button", $("#gp-hand"));
    var gst = store.get("pp-grip", { s: "vol", h: "r" });
    if (!window.GRIPS[gst.s]) gst.s = "vol";
    var GN = { c: "Continental grip", e: "Continental (eastern forehand is an option)", eb: "Continental (eastern backhand is an option)" };
    var grender = function () {
      store.set("pp-grip", gst);
      gsh.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === gst.s ? "true" : "false"); });
      ghd.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === gst.h ? "true" : "false"); });
      var r = window.GRIPS[gst.s], g = r[1];
      $("#gp-h").textContent = GN[g];
      $("#gp-p").textContent = r[0] + ": " + r[2];
      var bev = 1, alt = "";
      if (g === "e") { bev = gst.h === "r" ? 2 : 8; }
      if (g === "eb") { bev = gst.h === "r" ? 8 : 2; }
      $("#gp-mark").setAttribute("transform", "translate(110 110) rotate(" + ((bev - 1) * 45) + ") translate(0 -97)");
      if (g !== "c") alt = "The marker shows the optional grip: the V of your hand moves one bevel round, to bevel " + bev + ". For the continental grip it stays on bevel 1. ";
      else alt = "The marker shows where the V between your thumb and first finger sits: bevel 1, the top edge. ";
      $("#gp-src").textContent = alt + (gst.h === "l" ? "Left-handed: everything is mirrored." : "Right-handed view.");
    };
    gsh.forEach(function (b) { b.addEventListener("click", function () { gst.s = b.dataset.v; grender(); }); });
    ghd.forEach(function (b) { b.addEventListener("click", function () { gst.h = b.dataset.v; grender(); }); });
    grender();
  }

  /* ---------- padel grip: what grip am I using? ---------- */
  var gw = $("#gw");
  if (gw && $("#gw-bev")) {
    var gwb = $$("button", $("#gw-bev")), gws = $$("button", $("#gw-shot")), gwh = $$("button", $("#gw-hand"));
    var gwst = store.get("pp-gw", { b: 1, s: "net", h: "r" });
    if (!(gwst.b >= 1 && gwst.b <= 8)) gwst.b = 1;
    var GWN = { 1: ["c", "Continental grip"], 2: ["ef", "Eastern forehand grip"], 3: ["sw", "Semi-western forehand grip"], 4: ["w", "Western forehand grip"], 5: ["x", "Upside-down or very unusual grip"], 6: ["wb", "Extreme backhand grip"], 7: ["sb", "Semi-western backhand grip"], 8: ["eb", "Eastern backhand grip"] };
    var GWS = { net: "a volley at the net", serve: "the serve or return", over: "a bandeja, víbora or smash", glass: "a ball off the glass", fh: "a forehand drive from the back", bh: "a backhand from the back" };
    var gwrender = function () {
      store.set("pp-gw", gwst);
      gwb.forEach(function (b) { b.setAttribute("aria-pressed", +b.dataset.v === gwst.b ? "true" : "false"); });
      gws.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === gwst.s ? "true" : "false"); });
      gwh.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === gwst.h ? "true" : "false"); });
      /* bevels are numbered from the right-hander's view; mirror for left-handers */
      var rb = gwst.h === "l" ? (gwst.b === 1 ? 1 : (gwst.b === 5 ? 5 : 10 - gwst.b)) : gwst.b;
      var g = GWN[rb], k = g[0], s = gwst.s, ok;
      $("#gw-h").textContent = g[1];
      $("#gw-mark").setAttribute("transform", "translate(110 110) rotate(" + ((gwst.b - 1) * 45) + ") translate(0 -97)");
      if (k === "c") ok = "good";
      else if (k === "ef" && s === "fh") ok = "option";
      else if (k === "eb" && s === "bh") ok = "option";
      else ok = "change";
      var v = $("#gw-v"), p = $("#gw-p");
      if (ok === "good") { v.textContent = "Good grip for " + GWS[s] + "."; p.textContent = "The continental grip works for every padel shot. Keep the V on the top edge and reset it with your free hand on the throat after each shot."; }
      else if (ok === "option") { v.textContent = "Fine for " + GWS[s] + ", for improving players."; p.textContent = "Some coaches use this grip from the back of the court only. Turn back to continental with your free hand as you move forward, and never use it at the net. In your first months, continental is simpler."; }
      else if (k === "x") { v.textContent = "Change your grip."; p.textContent = "The V is on the bottom edge, so the racket is probably upside down in your hand or your hand has slid round. Stand the frame up, shake hands with the handle and put the V back on the top edge."; }
      else if (k === "sw" || k === "w") { v.textContent = "Change to continental for " + GWS[s] + "."; p.textContent = "This is a tennis-style forehand grip. It closes the racket face, so volleys, low balls and balls off the glass are much harder to control. Turn your hand back towards the top edge until the V sits on bevel 1."; }
      else { v.textContent = "Change to continental for " + GWS[s] + "."; p.textContent = (k === "ef" || k === "eb") ? "You are one bevel away from continental. That grip is only an option for " + (k === "ef" ? "forehand drives" : "backhands") + " from the back. Turn your hand one bevel back so the V sits on the top edge." : "This grip turns the racket face a long way. Turn your hand back so the V sits on the top edge, bevel 1."; }
      $("#gw-next").textContent = (gwst.h === "l" ? "Left-handed: the numbers are the same as in the drawing, so for you the eastern forehand is bevel 8 and the eastern backhand bevel 2, as in the grip types table. " : "") + "Next: try the shot grip finder above, or tick what you notice in the grip check below.";
    };
    gwb.forEach(function (b) { b.addEventListener("click", function () { gwst.b = +b.dataset.v; gwrender(); }); });
    gws.forEach(function (b) { b.addEventListener("click", function () { gwst.s = b.dataset.v; gwrender(); }); });
    gwh.forEach(function (b) { b.addEventListener("click", function () { gwst.h = b.dataset.v; gwrender(); }); });
    gwrender();
  }

  /* ---------- padel grip: pressure meter ---------- */
  var gpm = $("#gpm-r");
  if (gpm) {
    var gpmTxt = function (v) {
      if (v <= 2) return "Too loose. The racket can twist on a hard ball or a smash. Firm up a little, to about 4 or 5.";
      if (v <= 4) return "Light and relaxed. Good while you wait at the net or between points. Firm up a touch as you hit.";
      if (v <= 6) return "About right for rallies. Your hand is loose enough to react fast and turn the racket, but the racket will not move in your hand.";
      if (v === 7) return "Good at contact. Squeeze to about here just as you hit, then relax back to around 5.";
      return "Too tight for most shots. Holding at " + v + " out of 10 locks the wrist, tires the forearm and is linked to elbow pain. Relax to about 5 between shots.";
    };
    var gpmR = function () { var v = +gpm.value; $("#gpm-v").textContent = v; $("#gpm-out").textContent = gpmTxt(v); store.set("pp-gpm", v); };
    var gpv = store.get("pp-gpm", 5); if (gpv >= 1 && gpv <= 10) gpm.value = gpv;
    gpm.addEventListener("input", gpmR); gpmR();
  }

  /* ---------- padel grip: handle fit planner (22 Dec 2026) ---------- */
  var fitEl = $("#fit-out");
  if (fitEl && $("#fit-gap")) {
    var fgb = $$("button", $("#fit-gap")), fnb = $$("button", $("#fit-n")), fxb = $$("input", $("#fit-x"));
    var fst = store.get("pp-fit", { g: "ok", n: 1, x: [] });
    if (["none", "ok", "big"].indexOf(fst.g) < 0) fst.g = "ok";
    if (!(fst.n >= 0 && fst.n <= 3)) fst.n = 1;
    if (!Array.isArray(fst.x)) fst.x = [];
    fxb.forEach(function (b) { b.checked = fst.x.indexOf(b.dataset.f) > -1; });
    var frender = function () {
      fst.x = fxb.filter(function (b) { return b.checked; }).map(function (b) { return b.dataset.f; });
      store.set("pp-fit", fst);
      fgb.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === fst.g ? "true" : "false"); });
      fnb.forEach(function (b) { b.setAttribute("aria-pressed", +b.dataset.v === fst.n ? "true" : "false"); });
      var has = function (k) { return fst.x.indexOf(k) > -1; };
      var n = fst.n, h, p, after, extra = [];
      if (fst.g === "none" || (fst.g === "ok" && has("sq") && !has("turn"))) {
        if (n >= 3) { h = "Thicker base, not more layers"; p = "You already have three or more overgrips and the handle still feels thin. More layers get soft and lumpy. Try a thicker base (replacement) grip with one overgrip on top, or look at a racket with a thicker handle."; }
        else if (fst.g === "none") { h = "Add one overgrip (" + (n + 1) + " in total)"; p = "Your fingers dig into your palm, so the handle is too thin for your hand. Add one layer, or first try wrapping the top overgrip with more overlap. Then do the finger test again: you want about one finger of gap."; }
        else { h = "Try more overlap first"; p = "Your gap looks fine, but squeezing harder as you play can mean the handle is a touch thin. Rewrap the top overgrip with more overlap; add a layer only if that is not enough."; }
      } else if (fst.g === "big" || has("turn")) {
        if (n === 0) { h = "Wrap with little overlap"; p = "With only the base grip on, the handle is as thin as it gets. Add one thin overgrip with very little overlap for grip, and relax your hand. If it is still too big, a racket with a thinner handle (some brands make one for smaller hands, and junior rackets have thinner handles) is the answer."; }
        else { after = n - 1; h = after === 0 ? "Take the overgrip off, or overlap less" : "Take one layer off (" + after + " left)"; p = "A handle that is too thick is hard to turn at the net and hard to hold relaxed. Remove one layer, or rewrap the top one with less overlap. Keep at least one fresh overgrip on top for grip if you can."; if (after === 0) p += " Many players keep one thin overgrip on and simply overlap it less."; }
      } else {
        h = "Keep your set-up (" + n + (n === 1 ? " overgrip)" : " overgrips)"); p = "About one finger of gap is the size most guides aim for. Leave the layers as they are and just replace the top overgrip when it wears.";
      }
      if (has("old")) extra.push("Replace the worn top overgrip before you change anything else. A slippery grip makes any handle feel wrong and makes you squeeze.");
      if (has("arm")) extra.push("Sore forearm, wrist or elbow: check grip pressure on the meter above (about 5 out of 10 between shots) and see the padel elbow and wrist pain guides. Pain that lasts needs a physio or doctor.");
      $("#fit-h").textContent = h;
      $("#fit-p").textContent = p + (extra.length ? " " + extra.join(" ") : "");
      $("#fit-s").textContent = "One standard overgrip is about 0.6 mm thick and adds roughly 2 to 4 mm round the handle. One to three overgrips is common. Redo the finger test after every change.";
    };
    fgb.forEach(function (b) { b.addEventListener("click", function () { fst.g = b.dataset.v; frender(); }); });
    fnb.forEach(function (b) { b.addEventListener("click", function () { fst.n = +b.dataset.v; frender(); }); });
    fxb.forEach(function (b) { b.addEventListener("change", frender); });
    frender();
  }

  /* ---------- padel grip: wrist strap check (27 Dec 2026) ---------- */
  var scEl = $("#sc-out");
  if (scEl && $("#sc-list")) {
    var scb = $$("input", $("#sc-list"));
    var scs = store.get("pp-sc", []);
    if (!Array.isArray(scs)) scs = [];
    scb.forEach(function (b) { b.checked = scs.indexOf(b.dataset.s) > -1; });
    var SCM = {
      off: "Put the strap on before every point. The FIP rules say every racket has a cord and it is worn on the wrist, and if the racket leaves your hand and hits the ball you lose the point.",
      loose: "Slide the stopper further down so the loop sits just above the wrist bone and cannot slip over your hand.",
      tight: "Loosen the stopper a little. Snug is enough: you should turn your wrist freely and the cord should not leave a mark.",
      twist: "Put your hand through the loop before you take your grip and let the cord hang behind your wrist, not round the handle.",
      worn: "Replace the cord. Sweat and wear weaken the fibres and the knot; brands sell replacement cords and some rackets have clip-off cords.",
      long: "Check it: under the FIP rules the cord must not be stretchy and must be 35 cm long at most. A longer or elastic cord is not allowed in official play."
    };
    var screnderS = function () {
      var on = scb.filter(function (b) { return b.checked; }).map(function (b) { return b.dataset.s; });
      store.set("pp-sc", on);
      var rule = on.indexOf("off") > -1 || on.indexOf("long") > -1 || on.indexOf("worn") > -1;
      $("#sc-h").textContent = !on.length ? "Ready to play" : rule ? "Fix this before you play" : on.length === 1 ? "One small fix" : on.length + " small fixes";
      $("#sc-p").textContent = !on.length ? "Hand through the loop, stopper down until snug, cord behind the wrist, then the continental grip. Tick anything that feels wrong and the fix appears here." : on.map(function (k) { return SCM[k]; }).join(" ");
    };
    scb.forEach(function (b) { b.addEventListener("change", screnderS); });
    screnderS();
  }

  /* ---------- court sizes compared: ceiling height checker (27 Dec 2026) ---------- */
  var hhEl = $("#hh-out");
  if (hhEl && $("#hh-r")) {
    var hhR = $("#hh-r"), hhU = "m";
    var hhFt = function (m) { var i = Math.round(m * 39.3701); return Math.floor(i / 12) + " ft " + (i % 12) + " in"; };
    var hhF = function (m) { return hhU === "ft" ? hhFt(m) : m.toFixed(1) + " m"; };
    var HH = [
      ["Padel", [[6, "a", "Too low", "below the FIP minimum of 6 m"], [8, "i", "Meets the FIP minimum", "LTA Padel wants 8 m over the net"], [99, "b", "Meets FIP and LTA", "6 m at the ends and 8 m over the net"]]],
      ["Tennis", [[9, "a", "Too low at the net", "the LTA asks for 9 m over the net"], [99, "b", "Enough at the net", "9 m (LTA) to 9.14 m (WA guide)"]]],
      ["Badminton", [[6.7, "a", "Too low", "recreational halls start at about 6.7 m"], [7.5, "i", "Recreational", "competition wants 7.5-9 m"], [9, "i", "Competition", "BWF tournaments ask for 9 m"], [12, "b", "BWF tournaments", "12 m is needed for the Olympics and World Tour"], [99, "b", "Top international", "meets the 12 m BWF asks for at the biggest events"]]],
      ["Squash", [[5.64, "a", "Too low", "a singles court needs 5.64 m"], [7.31, "b", "Singles court", "a doubles court needs 7.31 m"], [99, "b", "Singles and doubles", "meets both World Squash heights"]]],
      ["Table tennis", [[3, "a", "Too low", "club and recreational play needs 3 m"], [4, "i", "Club and recreational", "English national events want 4 m"], [5, "i", "National events", "ITTF international events want 5 m"], [99, "b", "International", "meets the 5 m ITTF minimum"]]],
      ["Pickleball", [[4.9, "a", "Low for lobs", "builders suggest about 16-18 ft; there is no official minimum"], [5.5, "i", "Within builder advice", "about 16-18 ft suggested; not an official rule"], [99, "b", "Plenty for lobs", "above the 16-18 ft builders suggest; not an official rule"]]]
    ];
    var hhRender = function () {
      var h = +hhR.value;
      $("#hh-v").textContent = hhF(h);
      var fit = 0;
      hhEl.innerHTML = '<ul class="check" style="margin:0">' + HH.map(function (sp) {
        var b = sp[1].filter(function (x) { return h < x[0]; })[0] || sp[1][sp[1].length - 1];
        if (b[1] !== "a") fit++;
        return '<li style="list-style:none;padding:4px 0"><strong>' + sp[0] + '</strong> <span class="pill ' + b[1] + '">' + b[2] + '</span> <span class="muted">' + b[3] + '</span></li>';
      }).join("") + '</ul><p style="margin:8px 0 0"><strong>' + fit + ' of 6 sports</strong> fit under ' + hhF(h) + '.</p>';
    };
    hhR.addEventListener("input", hhRender);
    $$("button", $("#hh-u")).forEach(function (bt) {
      bt.addEventListener("click", function () {
        hhU = bt.dataset.v;
        $$("button", $("#hh-u")).forEach(function (x) { x.setAttribute("aria-pressed", x === bt ? "true" : "false"); });
        hhRender();
      });
    });
    hhRender();
  }

  /* ---------- padel grip: grip check ---------- */
  var gc = $("#gc");
  if (gc && window.GCFIX) {
    var gbox = $$("input", $("#gc-list")), gout = $("#gc-out");
    var gsv = store.get("pp-gc", []);
    gbox.forEach(function (b) { b.checked = gsv.indexOf(b.dataset.g) > -1; });
    var gcrender = function () {
      var on = gbox.filter(function (b) { return b.checked; }).map(function (b) { return b.dataset.g; });
      store.set("pp-gc", on);
      var fx = [];
      on.forEach(function (k) { var f = window.GCFIX[k]; if (f && fx.indexOf(f) < 0) fx.push(f); });
      var h, p, cls;
      if (!on.length) { cls = ""; h = "Your grip check"; p = "Tick what you notice and your fixes appear here. Nothing to tick? Your grip sounds good: keep it relaxed and continental."; }
      else if (fx.length >= 3) { cls = " mid"; h = fx.length + " things to fix"; p = "Work on one at a time, starting with the first. Small grip changes feel odd for a few sessions, then natural."; }
      else { cls = " good"; h = fx.length === 1 ? "One quick fix" : "Two quick fixes"; p = "Small changes, big difference:"; }
      var lk = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
      gout.className = "result" + cls;
      gout.innerHTML = "<h2>" + h + "</h2><p>" + p + "</p>" + (fx.length ? '<ul class="b-why">' + fx.map(function (f) { return "<li>" + f + "</li>"; }).join("") + "</ul>" : "") +
        (on.length ? '<p class="wr-src">General coaching advice. Pain that doesn\'t go away? See ' + lk("padel-injuries", "padel injuries") + ". Next: practise with the " + lk("drills", "drills planner") + ".</p>" : "");
    };
    gbox.forEach(function (b) { b.addEventListener("change", gcrender); });
    $("#gc-reset").addEventListener("click", function () { gbox.forEach(function (b) { b.checked = false; }); gcrender(); });
    gcrender();
  }

  /* ---------- overheads: bandeja vs víbora vs smash chooser ---------- */
  var oh = $("#oh");
  if (oh && window.OHS) {
    var ogr = $$("[data-oh]", oh);
    var ost = store.get("pp-oh", { pos: "mid", ball: "easy", opp: "back", lvl: "new" });
    var ZONE = { smash: [280, 50, 70, 140], vibora: [362, 22, 56, 54], bandeja: [366, 40, 48, 160], glass: [370, 40, 44, 160] };
    var MEX = { near: 185, mid: 95, deep: 45 };
    var opick = function () {
      var why = [], k;
      if (ost.ball === "over") { k = "glass"; why.push("The ball will go over you, so an overhead would be hit late and off balance."); }
      else if (ost.ball === "hard") { k = "bandeja"; why.push("You are stretching or moving back, so control beats power."); if (ost.pos === "deep") why.push("If you can't get behind it at all, letting it go to the glass is fine too."); }
      else if (ost.pos === "near") { k = "smash"; why.push("High, slow ball and you are close to the net: the best chance to finish."); if (ost.lvl === "new") why.push("Still new? Go for placement over power."); }
      else if (ost.pos === "mid") {
        if (ost.lvl === "new") { k = "bandeja"; why.push("From the service line a bandeja is the safe choice while you are learning. The víbora comes later."); }
        else { k = "vibora"; why.push("Balanced around the service line with a comfortable ball: room to attack with spin."); }
      } else { k = "bandeja"; why.push("From deep, a smash usually comes back off their glass. Keep the net with a deep bandeja."); }
      if (ost.opp === "net" && k !== "smash" && k !== "glass") why.push("They are at the net, so a deep, low ball pushes them back. Don't leave it short.");
      if (ost.opp === "net" && k === "smash") why.push("They are close: aim at their feet or between them, not at their bodies.");
      return [k, why];
    };
    var orender = function () {
      store.set("pp-oh", ost);
      ogr.forEach(function (g) { $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === ost[g.dataset.oh] ? "true" : "false"); }); });
      var r = opick(), k = r[0], s = window.OHS[k], z = ZONE[k];
      $("#oh-h").textContent = s.h;
      $("#oh-p1").textContent = s.what;
      $("#oh-how").innerHTML = s.how.map(function (x) { return "<li>" + x + "</li>"; }).join("");
      $("#oh-aim").innerHTML = "<b>Aim:</b> " + s.aim + ". <b>Then:</b> " + s.after;
      $("#oh-why").textContent = "Why: " + r[1].join(" ");
      var zr = $("#oh-zone"); zr.setAttribute("x", z[0]); zr.setAttribute("y", z[1]); zr.setAttribute("width", z[2]); zr.setAttribute("height", z[3]);
      var mx = MEX[ost.pos], my = 140, tx = z[0] + z[2] / 2, ty = z[1] + z[3] / 2;
      $("#oh-me").setAttribute("cx", mx); $("#oh-me").setAttribute("cy", my);
      $("#oh-p").setAttribute("cx", ost.pos === "deep" ? 45 : (ost.pos === "near" ? 185 : 110));
      var opx = ost.opp === "net" ? 262 : 392;
      $$(".oh-op", oh).forEach(function (c) { c.setAttribute("cx", opx); });
      var d = k === "glass" ? "M" + mx + " " + my + " L26 " + (my - 10) + " Q220 -30 " + tx + " " + ty : "M" + mx + " " + my + " Q" + ((mx + tx) / 2) + " " + (k === "smash" ? 80 : 30) + " " + tx + " " + ty;
      $("#oh-path").setAttribute("d", d);
    };
    ogr.forEach(function (g) { $$("button", g).forEach(function (b) { b.addEventListener("click", function () { ost[g.dataset.oh] = b.dataset.v; orender(); }); }); });
    orender();
  }

  /* ---------- intermediate racket upgrade check ---------- */
  var irb = $("#ir");
  if (irb && window.IRGO) {
    var igr = $$("[data-ir]", irb);
    var ist = store.get("pp-ir", { shape: "round", weight: "x", face: "glass", often: "2", style: "allround", arm: "no", feel: "power" });
    var NM = { round: "Round", teardrop: "Teardrop", diamond: "Diamond", light: "under 355 g", mid: "355 to 370 g", heavy: "over 370 g", glass: "Fibreglass", carbon: "Carbon" };
    var ipick = function () {
      var a = ist, why = [], t = {};
      var sore = a.arm === "yes";
      if (a.style === "control" || sore) t.shape = (a.style === "control" || a.feel === "control") ? "round" : "teardrop";
      else if (a.style === "attack" && a.often === "4" && a.feel !== "control") t.shape = "diamond";
      else t.shape = "teardrop";
      if (a.feel === "control" && t.shape === "diamond") t.shape = "teardrop";
      t.bal = t.shape === "round" ? "Low (head-light)" : (t.shape === "diamond" ? "Medium to high" : "Medium");
      if (sore && t.shape !== "round") t.bal = "Low to medium";
      t.w = (sore || a.feel === "heavy") ? "light" : (t.shape === "diamond" ? "heavy" : "mid");
      t.wt = t.w === "light" ? "About 355 to 365 g" : (t.w === "heavy" ? "About 365 to 375 g" : "About 360 to 370 g");
      t.core = sore ? "Soft" : (t.shape === "diamond" ? "Medium to firm" : "Soft or medium");
      t.face = sore ? "glass" : (a.often === "1" ? "glass" : "either");
      t.ft = t.face === "glass" ? "Fibreglass" : (t.shape === "diamond" ? "Carbon" : "Fibreglass or carbon");
      // compare
      var rows = [], changes = 0, unknown = 0;
      var row = function (lab, tgt, cur, same) {
        var tag;
        if (cur === "x") { tag = "check yours"; unknown++; } else if (same) tag = "keep"; else { tag = "change"; changes++; }
        rows.push([lab, tgt + " (" + tag + (cur !== "x" && !same ? ", yours: " + NM[cur] : "") + ")"]);
      };
      row("Shape", NM[t.shape], a.shape, a.shape === t.shape);
      rows.push(["Balance", t.bal]);
      row("Weight", t.wt, a.weight, a.weight === t.w || (t.w === "light" && a.weight === "light"));
      rows.push(["Core", t.core]);
      row("Face", t.ft, a.face, t.face === "either" ? (t.shape === "diamond" ? a.face === "carbon" : true) : a.face === t.face);
      // reasons
      if (t.shape === "teardrop") why.push("Teardrop is the usual next step: more punch than round, with a sweet spot that still forgives.");
      if (t.shape === "round") why.push(sore ? "Round rackets have a big, central sweet spot and usually a low balance, which is easier on the arm." : "You win with control, and round gives the biggest, most forgiving sweet spot.");
      if (t.shape === "diamond") why.push("You attack and play a lot, so a diamond's extra head weight can pay off. Try one first: the sweet spot is small and high.");
      if (t.shape === "diamond" && a.shape === "round") why.push("Round straight to diamond is a big jump. Many players try a teardrop in between.");
      if (sore) why.push("Sore arm: stay light, low balance and soft, and avoid stiff, head-heavy rackets.");
      if (a.feel === "heavy") why.push("A tired arm late in matches points to a lighter racket or a lower balance.");
      if (a.feel === "control") why.push("Balls flying long: more power will not help. Keep the balance low to medium.");
      if (a.feel === "power" && t.shape !== "round") why.push("More power comes from a slightly higher balance and a firmer feel, but timing and the overhead technique matter more.");
      if (a.style === "attack" && t.shape !== "diamond" && !sore) why.push(a.often === "4" ? "Get control of long balls first. A diamond can come later." : "A diamond is usually for players who play most days. Teardrop gives you power without the risk.");
      var h, p, cls;
      if (a.feel === "worn") { cls = " mid"; h = "Check it, then replace it"; p = "A racket that feels dead or damaged is the clearest reason to buy a new one. Here is what to look for:"; }
      else if (a.often === "1" && a.feel === "fine") { cls = " good"; h = "Keep your racket"; p = "You play once a week or less and nothing bothers you. Spend on a new overgrip or a lesson instead. When you do upgrade, look for:"; }
      else if (changes === 0 && unknown === 0) { cls = " good"; h = "Your racket already fits"; p = "Your specs match what suits your game. Keep it unless it is worn. If you replace it, stay close to:"; }
      else if (changes === 0) { cls = " mid"; h = "Check your racket's label"; p = "What you know matches. Check the rest on the frame or shop page, or with the balance decoder. Look for:"; }
      else { cls = ""; h = changes === 1 ? "Change one thing" : "Time for a different racket"; p = "For your game, look for:"; }
      return { cls: cls, h: h, p: p, rows: rows, why: why, shape: t.shape };
    };
    var irender = function () {
      store.set("pp-ir", ist);
      igr.forEach(function (g) { $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === ist[g.dataset.ir] ? "true" : "false"); }); });
      var r = ipick(), out = $("#ir-out");
      out.className = "result" + r.cls;
      $("#ir-h").textContent = r.h;
      $("#ir-p").textContent = r.p;
      $("#ir-spec").innerHTML = r.rows.map(function (x) { return "<dt>" + x[0] + "</dt><dd>" + x[1] + "</dd>"; }).join("");
      $("#ir-why").innerHTML = r.why.map(function (x) { return "<li>" + x + "</li>"; }).join("");
      var lk = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
      $("#ir-shop").innerHTML = '<a href="' + window.IRGO[r.shape] + '" rel="sponsored nofollow noopener" target="_blank" style="color:#e8f84a;font-weight:700">Browse ' + r.shape + " rackets</a> (affiliate link) · Compare specs in the " + lk("racket-balance", "balance decoder") + (ist.feel === "worn" ? " · Run the " + lk("racket-care", "racket health check") : "");
    };
    igr.forEach(function (g) { $$("button", g).forEach(function (b) { b.addEventListener("click", function () { ist[g.dataset.ir] = b.dataset.v; irender(); }); }); });
    irender();
  }

  /* ---------- padel gift finder + voucher ---------- */
  var gfb = $("#gf");
  if (gfb && window.GFGO) {
    var ggr = $$("[data-gf]", gfb);
    var gst = store.get("pp-gf", { who: "reg", budget: "m", racket: "yes", specs: "no", shoes: "no", bag: "no" });
    var gl = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var ga = function (k, t) { return '<a href="' + window.GFGO[k] + '" rel="sponsored nofollow noopener" target="_blank" style="color:#e8f84a">' + t + "</a> (affiliate link)"; };
    var BO = { s: 0, m: 1, l: 2, xl: 3 };
    var gpick = function () {
      var a = gst, b = BO[a.budget], L = [], warn = "";
      var add = function (min, max, score, h, t) { if (b >= min && b <= max) L.push({ s: score, h: h, t: t }); };
      add(0, 3, a.who === "new" ? 3 : 6, "Padel balls", "Everyone runs out. A can holds 3 balls; bigger budgets can buy a multi-pack. " + ga("padel-balls", "Shop balls"));
      add(0, 1, a.racket === "yes" ? 6 : 2, "A pack of overgrips", "Cheap and always needed when the handle gets slippery. " + ga("padel-overgrips", "Shop overgrips") + " · " + gl("padel-grip", "How to fit one"));
      add(0, 1, a.racket === "yes" ? 4 : 0, "Frame protector tape", "Guards the top of the frame against chips off the glass. " + gl("racket-care", "Racket care tips"));
      add(0, 0, 3, "Sweatbands and padel socks", "Small, useful and hard to get wrong.");
      add(1, 1, a.bag === "no" && a.racket === "yes" ? 5 : 2, "A racket cover or small backpack", "Keeps sand, heat and knocks off the racket. " + ga("padel-bags", "Shop bags"));
      add(1, 2, a.who === "keen" ? 4 : 5, "A court booking", "Book a court for four and play together. Ask the club about gift vouchers or court credit, or print the voucher below.");
      add(2, 3, a.bag === "no" ? 7 : 1, "A padel bag", "Holds rackets, shoes and balls in one. " + ga("padel-bags", "Shop bags"));
      add(2, 3, a.shoes === "no" ? 7 : 2, "Padel shoes", "Check their size and get a herringbone sole for most courts. Keep the gift receipt. " + ga("padel-shoes", "Shop shoes") + " · " + gl("padel-shoes", "Which sole?"));
      add(2, 3, a.who === "new" ? 8 : (a.who === "reg" ? 5 : 3), b === 3 ? "A block of lessons" : "A lesson with a coach", "Lessons change a game more than gear does, at any level. Ask the club or a local coach for a voucher.");
      if (a.racket === "no") add(2, 3, 9, "Their first racket", "Pick round, light, soft and head-light. " + ga("padel-round-rackets", "Shop round rackets") + " · " + gl("cheap-padel-rackets", "What to look for"));
      if (a.racket === "yes" && a.specs === "yes") add(3, 3, a.who === "keen" ? 8 : 4, "A racket they have tried", "Only the model they already like, or one with the same shape, weight and balance. " + gl("intermediate-padel-racket", "Upgrade check"));
      if (a.racket === "yes" && a.specs === "no") add(3, 3, a.who === "keen" ? 6 : 3, "A racket voucher", "Give the money for their next racket and let them demo and choose. " + gl("racket-finder", "Racket finder"));
      add(3, 3, a.who === "keen" ? 5 : 2, "A padel weekend or camp", "For keen players: coaching and games over a few days. Check what is included before you book.");
      add(0, 3, 1, "An Americano night", "Free to organise: book courts, invite friends and use our " + gl("americano", "Americano draw maker") + ".");
      L.sort(function (x, y) { return y.s - x.s; });
      L = L.slice(0, 5);
      if (a.racket === "yes" && a.specs === "no") warn = "Skip a surprise racket: regular players are picky, and the wrong weight or balance can hurt their arm.";
      else if (a.racket === "no") warn = "A first racket is a safe gift. Avoid stiff, heavy or diamond rackets for a new player.";
      else warn = "Keep the gift receipt for anything with a size or a feel, like shoes and rackets.";
      var who = { "new": "a new player", reg: "a weekly player", keen: "a keen player" }[a.who];
      return { h: "Top gifts for " + who, p: "Best first, for your budget:", L: L, warn: warn };
    };
    var grender = function () {
      store.set("pp-gf", gst);
      ggr.forEach(function (g) { $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === gst[g.dataset.gf] ? "true" : "false"); }); });
      var r = gpick();
      $("#gf-h").textContent = r.h;
      $("#gf-p").textContent = r.p;
      $("#gf-list").innerHTML = r.L.map(function (x) { return "<li><b>" + x.h + "</b><span>" + x.t + "</span></li>"; }).join("");
      $("#gf-warn").textContent = r.warn;
    };
    ggr.forEach(function (g) { $$("button", g).forEach(function (b) { b.addEventListener("click", function () { gst[g.dataset.gf] = b.dataset.v; grender(); }); }); });
    grender();
  }
  var gvb = $("#gv");
  if (gvb) {
    var GV = { lesson: "A padel lesson", court: "A court booking for four", americano: "An Americano night with friends", racket: "A new racket of your choice", shoes: "New padel shoes, we'll choose together" };
    var vst = store.get("pp-gv", { gift: "lesson", own: "", to: "", from: "", msg: "", date: "" });
    var vin = { own: $("#gv-own"), to: $("#gv-to"), from: $("#gv-from"), msg: $("#gv-msg"), date: $("#gv-date") };
    Object.keys(vin).forEach(function (k) { vin[k].value = vst[k] || ""; vin[k].addEventListener("input", function () { vst[k] = vin[k].value; vrender(); }); });
    var vbtn = $$("[data-gv] button", gvb);
    var vrender = function () {
      store.set("pp-gv", vst);
      vbtn.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === vst.gift ? "true" : "false"); });
      vin.own.parentNode.style.display = vst.gift === "own" ? "" : "none";
      $("#gv-gift").textContent = vst.gift === "own" ? (vst.own || "Your gift here") : GV[vst.gift];
      $("#gv-to-o").textContent = vst.to || "you";
      $("#gv-from-o").textContent = vst.from || "me";
      $("#gv-msg-o").textContent = vst.msg;
      $("#gv-date-o").textContent = vst.date ? " · Use by " + vst.date : "";
    };
    vbtn.forEach(function (b) { b.addEventListener("click", function () { vst.gift = b.dataset.v; vrender(); }); });
    $("#gv-print").addEventListener("click", function () {
      var root = document.createElement("div"); root.id = "gv-print-root"; root.appendChild($("#gv-card").cloneNode(true)); root.firstChild.removeAttribute("id");
      document.body.appendChild(root); document.body.classList.add("print-gv"); window.print();
      setTimeout(function () { document.body.classList.remove("print-gv"); if (root.parentNode) root.parentNode.removeChild(root); }, 500);
    });
    vrender();
  }

  /* ---------- padel equipment: kit planner / packing list ---------- */
  var kpb = $("#kp");
  if (kpb && window.KPGO) {
    var kgr = $$("[data-kp]", kpb);
    var kst = store.get("pp-kp", { often: "first", where: "in", wx: "mild", racket: "no", shoes: "run" });
    var ktick = store.get("pp-kp-tick", {});
    var kl = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var ka = function (k, t) { return '<a href="' + window.KPGO[k] + '" rel="sponsored nofollow noopener" target="_blank" style="color:#e8f84a">' + t + "</a> (affiliate link)"; };
    var kbuild = function () {
      var a = kst, M = [], G = [], S = [];
      var reg = a.often === "week", first = a.often === "first";
      if (a.racket === "no") M.push(["racket", "A padel racket", first ? "Rent one at the club or borrow one. Ask when you book." : "Rent for now, or buy a round, light, forgiving racket. " + kl("racket-finder", "Racket finder") + " · " + ka("padel-round-rackets", "Round rackets")]);
      else M.push(["racket", "Your racket", "Check the frame for cracks and the grip for wear. " + kl("racket-care", "Racket health check")]);
      M.push(["balls", "A can of padel balls (3 balls)", "Fresh balls bounce properly. Padel balls, not tennis balls. " + ka("padel-balls", "Shop balls")]);
      if (a.shoes === "padel") M.push(["shoes", "Your padel shoes", "Check the sole is not worn smooth. " + kl("padel-shoes", "When to replace")]);
      else if (a.shoes === "tennis") M.push(["shoes", "Your tennis or clay court shoes", reg ? "Fine to start, but padel shoes with a herringbone sole grip sand turf better if you play every week. " + ka("padel-shoes", "Shop padel shoes") : "Fine for now. " + kl("padel-shoes", "Shoe finder")]);
      else M.push(["shoes", "Court shoes, not running shoes", (first ? "Borrow tennis, clay court or padel shoes if you can. Running shoes slip on sand turf and give little side support. " : "Running shoes slip on sand turf and give little side support. Get padel shoes with a herringbone sole. " + ka("padel-shoes", "Shop padel shoes") + " · ") + kl("padel-shoes", "Which sole?")]);
      M.push(["top", a.wx === "cold" ? "A light technical top plus a base layer" : "A light technical top", "Polyester or similar that dries fast, not heavy cotton."]);
      M.push(["bottom", a.wx === "cold" && a.where === "out" ? "Leggings or joggers (or shorts with a layer)" : "Shorts, sports skirt or leggings with a pocket", "Stretchy, with a deep pocket for the second ball."]);
      M.push(["socks", "Padded sports socks", "Thin socks give blisters when you slide."]);
      M.push(["water", "A water bottle", a.wx === "warm" ? "Bring extra in the heat." : "Sip between games."]);
      if (a.wx === "cold") G.push(["jacket", "A windproof jacket or warm layer", "For the warm-up and between games. Take it off once you are warm."]);
      else G.push(["layer", "A light layer for the warm-up", "Keeps you warm while you get loose. " + kl("warm-up", "Warm-up timer")]);
      if (a.where === "out" && a.wx !== "cold") G.push(["sun", "Cap or visor, sports sunglasses and sun cream", "Glare off the glass and turf is strong on sunny days."]);
      if (a.where === "out" && a.wx === "cold") G.push(["hat", "A hat and gloves for before and after", "Hands go cold fast between games outdoors."]);
      G.push(["towel", "A small towel and a wristband", "Stops sweat running down to your hand and grip."]);
      if (a.racket === "yes" || !first) G.push(["grip", "A spare overgrip", "Swap it when the handle feels slippery. " + kl("padel-grip", "How to fit one") + " · " + ka("padel-overgrips", "Shop overgrips")]);
      if (reg) G.push(["bag", "A padel bag or sports bag", "One bag for racket, shoes and balls. A thermal pocket helps in heat and cold. " + ka("padel-bags", "Shop bags")]);
      G.push(["booking", "Your court booking and three other players", first ? "Check the booking time and arrive 10 minutes early. " + kl("beginners", "First match checklist") : "Need a format for 8 or more? " + kl("americano", "Americano draw maker")]);
      if (!reg) S.push(["sbag", "A dedicated padel bag", "Any sports bag works until you play every week."]);
      if (first && a.racket === "no") S.push(["sgrip", "Overgrips and frame protector", "Not needed on a rented racket."]);
      if (a.racket === "yes" && !reg) S.push(["sprot", "Frame protector tape", "Optional. It guards against chips but adds a few grams at the top."]);
      S.push(["sclothes", "Branded padel clothes", "Any tennis or gym kit works the same."]);
      if (first) S.push(["sracket", "Buying an expensive racket", "Play a few games first, then choose with the " + kl("racket-finder", "racket finder") + "."]);
      return { M: M, G: G, S: S };
    };
    var kgrp = function (title, L, skip) {
      if (!L.length) return "";
      return '<h3 class="kp-g">' + title + '</h3><ul class="kp-l">' + L.map(function (x) {
        if (skip) return '<li class="kp-skip"><span><b>' + x[1] + "</b><small>" + x[2] + "</small></span></li>";
        return '<li><label><input type="checkbox" data-k="' + x[0] + '"' + (ktick[x[0]] ? " checked" : "") + "><span><b>" + x[1] + "</b><small>" + x[2] + "</small></span></label></li>";
      }).join("") + "</ul>";
    };
    var klast;
    var krender = function () {
      store.set("pp-kp", kst);
      kgr.forEach(function (g) { $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === kst[g.dataset.kp] ? "true" : "false"); }); });
      var r = kbuild(); klast = r;
      var n = r.M.length + r.G.length, done = r.M.concat(r.G).filter(function (x) { return ktick[x[0]]; }).length;
      $("#kp-h").textContent = { first: "Your first game kit", some: "Your padel bag", week: "Your weekly padel kit" }[kst.often];
      $("#kp-p").textContent = done + " of " + n + " packed. Must bring: " + r.M.length + " items.";
      $("#kp-list").innerHTML = kgrp("Must bring", r.M) + kgrp("Good to have", r.G) + kgrp("Skip for now", r.S, true);
      $$("#kp-list input").forEach(function (c) { c.addEventListener("change", function () { if (c.checked) ktick[c.dataset.k] = 1; else delete ktick[c.dataset.k]; store.set("pp-kp-tick", ktick); var d2 = klast.M.concat(klast.G).filter(function (x) { return ktick[x[0]]; }).length; $("#kp-p").textContent = d2 + " of " + n + " packed. Must bring: " + klast.M.length + " items."; }); });
      $("#kp-next").innerHTML = "Next: " + kl("beginners", "first match rules") + " · " + kl("padel-shoes", "shoe finder") + " · " + kl("racket-finder", "racket finder");
    };
    kgr.forEach(function (g) { $$("button", g).forEach(function (b) { b.addEventListener("click", function () { kst[g.dataset.kp] = b.dataset.v; krender(); }); }); });
    $("#kp-clear").addEventListener("click", function () { ktick = {}; store.set("pp-kp-tick", ktick); krender(); });
    $("#kp-copy").addEventListener("click", function () {
      var strip = function (h) { var d = document.createElement("div"); d.innerHTML = h; return d.textContent; };
      var line = function (x) { return (ktick[x[0]] ? "[x] " : "[ ] ") + x[1]; };
      var txt = "My padel kit list\n\nMust bring\n" + klast.M.map(line).join("\n") + "\n\nGood to have\n" + klast.G.map(line).join("\n") + "\n\nSkip for now\n" + klast.S.map(function (x) { return "- " + x[1] + ": " + strip(x[2]); }).join("\n") + "\n\nhttps://padelglassbox.com/padel-equipment";
      var ok = function () { toast("List copied"); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(ok, function () { toast("Copy failed"); }); else toast("Copy not supported");
    });
    krender();
  }

  /* ---------- padel racket for kids: junior size finder ---------- */
  var jrb = $("#jr");
  if (jrb && window.JRGO) {
    var jgr = $$("[data-jr]", jrb);
    var jst = store.get("pp-jr", { age: "1", h: "x", build: "a", play: "try", sore: "no" });
    var jl = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var jg = function (k, t) { return '<a href="' + window.JRGO[k] + '" rel="sponsored nofollow noopener" target="_blank" style="color:#e8f84a">' + t + "</a> (affiliate link)"; };
    var JB = [
      { w: [210, 260], t: "Mini or foam racket", s: "Round", c: "Soft foam", f: "Fibreglass or foam", g: "Smallest junior handle" },
      { w: [260, 300], t: "Light junior racket", s: "Round", c: "Soft EVA or foam", f: "Fibreglass", g: "Thin junior handle" },
      { w: [300, 330], t: "Junior racket", s: "Round", c: "Soft EVA", f: "Fibreglass", g: "Junior handle, add an overgrip as hands grow" },
      { w: [330, 355], t: "Older junior or light adult racket", s: "Round, or teardrop for a strong, keen player", c: "Soft or medium EVA", f: "Fibreglass", g: "Junior or adult handle with a thin overgrip" },
      { w: [350, 360], t: "Light adult racket", s: "Round to start", c: "Soft EVA", f: "Fibreglass, carbon later", g: "Adult handle" }
    ];
    var jrender = function () {
      store.set("pp-jr", jst);
      jgr.forEach(function (g) { $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === jst[g.dataset.jr] ? "true" : "false"); }); });
      var a = +jst.age, i = a, note = [];
      if (jst.h !== "x") { var h = +jst.h, ha = Math.min(a, 3); if (h > ha && a < 4) { i++; note.push("tall for their age, so one band up"); } else if (h < ha) { i--; note.push("small for their age, so one band down"); } }
      if (jst.build === "s" && i === a) { i--; note.push("not so strong yet, so one band lighter"); }
      if (jst.build === "b" && i === a && jst.sore === "no" && jst.play !== "try") { i++; note.push("strong and playing often, so one band up"); }
      if (jst.sore === "yes") { i--; note.push("sore arm, so one band lighter"); }
      i = Math.max(0, Math.min(4, i));
      if (a < 4 && i === 4 && a < 3) i = 3;
      var B = JB[i];
      $("#jr-h").textContent = B.w[0] + " to " + B.w[1] + " g";
      $("#jr-p").textContent = "Look for a " + B.t.toLowerCase() + " in this weight band." + (note.length ? " Adjusted: " + note.join("; ") + "." : "");
      var x = function (gr) { return 10 + (gr - 200) * 1.5; };
      var band = $("#jr-band"); band.setAttribute("x", x(B.w[0]).toFixed(1)); band.setAttribute("width", ((B.w[1] - B.w[0]) * 1.5).toFixed(1));
      $("#jr-spec").innerHTML = "<dt>Type</dt><dd>" + B.t + "</dd><dt>Shape</dt><dd>" + B.s + "</dd><dt>Core</dt><dd>" + B.c + "</dd><dt>Face</dt><dd>" + B.f + "</dd><dt>Handle</dt><dd>" + B.g + "</dd><dt>Always</dt><dd>Wrist cord on</dd>";
      var mv;
      if (a <= 1) mv = "Adult racket: not yet. Most children move up at about 12 to 14.";
      else if (a === 2) mv = "Adult racket: probably not yet. Re-check when they grow or play more.";
      else if (jst.sore === "yes") mv = "Adult racket: wait. Fix the sore arm with a lighter, softer racket first.";
      else if (a === 3) mv = (jst.build === "b" || jst.h === "3") && jst.play !== "try" ? "Adult racket: they may be ready for a light, round one (about 350 to 360 g). Let them try one first." : "Adult racket: soon. A light adult racket is the next step when they are stronger.";
      else mv = "Adult racket: yes, a light round one to start. Then use the " + jl("racket-finder", "racket finder") + ".";
      $("#jr-move").innerHTML = mv;
      $("#jr-warn").innerHTML = jst.sore === "yes" ? "If pain lasts more than a few days, see a doctor or physio. " + jl("padel-injuries", "Padel injuries guide") : "Check the real weight in grams: some rackets sold as junior weigh 330 to 350 g.";
      $("#jr-next").innerHTML = "Shop: " + jg(i >= 3 && jst.build === "b" && jst.play === "lots" ? "padel-teardrop-rackets" : "padel-round-rackets", i >= 3 && jst.build === "b" && jst.play === "lots" ? "Teardrop rackets" : "Round rackets") + " · Next: " + jl("beginners", "beginner rules") + " · " + jl("drills", "fun drills");
    };
    jgr.forEach(function (g) { $$("button", g).forEach(function (b) { b.addEventListener("click", function () { jst[g.dataset.jr] = b.dataset.v; jrender(); }); }); });
    jrender();
  }

  /* ---------- padel lesson cost checker ---------- */
  var lsb = $("#ls");
  if (lsb && window.LSGO) {
    var lgr = $$("[data-ls]", lsb);
    var lst = store.get("pp-ls", { reg: "uk", type: "p1", per: "all", len: "60", blk: "1", price: 60, court: 0, n: 1, disc: "0" });
    var LCUR = { uk: "£", us: "$", eu: "€", ae: "AED " };
    var LRNG = { uk: { p1: [40, 80], p2: [25, 50], p4: [12, 30], cl: [10, 30] }, us: { p1: [50, 160], p2: [25, 80, 1], p4: [20, 60], cl: [20, 60] } };
    var LN = { p1: 1, p2: 2, p4: 4, cl: 6 };
    var LNAME = { p1: "private lesson", p2: "shared private lesson", p4: "small group lesson", cl: "group clinic" };
    var ll = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var lg = function (k, t) { return '<a href="' + window.LSGO[k] + '" rel="sponsored nofollow noopener" target="_blank" style="color:#e8f84a">' + t + "</a> (affiliate link)"; };
    var lin = { price: $("#ls-price"), court: $("#ls-court"), n: $("#ls-n"), disc: $("#ls-disc") };
    lin.price.value = lst.price; lin.court.value = lst.court; lin.n.value = lst.n; lin.disc.value = lst.disc;
    var money = function (c, v) { return c + (Math.round(v * 100) / 100).toFixed(v >= 100 ? 0 : 2).replace(/\.00$/, ""); };
    var lrender = function () {
      lst.price = Math.max(0, +lin.price.value || 0); lst.court = Math.max(0, +lin.court.value || 0);
      lst.n = Math.max(1, Math.min(8, Math.round(+lin.n.value || 1))); lst.disc = lin.disc.value;
      store.set("pp-ls", lst);
      lgr.forEach(function (g) { $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === lst[g.dataset.ls] ? "true" : "false"); }); });
      var c = LCUR[lst.reg], n = lst.n, len = +lst.len, blk = +lst.blk, d = +lst.disc / 100;
      var total = (lst.per === "all" ? lst.price : lst.price * n) + lst.court;
      var each = total / n, hr = each * 60 / len, block = each * blk * (1 - d);
      $("#ls-h").textContent = money(c, each) + " each";
      $("#ls-p").textContent = "For one " + len + "-minute " + LNAME[lst.type] + (n > 1 ? ", split " + n + " ways" : ", just you paying") + (lst.court ? ", court hire included." : ".");
      $("#ls-spec").innerHTML = "<dt>Whole lesson</dt><dd>" + money(c, total) + "</dd><dt>You, per hour</dt><dd>" + money(c, hr) + "</dd>" + (blk > 1 ? "<dt>" + blk + " lessons</dt><dd>" + money(c, block) + " each" + (d ? " after " + lst.disc + "% off" : "") + "</dd>" : "");
      var R = LRNG[lst.reg] && LRNG[lst.reg][lst.type], v;
      if (!lst.price) v = "Enter the price you were quoted.";
      else if (!R) v = "We found no reliable published price range for " + (lst.reg === "ae" ? "the UAE" : "Europe") + ", so compare this with two or three other local clubs or coaches.";
      else {
        var lab = c + R[0] + " to " + c + R[1] + " per person per hour" + (R[2] ? " (our estimate: the US private range split two ways)" : "");
        if (hr < R[0]) v = "Below the typical range of " + lab + ". Good value: check the group size and what is included.";
        else if (hr > R[1]) v = "Above the typical range of " + lab + ". It may be a senior coach or a premium club. Ask what is included, or try a shared lesson.";
        else v = "Within the typical range of " + lab + ".";
      }
      $("#ls-v").textContent = v;
      var tip;
      if (lst.type === "p1") tip = "Tip: share it with a friend. If the coach keeps the same total, you would pay " + money(c, total / 2) + " each (many add a small fee per extra player).";
      else if (lst.type === "cl") tip = "Tip: in a big group you get less feedback. Ask how many players there will be and whether they are your level.";
      else tip = "Tip: book with the same partner each time, so you learn to move as a pair.";
      if (lst.len === "30") tip += " A 30-minute lesson is short: it suits one focused skill.";
      $("#ls-tip").textContent = tip;
      $("#ls-next").innerHTML = "Next: " + ll("beginners", "beginner rules") + " · " + ll("level-calculator", "your level") + " · " + ll("drills", "practise between lessons") + " · Shop: " + lg("padel-round-rackets", "round rackets");
    };
    lgr.forEach(function (g) { $$("button", g).forEach(function (b) { b.addEventListener("click", function () {
      lst[g.dataset.ls] = b.dataset.v;
      if (g.dataset.ls === "type") { lin.n.value = LN[b.dataset.v]; if (b.dataset.v !== "p1") { lst.per = b.dataset.v === "p2" ? "all" : "pp"; } else lst.per = "all"; }
      lrender(); }); }); });
    ["price", "court", "n", "disc"].forEach(function (k) { lin[k].addEventListener("input", lrender); lin[k].addEventListener("change", lrender); });
    lrender();
  }

  /* ---------- padel rankings points calculator ---------- */
  var rkb = $("#rk");
  var rkq = document.getElementById("rk-q");
  if (rkq) {
    var rkn = function (t) { return (t || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); };
    rkq.addEventListener("input", function () {
      var v = rkn(rkq.value.trim()), n = 0;
      $$(".rk-t tbody tr").forEach(function (tr) {
        var hit = !!v && rkn(tr.dataset.n).indexOf(v) > -1;
        tr.classList.toggle("rk-hit", hit); if (hit) n++;
      });
      document.getElementById("rk-qn").textContent = v ? (n ? n + " found, highlighted below" : "Not in the top 20. Try another spelling.") : "";
    });
  }
  if (rkb && window.RK) {
    var rgr = $$("[data-rk]", rkb);
    var rst = store.get("pp-rk", { yr: "2026", cat: "p1", rd: "qf", list: [] });
    if (!Array.isArray(rst.list)) rst.list = [];
    var RCAT = { major: "Major", p1: "P1", p2: "P2" };
    var RRD = { w: "won", f: "runner-up", sf: "semi-final", qf: "quarter-final", r16: "last 16", r32: "last 32", r64: "last 64" };
    var rl = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var fmt = function (n) { return n.toLocaleString("en-GB"); };
    var ptsOf = function (r) { var t = window.RK.pts[rst.yr][r.cat]; return t && t[r.rd] ? t[r.rd] : 0; };
    var place = function (tot, rows) {
      for (var i = 0; i < rows.length; i++) { if (tot >= rows[i][2]) return i; }
      return -1;
    };
    var rrender = function () {
      store.set("pp-rk", rst);
      rgr.forEach(function (g) { $$("button", g).forEach(function (b) {
        b.setAttribute("aria-pressed", b.dataset.v === rst[g.dataset.rk] ? "true" : "false");
        if (g.dataset.rk === "rd") b.disabled = b.dataset.v === "r64" && rst.cat === "p2";
      }); });
      var max = rst.yr === "2027" ? 21 : 22;
      var scored = rst.list.map(function (r, i) { return { i: i, p: ptsOf(r) }; }).sort(function (a, b) { return b.p - a.p; });
      var keep = {}; scored.slice(0, max).forEach(function (x) { keep[x.i] = 1; });
      var tot = scored.slice(0, max).reduce(function (a, x) { return a + x.p; }, 0);
      var ul = $("#rk-list"); ul.innerHTML = "";
      rst.list.forEach(function (r, i) {
        var li = document.createElement("li"); if (!keep[i]) li.className = "off";
        li.innerHTML = "<span>" + (i + 1) + ". " + RCAT[r.cat] + ", " + RRD[r.rd] + (keep[i] ? "" : " (not counted)") + "</span><b>" + fmt(ptsOf(r)) + "</b>";
        var x = document.createElement("button"); x.type = "button"; x.textContent = "Remove"; x.setAttribute("aria-label", "Remove result " + (i + 1));
        x.addEventListener("click", function () { rst.list.splice(i, 1); rrender(); });
        li.appendChild(x); ul.appendChild(li);
      });
      $("#rk-h").textContent = fmt(tot) + " points";
      var n = rst.list.length;
      $("#rk-p").textContent = n ? "From " + Math.min(n, max) + " counted result" + (Math.min(n, max) === 1 ? "" : "s") + " using the " + rst.yr + " table (best " + max + " count)." : "Add a result to start, or try the example season.";
      var m = window.RK.men, w = window.RK.women, pm = place(tot, m), pw = place(tot, w);
      $("#rk-spec").innerHTML = "<dt>Men's no. 1</dt><dd>" + fmt(m[0][2]) + "</dd><dt>Men's no. 10</dt><dd>" + fmt(m[9][2]) + "</dd><dt>Men's no. 20</dt><dd>" + fmt(m[m.length - 1][2]) + "</dd><dt>Women's no. 1</dt><dd>" + fmt(w[0][2]) + "</dd><dt>Women's no. 10</dt><dd>" + fmt(w[9][2]) + "</dd><dt>Women's no. 20</dt><dd>" + fmt(w[w.length - 1][2]) + "</dd>";
      var say = function (p, rows, lab) {
        if (p === 0) return "level with or above the " + lab + " number 1s";
        if (p > 0) return "around number " + rows[p][0] + " in the " + lab + " top " + rows.length + " (ahead of " + rows[p][1] + ")";
        return fmt(rows[rows.length - 1][2] - tot) + " short of the " + lab + " top " + rows.length;
      };
      $("#rk-v").textContent = n ? "Against the FIP ranking of " + window.RK.date + ", that total would be " + say(pm, m, "men's") + ", and " + say(pw, w, "women's") + ". Real totals also include Finals and FIP Tour points." : "";
      $("#rk-next").innerHTML = "Next: " + rl("level-calculator", "your own club level") + " · " + rl("ladder", "run a club ladder") + " · " + rl("bandeja-vs-vibora", "pro overheads");
    };
    rgr.forEach(function (g) { $$("button", g).forEach(function (b) { b.addEventListener("click", function () {
      rst[g.dataset.rk] = b.dataset.v;
      if (rst.cat === "p2" && rst.rd === "r64") rst.rd = "r32";
      rrender(); }); }); });
    $("#rk-add").addEventListener("click", function () { if (rst.list.length < 40) rst.list.push({ cat: rst.cat, rd: rst.rd }); rrender(); });
    $("#rk-clear").addEventListener("click", function () { rst.list = []; rrender(); });
    $("#rk-demo").addEventListener("click", function () {
      rst.list = [{ cat: "major", rd: "sf" }, { cat: "major", rd: "qf" }, { cat: "p1", rd: "w" }, { cat: "p1", rd: "f" }, { cat: "p1", rd: "qf" }, { cat: "p1", rd: "qf" }, { cat: "p1", rd: "r16" }, { cat: "p2", rd: "w" }, { cat: "p2", rd: "sf" }, { cat: "p2", rd: "qf" }];
      rrender(); });
    rrender();
  }

  /* ---------- padel rankings: points change chart after the Finals (20 Dec 2026) ---------- */
  var rkc = document.getElementById("rk-chg");
  if (rkc && window.RK && window.RK.prev) {
    var rcs = { g: "men", o: "rank" };
    var rcf = function (n) { return Math.abs(n).toLocaleString("en-GB"); };
    var rcDraw = function () {
      var rows = window.RK[rcs.g].map(function (r, i) {
        var p = window.RK.prev[r[1]];
        return { i: i, rank: r[0], name: r[1], pts: r[2], d: typeof p === "number" ? r[2] - p : null };
      });
      if (rcs.o === "up") rows.sort(function (a, b) { return (b.d === null ? -1e9 : b.d) - (a.d === null ? -1e9 : a.d); });
      if (rcs.o === "dn") rows.sort(function (a, b) { return (a.d === null ? 1e9 : a.d) - (b.d === null ? 1e9 : b.d); });
      var max = 1;
      rows.forEach(function (r) { if (r.d !== null) max = Math.max(max, Math.abs(r.d)); });
      var out = document.getElementById("rkc-out"), h = "";
      rows.forEach(function (r) {
        var bar, lab;
        if (r.d === null) { bar = '<span class="rkc-new">New in top 20</span>'; lab = ""; }
        else {
          var w = Math.max(r.d === 0 ? 0 : 2, Math.round(Math.abs(r.d) / max * 100));
          bar = '<span class="rkc-bar ' + (r.d > 0 ? "up" : r.d < 0 ? "dn" : "eq") + '" style="width:' + w + '%"></span>';
          lab = r.d === 0 ? "0" : (r.d > 0 ? "+" : "-") + rcf(r.d);
        }
        h += '<div class="rkc-row"><span class="rkc-n">' + r.rank + ". " + r.name + '</span><span class="rkc-t">' + bar + '</span><span class="rkc-v">' + lab + "</span></div>";
      });
      out.innerHTML = h;
      var up = rows.filter(function (r) { return r.d > 0; }).length, dn = rows.filter(function (r) { return r.d < 0; }).length;
      document.getElementById("rkc-sum").textContent = (rcs.g === "men" ? "Men" : "Women") + ": " + up + " of the top 20 gained points and " + dn + " lost points between " + window.RK.prevDate + " and " + window.RK.date + ".";
    };
    [["rkc-g", "g"], ["rkc-o", "o"]].forEach(function (p) {
      var box = document.getElementById(p[0]);
      if (!box) return;
      box.addEventListener("click", function (ev) {
        var b = ev.target.closest("button");
        if (!b) return;
        rcs[p[1]] = b.getAttribute("data-v");
        box.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        rcDraw();
      });
    });
    rcDraw();
  }

  /* ---------- padel rankings: 2026 winners finder (31 Dec 2026) ---------- */
  var rktP = document.getElementById("rkt-p"), rktOut = document.getElementById("rkt-out");
  if (rktP && rktOut && window.RKT) {
    var rts = { g: 3, t: "all", p: "" };
    var rtFill = function () {
      var names = {};
      window.RKT.ev.forEach(function (ev) { names[ev[rts.g]] = (names[ev[rts.g]] || 0) + 1; });
      var list = Object.keys(names).sort(function (a, b) { return names[b] - names[a]; });
      rktP.innerHTML = '<option value="">All pairs</option>' + list.map(function (n) { return '<option value="' + n + '">' + n + " (" + names[n] + ")</option>"; }).join("");
      rts.p = "";
    };
    var rtDraw = function () {
      var rows = window.RKT.ev.filter(function (ev) { return (rts.t === "all" || ev[1] === rts.t) && (!rts.p || ev[rts.g] === rts.p); });
      var pts = rows.reduce(function (a, ev) { return a + window.RKT.win[ev[1]]; }, 0);
      var who = rts.p || (rts.g === 3 ? "All men's pairs" : "All women's pairs");
      var lvl = rts.t === "all" ? "events" : (rts.t === "Finals" ? "Finals" : rts.t + " events");
      var h = '<p style="margin:0 0 10px"><strong>' + who + ": " + rows.length + (rows.length === 1 ? " title" : " titles") + "</strong> in 2026 " + lvl + (rts.p ? ", worth " + pts.toLocaleString("en-GB") + " winner points." : ".") + "</p>";
      if (!rows.length) h += '<p class="muted" style="margin:0">No titles at this level. Try another level or "All".</p>';
      else h += '<div style="overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Month</th><th scope="col">Event</th><th scope="col">Level</th><th scope="col">Winners</th></tr></thead><tbody>' + rows.map(function (ev) { return "<tr><td>" + ev[2] + "</td><td>" + ev[0] + "</td><td>" + ev[1] + "</td><td>" + ev[rts.g] + "</td></tr>"; }).join("") + "</tbody></table></div>";
      rktOut.innerHTML = h;
    };
    [["rkt-g", "g"], ["rkt-t", "t"]].forEach(function (p) {
      var box = document.getElementById(p[0]);
      if (!box) return;
      box.addEventListener("click", function (ev) {
        var b = ev.target.closest("button");
        if (!b) return;
        var v = b.getAttribute("data-v");
        rts[p[1]] = p[1] === "g" ? parseInt(v, 10) : v;
        box.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        if (p[1] === "g") rtFill();
        rtDraw();
      });
    });
    rktP.addEventListener("change", function () { rts.p = rktP.value; rtDraw(); });
    rtFill(); rtDraw();
  }

  /* ---------- padel rankings: gap between two players (14 Dec 2026) ---------- */
  var rkgA = document.getElementById("rkg-a"), rkgB = document.getElementById("rkg-b");
  if (rkgA && rkgB && window.RK) {
    var gfmt = function (n) { return n.toLocaleString("en-GB"); };
    var opts = function (sel) {
      [["men", "Men"], ["women", "Women"]].forEach(function (g) {
        var og = document.createElement("optgroup"); og.label = g[1];
        window.RK[g[0]].forEach(function (r, i) {
          var o = document.createElement("option"); o.value = g[0] + ":" + i;
          o.textContent = r[0] + ". " + r[1] + " (" + gfmt(r[2]) + ")"; og.appendChild(o);
        });
        sel.appendChild(og);
      });
    };
    opts(rkgA); opts(rkgB);
    var gs = store.get("pp-rkg", { a: "men:2", b: "men:4" });
    rkgA.value = gs.a; rkgB.value = gs.b;
    if (!rkgA.value) rkgA.value = "men:2";
    if (!rkgB.value) rkgB.value = "men:4";
    var tim = function (gap, per) { var n = Math.ceil(gap / per); return n + (n === 1 ? " title" : " titles"); };
    var grender = function () {
      store.set("pp-rkg", { a: rkgA.value, b: rkgB.value });
      var pa = rkgA.value.split(":"), pb = rkgB.value.split(":"), out = document.getElementById("rkg-out");
      if (pa[0] !== pb[0]) { out.innerHTML = "<p><strong>Pick two players from the same list.</strong> Men and women have separate rankings with different points totals.</p>"; return; }
      var rows = window.RK[pa[0]], A = rows[+pa[1]], B = rows[+pb[1]];
      if (A[1] === B[1]) { out.innerHTML = "<p>Pick two different players.</p>"; return; }
      var hi = A[2] >= B[2] ? A : B, lo = hi === A ? B : A, gap = hi[2] - lo[2];
      if (gap === 0) { out.innerHTML = "<p><strong>" + A[1] + " and " + B[1] + " are level on " + gfmt(A[2]) + " points.</strong> Partners who play every event together often share a place.</p>"; return; }
      var between = Math.abs(+pa[1] - +pb[1]) - 1;
      out.innerHTML = '<h3 style="margin:0 0 6px">' + gfmt(gap) + " points apart</h3><p>" + hi[1] + " (rank " + hi[0] + ", " + gfmt(hi[2]) + ") is ahead of " + lo[1] + " (rank " + lo[0] + ", " + gfmt(lo[2]) + ")" + (between > 0 ? ", with " + between + " player" + (between === 1 ? "" : "s") + " between them" : "") + ".</p>" +
        '<div class="tbl"><table><thead><tr><th>To close the gap with only</th><th>' + lo[1] + " would need about</th></tr></thead><tbody>" +
        "<tr><td>Major titles (2,000 each)</td><td>" + tim(gap, 2000) + "</td></tr><tr><td>Finals title (1,500)</td><td>" + (gap <= 1500 ? "One Finals title is enough" : "Not enough on its own (" + gfmt(gap - 1500) + " short)") + "</td></tr><tr><td>P1 titles (1,000 each)</td><td>" + tim(gap, 1000) + "</td></tr><tr><td>P2 titles (600 each)</td><td>" + tim(gap, 600) + "</td></tr></tbody></table></div>" +
        '<p class="muted" style="margin:8px 0 0">This assumes ' + hi[1] + " wins no new points and no old points drop off.</p>";
    };
    rkgA.addEventListener("change", grender); rkgB.addEventListener("change", grender);
    grender();
  }

  /* ---------- padel rankings: make your own 2027 pair (26 Dec 2026) ---------- */
  var rkpA = document.getElementById("rkp-a"), rkpB = document.getElementById("rkp-b");
  if (rkpA && rkpB && window.RK && window.RK.pairs) {
    var pfmt = function (n) { return n.toLocaleString("en-GB"); };
    [rkpA, rkpB].forEach(function (sel) {
      [["men", "Men"], ["women", "Women"]].forEach(function (g) {
        var og = document.createElement("optgroup"); og.label = g[1];
        window.RK[g[0]].forEach(function (r, i) {
          var o = document.createElement("option"); o.value = g[0] + ":" + i;
          o.textContent = r[0] + ". " + r[1] + " (" + pfmt(r[2]) + ")"; og.appendChild(o);
        });
        sel.appendChild(og);
      });
    });
    var ps = store.get("pp-rkp", { a: "women:0", b: "women:3" });
    rkpA.value = ps.a; rkpB.value = ps.b;
    if (!rkpA.value) rkpA.value = "women:0";
    if (!rkpB.value) rkpB.value = "women:3";
    var prender = function () {
      store.set("pp-rkp", { a: rkpA.value, b: rkpB.value });
      var pa = rkpA.value.split(":"), pb = rkpB.value.split(":"), out = document.getElementById("rkp-out");
      if (pa[0] !== pb[0]) { out.innerHTML = "<p><strong>Pick two players from the same list.</strong> Men and women play in separate draws.</p>"; return; }
      var A = window.RK[pa[0]][+pa[1]], B = window.RK[pa[0]][+pb[1]];
      if (A[1] === B[1]) { out.innerHTML = "<p>Pick two different players.</p>"; return; }
      var tot = A[2] + B[2], list = window.RK.pairs[pa[0]], above = 0, same = null;
      var sn = function (n) { return n.split(" ").pop(); };
      list.forEach(function (q) { var nm = q[0]; if (nm.indexOf(sn(A[1])) > -1 && nm.indexOf(sn(B[1])) > -1) same = nm; });
      list.forEach(function (q) { if (q[0] !== same && q[1] > tot) above++; });
      var place = above + 1, top = list[0];
      var msg = same ? "This is a real 2027 pair from the table above." : "That would make them pair number " + place + " of " + (list.length + 1) + " on combined points, compared with the 2027 pairs above.";
      out.innerHTML = '<h3 style="margin:0 0 6px">' + pfmt(tot) + " combined points</h3><p>" + A[1] + " (" + pfmt(A[2]) + ") + " + B[1] + " (" + pfmt(B[2]) + "). " + msg + "</p>" +
        (top[0] !== same && top[1] > tot ? '<p class="muted" style="margin:6px 0 0">' + pfmt(top[1] - tot) + " points behind " + top[0] + " (" + pfmt(top[1]) + ").</p>" : "") +
        '<p class="muted" style="margin:6px 0 0">Uses the FIP ranking of ' + window.RK.date + ". A guide only: real entry lists use the latest ranking before each event.</p>";
    };
    rkpA.addEventListener("change", prender); rkpB.addEventListener("change", prender);
    prender();
  }

  /* ---------- racket materials label decoder ---------- */
  var mtb = $("#mt");
  if (mtb && window.MTGO) {
    var mgr = $$("[data-mt]", mtb);
    var RK_KEYS = ["face", "k", "core", "surf"];
    var mdef = { which: "a", lvl: "new", arm: "no", a: { face: "glass", k: "none", core: "soft", surf: "smooth" }, b: { face: "carbon", k: "12", core: "hard", surf: "3d" } };
    var mst = store.get("pp-mt", mdef);
    if (!mst.a || !mst.b) mst = mdef;
    var FACE = { glass: [20, 20, 5, -15], hybrid: [8, 8, 2, -5], carbon: [-12, -10, -5, 15], x: [0, 0, 0, 0] };
    // [comfort, forgiveness, easy power at slow speed, power on fast swings]
    var CORE = { foam: [30, 22, 30, -25], soft: [22, 15, 22, -12], med: [5, 5, 5, 5], hard: [-20, -15, -20, 25], multi: [10, 6, 10, 6], x: [0, 0, 0, 0] };
    var SURF = { smooth: 20, sand: 70, "3d": 60, both: 75, x: 45 };
    var MN = { glass: "fibreglass", hybrid: "fibreglass + carbon", carbon: "carbon", foam: "foam", soft: "soft EVA", med: "medium EVA", hard: "hard EVA", multi: "mixed core" };
    var cl = function (n) { return Math.max(5, Math.min(95, n)); };
    var score = function (r) {
      var f = FACE[r.face] || FACE.x, c = CORE[r.core] || CORE.x;
      return [cl(50 + f[0] + c[0]), cl(50 + f[1] + c[1]), cl(50 + f[2] + c[2]), cl(50 + f[3] + c[3]), SURF[r.surf] || 45];
    };
    var LAB = ["Comfort", "Forgives mis-hits", "Easy power, slow swings", "Power, fast swings", "Spin help"];
    var mrender = function () {
      store.set("pp-mt", mst);
      var cur = mst[mst.which];
      mgr.forEach(function (g) {
        var k = g.dataset.mt, val = RK_KEYS.indexOf(k) > -1 ? cur[k] : mst[k];
        $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === val ? "true" : "false"); });
      });
      $$("button", $("#mt-which")).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === mst.which ? "true" : "false"); });
      var A = score(mst.a), B = score(mst.b);
      $("#mt-bars").innerHTML = '<p style="margin:4px 0 8px;font-size:.88rem"><span style="color:#e8f84a;font-weight:700">A</span> yellow · <span style="color:#fff;font-weight:700">B</span> white</p><dl class="spec" style="grid-template-columns:1fr">' + LAB.map(function (l, i) {
        return "<dt>" + l + '</dt><dd><div class="meter" aria-label="Racket A ' + A[i] + ' of 100"><i style="width:' + A[i] + '%"></i></div><div class="meter" aria-label="Racket B ' + B[i] + ' of 100"><i style="width:' + B[i] + '%;background:#fff"></i></div></dd>';
      }).join("") + "</dl>";
      var s = score(cur), why = [], L = mst.which.toUpperCase();
      var desc = [cur.face !== "x" ? MN[cur.face] + " face" : "", cur.core !== "x" ? MN[cur.core] + " core" : ""].filter(Boolean).join(", ");
      var h, p, cls = "";
      if (s[0] >= 70 && s[1] >= 65) { h = "Racket " + L + ": soft and forgiving"; p = "Comfortable and easy to play, with easy power at slow speed. Less punch when you swing hard."; cls = " good"; }
      else if (s[3] >= 70) { h = "Racket " + L + ": stiff and powerful"; p = "Lively when you swing fast and hit the middle. Less forgiving, and more vibration reaches the arm."; }
      else { h = "Racket " + L + ": a middle feel"; p = "A mix of comfort and firmness. Shape, weight and balance will decide most of how it plays."; cls = " mid"; }
      if (desc) p = desc.charAt(0).toUpperCase() + desc.slice(1) + ". " + p;
      if (mst.arm === "yes" && s[0] < 55) { why.push("Your arm gets sore: this build is on the stiff side. A soft EVA or foam core and a fibreglass face are kinder."); cls = ""; }
      if (mst.arm === "yes" && s[0] >= 55) why.push("Good for a sore arm. Keep the weight light and the balance low too.");
      if (mst.lvl === "new" && (s[1] < 45 || s[3] >= 70)) why.push("For a new player this may feel hard and unforgiving. Most guides start beginners on fibreglass with a soft core.");
      if (mst.lvl === "new" && s[1] >= 60) why.push("A forgiving build is a good match while you learn to hit cleanly.");
      if (mst.lvl === "adv" && s[0] >= 70 && s[3] < 45) why.push("You may miss some punch on smashes. A medium or mixed core gives more without going fully hard.");
      if (cur.k !== "none" && cur.k !== "x") why.push(cur.k + "K describes the carbon weave, usually of the outer layer only. It is not scored: guides disagree on what it changes.");
      if (cur.k !== "none" && cur.face === "glass") why.push("A K number with a fibreglass face usually means some carbon in the frame or the top sheet. Check the full spec.");
      if (cur.surf === "sand") why.push("A sandy finish grips well when new but can wear smoother over time.");
      if (cur.surf === "smooth") why.push("Smooth face: fine for flat, controlled shots. Spin comes mostly from technique.");
      if (cur.face === "x" || cur.core === "x") why.push("Some parts are not stated. Ask the shop or look for a review before you buy.");
      var d = 0; for (var i = 0; i < 4; i++) d += Math.abs(A[i] - B[i]);
      why.push(d < 25 ? "A and B are close in materials. Compare shape, weight and balance instead." : "Biggest gap between A and B: " + LAB[[0, 1, 2, 3].sort(function (x, y) { return Math.abs(B[y] - A[y]) - Math.abs(B[x] - A[x]); })[0]].toLowerCase() + ".");
      var out = $("#mt-out"); out.className = "result" + cls;
      $("#mt-h").textContent = h; $("#mt-p").textContent = p;
      $("#mt-why").innerHTML = why.map(function (x) { return "<li>" + x + "</li>"; }).join("");
      var lk = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
      var shp = (s[0] >= 70 && s[1] >= 65) ? "round" : (s[3] >= 70 ? "diamond" : "teardrop");
      if (mst.lvl === "new" || mst.arm === "yes") shp = "round";
      $("#mt-next").innerHTML = "Next: " + lk("racket-finder", "match the shape") + " · " + lk("racket-balance", "check weight and balance") + " · " + '<a href="' + window.MTGO[shp] + '" rel="sponsored nofollow noopener" target="_blank" style="color:#e8f84a;font-weight:700">Browse ' + shp + " rackets</a> (affiliate link)";
    };
    mgr.forEach(function (g) { $$("button", g).forEach(function (b) { b.addEventListener("click", function () {
      var k = g.dataset.mt;
      if (RK_KEYS.indexOf(k) > -1) mst[mst.which][k] = b.dataset.v; else mst[k] = b.dataset.v;
      mrender(); }); }); });
    $$("button", $("#mt-which")).forEach(function (b) { b.addEventListener("click", function () { mst.which = b.dataset.v; mrender(); }); });
    mrender();
  }
  /* ---------- court space planner ---------- */
  var csp = $("#csp");
  if (csp) {
    var FTm = 0.3048;
    var SP = { padel: ["Padel", 20, 10, 0.4, 1.5, 0.4, 1.5], pickleball: ["Pickleball", 60 * FTm, 30 * FTm, 0, 0, 0, 0], badminton: ["Badminton", 13.4, 6.1, 2, 2, 1.5, 1.5], tennis: ["Tennis", 120 * FTm, 60 * FTm, 0, 0, 0, 0] };
    var cs = store.get("csp", { s: "padel", u: "m", l: 36.58, w: 18.29 });
    function setP(group, v) { $$("button", group).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === v ? "true" : "false"); }); }
    function lay(sp, d1, d2) {
      var a = Math.max(0, Math.floor((d1 - 2 * sp[3] + sp[4]) / (sp[1] + sp[4]) + 1e-6)), b = Math.max(0, Math.floor((d2 - 2 * sp[5] + sp[6]) / (sp[2] + sp[6]) + 1e-6));
      return { a: a, b: b, n: a * b };
    }
    function need(sp, k, along) { return along ? k * sp[1] + (k - 1) * sp[4] + 2 * sp[3] : k * sp[2] + (k - 1) * sp[6] + 2 * sp[5]; }
    function cRender() {
      var f = cs.u === "ft" ? FTm : 1, L = (+$("#csp-l").value || 0) * f, W = (+$("#csp-w").value || 0) * f, sp = SP[cs.s];
      var x = lay(sp, L, W), y = lay(sp, W, L), best = x.n >= y.n ? { r: x, rot: false } : { r: y, rot: true };
      var r = best.r, u = function (m) { return cs.u === "ft" ? (m / FTm).toFixed(1) + " ft" : m.toFixed(2) + " m"; };
      var h = '<p class="big">' + r.n + " " + sp[0].toLowerCase() + " court" + (r.n === 1 ? "" : "s") + " fit" + (r.n === 1 ? "s" : "") + "</p>";
      if (r.n) h += "<p>Laid out as " + r.a + " × " + r.b + (best.rot ? ", courts running across the width." : ", courts running along the length.") + "</p>";
      // what it takes to fit one more
      var opts = [];
      [[false, L, W], [true, W, L]].forEach(function (o) {
        var g = lay(sp, o[1], o[2]), a1 = Math.max(g.a, 1), b1 = Math.max(g.b, 1);
        var tA = need(sp, g.a + 1, true), tB = need(sp, b1, false); if ((g.a + 1) * b1 > r.n) opts.push({ d: Math.max(0, tA - o[1]) + Math.max(0, tB - o[2]), t: [tA, tB], rot: o[0], n: (g.a + 1) * b1 });
        tA = need(sp, a1, true); tB = need(sp, g.b + 1, false); if (a1 * (g.b + 1) > r.n) opts.push({ d: Math.max(0, tA - o[1]) + Math.max(0, tB - o[2]), t: [tA, tB], rot: o[0], n: a1 * (g.b + 1) });
      });
      opts.sort(function (p, q) { return p.d - q.d; });
      if (opts.length) { var o = opts[0], len = o.rot ? o.t[1] : o.t[0], wid = o.rot ? o.t[0] : o.t[1]; h += '<p class="muted">To fit ' + o.n + ", you'd need about " + u(Math.max(len, L)) + " × " + u(Math.max(wid, W)) + ".</p>"; }
      // drawing
      if (L > 0 && W > 0) {
        var sc = 600 / Math.max(L, W), pw = L * sc, ph = W * sc, svg = '<svg viewBox="-10 -10 ' + (pw + 20).toFixed(0) + " " + (ph + 20).toFixed(0) + '" role="img" aria-label="Layout of ' + r.n + ' courts in your space"><rect x="0" y="0" width="' + pw.toFixed(1) + '" height="' + ph.toFixed(1) + '" fill="none" stroke="#e8f84a" stroke-width="2" stroke-dasharray="6 4"/>';
        var cl = best.rot ? sp[2] : sp[1], cw = best.rot ? sp[1] : sp[2], ml = best.rot ? sp[5] : sp[3], mw = best.rot ? sp[3] : sp[5], gl = best.rot ? sp[6] : sp[4], gw = best.rot ? sp[4] : sp[6];
        var nl = best.rot ? r.b : r.a, nw = best.rot ? r.a : r.b;
        for (var i = 0; i < nl; i++) for (var j = 0; j < nw; j++) svg += '<rect x="' + ((ml + i * (cl + gl)) * sc).toFixed(1) + '" y="' + ((mw + j * (cw + gw)) * sc).toFixed(1) + '" width="' + (cl * sc).toFixed(1) + '" height="' + (cw * sc).toFixed(1) + '" fill="#1f4fd1" stroke="#fff" stroke-width="2"/>';
        h += svg + "</svg>";
      }
      h += '<p style="margin-top:12px">Next: <a href="' + (location.protocol === "file:" ? "court-dimensions.html" : "/court-dimensions") + '">padel court dimensions</a> · <a href="' + (location.protocol === "file:" ? "padel-court-cost.html" : "/padel-court-cost") + '">what a padel court costs</a></p>';
      $("#csp-out").innerHTML = h;
      cs.l = +$("#csp-l").value; cs.w = +$("#csp-w").value; store.set("csp", cs);
    }
    $("#csp-l").value = cs.l; $("#csp-w").value = cs.w; setP($("#csp-s"), cs.s); setP($("#csp-u"), cs.u);
    $$("button", $("#csp-s")).forEach(function (b) { b.addEventListener("click", function () { cs.s = b.dataset.v; setP($("#csp-s"), cs.s); cRender(); }); });
    $$("button", $("#csp-u")).forEach(function (b) { b.addEventListener("click", function () {
      if (b.dataset.v === cs.u) return; var k = b.dataset.v === "ft" ? 1 / FTm : FTm;
      $("#csp-l").value = (+$("#csp-l").value * k).toFixed(1); $("#csp-w").value = (+$("#csp-w").value * k).toFixed(1); cs.u = b.dataset.v; setP($("#csp-u"), cs.u); cRender(); }); });
    $$("button", $("#csp-p")).forEach(function (b) { b.addEventListener("click", function () {
      var k = cs.u === "ft" ? 1 / FTm : 1; $("#csp-l").value = (+b.dataset.l * k).toFixed(2); $("#csp-w").value = (+b.dataset.w * k).toFixed(2); cRender(); }); });
    ["#csp-l", "#csp-w"].forEach(function (id) { $(id).addEventListener("input", cRender); });
    cRender();
  }

  /* ---------- court vs court overlay (court sizes compared, 7 Dec 2026) ---------- */
  var cvc = $("#cvc");
  if (cvc) {
    var CV = { tennis: ["tennis doubles court", 23.77, 10.97, "#3a6ea5"], "tennis-s": ["tennis singles court", 23.77, 8.23, "#3a6ea5"], padel: ["padel court", 20, 10, "#1f4fd1"],
      pickleball: ["pickleball court", 13.4112, 6.096, "#3b82c4"], badminton: ["badminton doubles court", 13.4, 6.1, "#2f7d4f"], squash: ["squash court", 9.75, 6.4, "#b98a52"], tt: ["table tennis table", 2.74, 1.525, "#2b6cb0"] };
    var FTc = 0.3048;
    function fi(m) { var t = Math.abs(m) / FTc, f = Math.floor(t), i = Math.round((t - f) * 12); if (i === 12) { f++; i = 0; } return f + " ft" + (i ? " " + i + " in" : ""); }
    function mm(m) { return (Math.round(Math.abs(m) * 100) / 100) + " m"; }
    function cvRender() {
      var ka = $("#cvc-a").value, kb = $("#cvc-b").value, A = CV[ka], B = CV[kb];
      var big = A[1] * A[2] >= B[1] * B[2] ? A : B, sm = big === A ? B : A;
      var aBig = big[1] * big[2], aSm = sm[1] * sm[2], h = "";
      if (ka === kb) h = '<p style="font-size:1.5rem;font-weight:700;margin:0 0 6px">Same court</p><p>Pick two different courts to compare them.</p>';
      else {
        var dl = big[1] - sm[1], dw = big[2] - sm[2];
        h = '<p style="font-size:1.5rem;font-weight:700;margin:0 0 6px">' + Math.round(aSm / aBig * 100) + "% of the size</p>";
        h += "<p>A " + sm[0] + " (" + mm(sm[1]) + " × " + mm(sm[2]) + ", " + Math.round(aSm) + " m²) is " + Math.round(aSm / aBig * 100) + "% of a " + big[0] + " (" + mm(big[1]) + " × " + mm(big[2]) + ", " + Math.round(aBig) + " m²). The " + big[0] + " is " + (aBig / aSm).toFixed(2) + " times bigger.</p>";
        h += '<ul><li>Length: the ' + big[0] + " is " + (dl >= 0 ? mm(dl) + " (" + fi(dl) + ") longer" : mm(dl) + " (" + fi(dl) + ") shorter") + ".</li>";
        h += "<li>Width: the " + big[0] + " is " + (Math.abs(dw) < 0.005 ? "the same width" : (dw >= 0 ? mm(dw) + " (" + fi(dw) + ") wider" : mm(dw) + " (" + fi(dw) + ") narrower")) + ".</li>";
        h += "<li>Area: " + Math.round(aBig - aSm) + " m² (" + Math.round((aBig - aSm) / FTc / FTc) + " sq ft) more.</li></ul>";
        // to-scale overlay, both centred
        var sc = 560 / big[1], pw = big[1] * sc, ph = big[2] * sc, ox = 20, oy = 20;
        var sx = ox + (pw - sm[1] * sc) / 2, sy = oy + (ph - sm[2] * sc) / 2;
        var svg = '<svg viewBox="0 0 600 ' + (ph + 90).toFixed(0) + '" role="img" aria-label="A ' + sm[0] + " drawn on top of a " + big[0] + ', to scale" style="width:100%;max-width:720px;height:auto;display:block;margin:0 auto">';
        svg += '<rect x="' + ox + '" y="' + oy + '" width="' + pw.toFixed(1) + '" height="' + ph.toFixed(1) + '" fill="' + big[3] + '" fill-opacity=".55" stroke="#fff" stroke-width="2"/>';
        svg += '<rect x="' + sx.toFixed(1) + '" y="' + sy.toFixed(1) + '" width="' + (sm[1] * sc).toFixed(1) + '" height="' + (sm[2] * sc).toFixed(1) + '" fill="#e8f84a" fill-opacity=".35" stroke="#e8f84a" stroke-width="3" stroke-dasharray="8 4"/>';
        svg += '<line x1="' + (ox + pw / 2) + '" y1="' + (oy - 6) + '" x2="' + (ox + pw / 2) + '" y2="' + (oy + ph + 6) + '" stroke="#111" stroke-width="3" stroke-dasharray="5 3"/>';
        svg += '<text x="' + (ox + pw / 2) + '" y="' + (oy + ph + 34).toFixed(0) + '" text-anchor="middle" font-size="20" fill="#e4eef6">Blue: ' + big[0] + " · Yellow dashed: " + sm[0] + "</text>";
        svg += '<text x="' + (ox + pw / 2) + '" y="' + (oy + ph + 60).toFixed(0) + '" text-anchor="middle" font-size="17" fill="#c9d6fb">Both centred on the net line, drawn to the same scale</text></svg>';
        h += '<div class="court-art" style="background:#0f2a5c;border-radius:14px;padding:8px;margin-top:10px">' + svg + "</div>";
      }
      var pre = location.protocol === "file:" ? "" : "/", ext = location.protocol === "file:" ? ".html" : "";
      h += '<p style="margin-top:12px">Next: <a href="' + pre + "court-dimensions" + ext + '">padel court dimensions</a> · <a href="#csp">how many courts fit in my space</a> · <a href="' + pre + "padel-vs-tennis-vs-pickleball" + ext + '">padel vs tennis vs pickleball: the games</a></p>';
      $("#cvc-out").innerHTML = h;
    }
    $("#cvc-a").addEventListener("change", cvRender); $("#cvc-b").addEventListener("change", cvRender);
    $$("button", $("#cvc-p")).forEach(function (b) { b.addEventListener("click", function () { $("#cvc-a").value = b.dataset.a; $("#cvc-b").value = b.dataset.b; cvRender(); }); });
    cvRender();
  }

  /* ---------- court sizes measure by measure (court sizes compared, 14 Dec 2026) ---------- */
  var cmm = $("#cmm");
  if (cmm) {
    // [label, unit, note, rows: [sport, value, extra]] values in m (or m² for areas); same figures as the court pages
    var CM = {
      len: ["Length", "m", "Padel is 3.77 m shorter than tennis but 6.6 m longer than pickleball. With walls in play, you rarely run the full length.",
        [["Tennis", 23.77], ["Padel", 20], ["Pickleball", 13.41], ["Badminton", 13.4], ["Squash", 9.75], ["Table tennis", 2.74]]],
      wid: ["Width (doubles)", "m", "Padel and tennis doubles are within 1 m of each other in width. Pickleball and badminton are the same width: 6.10 m (20 ft).",
        [["Tennis", 10.97], ["Padel", 10], ["Squash", 6.4], ["Pickleball", 6.1], ["Badminton", 6.1], ["Table tennis", 1.525]]],
      area: ["Playing area", "m2", "A padel court is about 77% of a tennis doubles court and about 2.4 times a pickleball or badminton court.",
        [["Tennis", 23.77 * 10.97], ["Padel", 200], ["Pickleball", 13.4112 * 6.096], ["Badminton", 13.4 * 6.1], ["Squash", 9.75 * 6.4], ["Table tennis", 2.74 * 1.525]]],
      net: ["Net height in the centre", "m", "Padel, tennis and pickleball nets are within 5 cm of each other in the centre, so groundstrokes feel familiar. Badminton's net is far higher because the shuttle is hit up, not across.",
        [["Badminton", 1.524], ["Tennis", 0.914], ["Padel", 0.88], ["Pickleball", 0.864], ["Squash", 0.48, "no net: top of the tin"], ["Table tennis", 0.1525]]],
      svc: ["Net to service line", "m", "Padel's service line is the furthest from the net, but only 3.05 m of court is left behind it. Pickleball's 'line' is the kitchen line: the serve must land past it.",
        [["Padel", 6.95], ["Tennis", 6.4], ["Squash", 5.44, "short line, from the front wall"], ["Pickleball", 2.13, "kitchen line"], ["Badminton", 1.98, "short service line"]]],
      space: ["Space for one court", "m2", "Padel needs only about 0.4 m around the glass, so one court takes about a third of the land a tennis court with run-off needs.",
        [["Tennis", 36.576 * 18.288, "36.6 × 18.3 m with run-off"], ["Padel", 20.8 * 10.8, "20.8 × 10.8 m (LTA Padel)"], ["Pickleball", 18.288 * 9.144, "60 × 30 ft"], ["Badminton", 17.4 * 9.1, "17.4 × 9.1 m"], ["Table tennis", 14 * 7, "14 × 7 m, competition"], ["Squash", 9.75 * 6.4, "the room itself"]]],
      pp: ["Court per player", "m2", "Padel is a big court shared by four, so each player covers about 50 m², a 10 × 5 m patch. A tennis singles player covers about 98 m² alone.",
        [["Tennis", 23.77 * 10.97 / 4, "doubles; singles: 98 m²"], ["Padel", 50, "doubles"], ["Squash", 9.75 * 6.4 / 2, "2 players share the floor"], ["Pickleball", 13.4112 * 6.096 / 4, "doubles"], ["Badminton", 13.4 * 6.1 / 4, "doubles"]]],
      diag: ["Corner to corner", "m", "The cross-court diagonal is the longest straight shot inside the lines. In padel it is 2.36 m (12%) longer than down the line.",
        [["Tennis", 26.18, "doubles"], ["Padel", 22.36], ["Pickleball", 14.73], ["Badminton", 14.72, "doubles"], ["Squash", 11.66], ["Table tennis", 3.14]]]
    };
    var FTm2 = 0.3048;
    function cmFt(m) { var t = m / FTm2; if (t < 3) return Math.round(t * 12) + " in"; var f = Math.floor(t), i = Math.round((t - f) * 12); if (i === 12) { f++; i = 0; } return f + " ft" + (i ? " " + i + " in" : ""); }
    function cmVal(v, u) { return u === "m2" ? (v < 100 ? (Math.round(v * 10) / 10) : Math.round(v)) + " m² · " + Math.round(v / FTm2 / FTm2).toLocaleString("en-GB") + " sq ft" : (Math.round(v * 1000) / 1000) + " m · " + cmFt(v); }
    function cmRender(k) {
      var d = CM[k], rows = d[3], max = rows[0][1], pad = null, ten = null, h = "";
      rows.forEach(function (r) { if (r[0] === "Padel") pad = r[1]; if (r[0] === "Tennis") ten = r[1]; });
      h += '<p style="font-size:1.3rem;font-weight:700;margin:0 0 4px">' + d[0] + ": padel is " + cmVal(pad, d[1]) + "</p>";
      if (ten) h += '<p class="muted" style="margin:0 0 12px">That is ' + Math.round(pad / ten * 100) + "% of tennis.</p>";
      h += '<div class="cmm-bars">';
      rows.forEach(function (r) {
        h += '<div class="cmm-row' + (r[0] === "Padel" ? " on" : "") + '"><span>' + r[0] + '</span><span class="cmm-bar"><i style="width:' + Math.max(2, r[1] / max * 100).toFixed(1) + '%"></i></span><b>' + cmVal(r[1], d[1]) + (r[2] ? '<em>' + r[2] + "</em>" : "") + "</b></div>";
      });
      h += "</div><p style=\"margin-top:12px\">" + d[2] + "</p>";
      var pre = location.protocol === "file:" ? "" : "/", ext = location.protocol === "file:" ? ".html" : "";
      h += '<p style="margin-top:8px">Next: <a href="#overlay">lay two courts on top of each other</a> · <a href="#csp">how many courts fit in my space</a> · <a href="' + pre + "court-dimensions" + ext + '">every line of a padel court</a></p>';
      $("#cmm-out").innerHTML = h;
      $$("button", $("#cmm-k")).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === k ? "true" : "false"); });
    }
    $$("button", $("#cmm-k")).forEach(function (b) { b.addEventListener("click", function () { cmRender(b.dataset.v); }); });
    cmRender("len");
  }

  /* ---------- pickleball score keeper ---------- */
  var pbs = $("#pbs");
  if (pbs) {
    var pz = store.get("pbs", null);
    function pNew(keep) { var o = keep || pz || {}; pz = { m: o.m || "d", y: o.y || "t", to: o.to || 11, sc: [0, 0], srv: o.first || 0, first: o.first || 0, n: (o.m || "d") === "d" && (o.y || "t") === "t" ? 2 : 1, win: -1, h: [], games: o.games || [] }; }
    if (!pz || !pz.sc) pNew({});
    function pSave() { store.set("pbs", pz); }
    function pWin(w) {
      if (pz.win >= 0) return;
      pz.h.push(JSON.stringify({ sc: pz.sc, srv: pz.srv, n: pz.n }));
      var s = pz.srv, msg = "";
      if (pz.y === "t") {
        if (w === s) { pz.sc[s]++; msg = "Point."; }
        else if (pz.m === "d" && pz.n === 1) { pz.n = 2; msg = "Second server."; }
        else { pz.srv = w; pz.n = 1; msg = "Side out."; }
      } else {
        if (w === s) { pz.sc[w]++; msg = "Point."; }
        else if (pz.sc[w] + 1 >= pz.to && pz.sc[w] + 1 - pz.sc[s] >= 2) { pz.srv = w; msg = "Side out. Game point must be won on serve."; }
        else { pz.sc[w]++; pz.srv = w; msg = "Point and side out."; }
      }
      [0, 1].forEach(function (i) { if (pz.sc[i] >= pz.to && pz.sc[i] - pz.sc[1 - i] >= 2) { pz.win = i; pz.games.push(pz.sc[0] + "-" + pz.sc[1]); } });
      pz.msg = msg; pRender(true, w);
    }
    function pRender(flash, w) {
      var s = pz.srv, call = pz.sc[s] + "-" + pz.sc[1 - s] + (pz.m === "d" && pz.y === "t" ? "-" + pz.n : "");
      $("#pbs-call").textContent = pz.win >= 0 ? (pz.win ? "Side B" : "Side A") + " wins " + pz.sc[pz.win] + "-" + pz.sc[1 - pz.win] : call;
      $$(".team", pbs).forEach(function (b, i) {
        $(".pts", b).textContent = pz.sc[i]; $(".srv", b).style.visibility = i === s && pz.win < 0 ? "visible" : "hidden";
        $(".gs", b).textContent = i === s && pz.win < 0 ? "Serving" + (pz.m === "d" && pz.y === "t" ? ": server " + pz.n : "") + ", from the " + (pz.sc[s] % 2 ? "left" : "right") : "Receiving";
        if (flash && i === w) { b.classList.remove("flash"); void b.offsetWidth; b.classList.add("flash"); }
      });
      $("#pbs-msg").textContent = pz.win >= 0 ? "Game over. Tap New game to play again." : (pz.msg || "Tap the side that wins each rally.");
      $("#pbs-games").innerHTML = pz.games.slice(-6).map(function (g, i) { return "<span>Game " + (pz.games.length - Math.min(6, pz.games.length) + i + 1) + ": " + g + "</span>"; }).join("");
      [["#pbs-m", pz.m], ["#pbs-y", pz.y], ["#pbs-g", String(pz.to)]].forEach(function (g) { $$("button", $(g[0])).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === g[1] ? "true" : "false"); }); });
      pSave();
    }
    $$(".team", pbs).forEach(function (b) { b.addEventListener("click", function () { pWin(+b.dataset.i); }); });
    $("#pbs-undo").addEventListener("click", function () {
      if (!pz.h.length) return; if (pz.win >= 0) { pz.games.pop(); pz.win = -1; }
      var o = JSON.parse(pz.h.pop()); pz.sc = o.sc; pz.srv = o.srv; pz.n = o.n; pz.msg = "Undone."; pRender();
    });
    $("#pbs-new").addEventListener("click", function () { pNew(pz); pz.msg = "New game."; pRender(); });
    $("#pbs-swap").addEventListener("click", function () { var o = pz; o.first = 1 - (o.first || 0); pNew(o); pz.msg = (pz.first ? "Side B" : "Side A") + " serves first."; pRender(); });
    [["#pbs-m", "m"], ["#pbs-y", "y"], ["#pbs-g", "to"]].forEach(function (g) {
      $$("button", $(g[0])).forEach(function (b) { b.addEventListener("click", function () { var o = pz; o[g[1]] = g[1] === "to" ? +b.dataset.v : b.dataset.v; o.games = []; pNew(o); pz.msg = "New game."; pRender(); }); });
    });
    pRender();
  }
  /* ---------- fix my padel: problem fixer (26 Nov 2026) ---------- */
  var fxw = $("#fx");
  if (fxw && window.FIX) {
    var FX = window.FIX, fst = store.get("fixp", { on: "glass", list: [] });
    if (!FX[fst.on]) fst.on = "glass";
    if (!Array.isArray(fst.list)) fst.list = [];
    var esc = function (x) { return String(x).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
    var flk = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + esc(t) + "</a>"; };
    var fxRender = function () {
      var x = FX[fst.on];
      $$("button", $("#fx-pick")).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === fst.on ? "true" : "false"); });
      $("#fx-h").textContent = x.q;
      $("#fx-c").innerHTML = "<strong>Likely cause:</strong> " + x.cause.map(esc).join(" Or: ");
      $("#fx-f").innerHTML = x.fix.map(function (f) { return "<li>" + esc(f) + "</li>"; }).join("");
      $("#fx-d").innerHTML = "<strong>Drill: " + esc(x.drill[0]) + ".</strong> " + esc(x.drill[1]) + " <strong>Reps: " + esc(x.drill[2]) + ".</strong>";
      $("#fx-l").innerHTML = "Read next: " + x.links.map(function (l) { return flk(l[0], l[1]); }).join(" · ");
      var inl = fst.list.indexOf(fst.on) > -1;
      $("#fx-add").textContent = inl ? "On your practice list" : "Add to my practice list";
      $("#fx-list").innerHTML = fst.list.filter(function (k) { return FX[k]; }).map(function (k) {
        var y = FX[k];
        return '<li><label><input type="checkbox" data-k="' + k + '"><span><strong>' + esc(y.drill[0]) + "</strong> (" + esc(y.drill[2]) + "): " + esc(y.fix[0]) + "</span></label></li>";
      }).join("");
      $("#fx-empty").style.display = fst.list.length ? "none" : "";
      $$("input", $("#fx-list")).forEach(function (c) { c.addEventListener("change", function () {
        if (c.checked) { fst.list = fst.list.filter(function (k) { return k !== c.dataset.k; }); store.set("fixp", fst); toast("Nice work. Removed from your list."); fxRender(); }
      }); });
      store.set("fixp", fst);
    };
    $$("button", $("#fx-pick")).forEach(function (b) { b.addEventListener("click", function () {
      fst.on = b.dataset.v; fxRender();
      if (window.innerWidth < 900) $("#fx-out").scrollIntoView({ behavior: "smooth", block: "start" });
    }); });
    $("#fx-add").addEventListener("click", function () { if (fst.list.indexOf(fst.on) < 0) { fst.list.push(fst.on); toast("Added to your practice list"); } fxRender(); });
    $("#fx-clear").addEventListener("click", function () { fst.list = []; fxRender(); });
    $("#fx-copy").addEventListener("click", function () {
      var txt = "My padel practice list (padelglassbox.com/fix-my-padel)\n" + fst.list.map(function (k) { var y = FX[k]; return "- " + y.q + " Fix: " + y.fix[0] + " Drill: " + y.drill[0] + " (" + y.drill[2] + ")"; }).join("\n");
      try { navigator.clipboard.writeText(txt).then(function () { toast("List copied"); }, function () { toast("Copy not allowed here"); }); } catch (e) { toast("Copy not allowed here"); }
    });
    fxRender();
  }

  /* ---------- which side quiz: left or right (26 Nov 2026) ---------- */
  var sdw = $("#sd");
  if (sdw) {
    var sdg = $$("[data-sd]", sdw), sst = store.get("side", {});
    var sdRender = function () {
      sdg.forEach(function (g) {
        var k = g.dataset.sd, on = $('button[aria-pressed="true"]', g);
        if (sst[k] && $('button[data-v="' + sst[k] + '"]', g)) { $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === sst[k] ? "true" : "false"); }); }
        else sst[k] = on ? on.dataset.v : $("button", g).dataset.v;
      });
      store.set("side", sst);
      var me = sst.hand, ph = sst.ph, why = [], role = 0;
      var midSide = me === "r" ? "left" : "right", otherSide = midSide === "left" ? "right" : "left";
      var pt = function (v, n, a, b) { if (v === "me") { role += n; why.push(a); } else if (v === "p") { role -= n; why.push(b); } };
      pt(sst.over, 2, "Your overhead is more reliable, and the middle-lob side needs it.", "Your partner's overhead is more reliable, so they should take the middle lobs.");
      pt(sst.move, 1, "You move faster sideways and backwards, which the finishing side needs.", "Your partner moves faster, which suits the finishing side.");
      if (sst.calm === "me") { role -= 1; why.push("You make fewer errors in long rallies: a strength for the building side."); }
      else if (sst.calm === "p") { role += 1; why.push("Your partner is steadier in rallies, so they suit the building side."); }
      if (sst.fh === "fh") { role += 1; why.push("Your forehand is your best shot, and on the " + midSide + " it covers the middle."); }
      else if (sst.fh === "bh") { role -= 1; why.push("Your backhand is strong: on the " + otherSide + " you hit more backhands down the line."); }
      if (sst.style === "f") { role += 1; why.push("You like to finish points."); } else if (sst.style === "b") { role -= 1; why.push("You like to build points patiently."); }
      var side, conf;
      if (ph !== "x" && ph !== me) {
        side = me === "l" ? "right" : "left";
        conf = "Clear: mixed-hand pair.";
        why.unshift(me === "l" ? "You are left-handed with a right-handed partner. On the right, your forehand and overhead cover the middle, and so do your partner's on the left." : "Your partner is left-handed. They usually play the right, so you take the left and both forehands cover the middle.");
        if (role <= -3) why.push("Your answers lean the other way, so try one set swapped, but most pairs keep this set-up.");
      } else if (role >= 2) { side = midSide; conf = role >= 4 ? "Clear lean." : "Leaning this way."; }
      else if (role <= -2) { side = otherSide; conf = role <= -4 ? "Clear lean." : "Leaning this way."; }
      else { side = "either"; conf = "Toss-up: your answers are balanced."; }
      if (ph === "x" && side !== "either" && ph !== me) conf += " With no fixed partner, ask your partner on the day which side they prefer.";
      if (me === "l" && ph === "l") why.unshift("Two left-handers: roles are mirrored, so the player with the forehand in the middle is on the right.");
      var sname = side === "left" ? "Left side (revés)" : side === "right" ? "Right side (drive)" : "Either side: play a set each way";
      var fin = side === midSide;
      $("#sd-h").textContent = sname;
      $("#sd-conf").innerHTML = "<strong>" + conf + "</strong>" + (sst.lvl === "new" ? " You are new to padel, so swap sides often for now and repeat this quiz in a few months." : "");
      $("#sd-why").innerHTML = (why.length ? why : ["Nothing in your answers points strongly either way."]).map(function (w) { return "<li>" + w + "</li>"; }).join("");
      $("#sd-job").innerHTML = side === "either" ? "<strong>How to decide:</strong> play one set with each set-up, count unforced errors, and keep the one with fewer." :
        (fin ? "<strong>Your job:</strong> finish the point. Take the middle balls on your forehand and the lobs down the middle with a bandeja, víbora or smash. Move a lot and stay ready." :
               "<strong>Your job:</strong> build the point. Keep the ball low, deep and in play, return low cross-court, and set up your partner to finish. Patience wins.");
      $("#sd-drill").innerHTML = side === "either" ? "" : (fin ? "<strong>Drill:</strong> partner feeds 15 lobs down the middle; play bandejas to the back corner. 3 sets, count the ones that land past the service line." :
        "<strong>Drill:</strong> cross-court rally at medium pace, keeping every ball below the top of the net on their side. 3 sets of 20 in a row.");
      var lk = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
      $("#sd-next").innerHTML = "Next: " + (fin || side === "either" ? lk("bandeja-vs-vibora", "Bandeja vs víbora") + " · " : "") + lk("positioning", "Where to stand") + " · " + lk("fix-my-padel", "Fix my padel");
    };
    sdg.forEach(function (g) { $$("button", g).forEach(function (b) { b.addEventListener("click", function () { sst[g.dataset.sd] = b.dataset.v; sdRender(); }); }); });
    sdRender();
  }

  /* ---------- shared helpers for 26 Nov tools ---------- */
  var esc2 = function (x) { return String(x).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var lk2 = function (f, t) { var h = f.split("#"); return '<a href="' + (location.protocol === "file:" ? h[0] + ".html" : "/" + h[0]) + (h[1] ? "#" + h[1] : "") + '" style="color:#e8f84a">' + esc2(t) + "</a>"; };
  var copyTxt = function (txt, ok) { try { navigator.clipboard.writeText(txt).then(function () { toast(ok); }, function () { toast("Copy not allowed here"); }); } catch (e) { toast("Copy not allowed here"); } };

  /* ---------- padel match tracker (26 Nov 2026) ---------- */
  var mtw = $("#mt");
  if (mtw && window.MTRK) {
    var MK = window.MTRK, MDR = {}, mst = store.get("mtrk", { who: "me", log: [], hist: [] });
    (window.MTDR || []).forEach(function (d) { MDR[d.id] = d; });
    if (!Array.isArray(mst.log)) mst.log = [];
    if (!Array.isArray(mst.hist)) mst.hist = [];
    var SN = {}; MK.shots.forEach(function (s) { SN[s[0]] = s[1]; });
    var mtCount = function (log) {
      var c = { w: 0, e: 0, ow: 0, oe: 0, by: {}, me: { w: 0, e: 0 }, pa: { w: 0, e: 0 } };
      MK.shots.forEach(function (s) { c.by[s[0]] = { w: 0, e: 0 }; });
      log.forEach(function (x) {
        if (x.t === "ow" || x.t === "oe") { c[x.t]++; return; }
        if (!c.by[x.s]) return;
        c.by[x.s][x.t]++; c[x.t]++; c[x.p === "pa" ? "pa" : "me"][x.t]++;
      });
      c.won = c.w + c.oe; c.lost = c.e + c.ow;
      var worst = null;
      MK.shots.forEach(function (s) { var b = c.by[s[0]]; if (b.e > 0 && (!worst || b.e > c.by[worst].e || (b.e === c.by[worst].e && b.w < c.by[worst].w))) worst = s[0]; });
      c.worst = worst;
      var best = null;
      MK.shots.forEach(function (s) { var b = c.by[s[0]]; if (b.w > 0 && (!best || b.w - b.e > c.by[best].w - c.by[best].e)) best = s[0]; });
      c.best = best;
      return c;
    };
    var mtRender = function () {
      $$("button", $("#mt-who")).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === mst.who ? "true" : "false"); });
      var c = mtCount(mst.log), tot = c.won + c.lost;
      MK.shots.forEach(function (s) { var el = $("#mt-c-" + s[0]); if (el) el.textContent = c.by[s[0]].w + " / " + c.by[s[0]].e; });
      $("#mt-pts").innerHTML = "<strong>Points logged: " + tot + "</strong> · won " + c.won + ", lost " + c.lost;
      $("#mt-sum").innerHTML = tot ? "Our winners " + c.w + " (me " + c.me.w + ", partner " + c.pa.w + ") · our errors " + c.e + " (me " + c.me.e + ", partner " + c.pa.e + ") · their winners " + c.ow + " · their errors " + c.oe + "." : "Tap a button on the left when a point ends.";
      var mx = 1; MK.shots.forEach(function (s) { var b = c.by[s[0]]; mx = Math.max(mx, b.w, b.e); });
      $("#mt-bars").innerHTML = tot ? MK.shots.filter(function (s) { var b = c.by[s[0]]; return b.w || b.e; }).map(function (s) {
        var b = c.by[s[0]];
        return '<div class="mt-bar"><span>' + esc2(s[1]) + '</span><i class="w" style="width:' + (b.w / mx * 45) + '%"></i><i class="e" style="width:' + (b.e / mx * 45) + '%"></i><b>' + b.w + " / " + b.e + "</b></div>";
      }).join("") : "";
      if (c.worst) {
        var f = MK.fix[c.worst], d = MDR[MK.drill[c.worst]];
        $("#mt-h").textContent = "Biggest leak: " + SN[c.worst];
        $("#mt-tip").innerHTML = "<strong>" + c.by[c.worst].e + " errors on the " + esc2(SN[c.worst].toLowerCase()) + ".</strong>" + (c.e && tot ? " Your errors gave away " + Math.round(c.e / tot * 100) + "% of all points." : "") + (d ? " <strong>Drill:</strong> " + esc2(d.n) + ". " + esc2(d.d) : "") + (c.best ? " Best shot so far: " + esc2(SN[c.best].toLowerCase()) + "." : "");
        $("#mt-next").innerHTML = "Fix it: " + lk2(f[0], f[1]) + " · " + lk2("padel-training-plan", "4-week training plan") + " · " + lk2("drills", "Drills planner");
      } else {
        $("#mt-h").textContent = "This match";
        $("#mt-tip").innerHTML = c.w ? "No errors logged yet. Nice." : "";
        $("#mt-next").innerHTML = "Next: " + lk2("score", "Score keeper") + " · " + lk2("fix-my-padel", "Fix my padel");
      }
      var h = mst.hist.slice(-10).reverse();
      $("#mt-hempty").style.display = h.length ? "none" : "";
      $("#mt-hist").innerHTML = h.length ? '<div style="overflow-x:auto"><table class="mt"><thead><tr><th scope="col">Date</th><th scope="col">Points won / lost</th><th scope="col">Our winners</th><th scope="col">Our errors</th><th scope="col">Biggest leak</th></tr></thead><tbody>' + h.map(function (m) {
        return "<tr><td>" + esc2(m.d) + "</td><td>" + m.won + " / " + m.lost + "</td><td>" + m.w + "</td><td>" + m.e + "</td><td>" + esc2(m.worst ? SN[m.worst] || "-" : "-") + "</td></tr>";
      }).join("") + "</tbody></table></div>" : "";
      if (mst.hist.length >= 2) {
        var a = mst.hist[mst.hist.length - 2], z = mst.hist[mst.hist.length - 1];
        var ra = a.won + a.lost ? a.e / (a.won + a.lost) : 0, rz = z.won + z.lost ? z.e / (z.won + z.lost) : 0;
        $("#mt-trend").textContent = "Trend: your errors were " + Math.round(rz * 100) + "% of points in the last match, " + (rz < ra ? "down" : rz > ra ? "up" : "same as") + " from " + Math.round(ra * 100) + "% the match before.";
      } else $("#mt-trend").textContent = "";
      store.set("mtrk", mst);
    };
    $$("button", $("#mt-who")).forEach(function (b) { b.addEventListener("click", function () { mst.who = b.dataset.v; mtRender(); }); });
    $$("button[data-s]", $("#mt-grid")).forEach(function (b) { b.addEventListener("click", function () {
      mst.log.push({ s: b.dataset.s, t: b.dataset.t, p: mst.who }); mtRender();
      toast((b.dataset.t === "w" ? "Winner: " : "Error: ") + SN[b.dataset.s] + (mst.who === "pa" ? " (partner)" : ""));
    }); });
    $("#mt-oe").addEventListener("click", function () { mst.log.push({ t: "oe" }); mtRender(); toast("Their error: our point"); });
    $("#mt-ow").addEventListener("click", function () { mst.log.push({ t: "ow" }); mtRender(); toast("Their winner: their point"); });
    $("#mt-undo").addEventListener("click", function () { if (mst.log.length) { mst.log.pop(); toast("Last point removed"); } mtRender(); });
    $("#mt-reset").addEventListener("click", function () { if (!mst.log.length || window.confirm("Clear the points logged for this match?")) { mst.log = []; mtRender(); } });
    $("#mt-save").addEventListener("click", function () {
      if (!mst.log.length) { toast("Log some points first"); return; }
      var c = mtCount(mst.log), dt = new Date();
      mst.hist.push({ d: dt.toISOString().slice(0, 10), won: c.won, lost: c.lost, w: c.w, e: c.e, worst: c.worst });
      if (mst.hist.length > 50) mst.hist = mst.hist.slice(-50);
      mst.log = []; mtRender(); toast("Match saved");
    });
    $("#mt-copy").addEventListener("click", function () {
      var c = mtCount(mst.log);
      var lines = ["My padel match stats (padelglassbox.com/padel-match-tracker)", "Points won " + c.won + ", lost " + c.lost, "Our winners " + c.w + ", our errors " + c.e + ", their winners " + c.ow + ", their errors " + c.oe];
      MK.shots.forEach(function (s) { var b = c.by[s[0]]; if (b.w || b.e) lines.push("- " + s[1] + ": " + b.w + " winners, " + b.e + " errors"); });
      if (c.worst) lines.push("Biggest leak: " + SN[c.worst]);
      copyTxt(lines.join("\n"), "Summary copied");
    });
    mtRender();
  }

  /* ---------- padel training plan generator (26 Nov 2026) ---------- */
  var tpw = $("#tp");
  if (tpw && window.TPDR) {
    var TD = window.TPDR, tpg = $$("[data-tp]", tpw), tst = store.get("tplan", {}), tpText = "";
    var GN = { cons: "fewer errors", net: "winning at the net", wall: "playing off the glass", over: "lobs and overheads", serve: "serve and return", game: "winning more matches" };
    var SEC = { cons: "net", net: "over", wall: "cons", over: "net", serve: "cons", game: "cons" };
    var WK = [["Learn", "slow, easy feeds; get the movement right"], ["Repeat", "same drills, now count your streak or targets and write it down"], ["Pressure", "faster feeds, start each ball on the move, or points that count"], ["Test", "shorter drills, more games; log a match with the tracker"]];
    var r5 = function (x) { return Math.max(5, Math.round(x / 5) * 5); };
    var pick = function (tag, who, skip) {
      var l = TD.filter(function (d) { return d.f.indexOf(tag) > -1 && d.who.indexOf(who) > -1 && skip.indexOf(d.id) < 0; });
      if (!l.length) l = TD.filter(function (d) { return d.who.indexOf(who) > -1 && skip.indexOf(d.id) < 0; });
      return l[0];
    };
    var tpRender = function () {
      tpg.forEach(function (g) {
        var k = g.dataset.tp;
        if (!tst[k] || !$('button[data-v="' + tst[k] + '"]', g)) { var on = $('button[aria-pressed="true"]', g); tst[k] = on ? on.dataset.v : $("button", g).dataset.v; }
        $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === tst[k] ? "true" : "false"); });
      });
      store.set("tplan", tst);
      var lvl = tst.lvl, days = +tst.days, len = +tst.len, who = +tst.who, goal = tst.goal;
      var main = goal === "game" ? "cons" : goal, sec = SEC[goal];
      var d1 = pick(main, who, []), d2 = pick(main, who, [d1 && d1.id]) , d3 = pick(sec, who, [d1 && d1.id, d2 && d2.id]);
      var gameD = TD.filter(function (d) { return d.id === "cards"; })[0];
      var canGame = who > 1;
      var core = len - 15;
      var sessions = [];
      var techn = function (wk) {
        var gm = canGame ? r5(core * (wk === 3 ? 0.5 : lvl === "new" ? 0.4 : 0.3)) : 0, rest = core - gm;
        var b = [["Warm-up", 10, "Joints, short sprints, then easy rallies (warm-up timer)."], [d1.n, r5(rest * 0.55), d1.d], [d2 && d2.id !== d1.id ? d2.n : d1.n + " (again, harder)", rest - r5(rest * 0.55), d2 ? d2.d : d1.d]];
        if (gm) b.push([goal === "game" ? "Yellow card, red card games" : "Games: points from your goal count double", gm, gameD ? gameD.d : "Play normal games."]);
        b.push(["Cool-down", 5, "Walk, easy stretches, water."]);
        return { t: "Drill session: " + GN[goal], b: b };
      };
      var mixed = function (wk) {
        var gm = canGame ? r5(core * 0.45) : 0, rest = core - gm;
        var b = [["Warm-up", 10, "Joints, short sprints, then easy rallies."], [d3 ? d3.n : d1.n, r5(rest * 0.5), d3 ? d3.d : d1.d], [d1.n, rest - r5(rest * 0.5), d1.d]];
        if (gm) b.push(["Games", gm, "Play games or a short set. Focus on your goal."]);
        b.push(["Cool-down", 5, "Walk, easy stretches, water."]);
        return { t: canGame ? "Mixed session" : "Second skill session", b: b };
      };
      var match = function (wk) {
        if (!canGame) return { t: "Solo session: footwork and control", b: [["Warm-up", 10, "Joints and short sprints."], ["Footwork and split step", r5(core * 0.4), (TD.filter(function (d) { return d.id === "feet"; })[0] || {}).d || ""], [d1.n, core - r5(core * 0.4), d1.d], ["Cool-down", 5, "Walk, easy stretches, water."]] };
        return { t: "Match session", b: [["Warm-up", 10, "Easy rallies, volleys, a few lobs and serves. No smashing at the other pair."], ["Match play", core, wk === 3 ? "Play a full match and log it with the match tracker. Compare your errors with week 1." : "Play sets. After each set, ask: did I use what I practised?"], ["Cool-down", 5, "Walk, easy stretches, water."]] };
      };
      var plan = [];
      for (var wk = 0; wk < 4; wk++) {
        var s = [];
        if (days === 1) s = [mixed(wk)];
        else if (days === 2) s = [techn(wk), wk === 3 ? match(wk) : (lvl === "new" ? mixed(wk) : match(wk))];
        else if (days === 3) s = [techn(wk), wk === 3 ? mixed(wk) : techn(wk), match(wk)];
        else s = [techn(wk), mixed(wk), wk === 3 ? match(wk) : techn(wk), match(wk)];
        plan.push(s);
      }
      var dayName = { 1: ["Day 1"], 2: ["Day 1", "Day 3 or 4"], 3: ["Day 1", "Day 3", "Day 5"], 4: ["Day 1", "Day 2", "Day 4", "Day 6"] }[days];
      var lvTxt = { new: "Keep feeds slow and easy, and stop a drill while it still feels good.", imp: "Count every drill so you can see progress.", club: "Feed faster from week 2 and make your partner move you.", adv: "From week 3, start every drill ball on the move and add targets." }[lvl];
      $("#tp-h").textContent = "4 weeks: " + GN[goal];
      $("#tp-sum").innerHTML = "<strong>" + days + " session" + (days > 1 ? "s" : "") + " a week, " + len + " minutes each.</strong> " + lvTxt + (days >= 3 ? " Rest at least one day between drill days." : "") + (who === 1 ? " Training alone: book a match with friends when you can, to test what you practise." : "");
      $("#tp-wk").innerHTML = WK.map(function (w, i) { return "<li><strong>Week " + (i + 1) + ", " + w[0].toLowerCase() + ":</strong> " + w[1] + ".</li>"; }).join("");
      var txt = ["My 4-week padel training plan (padelglassbox.com/padel-training-plan)", "Goal: " + GN[goal] + " · " + days + " x " + len + " min a week"];
      var html = "";
      plan.forEach(function (s, wi) {
        txt.push("", "WEEK " + (wi + 1) + " (" + WK[wi][0] + ": " + WK[wi][1] + ")");
        html += '<div class="card tp-week"><h2 style="font-size:1.25rem;margin-top:0">Week ' + (wi + 1) + ": " + WK[wi][0] + '</h2><p class="muted" style="margin-top:0">' + esc2(WK[wi][1]) + '.</p><div class="tp-days">';
        s.forEach(function (ss, di) {
          txt.push(dayName[di] + " - " + ss.t);
          html += '<div class="tp-day"><h3>' + esc2(dayName[di]) + ": " + esc2(ss.t) + '</h3><table class="tp-t"><tbody>' + ss.b.map(function (b) {
            txt.push("  " + b[1] + " min  " + b[0]);
            return '<tr><td class="num"><b>' + b[1] + " min</b></td><td><strong>" + esc2(b[0]) + "</strong><br><span class=\"muted\">" + esc2(b[2]) + "</span></td></tr>";
          }).join("") + "</tbody></table></div>";
        });
        html += "</div></div>";
      });
      html += '<p class="muted">Want a timer? Run any session block by block in the ' + lk2("drills", "drills planner").replace(' style="color:#e8f84a"', "") + ". Log your week 4 match with the " + lk2("padel-match-tracker", "match tracker").replace(' style="color:#e8f84a"', "") + ".</p>";
      $("#tp-plan").innerHTML = html;
      tpText = txt.join("\n");
    };
    tpg.forEach(function (g) { $$("button", g).forEach(function (b) { b.addEventListener("click", function () { tst[g.dataset.tp] = b.dataset.v; tpRender(); }); }); });
    $("#tp-copy").addEventListener("click", function () { copyTxt(tpText, "Plan copied"); });
    $("#tp-print").addEventListener("click", function () { document.body.classList.add("print-tp"); window.print(); setTimeout(function () { document.body.classList.remove("print-tp"); }, 500); });
    tpRender();
  }

  /* ---------- padel etiquette quiz (26 Nov 2026) ---------- */
  var etw = $("#et");
  if (etw && window.ETQ) {
    var EQ = window.ETQ, est = store.get("etq", {});
    var etRender = function () {
      var n = 0, right = 0;
      $("#et-q").innerHTML = EQ.map(function (q, i) {
        var a = est[i], done = a !== undefined && q.o[a];
        if (done) { n++; if (q.o[a][1]) right++; }
        return '<div class="q"><h3>' + (i + 1) + ". " + esc2(q.q) + '</h3><div class="opts" role="group" aria-label="Situation ' + (i + 1) + '">' + q.o.map(function (o, j) {
          return '<button type="button" class="opt" data-q="' + i + '" data-v="' + j + '" aria-pressed="' + (a === j ? "true" : "false") + '">' + esc2(o[0]) + "</button>";
        }).join("") + "</div>" + (done ? '<p class="et-fb ' + (q.o[a][1] ? "ok" : "no") + '">' + (q.o[a][1] ? "Good call. " : "Not quite. ") + esc2(q.w) + "</p>" : "") + "</div>";
      }).join("");
      $$("button[data-q]", $("#et-q")).forEach(function (b) { b.addEventListener("click", function () { est[b.dataset.q] = +b.dataset.v; etRender(); }); });
      $("#et-s").innerHTML = "<strong>" + right + " of " + EQ.length + "</strong> right" + (n < EQ.length ? " · " + (EQ.length - n) + " left to answer" : "");
      $("#et-m").textContent = n < EQ.length ? "Answer all ten to get your verdict." : right === EQ.length ? "Perfect. Everyone wants to play with you." : right >= 8 ? "Great court manners. Check the ones you missed below." : right >= 5 ? "Not bad. Read the checklist below before your next game." : "Read the checklist below before your next game. Your partners will thank you.";
      store.set("etq", est);
    };
    $("#et-reset").addEventListener("click", function () { est = {}; etRender(); });
    etRender();
  }

  /* ---------- serve practice tracker (26 Nov 2026) ---------- */
  var svw = $("#sv");
  if (svw && window.SERVE) {
    var SV = window.SERVE, svCur = store.get("svcur", []), svHist = store.get("svhist", []), svT = "wide";
    var svStats = function (arr) {
      var o = { n: arr.length, inn: 0, hit: 0, by: {}, f: {} };
      arr.forEach(function (x) {
        var c = SV.r[x.r][1];
        o.by[x.t] = o.by[x.t] || { n: 0, hit: 0, inn: 0 };
        o.by[x.t].n++;
        if (c === "in") { o.inn++; o.by[x.t].inn++; }
        if (x.r === "hit") { o.hit++; o.by[x.t].hit++; }
        if (c === "f") o.f[x.r] = (o.f[x.r] || 0) + 1;
      });
      return o;
    };
    var pct = function (a, b) { return b ? Math.round(a * 100 / b) : 0; };
    var svText = "";
    var svRender = function () {
      var st = svStats(svCur);
      $("#sv-sum").innerHTML = st.n ? "<strong>" + st.n + "</strong> serve" + (st.n === 1 ? "" : "s") + " · <strong>" + pct(st.inn, st.n) + "%</strong> in · <strong>" + pct(st.hit, st.n) + "%</strong> on target" : "No serves yet. Pick a target and tap what happened.";
      $("#sv-bars").innerHTML = Object.keys(SV.t).map(function (k) {
        var b = st.by[k] || { n: 0, hit: 0, inn: 0 };
        return '<div class="mt-bar"><span>' + esc2(SV.t[k].split(" (")[0]) + '</span><span><i class="w" style="width:' + pct(b.hit, b.n) + '%"></i></span><b>' + (b.n ? pct(b.inn, b.n) + "% in" : "-") + "</b></div>";
      }).join("") + (st.n ? '<p class="muted" style="color:#9fb0e0;font-size:.85rem;margin:6px 0 0">Bar = share on target. Right = share in the box.</p>' : "");
      var worst = null; Object.keys(st.f).forEach(function (k) { if (!worst || st.f[k] > st.f[worst]) worst = k; });
      var tip;
      if (st.n < 5) tip = "Log at least 10 serves for a useful tip.";
      else if (worst && st.f[worst] >= 2) tip = SV.tip[worst];
      else if (pct(st.inn, st.n) >= 80) tip = "8 in 10 or better: well done. Now aim for the target more often, or add slice.";
      else tip = "Slow down a little: aim to get 8 in 10 serves in before you add pace or spin.";
      $("#sv-tip").textContent = tip;
      var h = $("#sv-hist");
      h.innerHTML = svHist.length ? '<table class="tp-t"><tbody>' + svHist.slice(-10).reverse().map(function (x) { return "<tr><td>" + esc2(x.d) + "</td><td>" + x.n + " serves</td><td>" + x.i + "% in</td><td>" + x.h + "% on target</td></tr>"; }).join("") + "</tbody></table>" : "";
      $("#sv-hempty").hidden = svHist.length > 0;
      svText = "Padel serve practice: " + st.n + " serves, " + pct(st.inn, st.n) + "% in, " + pct(st.hit, st.n) + "% on target. " + tip;
      store.set("svcur", svCur); store.set("svhist", svHist);
    };
    $$("button", $("#sv-tgt")).forEach(function (b) { b.addEventListener("click", function () { svT = b.dataset.v; $$("button", $("#sv-tgt")).forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); }); }); });
    $$("button[data-r]", $("#sv-res")).forEach(function (b) { b.addEventListener("click", function () { svCur.push({ t: svT, r: b.dataset.r }); svRender(); }); });
    $("#sv-undo").addEventListener("click", function () { svCur.pop(); svRender(); });
    $("#sv-reset").addEventListener("click", function () { svCur = []; svRender(); });
    $("#sv-save").addEventListener("click", function () {
      var st = svStats(svCur); if (!st.n) { toast("Log some serves first"); return; }
      svHist.push({ d: new Date().toLocaleDateString(), n: st.n, i: pct(st.inn, st.n), h: pct(st.hit, st.n) });
      svCur = []; svRender(); toast("Session saved");
    });
    $("#sv-copy").addEventListener("click", function () { copyTxt(svText, "Summary copied"); });
    svRender();
  }

  /* ---------- padel tactics trainer (26 Nov 2026) ---------- */
  var tcw = $("#tc");
  if (tcw && window.TACQ) {
    var TQ = window.TACQ, tst = store.get("tacq", {});
    var tcRender = function () {
      var n = 0, right = 0;
      $("#tc-q").innerHTML = TQ.map(function (q, i) {
        var a = tst[i], done = a !== undefined && q.o[a];
        if (done) { n++; if (q.o[a][1]) right++; }
        return '<div class="q tc-item"><div class="tc-row">' + q.svg + '<div><h3>' + (i + 1) + ". " + esc2(q.t) + '</h3><p class="muted" style="margin:0 0 10px">' + esc2(q.s) + '</p><div class="opts" role="group" aria-label="Scenario ' + (i + 1) + '">' + q.o.map(function (o, j) {
          return '<button type="button" class="opt" data-q="' + i + '" data-v="' + j + '" aria-pressed="' + (a === j ? "true" : "false") + '">' + esc2(o[0]) + "</button>";
        }).join("") + "</div>" + (done ? '<p class="et-fb ' + (q.o[a][1] ? "ok" : "no") + '">' + (q.o[a][1] ? "Good choice. " : "Not the best option. ") + esc2(q.w) + "</p>" : "") + "</div></div></div>";
      }).join("");
      $$("button[data-q]", $("#tc-q")).forEach(function (b) { b.addEventListener("click", function () { tst[b.dataset.q] = +b.dataset.v; tcRender(); }); });
      $("#tc-s").innerHTML = "<strong>" + right + " of " + TQ.length + "</strong> best choices" + (n < TQ.length ? " · " + (TQ.length - n) + " left" : "");
      $("#tc-m").textContent = n < TQ.length ? "Answer all ten to get your verdict." : right >= 9 ? "Excellent padel brain. Now make it happen on court." : right >= 6 ? "Good tactical sense. Read the rules below for the ones you missed." : "Read the tactics table and rules below, then try again.";
      store.set("tacq", tst);
    };
    $("#tc-reset").addEventListener("click", function () { tst = {}; tcRender(); });
    tcRender();
  }

  /* ---------- improvement guide level picker (26 Nov 2026) ---------- */
  var igp = $("#ig-pick");
  if (igp) {
    var igSet = function (v) {
      $$("button", igp).forEach(function (x) { x.setAttribute("aria-pressed", x.dataset.v === v ? "true" : "false"); });
      $$(".ig-p").forEach(function (p) { p.hidden = p.dataset.lv !== v; });
      store.set("iglv", v);
    };
    $$("button", igp).forEach(function (b) { b.addEventListener("click", function () { igSet(b.dataset.v); }); });
    var igv = store.get("iglv", ""); if (igv) igSet(igv);
  }
  /* ---------- padel cost calculator ---------- */
  var pcb = $("#pc");
  if (pcb && window.PCDEF) {
    var pgr = $$("[data-pc]", pcb);
    var PK = ["court", "n", "rent", "can", "racket", "shoes", "lesson", "mem", "disc"];
    var pin = {}; PK.forEach(function (k) { pin[k] = $("#pc-" + k); }); pin.life = $("#pc-life");
    var pst = store.get("pp-pc", null);
    var load = function (reg) { var d = window.PCDEF[reg]; var o = { reg: reg, len: "60", wk: "4", life: "12", n: 4 }; PK.forEach(function (k) { if (k !== "n") o[k] = d[k]; }); return o; };
    if (!pst || !window.PCDEF[pst.reg]) pst = load("uk");
    PK.forEach(function (k) { pin[k].value = pst[k]; }); pin.life.value = pst.life;
    var pl = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var pg = function (k, t) { return '<a href="' + window.PCGO[k] + '" rel="sponsored nofollow noopener" target="_blank" style="color:#e8f84a">' + t + "</a> (affiliate link)"; };
    var pm = function (v) { var c = window.PCDEF[pst.reg].cur; v = Math.round(v * 100) / 100; return c + (v >= 100 ? Math.round(v).toLocaleString("en-GB") : v.toFixed(2).replace(/\.00$/, "")); };
    var prender = function () {
      PK.forEach(function (k) { pst[k] = Math.max(0, +pin[k].value || 0); });
      pst.n = Math.max(1, Math.min(8, Math.round(pst.n || 1))); pst.disc = Math.min(100, pst.disc); pst.life = pin.life.value;
      store.set("pp-pc", pst);
      pgr.forEach(function (g) { $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === pst[g.dataset.pc] ? "true" : "false"); }); });
      var per = +pst.wk, n = pst.n, life = +pst.life;
      var courtEach = pst.court / n, courtMem = courtEach * (1 - pst.disc / 100);
      var balls = pst.can / 4 / n;
      var session = (pst.mem ? courtMem : courtEach) + pst.rent + balls;
      var kitM = (pst.racket + pst.shoes) / life;
      var month = session * per + pst.lesson + pst.mem + kitM;
      var play = session * per;
      $("#pc-h").textContent = pm(session) + " a game";
      $("#pc-p").textContent = "Your share of a " + pst.len + "-minute booking split " + n + " way" + (n === 1 ? "" : "s") + ", playing " + per + " times a month.";
      $("#pc-spec").innerHTML = "<dt>Per month</dt><dd>" + pm(month) + "</dd><dt>Per year</dt><dd>" + pm(month * 12) + "</dd><dt>First kit</dt><dd>" + pm(pst.racket + pst.shoes) + " up front" + (pst.racket + pst.shoes ? ", spread over " + (life / 12 === 1 ? "1 year" : life / 12 + " years") : "") + "</dd><dt>Per hour each</dt><dd>" + pm(session * 60 / +pst.len) + "</dd>";
      var parts = [["Court", (pst.mem ? courtMem : courtEach) * per], ["Racket hire", pst.rent * per], ["Balls", balls * per], ["Kit", kitM], ["Lessons", pst.lesson], ["Membership", pst.mem]];
      var mx = Math.max.apply(null, parts.map(function (x) { return x[1]; })) || 1;
      $("#pc-bars").innerHTML = parts.filter(function (x) { return x[1] > 0; }).map(function (x) { return '<div class="pc-row"><span>' + x[0] + '</span><div class="pc-bar"><i style="width:' + Math.max(3, x[1] / mx * 100) + '%"></i></div><b>' + pm(x[1]) + "</b></div>"; }).join("") + '<p class="muted" style="color:#9fb0e0;margin:6px 0 0;font-size:.85rem">Monthly cost by item</p>';
      var mt;
      if (pst.mem && pst.disc) {
        var save = (courtEach - courtMem) * per, be = (courtEach - courtMem) > 0 ? Math.ceil(pst.mem / (courtEach - courtMem)) : 0;
        mt = "Membership check: you save " + pm(save) + " a month on courts for a " + pm(pst.mem) + " fee. It pays off at " + be + " games a month" + (per >= be ? " - you play enough." : " - you play " + per + ", so it costs you " + pm(pst.mem - save) + " more than paying per game.");
      } else if (pst.mem) mt = "Add the member discount on court hire to see if the membership pays.";
      else mt = "Thinking of a membership? Enter its monthly fee and the member discount to see how many games a month it needs.";
      $("#pc-memo").textContent = mt;
      var tip;
      if (n < 4) tip = "Tip: fill the court. With 4 players your share would be " + pm(pst.court / 4) + " instead of " + pm(courtEach) + ".";
      else if (pst.rent && per >= 4) tip = "Tip: you hire a racket " + per + " times a month (" + pm(pst.rent * per) + "). A beginner racket would pay for itself in about " + Math.max(1, Math.round((window.PCDEF[pst.reg].racket || pst.rent * 10) / (pst.rent * per))) + " months.";
      else if (pst.court / n * 60 / +pst.len > (pst.reg === "us" ? 15 : pst.reg === "uk" ? 20 : pst.reg === "qa" ? 75 : pst.reg === "es" ? 10 : pst.reg === "ae" ? 110 : 999)) tip = "Tip: your court share is above the published typical range. Try off-peak slots or another club.";
      else tip = "Tip: off-peak slots are usually the cheapest way to play more.";
      $("#pc-tip").textContent = tip;
      $("#pc-next").innerHTML = "Next: " + pl("padel-lessons", "lesson prices") + " · " + pl("padel-beginner-plan", "30-day beginner plan") + " · Shop: " + pg("padel-round-rackets", "round rackets");
    };
    pgr.forEach(function (g) { $$("button", g).forEach(function (b) { b.addEventListener("click", function () {
      if (g.dataset.pc === "reg") { var keep = { len: pst.len, wk: pst.wk, life: pst.life, n: pst.n }; pst = load(b.dataset.v); pst.len = keep.len; pst.wk = keep.wk; pst.life = keep.life; pst.n = keep.n; PK.forEach(function (k) { pin[k].value = pst[k]; }); pin.life.value = pst.life; }
      else pst[g.dataset.pc] = b.dataset.v;
      prender(); }); }); });
    PK.concat(["life"]).forEach(function (k) { pin[k].addEventListener("input", prender); pin[k].addEventListener("change", prender); });
    prender();
  }

  /* ---------- 30-day beginner plan ---------- */
  var bpb = $("#bp");
  if (bpb) {
    var days = $$(".bp-day", bpb), bdone = store.get("pp-bp", {}), bfil = "all";
    var bupd = function () {
      var n = 0, next = null;
      days.forEach(function (li) {
        var d = li.dataset.day, on = !!bdone[d]; li.querySelector("input").checked = on; li.classList.toggle("done", on);
        if (on) n++; else if (!next) next = li;
        li.hidden = bfil === "all" ? false : bfil === "todo" ? on : li.dataset.kind !== bfil && !(bfil === "home" && li.dataset.kind === "rest");
        li.classList.remove("next");
      });
      if (next) next.classList.add("next");
      $("#bp-bar").style.width = (n / days.length * 100) + "%";
      $("#bp-count").textContent = n + " of " + days.length + " days done";
      $("#bp-today").textContent = next ? "Next up: " + next.querySelector("b").textContent + "." : "All 30 days done. Well played! Make a plan for month two below.";
      store.set("pp-bp", bdone);
    };
    days.forEach(function (li) { li.querySelector("input").addEventListener("change", function (ev) { bdone[li.dataset.day] = ev.target.checked; bupd(); }); });
    $("#bp-next").addEventListener("click", function () { var x = $(".bp-day.next", bpb); if (x) { if (x.hidden) { bfil = "all"; $$("#bp-filter button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === "all" ? "true" : "false"); }); bupd(); } x.scrollIntoView({ behavior: "smooth", block: "center" }); } });
    $("#bp-reset").addEventListener("click", function () { if (window.confirm("Clear all your ticks and start the plan again?")) { bdone = {}; bupd(); toast("Plan reset"); } });
    choose($("#bp-filter"), function (v) { bfil = v; bupd(); });
    bupd();
  }

  /* ---------- knockout bracket generator ---------- */
  var kob = $("#ko");
  if (kob) {
    var kst = store.get("pp-ko", null), kopt = { seed: "seed", fmt: "30" };
    var kn = $("#ko-names"), kcount = function () { var n = kn.value.split("\n").map(function (x) { return x.trim(); }).filter(Boolean).length; $("#ko-count").textContent = n ? n + " pair" + (n === 1 ? "" : "s") : ""; };
    kn.addEventListener("input", kcount);
    $$("[data-ko]", kob).forEach(function (g) { choose(g, function (v) { kopt[g.dataset.ko] = v; }); });
    var kl = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var order = function (size) { var s = [1, 2]; while (s.length < size) { var m = s.length * 2 + 1, nx = []; s.forEach(function (x) { nx.push(x, m - x); }); s = nx; } return s; };
    var esc = function (x) { return String(x).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
    var rname = function (r, R) { var left = R - r; return left === 0 ? "Final" : left === 1 ? "Semi-finals" : left === 2 ? "Quarter-finals" : "Round " + (r + 1); };
    // resolve: build each round's slots from round-1 + winners; auto-advance byes
    var resolve = function () {
      var R = kst.rounds.length, rows = [];
      var cur = kst.first.slice();
      for (var r = 0; r < R; r++) {
        var ms = [], nxt = [];
        for (var i = 0; i < cur.length; i += 2) {
          var a = cur[i], b = cur[i + 1], w = kst.win[r + "-" + (i / 2)];
          if (a === -1 && b === -1) w = undefined;
          else if (a === -1 && b !== null) w = 1;
          else if (b === -1 && a !== null) w = 0;
          else if (a === null || b === null) w = undefined;
          ms.push({ a: a, b: b, w: w, bye: a === -1 || b === -1 });
          nxt.push(w === 0 ? a : w === 1 ? b : (a === -1 && b === -1 ? -1 : null));
        }
        rows.push(ms); cur = nxt;
      }
      return rows;
    };
    var kslots = function (rows) { var t = 0, per = []; rows.forEach(function (ms) { var real = ms.filter(function (m) { return !m.bye; }).length; per.push(real); t += Math.ceil(real / kst.courts); }); return { slots: t, per: per }; };
    var krender = function () {
      var rows = resolve(), R = rows.length, N = kst.names.length;
      var html = rows.map(function (ms, r) {
        return '<div class="ko-col"><h3>' + rname(r, R - 1) + '</h3><div class="ko-ms">' + ms.map(function (m, i) {
          var team = function (x, side) {
            if (x === -1) return '<span class="ko-t bye">Bye</span>';
            if (x === null) return '<span class="ko-t tbd">Winner of ' + (r ? rname(r - 1, R - 1).replace(/s$/, "") + " " + (i * 2 + side + 1) : "") + "</span>";
            var on = m.w === side, can = !m.bye && m.a !== null && m.b !== null;
            return '<button type="button" class="ko-t' + (on ? " win" : m.w === 1 - side ? " out" : "") + '"' + (can ? "" : " disabled") + ' data-r="' + r + '" data-i="' + i + '" data-s="' + side + '"><i>' + (kst.seeded ? (x + 1) : "") + "</i>" + esc(kst.names[x]) + "</button>";
          };
          return '<div class="ko-m' + (m.bye ? " is-bye" : "") + '">' + team(m.a, 0) + team(m.b, 1) + "</div>";
        }).join("") + "</div></div>";
      }).join("");
      var fin = rows[R - 1][0], champ = fin.w === 0 ? fin.a : fin.w === 1 ? fin.b : null;
      var third = "";
      if (kst.third && R >= 2) {
        var sf = rows[R - 2], losers = sf.map(function (m) { return m.w === 0 ? m.b : m.w === 1 ? m.a : null; });
        var tw = kst.win["3rd"], ok = losers[0] !== null && losers[1] !== null && losers[0] !== -1 && losers[1] !== -1;
        third = '<div class="ko-col"><h3>3rd place</h3><div class="ko-ms"><div class="ko-m">' + [0, 1].map(function (s) { var x = losers[s]; if (x === null || x === -1) return '<span class="ko-t tbd">Semi-final loser</span>'; return '<button type="button" class="ko-t' + (tw === s ? " win" : tw === 1 - s ? " out" : "") + '"' + (ok ? "" : " disabled") + ' data-third="' + s + '"><i>' + (kst.seeded ? x + 1 : "") + "</i>" + esc(kst.names[x]) + "</button>"; }).join("") + "</div></div></div>";
      }
      html += third + '<div class="ko-col ko-champ"><h3>Champions</h3><div class="ko-ms"><div class="ko-m"><span class="ko-t' + (champ !== null ? " win" : " tbd") + '">' + (champ !== null ? esc(kst.names[champ]) : "To be decided") + "</span></div></div></div>";
      $("#ko-bk").innerHTML = html;
      $$(".ko-t[data-r]", kob).forEach(function (b) { b.addEventListener("click", function () {
        var r = +b.dataset.r, i = +b.dataset.i, s = +b.dataset.s, k = r + "-" + i;
        if (kst.win[k] === s) delete kst.win[k]; else kst.win[k] = s;
        // clear later results that may now be invalid
        for (var rr = r + 1; rr < R; rr++) { var ii = Math.floor(i / Math.pow(2, rr - r)); delete kst.win[rr + "-" + ii]; }
        if (r >= R - 2) delete kst.win["3rd"];
        store.set("pp-ko", kst); krender(); }); });
      $$(".ko-t[data-third]", kob).forEach(function (b) { b.addEventListener("click", function () { var s = +b.dataset.third; if (kst.win["3rd"] === s) delete kst.win["3rd"]; else kst.win["3rd"] = s; store.set("pp-ko", kst); krender(); }); });
      var sl = kslots(rows), matches = N - 1 + (kst.third && R >= 2 ? 1 : 0), byes = kst.first.length - N;
      var slots = sl.slots, mins = slots * (kst.fmt + 5);
      var done = Object.keys(kst.win).length;
      $("#ko-sum").textContent = N + " pairs · " + matches + " matches · " + R + " rounds";
      $("#ko-board").innerHTML = "<h2>" + (champ !== null ? esc(kst.names[champ]) + " win!" : "Your event") + '</h2><dl class="spec" style="display:grid;grid-template-columns:auto 1fr;gap:8px 16px"><dt>Pairs</dt><dd>' + N + "</dd><dt>Matches</dt><dd>" + matches + "</dd><dt>Rounds</dt><dd>" + R + "</dd><dt>Byes</dt><dd>" + byes + (byes ? " (to the top " + (kst.seeded ? "seeds" : "drawn teams") + ")" : "") + "</dd><dt>Courts</dt><dd>" + kst.courts + "</dd><dt>Est. time</dt><dd>About " + (mins >= 60 ? Math.floor(mins / 60) + " h " + (mins % 60 ? mins % 60 + " min" : "") : mins + " min") + "</dd></dl><p>" + sl.per.map(function (n, r) { return rname(r, R - 1) + ": " + n + " match" + (n === 1 ? "" : "es") + (n ? ", " + Math.ceil(n / kst.courts) + " slot" + (Math.ceil(n / kst.courts) === 1 ? "" : "s") : ""); }).join("<br>") + (kst.third && R >= 2 ? "<br>3rd place: 1 match, played next to the final" : "") + '</p><p style="font-size:.9rem">Time = match slots x (' + kst.fmt + " min + 5 min changeover). Results entered: " + done + ".</p><p>Next: " + kl("score", "score keeper") + " · " + kl("round-robin", "round robin groups") + " · " + kl("americano", "Americano") + "</p>";
    };
    var kstart = function (names) {
      var N = names.length, err = $("#ko-err"); err.textContent = "";
      if (N < 3 || N > 32) { err.textContent = "Add between 3 and 32 pairs, one per line."; return; }
      if (kopt.seed === "rand") { names = names.slice(); for (var i = names.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = names[i]; names[i] = names[j]; names[j] = x; } }
      var size = Math.pow(2, Math.ceil(Math.log2(N))), R = Math.log2(size);
      var first = order(size).map(function (sd) { return sd <= N ? sd - 1 : -1; });
      kst = { names: names, first: first, rounds: new Array(R), win: {}, courts: Math.max(1, Math.min(16, +$("#ko-courts").value || 1)), third: $("#ko-third").value === "1", fmt: +kopt.fmt, seeded: kopt.seed === "seed" };
      store.set("pp-ko", kst); kshow();
    };
    var kshow = function () { $("#ko-setup").hidden = true; $("#ko-live").hidden = false; kob.classList.add("live"); kst.rounds = new Array(Math.log2(kst.first.length)); krender(); };
    $("#ko-start").addEventListener("click", function () { kstart(kn.value.split("\n").map(function (x) { return x.trim(); }).filter(Boolean)); });
    $("#ko-demo").addEventListener("click", function () { kn.value = ["Sam & Priya", "Omar & Lucia", "Ben & Aisha", "Tom & Mia", "Leo & Sara", "Raj & Emma", "Dan & Noor", "Max & Ella", "Ali & Grace", "Jon & Ruth", "Kai & Zoe", "Ian & Fatima"].join("\n"); kcount(); });
    $("#ko-new").addEventListener("click", function () { if (window.confirm("Start a new draw? This clears the current results.")) { kn.value = kst.names.join("\n"); kcount(); kst = null; store.set("pp-ko", null); $("#ko-setup").hidden = false; $("#ko-live").hidden = true; kob.classList.remove("live"); $("#ko-board").innerHTML = "<h2>Your event</h2><p>Make the draw to see the number of matches, rounds and how long it will take.</p>"; } });
    $("#ko-copy").addEventListener("click", function () {
      var rows = resolve(), R = rows.length, nm = function (x) { return x === -1 ? "Bye" : x === null ? "TBD" : kst.names[x]; };
      var txt = "Padel knockout draw\n" + rows.map(function (ms, r) { return "\n" + rname(r, R - 1) + "\n" + ms.map(function (m) { return nm(m.a) + " v " + nm(m.b) + (m.w === 0 ? "  -> " + nm(m.a) : m.w === 1 ? "  -> " + nm(m.b) : ""); }).join("\n"); }).join("\n") + "\n\nMade with padelglassbox.com/padel-tournament-bracket";
      if (navigator.clipboard) navigator.clipboard.writeText(txt).then(function () { toast("Draw copied"); }, function () { toast("Couldn't copy"); }); else toast("Couldn't copy");
    });
    var kimp = store.get("pp-ko-import", null);
    if (kimp && kimp.length) { store.set("pp-ko-import", null); kst = null; store.set("pp-ko", null); kn.value = kimp.join("\n"); kcount(); toast("Qualifiers added: check the order, then make the draw"); }
    if (kst && kst.names && kst.first) kshow();
  }

  /* ---------- beginner racket checker ---------- */
  var bcb = $("#bc");
  if (bcb && window.BCGO) {
    var bs = store.get("pp-bc", { shape: "round", bal: "low", core: "soft", face: "glass", arm: "n", who: "adult", w: 360 });
    var bw = $("#bc-w"); bw.value = bs.w;
    var bl = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var bgo = function (k, t) { return '<a href="' + window.BCGO[k] + '" rel="sponsored nofollow noopener" target="_blank" style="color:#e8f84a">' + t + "</a> (affiliate link)"; };
    var brender = function () {
      bs.w = +bw.value || 0; store.set("pp-bc", bs);
      $$("[data-bc]", bcb).forEach(function (g) { $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === bs[g.dataset.bc] ? "true" : "false"); }); });
      var out = [], score = 0, max = 0, zeros = 0, add = function (lvl, label, txt) { max += 2; score += lvl; if (!lvl) zeros++; out.push('<li class="bc-' + (lvl === 2 ? "ok" : lvl === 1 ? "mid" : "no") + '"><b>' + label + ":</b> " + txt + "</li>"); };
      var lo = bs.who === "adult" ? (bs.arm === "y" ? 340 : 350) : 330, hi = bs.who === "adult" ? (bs.arm === "y" ? 360 : 370) : 355;
      if (bs.who === "kid") { $("#bc-h").textContent = "Look at a junior racket"; $("#bc-p").textContent = "Children under about 12 usually need a shorter, lighter junior racket, not an adult one."; $("#bc-list").innerHTML = ""; $("#bc-next").innerHTML = "Next: " + bl("padel-racket-for-kids", "padel rackets for kids by age") + " · " + bl("padel-beginner-plan", "30-day beginner plan"); return; }
      add(bs.shape === "round" ? 2 : bs.shape === "tear" ? 1 : bs.shape === "x" ? 1 : 0, "Shape", bs.shape === "round" ? "Round is the best beginner shape: big, low sweet spot." : bs.shape === "tear" ? "Teardrop is OK if you already play tennis or squash, but round is more forgiving." : bs.shape === "x" ? "Check it: a round head (widest near the middle) is what you want." : "Diamond puts the sweet spot high and is hard to control. Not a beginner racket.");
      var w = bs.w;
      add(w >= lo && w <= hi ? 2 : (w >= lo - 10 && w <= hi + 10) ? 1 : 0, "Weight", w ? (w >= lo && w <= hi ? w + " g is in the sweet range (" + lo + "-" + hi + " g) for you." : w > hi ? w + " g is on the heavy side for you; aim for " + lo + "-" + hi + " g." : w + " g is light; fine for control, but it may feel unstable. " + lo + "-" + hi + " g suits most.") : "Enter the weight; aim for " + lo + "-" + hi + " g.");
      add(bs.bal === "low" ? 2 : bs.bal === "even" ? 2 : bs.bal === "x" ? 1 : 0, "Balance", bs.bal === "high" ? "Head-heavy gives power but is slow at the net and harder on the elbow." : bs.bal === "x" ? "Look for low or even balance. Round rackets are usually low." : "Low or even balance is quick and easy to handle.");
      add(bs.core === "soft" ? 2 : bs.core === "med" ? (bs.arm === "y" ? 1 : 2) : bs.core === "x" ? 1 : 0, "Core", bs.core === "hard" ? "A hard core needs a fast swing to get depth and passes more shock to the arm." : bs.core === "med" ? (bs.arm === "y" ? "Medium is OK, but with arm pain a soft core is kinder." : "Medium is a fine all-round choice.") : bs.core === "x" ? "Look for soft EVA or foam." : "Soft gives easy depth and comfort.");
      add(bs.face === "glass" || bs.face === "hyb" ? 2 : bs.face === "x" ? 1 : (bs.arm === "y" ? 0 : 1), "Face", bs.face === "carbon" ? "Carbon is stiffer and pricier. A low-K (3K) carbon face can work; high-K carbon is for fast swings." : bs.face === "x" ? "Fibreglass or a fibreglass-carbon mix is the beginner pick." : "Fibreglass-based faces are flexible and forgiving.");
      var pct = score / max; if (bs.shape === "diamond" || zeros >= 2) pct = Math.min(pct, 0.5); else if (zeros === 1) pct = Math.min(pct, 0.8);
      $("#bc-h").textContent = pct >= 0.85 ? "Great beginner racket" : pct >= 0.6 ? "OK for a beginner, with a catch" : "Not ideal for a beginner";
      $("#bc-p").textContent = "Score " + score + " of " + max + ". " + (pct >= 0.85 ? "This spec is forgiving and easy on the arm." : pct >= 0.6 ? "It will work, but see the amber points below." : "It is built for faster, more advanced players. Look for the green specs below.") + (bs.arm === "y" ? " With arm pain, also see a doctor or physio if it keeps coming back." : "");
      $("#bc-list").innerHTML = out.join("");
      $("#bc-next").innerHTML = "Next: " + bl("racket-finder", "full racket finder") + " · " + bl("cheap-padel-rackets", "cheap rackets that pass") + " · Shop: " + bgo("padel-round-rackets", "round rackets");
    };
    $$("[data-bc]", bcb).forEach(function (g) { $$("button", g).forEach(function (b) { b.addEventListener("click", function () { bs[g.dataset.bc] = b.dataset.v; brender(); }); }); });
    bw.addEventListener("input", brender);
    brender();
  }

  /* ---------- padel vs racquetball quiz ---------- */
  var vrb = $("#vr");
  if (vrb) {
    var va = { a: "p", b: "p", c: "p" };
    var vl = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var VR = {
      p: ["Try padel", "Doubles, long rallies and a gentle underarm serve: most people play a proper game in their first hour.", vl("beginners", "first match checklist") + " · " + vl("padel-beginner-plan", "30-day beginner plan") + " · " + vl("padel-cost", "what it costs")],
      r: ["Try racquetball", "Fast, every surface in play and easy to book for two. If you like that intensity, padel's walls will feel familiar later.", vl("squash-court-dimensions", "squash court size") + " · " + vl("padel-vs-tennis-vs-pickleball", "padel vs tennis vs pickleball")],
      t: ["Try platform tennis", "Outdoor doubles through the winter, very close to padel. Padel is the easy switch in the warmer months.", vl("rules", "padel rules") + " · " + vl("court-sizes-compared", "court sizes compared")]
    };
    var vrender = function () { var c = { p: 0, r: 0, t: 0 }; Object.keys(va).forEach(function (k) { c[va[k]]++; }); var best = c.r > c.p && c.r >= c.t ? "r" : c.t > c.p && c.t > c.r ? "t" : "p"; $("#vr-h").textContent = VR[best][0]; $("#vr-p").textContent = VR[best][1]; $("#vr-next").innerHTML = "Next: " + VR[best][2]; };
    $$("[data-vr]", vrb).forEach(function (g) { choose(g, function (v) { va[g.dataset.vr] = v; vrender(); }); });
    vrender();
  }
  /* ---------- group stage generator (groups then knockout) ---------- */
  var gsb = $("#gs");
  if (gsb) {
    var gst = store.get("pp-grp", null), gopt = { size: "4", q: "2", fmt: "30" };
    var gn = $("#gs-names"), gesc = function (x) { return String(x).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
    var gl = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var glist = function () { return gn.value.split("\n").map(function (x) { return x.trim(); }).filter(Boolean); };
    var gcount = function () { var n = glist().length; $("#gs-count").textContent = n ? n + " pair" + (n === 1 ? "" : "s") : ""; };
    gn.addEventListener("input", gcount);
    $$("[data-gs]", gsb).forEach(function (g) { choose(g, function (v) { gopt[g.dataset.gs] = v; }); });
    var LET = "ABCDEFGH";
    var rr = function (n) { var m = []; for (var i = 0; i < n; i++) for (var j = i + 1; j < n; j++) m.push([i, j]); return m; };
    var order4 = function (ms, n) {
      // spread matches so the same pair does not play twice in a row where possible
      if (n === 4) return [[0, 3], [1, 2], [0, 2], [1, 3], [0, 1], [2, 3]];
      if (n === 3) return [[0, 1], [1, 2], [0, 2]];
      if (n === 5) return [[0, 1], [2, 3], [0, 4], [1, 2], [3, 4], [0, 2], [1, 3], [2, 4], [0, 3], [1, 4]];
      return ms;
    };
    var table = function (g) {
      var rows = g.teams.map(function (t) { return { t: t, p: 0, w: 0, gf: 0, ga: 0 }; });
      g.m.forEach(function (m) {
        var a = m.s[0], b = m.s[1];
        if (a === "" || b === "" || a == null || b == null || a === b) return;
        a = +a; b = +b;
        var A = rows[m.p[0]], B = rows[m.p[1]];
        A.p++; B.p++; A.gf += a; A.ga += b; B.gf += b; B.ga += a;
        if (a > b) A.w++; else B.w++;
      });
      rows.sort(function (x, y) { return y.w - x.w || (y.gf - y.ga) - (x.gf - x.ga) || y.gf - x.gf || x.t - y.t; });
      return rows;
    };
    var gtime = function () { var tot = gst.groups.reduce(function (s, g) { return s + g.m.length; }, 0); return { tot: tot, mins: Math.ceil(tot / gst.courts) * (gst.fmt + 5) }; };
    var hm = function (mins) { return mins >= 60 ? Math.floor(mins / 60) + " h" + (mins % 60 ? " " + mins % 60 + " min" : "") : mins + " min"; };
    var quals = function () {
      var tabs = gst.groups.map(table), out = [];
      for (var r = 0; r < gst.q; r++) { var lvl = tabs.map(function (t, i) { return { n: gst.names[t[r].t], g: i }; }); if (r % 2) lvl.reverse(); out = out.concat(lvl); }
      return out;
    };
    var gboard = function () {
      var t = gtime(), done = 0, tabs = gst.groups.map(table);
      gst.groups.forEach(function (g) { g.m.forEach(function (m) { if (m.s[0] !== "" && m.s[1] !== "" && m.s[0] !== m.s[1]) done++; }); });
      var all = done === t.tot, q = quals(), ko = q.length;
      $("#gs-sum").textContent = gst.names.length + " pairs · " + gst.groups.length + " groups · " + t.tot + " group matches";
      $("#gs-board").innerHTML = "<h2>" + (all ? "Groups finished" : "Your event") + '</h2><dl class="spec" style="display:grid;grid-template-columns:auto 1fr;gap:8px 16px"><dt>Groups</dt><dd>' + gst.groups.map(function (g, i) { return LET[i] + " (" + g.teams.length + ")"; }).join(", ") + "</dd><dt>Group matches</dt><dd>" + t.tot + " (" + done + " played)</dd><dt>Courts</dt><dd>" + gst.courts + "</dd><dt>Group stage</dt><dd>About " + hm(t.mins) + "</dd><dt>Qualifiers</dt><dd>" + ko + " (top " + gst.q + " per group)</dd><dt>Knockout</dt><dd>" + (ko - 1) + " matches</dd></dl>" +
        "<p><b>" + (all ? "Qualified" : "Qualifying now") + ":</b><br>" + q.map(function (x, i) { return (i + 1) + ". " + gesc(x.n) + " (" + LET[x.g] + ")"; }).join("<br>") + "</p>" +
        '<button class="btn lime sm" type="button" id="gs-send"' + (all ? "" : "") + ">Send to knockout bracket</button>" +
        '<p style="font-size:.9rem;margin-top:10px">' + (all ? "Seed order: group winners first, then runners-up, so winners meet runners-up early." : "You can send the current order now, but finish the groups first for the final order.") + "</p><p>Next: " + gl("padel-tournament-bracket", "knockout bracket") + " · " + gl("score", "score keeper") + " · " + gl("americano", "Americano") + "</p>";
      $("#gs-send").addEventListener("click", function () { store.set("pp-ko-import", q.map(function (x) { return x.n; })); location.href = location.protocol === "file:" ? "padel-tournament-bracket.html" : "/padel-tournament-bracket"; });
      return tabs;
    };
    var grender = function () {
      $("#gs-groups").innerHTML = gst.groups.map(function (g, gi) {
        var nm = function (i) { return gesc(gst.names[g.teams[i]]); };
        return '<div class="card" style="margin-bottom:14px"><h3>Group ' + LET[gi] + '</h3><div style="overflow-x:auto"><table class="mt gs-tab" id="gs-t' + gi + '"></table></div><h4 style="margin:14px 0 6px">Matches</h4>' +
          g.m.map(function (m, mi) { return '<div class="gs-m"><span>' + nm(m.p[0]) + '</span><input class="search" type="number" min="0" max="99" inputmode="numeric" aria-label="Games won by ' + nm(m.p[0]) + '" data-g="' + gi + '" data-m="' + mi + '" data-s="0" value="' + gesc(m.s[0]) + '"><b>v</b><input class="search" type="number" min="0" max="99" inputmode="numeric" aria-label="Games won by ' + nm(m.p[1]) + '" data-g="' + gi + '" data-m="' + mi + '" data-s="1" value="' + gesc(m.s[1]) + '"><span>' + nm(m.p[1]) + "</span></div>"; }).join("") + "</div>";
      }).join("");
      $$(".gs-m input", gsb).forEach(function (inp) { inp.addEventListener("input", function () { gst.groups[+inp.dataset.g].m[+inp.dataset.m].s[+inp.dataset.s] = inp.value === "" ? "" : String(Math.max(0, Math.min(99, parseInt(inp.value, 10) || 0))); store.set("pp-grp", gst); gtables(); }); });
      gtables();
    };
    var gtables = function () {
      var tabs = gboard();
      tabs.forEach(function (rows, gi) {
        $("#gs-t" + gi).innerHTML = '<thead><tr><th scope="col">#</th><th scope="col">Pair</th><th scope="col">P</th><th scope="col">W</th><th scope="col">Games</th><th scope="col">+/-</th></tr></thead><tbody>' + rows.map(function (r, i) { var d = r.gf - r.ga; return "<tr" + (i < gst.q ? ' class="gs-q"' : "") + "><td>" + (i + 1) + "</td><td>" + gesc(gst.names[r.t]) + "</td><td>" + r.p + "</td><td>" + r.w + "</td><td>" + r.gf + "-" + r.ga + "</td><td>" + (d > 0 ? "+" : "") + d + "</td></tr>"; }).join("") + "</tbody>";
      });
    };
    var gshow = function () { $("#gs-setup").hidden = true; $("#gs-live").hidden = false; gsb.classList.add("live"); grender(); };
    $("#gs-start").addEventListener("click", function () {
      var names = glist(), N = names.length, err = $("#gs-err"), size = +gopt.size; err.textContent = "";
      if (N < 4) { err.textContent = "Add at least 4 pairs."; return; }
      if (N > 32) { err.textContent = "Up to 32 pairs, please."; return; }
      var G = Math.max(2, Math.round(N / size)); while (G > 2 && Math.ceil(N / G) < 3) G--; G = Math.min(G, 8);
      if (Math.floor(N / G) < 2) G = Math.floor(N / 2);
      var idx = names.map(function (_, i) { return i; });
      if ($("#gs-draw").value === "rand") for (var i = idx.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = idx[i]; idx[i] = idx[j]; idx[j] = x; }
      var groups = []; for (var g = 0; g < G; g++) groups.push({ teams: [] });
      idx.forEach(function (t, k) { var row = Math.floor(k / G), pos = k % G; groups[row % 2 ? G - 1 - pos : pos].teams.push(t); });
      groups.forEach(function (g) { g.m = order4(rr(g.teams.length), g.teams.length).map(function (p) { return { p: p, s: ["", ""] }; }); });
      var q = Math.min(+gopt.q, Math.min.apply(null, groups.map(function (g) { return g.teams.length; })) - 1);
      gst = { names: names, groups: groups, q: Math.max(1, q), fmt: +gopt.fmt, courts: Math.max(1, Math.min(16, +$("#gs-courts").value || 1)) };
      store.set("pp-grp", gst); gshow();
    });
    $("#gs-demo").addEventListener("click", function () { gn.value = ["Sam & Priya", "Omar & Lucia", "Ben & Aisha", "Tom & Mia", "Leo & Sara", "Raj & Emma", "Dan & Noor", "Max & Ella", "Ali & Grace", "Jon & Ruth", "Kai & Zoe", "Ian & Fatima"].join("\n"); gcount(); });
    $("#gs-new").addEventListener("click", function () { if (window.confirm("Start a new event? This clears the current groups and scores.")) { gn.value = gst.names.join("\n"); gcount(); gst = null; store.set("pp-grp", null); $("#gs-setup").hidden = false; $("#gs-live").hidden = true; gsb.classList.remove("live"); $("#gs-board").innerHTML = "<h2>Your event</h2><p>Make the groups to see the number of matches, how long the group stage takes, and who qualifies.</p>"; } });
    $("#gs-copy").addEventListener("click", function () {
      var txt = "Padel group stage\n" + gst.groups.map(function (g, gi) { var nm = function (i) { return gst.names[g.teams[i]]; }; return "\nGroup " + LET[gi] + "\n" + g.teams.map(function (t) { return "- " + gst.names[t]; }).join("\n") + "\nMatches:\n" + g.m.map(function (m) { return nm(m.p[0]) + " v " + nm(m.p[1]) + (m.s[0] !== "" && m.s[1] !== "" ? "  " + m.s[0] + "-" + m.s[1] : ""); }).join("\n"); }).join("\n") + "\n\nMade with padelglassbox.com/padel-group-stage-generator";
      if (navigator.clipboard) navigator.clipboard.writeText(txt).then(function () { toast("Groups copied"); }, function () { toast("Couldn't copy"); }); else toast("Couldn't copy");
    });
    if (gst && gst.groups && gst.names) gshow();
  }

  /* ---------- DUPR match checker ---------- */
  var dpb = $("#dp");
  if (dpb) {
    var dmode = "d";
    var dv = function (id) { var x = parseFloat($("#dp-" + id).value); return isNaN(x) ? null : Math.max(2, Math.min(8, x)); };
    var dl = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var drender = function () {
      $("#dp-a2w").hidden = $("#dp-b2w").hidden = dmode === "s";
      var a1 = dv("a1"), a2 = dv("a2"), b1 = dv("b1"), b2 = dv("b2");
      if (a1 === null || b1 === null || (dmode === "d" && (a2 === null || b2 === null))) { $("#dp-h").textContent = "Type the ratings"; $("#dp-p").textContent = "Use numbers from 2.000 to 8.000."; $("#dp-t").innerHTML = ""; return; }
      var A = dmode === "d" ? (a1 + a2) / 2 : a1, B = dmode === "d" ? (b1 + b2) / 2 : b1, gap = A - B, ag = Math.abs(gap);
      var h, p;
      if (ag < 0.1) { h = "Even match"; p = "The teams are almost level. Win more points than them and your rating should go up; lose clearly and it should drop."; }
      else if (gap > 0) { h = "You are the favourite by " + ag.toFixed(3); p = ag >= 0.5 ? "DUPR expects your team to win clearly. A narrow win could still lower your rating, and a loss would cost you more than usual." : "DUPR expects your team to win. Win comfortably to gain; a very tight win may barely move you."; }
      else { h = "They are the favourite by " + ag.toFixed(3); p = ag >= 0.5 ? "DUPR expects you to lose. A close loss could still raise your rating, and a win would lift it a lot." : "DUPR expects a close loss. Take as many points as you can: a tight score or a win should move you up."; }
      $("#dp-h").textContent = h;
      $("#dp-p").textContent = p;
      $("#dp-t").innerHTML = (dmode === "d" ? "Team averages: you " + A.toFixed(3) + " v them " + B.toFixed(3) + ". " : "") + "Next: " + dl("pickleball-score", "pickleball score keeper") + " · " + dl("pickleball-rules", "pickleball rules");
    };
    $$("[data-dp]", dpb).forEach(function (g) { choose(g, function (v) { dmode = v; drender(); }); });
    $$("input", dpb).forEach(function (i) { i.addEventListener("input", drender); });
    drender();
  }

  /* ---------- padel vs squash habit fixer ---------- */
  var svb = $("#sv");
  if (svb && $("#sv-h") && $("[data-sv]", svb)) {
    var sl = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var SV = {
      back: ["Let the glass do the work", "In padel the ball must land on their side before it touches their walls, and hitting hard into the back glass only sends it back to them. Aim deep and low at their feet, or lob over them.", sl("wall-rules", "wall rules") + " · " + sl("padel-tactics", "tactics trainer")],
      wrist: ["Lock your wrist", "Padel rackets are heavier and have no strings. A squash flick sends the ball long and strains the elbow. Keep the wrist firm and swing from the shoulder.", sl("padel-grip", "grip guide") + " · " + sl("padel-injuries", "elbow care")],
      all: ["Move as a pair", "You only cover your half. Move up and back with your partner like you are tied by a rope, and leave the middle ball to the forehand on that side (agree this first).", sl("positioning", "where to stand") + " · " + sl("which-side-padel", "left or right side quiz")],
      volley: ["Wait for the rebound", "At the back of the court, let the ball bounce and come off the glass: you get more time and an easier shot. Volley mainly when you are at the net.", sl("wall-rules", "playing off the glass") + " · " + sl("drills", "drills planner")],
      drop: ["Swap boasts for lobs", "Drop shots can work, but the padel shot that wins most points is the lob that pushes the net team back. Your soft hands make a great lob.", sl("shots", "shot library") + " · " + sl("bandeja-vs-vibora", "bandeja vs víbora")],
      serve: ["Serve underarm", "Padel serves are underarm: bounce the ball behind the line and hit it at or below your waist, diagonally into the box. You get 2 tries.", sl("how-to-serve-padel", "how to serve") + " · " + sl("serve-rules", "serve rules checker")]
    };
    $$("[data-sv]", svb).forEach(function (g) { choose(g, function (v) { var r = SV[v]; $("#sv-h").textContent = r[0]; $("#sv-p").textContent = r[1]; $("#sv-next").innerHTML = "Next: " + r[2]; }); });
    var r0 = SV.back; $("#sv-h").textContent = r0[0]; $("#sv-p").textContent = r0[1]; $("#sv-next").innerHTML = "Next: " + r0[2];
  }

  /* ---------- padel booking app chooser ---------- */
  var bkb = $("#bk");
  if (bkb) {
    var bl = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var bw = "uk", bn = "book";
    var BW = {
      uk: ["ClubSpark, Playtomic or MATCHi", "In the UK, many LTA registered venues take bookings through ClubSpark, and many padel-only clubs use Playtomic or MATCHi. Use the booking link on your club's website."],
      eu: ["Playtomic first", "Playtomic is the most widely used padel app in Spain and across Europe. MATCHi is common at some venues. Your club's website shows which one it uses."],
      us: ["Check your club: Playtomic, PlayByPoint, CourtReserve or OpenCourt", "In the US, Playtomic and PlayByPoint are the two most used systems at padel clubs, then CourtReserve. Clubs often show PlayByPoint, CourtReserve or OpenCourt under their own app name."],
      me: ["Start with Playtomic, then check the club", "Playtomic is used in many countries, including the Middle East, but some clubs use their own app or WhatsApp booking. Check the club's website or social pages."],
      x: ["Ask the club which system it uses", "Playtomic is the most widely used padel app worldwide, but many clubs use their own booking page. Look for the book link on the club's website."]
    };
    var BN = {
      book: ["Tip:", "Book 60 or 90 minutes for 4 players, a few days ahead for evenings. Then use the invite maker below to fill the court and split the price."],
      find: ["Tip:", "Open matches are the fastest way: Playtomic lets you join games at your level (0 to 7). Club apps like PlayByPoint and CourtReserve list clinics and socials more than partner matches, so join those and the club WhatsApp group."],
      learn: ["Tip:", "Club apps list lessons, clinics and leagues. In the UK, the LTA has coach and competition finders, and Grade 5 and 4 events suit beginners to intermediates."]
    };
    var brender = function () {
      var a = BW[bw], b = BN[bn];
      $("#bk-h").textContent = a[0];
      $("#bk-p").textContent = a[1] + " " + b[0] + " " + b[1];
      $("#bk-next").innerHTML = "Next: " + (bn === "find" ? bl("level-calculator", "check your level") + " · " + bl("americano", "Americano nights") : bn === "learn" ? bl("padel-lessons", "padel lessons") + " · " + bl("padel-beginner-plan", "30-day plan") : bl("padel-cost", "court prices") + " · " + bl("padel-etiquette", "etiquette"));
    };
    $$("[data-bk]", bkb).forEach(function (g) { choose(g, function (v) { if (g.dataset.bk === "where") bw = v; else bn = v; brender(); }); });
    brender();
  }

  /* ---------- padel game invite maker ---------- */
  var pib = $("#pinv");
  if (pib) {
    var pv = { lvl: "Improver (2-3)", need: "1", type: "Friendly, rotate partners" };
    var pmsg = "";
    var prender = function () {
      var day = $("#pi-day").value.trim() || "[day]", tm = $("#pi-time").value || "[time]", club = $("#pi-club").value.trim() || "[club]";
      var len = $("#pi-len").value, cur = $("#pi-cur").value, price = parseFloat($("#pi-price").value);
      var each = isNaN(price) || price <= 0 ? "" : cur + (Math.round(price / 4 * 100) / 100).toFixed(2).replace(/\.00$/, "");
      var n = parseInt(pv.need, 10);
      pmsg = "Padel game: " + n + " player" + (n === 1 ? "" : "s") + " needed\n" +
        "When: " + day + ", " + tm + " (" + len + " min)\n" +
        "Where: " + club + "\n" +
        "Level: " + pv.lvl + "\n" +
        "Game: " + pv.type + "\n" +
        (each ? "Cost: " + each + " each (court split 4 ways)\n" : "") +
        ($("#pi-balls").checked ? "Balls: I'm bringing new ones\n" : "Balls: please bring a can if you have one\n") +
        "Reply here to grab a spot. First come, first served.";
      $("#pi-msg").textContent = pmsg;
      $("#pi-each").textContent = each ? "Each player pays " + each + " for " + len + " minutes." : "Add the court price to split it.";
      $("#pi-wa").href = "https://wa.me/?text=" + encodeURIComponent(pmsg);
    };
    $$("[data-pi]", pib).forEach(function (g) { choose(g, function (v) { pv[g.dataset.pi] = v; prender(); }); });
    $$("input, select", pib).forEach(function (i) { i.addEventListener("input", prender); i.addEventListener("change", prender); });
    $("#pi-copy").addEventListener("click", function () {
      if (navigator.clipboard) navigator.clipboard.writeText(pmsg).then(function () { toast("Invite copied"); }, function () { toast("Select the text to copy"); });
      else toast("Select the text to copy");
    });
    prender();
  }

  /* ---------- history of padel timeline filter ---------- */
  var htb = $("#ht");
  if (htb) {
    var yrs = new Date().getFullYear() - 1969;
    $("#ht-age").textContent = "Padel is " + yrs + " years old this year. Tap a theme to filter.";
    $$("[data-ht]", htb).forEach(function (g) { choose(g, function (v) { $$(".ht-i", htb).forEach(function (li) { li.hidden = !(v === "all" || li.dataset.era === v); }); }); });
  }

  /* ---------- padel lob picker + facing a lob ---------- */
  var lbl = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
  var lpb = $("#lbp");
  if (lpb) {
    var lv = { opp: "net", bal: "set", opp2: "avg" };
    var lrender = function () {
      var h, p, t;
      if (lv.opp === "back") {
        h = "Don't lob: keep it low";
        p = "Both opponents are already back, so a lob only hands them the net. Play a low, slow ball at their feet (a chiquita) and move forward together.";
        t = "Next: " + lbl("shots", "padel shots") + " · " + lbl("padel-tactics", "tactics trainer");
      } else if (lv.bal === "rush") {
        h = "High defensive lob";
        p = "You are in trouble, so go for height and safety, not speed. Aim cross-court and deep, past the service line, and use the time to get back into position.";
        t = "Target: past the service line, before the back glass. Then recover: " + lbl("positioning", "where to stand");
      } else if (lv.opp2 === "short" || (lv.opp === "mid" && lv.bal === "set")) {
        h = "Attacking lob";
        p = "You have time and a net player you can beat over the top. Play a lower, faster lob just over their reach" + (lv.opp === "mid" ? ", over the player at the net" : "") + ", cross-court. Follow it in and take the net as they turn.";
        t = "Risk: too low and it is an easy smash. If unsure, add height.";
      } else if (lv.opp2 === "tall") {
        h = "Extra high, extra deep lob";
        p = "Tall or quick smashers kill medium lobs. Go higher than feels normal and aim deep, so it lands well past the service line and dies near the back glass.";
        t = "Mix in low balls at their feet so they cannot wait for the lob.";
      } else {
        h = "Deep cross-court lob";
        p = (lv.bal === "glass" ? "Let the ball come off the back glass, stay low and lift it. " : "") + "Play a high lob cross-court, landing between the service line and the back glass. When they turn and run back, move up to the net with your partner.";
        t = "Cross-court is the longest line: more room for error. Down the line is your surprise.";
      }
      $("#lbp-h").textContent = h; $("#lbp-p").textContent = p; $("#lbp-t").innerHTML = t;
    };
    $$("[data-lbp]", lpb).forEach(function (g) { choose(g, function (v) { lv[g.dataset.lbp] = v; lrender(); }); });
    lrender();
  }
  var ldb = $("#lbd");
  if (ldb) {
    var dv = { dep: "mid", side: "fh" };
    var LD = {
      "short-fh": ["Smash it, flat or with a víbora", "A short lob on your forehand side is your chance to attack. Hit a flat smash to win the point, or a víbora with side spin into the side glass."],
      "short-bh": ["Víbora or topspin smash", "On the backhand side you cannot swing a forehand flat smash easily. Turn sideways and play a víbora, or a topspin smash if you are confident."],
      "mid-fh": ["Bandeja or aggressive víbora", "A middle lob is not short enough to put away safely. A bandeja keeps the net; a firmer víbora puts pressure on."],
      "mid-bh": ["Bandeja, or a gancho if you have it", "Keep it simple: a controlled bandeja to the back corner so you keep the net. Advanced players use a gancho on this side."],
      "deep-fh": ["Let it go onto the back glass", "A deep lob is hard to attack. Let it pass, play it off the back glass and lob back or hit a low ball, then win the net again."],
      "deep-bh": ["Let it go, then lob back", "Turn and run back, let it come off the back glass and play a defensive lob. Trying to smash a deep lob on your backhand usually loses the net anyway."]
    };
    var drender = function () {
      var a = LD[dv.dep + "-" + dv.side];
      $("#lbd-h").textContent = a[0]; $("#lbd-p").textContent = a[1];
      $("#lbd-t").innerHTML = "Left-handed? Swap the sides. Learn the shots: " + lbl("bandeja-vs-vibora", "bandeja vs víbora vs smash") + " · " + lbl("out-of-court-play", "out-of-court play");
    };
    $$("[data-lbd]", ldb).forEach(function (g) { choose(g, function (v) { dv[g.dataset.lbd] = v; drender(); }); });
    drender();
  }

  /* ---------- lob landing tracker (padel-lob, 10 Dec 2026) ---------- */
  (function () {
    var svg = $("#lbt-svg"), dots = $("#lbt-dots"), seg = $("#lbt-side"), hh = $("#lbt-h"), rows = $("#lbt-rows"), tip = $("#lbt-tip");
    if (!svg || !dots || !seg || !hh || !rows || !tip) return;
    var KEY = "pgb-lob-tracker", st = { side: "L", lobs: [] };
    try { var sv = JSON.parse(localStorage.getItem(KEY) || "null"); if (sv && sv.lobs && sv.lobs.length !== undefined) st = sv; } catch (e) {}
    function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
    function pct(a, n) { return n ? Math.round(a * 100 / n) + "%" : "-"; }
    function render() {
      $$("button", seg).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === st.side ? "true" : "false"); });
      var g = "", n = st.lobs.length, deep = 0, short = 0, out = 0, cut = 0, cross = 0, inn = 0;
      st.lobs.forEach(function (l, i) {
        if (l.k === "out") { out++; return; }
        if (l.k === "cut") { cut++; return; }
        inn++;
        var good = l.d >= 6.95; if (good) deep++; else short++;
        var isCross = l.s === "L" ? l.x > 5 : l.x < 5; if (isCross) cross++;
        var last = i === n - 1;
        g += '<circle cx="' + (20 + l.x * 20).toFixed(1) + '" cy="' + (220 - l.d * 20).toFixed(1) + '" r="' + (last ? 6 : 4.5) + '" fill="' + (good ? "#e8f84a" : "#ff8a7a") + '" stroke="#0e2468" stroke-width="' + (last ? 2 : 1.2) + '"/>';
      });
      dots.innerHTML = g;
      if (!n) {
        hh.textContent = "Log your first lob";
        rows.innerHTML = "";
        tip.textContent = "Tap the court where your lob bounced. Yellow dots are deep enough, red dots are short.";
        return;
      }
      hh.textContent = pct(deep, n) + " of your lobs were deep enough";
      rows.innerHTML = [["Lobs logged", n], ["Past the service line", deep + " (" + pct(deep, n) + ")"], ["Short (smash ball)", short + " (" + pct(short, n) + ")"], ["Out: glass or fence first", out + " (" + pct(out, n) + ")"], ["Cut off before the bounce", cut + " (" + pct(cut, n) + ")"], ["Cross-court (of lobs that landed)", inn ? cross + " of " + inn + " (" + pct(cross, inn) + ")" : "-"]]
        .map(function (r) { return '<tr><th scope="row">' + r[0] + "</th><td>" + r[1] + "</td></tr>"; }).join("");
      var t;
      if (n < 5) t = "Log at least 10 lobs for a fair picture.";
      else if (cut / n >= 0.2) t = "Too many lobs are cut off: they are too low. Open the racket face more and finish higher, above your head.";
      else if (short / n >= 0.3) t = "Too many land short. Bend your knees, push up with your legs and finish high, so the ball travels further, not harder.";
      else if (out / n >= 0.2) t = "Too many fly long. Slow the swing, stay low and aim higher rather than longer, especially outdoors in wind.";
      else if (deep / n < 0.6) t = "Getting there. Our practice target is at least 6 in 10 past the service line: lift the finish higher and use your legs, not your arm.";
      else if (inn && cross / inn < 0.5) t = "Good depth. Now play more of them cross-court: the diagonal is the longest line and gives you more room.";
      else t = "Great lobbing. Next step: disguise it, so the net pair cannot step back early, and follow your lob to the net.";
      tip.textContent = t;
    }
    svg.addEventListener("click", function (ev) {
      var r = svg.getBoundingClientRect(); if (!r.width) return;
      var x = (ev.clientX - r.left) * 240 / r.width, y = (ev.clientY - r.top) * 262 / r.height;
      if (x < 20 || x > 220 || y < 20 || y > 220) return;
      st.lobs.push({ k: "in", x: Math.round((x - 20) / 2) / 10, d: Math.round((220 - y) / 2) / 10, s: st.side });
      save(); render();
    });
    $$("button", seg).forEach(function (b) { b.addEventListener("click", function () { st.side = b.dataset.v; save(); render(); }); });
    var add = function (id, k) { var b = $(id); if (b) b.addEventListener("click", function () { if (k) st.lobs.push({ k: k, s: st.side }); else st.lobs.pop(); save(); render(); }); };
    add("#lbt-long", "out"); add("#lbt-cut", "cut"); add("#lbt-undo", null);
    var rs = $("#lbt-reset"); if (rs) rs.addEventListener("click", function () { st.lobs = []; save(); render(); });
    render();
  })();

  /* ---------- return of serve tracker (padel-return-of-serve, 10 Dec 2026) ---------- */
  (function () {
    var sideSeg = $("#rtt-side"), srvSeg = $("#rtt-serve"), hh = $("#rtt-h"), rows = $("#rtt-rows"), tip = $("#rtt-tip");
    if (!sideSeg || !srvSeg || !hh || !rows || !tip) return;
    var KEY = "pgb-return-tracker", st = { side: "R", sv: "1", r: [] };
    try { var sv = JSON.parse(localStorage.getItem(KEY) || "null"); if (sv && sv.r && sv.r.length !== undefined) st = sv; } catch (e) {}
    function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
    function pct(a, n) { return n ? Math.round(a * 100 / n) + "%" : "-"; }
    function isIn(x) { return x.k === "lob" || x.k === "low"; }
    function part(f) { var a = st.r.filter(f), i = a.filter(isIn).length; return a.length ? i + " of " + a.length + " (" + pct(i, a.length) + ")" : "-"; }
    function render() {
      $$("button", sideSeg).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === st.side ? "true" : "false"); });
      $$("button", srvSeg).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === st.sv ? "true" : "false"); });
      var n = st.r.length;
      if (!n) { hh.textContent = "Log your first return"; rows.innerHTML = ""; tip.textContent = "Pick your side and first or second serve, then tap what happened after each return."; return; }
      var c = { lob: 0, low: 0, net: 0, out: 0, miss: 0 }, streak = 0, best = 0;
      st.r.forEach(function (x) { c[x.k]++; if (isIn(x)) { streak++; if (streak > best) best = streak; } else streak = 0; });
      var inn = c.lob + c.low;
      hh.textContent = inn + " of " + n + " returns in play (" + pct(inn, n) + ")";
      rows.innerHTML = [["First serves", part(function (x) { return x.s === "1"; })], ["Second serves", part(function (x) { return x.s === "2"; })], ["Right side", part(function (x) { return x.d === "R"; })], ["Left side", part(function (x) { return x.d === "L"; })], ["Lobs (of returns in play)", inn ? c.lob + " (" + pct(c.lob, inn) + ")" : "-"], ["Into the net", c.net], ["Out", c.out], ["Missed", c.miss], ["In-play streak", streak + " (best " + best + ")"]]
        .map(function (r) { return '<tr><th scope="row">' + r[0] + "</th><td>" + r[1] + "</td></tr>"; }).join("");
      var s2 = st.r.filter(function (x) { return x.s === "2"; }), s2in = s2.filter(isIn).length, t;
      if (n < 8) t = "Log at least 10 returns for a fair picture.";
      else if (c.miss / n >= 0.25) t = "Many serves get past you. Split step as the server hits, take the racket back before the bounce, and start a little deeper.";
      else if (c.net >= c.out && c.net / n >= 0.15) t = "Most errors go into the net. Bend your knees, open the face a little and aim higher over the net, or lob more.";
      else if (c.out / n >= 0.15) t = "Most errors fly long or wide. Shorten the swing to a block and aim cross-court, the longest line.";
      else if (s2.length >= 4 && s2in / s2.length < 0.8) t = "You miss too many second serves. They are slower: stay calm, step in and play a safe, deep return.";
      else if (inn / n < 0.8) t = "Close. Our practice target is 8 in 10 in play: choose the safe return more often and save winners for easy serves.";
      else if (inn && c.lob / inn < 0.15) t = "Very reliable. Mix in a deep lob over the net player now and then, so they cannot crowd the net.";
      else t = "Great returning. Next step: follow each return to the net with your partner.";
      tip.textContent = t;
    }
    $$("button", sideSeg).forEach(function (b) { b.addEventListener("click", function () { st.side = b.dataset.v; save(); render(); }); });
    $$("button", srvSeg).forEach(function (b) { b.addEventListener("click", function () { st.sv = b.dataset.v; save(); render(); }); });
    $$("[data-rtt]").forEach(function (b) { b.addEventListener("click", function () { st.r.push({ k: b.dataset.rtt, d: st.side, s: st.sv }); if (st.sv === "2") st.sv = "1"; save(); render(); }); });
    var u = $("#rtt-undo"); if (u) u.addEventListener("click", function () { st.r.pop(); save(); render(); });
    var rs = $("#rtt-reset"); if (rs) rs.addEventListener("click", function () { st.r = []; save(); render(); });
    render();
  })();

  /* ---------- overgrip change calculator + worn signs ---------- */
  var ogb = $("#ogc");
  if (ogb) {
    var ov = { sweat: "1", clim: "1", lvl: "1" };
    var orender = function () {
      var n = parseFloat($("#og-n").value), len = parseFloat($("#og-len").value), price = parseFloat($("#og-p").value), cur = $("#og-cur").value;
      if (isNaN(n) || n <= 0) { $("#og-h").textContent = "Add your sessions per week"; $("#og-p2").textContent = ""; $("#og-y").textContent = ""; return; }
      var life = 10 * parseFloat(ov.sweat) * parseFloat(ov.clim) * parseFloat(ov.lvl);
      var sess = Math.max(1, Math.round(life / len));
      var days = Math.min(60, Math.round(sess / n * 7));
      var perYear = Math.ceil(365 / Math.max(days, 1));
      var when = days >= 56 ? "about every 2 months" : days >= 12 ? "about every " + Math.round(days / 7) + " weeks" : days >= 6 ? "about once a week" : "every few days";
      $("#og-h").textContent = sess === 1 ? "Every session" : "Every " + sess + " sessions";
      $("#og-p2").textContent = (sess === 1 ? "Fit a fresh one before each game" : "That is " + when) + " (about " + (Math.round(life * 10) / 10) + " hours of play per overgrip" + (days >= 60 ? ", capped at the two-month maximum" : "") + ").";
      $("#og-y").textContent = "About " + perYear + " overgrips a year" + (!isNaN(price) && price > 0 ? ", roughly " + cur + Math.round(perYear * price) + " a year." : ".");
      $("#og-tip").textContent = ov.sweat === "0.6" || ov.clim === "0.5" ? "Sweaty hands or humid courts: try an absorbent (dry) overgrip and keep a towel or wristband handy." : perYear >= 24 ? "Using 2 or more a month? A 12-pack usually costs less per grip." : "Change it sooner if it feels slippery when dry, whatever the calculator says.";
    };
    $$("[data-og]", ogb).forEach(function (g) { choose(g, function (v) { ov[g.dataset.og] = v; orender(); }); });
    $$("input, select", ogb).forEach(function (i) { i.addEventListener("input", orender); i.addEventListener("change", orender); });
    orender();
  }
  var ogsb = $("#ogs");
  if (ogsb) {
    var osr = function () {
      var c = $$("[data-ogs]:checked", ogsb).length;
      $("#ogs-out").textContent = c === 0 ? "No signs ticked: your overgrip is fine for now." : c === 1 ? "One sign: change it before your next match." : c + " signs: change it today. Your hand is working harder than it needs to.";
    };
    $$("[data-ogs]", ogsb).forEach(function (i) { i.addEventListener("change", osr); });
    osr();
  }


  /* ---------- volley picker + volley fault finder ---------- */
  var vpb = $("#vop");
  if (vpb) {
    var vv = { spd: "med", ht: "chest", opp: "back" };
    var vrender = function () {
      var h, p, t = "";
      if (vv.ht === "high") {
        if (vv.spd === "slow") { h = "Finish it: firm volley or smash"; p = "A slow, high ball is your chance. Step in and play a firm volley " + (vv.opp === "net" ? "at the feet of the nearest opponent or through the middle." : "into the back corner, at the double glass, or a smash if it is above your head."); }
        else { h = "High block, deep"; p = "Fast and high is hard to control. Keep the racket in front of your head, block it firmly and send it deep down the middle. If it is over your head, a bandeja is safer."; t = lbl("bandeja-vs-vibora", "Bandeja vs víbora vs smash"); }
      } else if (vv.ht === "low") {
        h = "Low volley: slow and deep";
        p = "You are below the net, so you cannot attack. Bend your knees, open the face a little and play it slow" + (vv.opp === "back" ? " and deep, past the service line." : vv.opp === "mid" ? " and low at the feet of the player coming in." : ", soft, back down the middle, then get ready for the next ball.");
        t = "Keep the racket head up: bend the legs, not the wrist.";
      } else if (vv.spd === "fast") {
        h = "Block volley";
        p = "Hold the racket firm in front of you and do not swing. Let the ball's speed send it back, deep and through the middle" + (vv.opp === "net" ? ", or softly at their feet if they are both very close." : ".");
        t = "Short backswing, firm wrist, step in.";
      } else if (vv.spd === "slow") {
        h = vv.opp === "back" ? "Slice volley into the corner" : "Attacking volley at the feet";
        p = vv.opp === "back" ? "A slow ball at chest height can hurt them. Cut under it for backspin and send it deep into the corner, so it stays low after the back glass." : "Step in and play it firmly down at the feet of the player " + (vv.opp === "mid" ? "coming in." : "nearest you, or through the middle between them.");
        t = vv.opp === "back" ? "Close to the net with both of them on their glass? A drop volley (dejada) just over the net is the other choice. Not clearly easy? Play a deep push." : "If it is not clearly easy, play a deep push instead.";
      } else {
        h = vv.opp === "mid" ? "Volley at the feet of the player coming in" : vv.opp === "net" ? "Low, soft volley down the middle" : "Deep push volley";
        p = vv.opp === "mid" ? "One opponent is moving forward. A low volley at their feet makes them hit up to you." : vv.opp === "net" ? "All four at the net: keep it low so they must hit up. Down the middle makes them think about who takes it." : "Push it deep, past the service line and through the middle. Keep them back and wait for an easier ball. Or play a setup volley into the corner.";
      }
      $("#vop-h").textContent = h; $("#vop-p").textContent = p; $("#vop-t").innerHTML = t;
    };
    $$("[data-vop]", vpb).forEach(function (g) { choose(g, function (v) { vv[g.dataset.vop] = v; vrender(); }); });
    vrender();
  }
  /* ---------- volley or let it go (26 Dec 2026) ---------- */
  var vlgb = $("#vlg");
  if (vlgb) {
    var vlgm = {};
    try { vlgm = JSON.parse(vlgb.getAttribute("data-m") || "{}"); } catch (err) { vlgm = {}; }
    var vls = { pos: "mid", ht: "mid", dest: "glass" };
    var vlgr = function () {
      var m = vlgm[vls.dest] || {}, r = vls.dest === "full" ? m["*"] : m[vls.pos + "-" + vls.ht];
      if (!r) return;
      $("#vlg-h").textContent = r[0]; $("#vlg-p").textContent = r[1];
      $("#vlg-t").textContent = vls.dest === "full" ? "FIP rules 13.1(g) and 13.1(k)." : vls.pos === "back" ? "Tip: get into your ready position early. It gives you time to decide whether to take the ball or leave it for the glass." : vls.pos === "net" ? "Tip: racket up and in front, so you only need a short punch." : "Tip: decide before the ball crosses the net. Half-decisions cause most mistakes here.";
    };
    $$("[data-vlg]", vlgb).forEach(function (g) { choose(g, function (v) { vls[g.dataset.vlg] = v; vlgr(); }); });
    vlgr();
  }
  var vfs = $("#vof-s");
  if (vfs) {
    var VF = {
      up: ["Racket face too open, or you were late.", "Get the racket ready earlier, meet the ball in front of you and keep the face a little more closed. Use a continental grip, not a flat one.", "Drill: partner feeds 20 balls at chest height; every volley must land past the service line."],
      net: ["Trying to attack a difficult ball.", "On low or fast balls, play a softer block and aim higher over the net. Only attack balls above the net.", "Bend your knees on low balls instead of dropping the racket head."],
      long: ["Swinging too much.", "Shorten the swing to a short punch and stop the racket after contact. Let the step give you power, not the arm.", "Aim for the ball to bounce before the back glass, past the service line."],
      late: ["Racket too low in the ready position.", "Keep the racket up and in front of your body all the time at the net, even when you run in after the serve.", "Split step every time an opponent hits."],
      lob: ["Standing too close to the net.", "Stand about two to three metres from the net and step forward into each volley. Then you have time to go back for the lob.", "See the lob guide for how to answer lobs."],
      weak: ["Arm only, no step or shoulder turn.", "Turn your shoulders and step towards the ball with the opposite foot as you hit. On easy balls you may use a slightly longer swing.", "Power comes from the legs and the step."],
      bh: ["Wrist and grip, usually.", "Keep the continental grip (do not turn to a forehand grip), turn the shoulders more and lead with the step of the right foot (right-hander). Keep the racket head above the wrist.", "Practise 10 backhand blocks against a wall, then with a partner."]
    };
    var vfr = function () { var a = VF[vfs.value]; $("#vof-c").textContent = a[0]; $("#vof-f").textContent = a[1]; $("#vof-d").innerHTML = a[2] + (vfs.value === "lob" ? " " + lbl("padel-lob", "Padel lob guide") : " More problems: " + lbl("fix-my-padel", "fix my padel")); };
    vfs.addEventListener("change", vfr);
    vfr();
  }

  /* ---------- volley practice counter (6 Dec 2026) ---------- */
  var vot = $("#vot");
  if (vot) {
    var VK = "pgb-volley-counter";
    var vs = store.get(VK, null);
    if (!vs || !vs.log) vs = { log: [], best: 0 };
    var vside = "fh";
    var vsave = function () { store.set(VK, vs); };
    var pct = function (a, b) { return b ? Math.round(a / b * 100) + "%" : "-"; };
    var vdraw = function () {
      var c = { fh: { n: 0, d: 0, i: 0 }, bh: { n: 0, d: 0, i: 0 } }, st = 0;
      vs.log.forEach(function (r) {
        var o = c[r.s]; o.n++;
        if (r.r === "deep") o.d++;
        if (r.r === "deep" || r.r === "short") { o.i++; st++; } else st = 0;
        if (st > vs.best) vs.best = st;
      });
      ["fh", "bh"].forEach(function (k) {
        $("#vot-" + k + "-n").textContent = c[k].n;
        $("#vot-" + k + "-d").textContent = pct(c[k].d, c[k].n);
        $("#vot-" + k + "-i").textContent = pct(c[k].i, c[k].n);
      });
      $("#vot-st").textContent = st; $("#vot-best").textContent = vs.best;
      var n = c.fh.n + c.bh.n, d = c.fh.d + c.bh.d, ins = c.fh.i + c.bh.i;
      var errs = vs.log.filter(function (r) { return r.r === "net"; }).length, outs = vs.log.filter(function (r) { return r.r === "out"; }).length;
      var v, tip = "";
      if (n < 10) { v = n ? "Keep going: " + (10 - n) + " more for a first verdict." : "Tap a button after each volley."; tip = "Start with 20 forehands, then 20 backhands."; }
      else if (ins / n < 0.6) { v = "Control first: too many volleys are missed."; tip = errs >= outs ? "Most misses go into the net: aim higher over the net and only attack balls above it." : "Most misses go long: shorten the swing to a punch and stop the racket after contact."; }
      else if (d / n < 0.4) { v = "Safe, but short: push them deeper."; tip = "Meet the ball further in front and step in, so the volley lands past the service line."; }
      else if (d / n < 0.6) { v = "Good: most volleys are in, many deep."; tip = "Next goal: 6 of every 10 past the service line."; }
      else { v = "Match-ready volleys: deep and in court."; tip = "Now add targets: the middle, and the feet of a player coming in."; }
      if (n >= 10 && c.fh.n >= 5 && c.bh.n >= 5) {
        var fd = c.fh.d / c.fh.n, bd = c.bh.d / c.bh.n;
        if (Math.abs(fd - bd) >= 0.2) tip += " Your " + (fd < bd ? "forehand" : "backhand") + " is the weaker side: spend more time on it.";
      }
      $("#vot-v").textContent = v; $("#vot-tip").textContent = tip;
    };
    choose($("#vot-side"), function (v) { vside = v; });
    $$("[data-vot]", vot).forEach(function (b) {
      b.addEventListener("click", function () { vs.log.push({ s: vside, r: b.dataset.vot }); if (vs.log.length > 500) vs.log.shift(); vdraw(); vsave(); });
    });
    $("#vot-undo").addEventListener("click", function () { vs.log.pop(); vdraw(); vsave(); });
    $("#vot-reset").addEventListener("click", function () { vs.log = []; vdraw(); vsave(); });
    vdraw();
  }

  /* ---------- serve picker (7 Dec 2026) ---------- */
  var spb = $("#svp");
  if (spb) {
    var spv = { n: "1", box: "r", hand: "rh", weak: "x", lvl: "i", pt: "n" };
    var sprender = function () {
      // backhand side of the receiver: right-hander receiving in the right box (from our view the box we serve into from the right) has the backhand towards the centre
      var bhT = (spv.box === "r") === (spv.hand === "rh");
      var safe = spv.n === "2" || spv.pt === "big";
      var tgt, why;
      if (spv.weak === "bh") { tgt = bhT ? "Down the T (centre line)" : "Wide, into the side glass"; why = "That is where this receiver's backhand is."; }
      else if (spv.weak === "glass") { tgt = "Wide, into the side glass"; why = "Make them play the ball coming off the glass."; }
      else if (spv.weak === "att") { tgt = "At the body (hip)"; why = "A serve into the body gives them no room to swing, so it is hard to attack."; }
      else { tgt = safe ? "Wide, into the side glass" : "Wide into the glass, then mix in the T"; why = "The side glass works at every level, and changing targets stops the receiver settling."; }
      if (safe && spv.weak === "bh" && bhT && spv.lvl === "b") { tgt = "Deep, towards the T"; why = "Aim at the backhand, but leave a margin from the centre line."; }
      var type, pace;
      if (spv.lvl === "b") { type = "Flat serve"; pace = safe ? "About half pace, deep in the box." : "About half to two thirds pace, deep."; }
      else if (spv.lvl === "i") { type = safe ? "Your steadiest slice" : "Slice (backspin), so it stays low off the glass"; pace = safe ? "About half to two thirds pace. Depth first." : "About two thirds pace."; }
      else { type = safe ? "Your most reliable slice" : (spv.weak === "glass" ? "Side-spin into the glass" : "Slice or side-spin"); pace = safe ? "About two thirds pace, no risk on the lines." : "Two thirds pace, change speed now and then."; }
      var nxt = "Then follow the serve to your volley spot, about 2 to 2.5 m from the net.";
      if (/T/.test(tgt)) nxt += " A serve down the middle often comes back as a lob: be ready to turn and play a bandeja.";
      else if (/body/.test(tgt)) nxt += " Expect a weak, high block: step in and volley deep.";
      else nxt += " Watch for a return down the line along the glass; your partner covers the middle.";
      var p = safe ? "On " + (spv.n === "2" ? "a second serve" : "a big point") + ", a double fault gives the point away. Aim well inside the lines." : "First serve: you can take a little more risk, but aim to land 8 in 10.";
      $("#svp-t").textContent = "Target: " + tgt + ". " + why;
      $("#svp-k").textContent = "Serve: " + type + ". " + pace;
      $("#svp-p").textContent = p;
      $("#svp-f").textContent = nxt;
    };
    $$("[data-svp]", spb).forEach(function (g) { choose(g, function (v) { spv[g.dataset.svp] = v; sprender(); }); });
    sprender();
  }

  /* ---------- double fault calculator: big vs safe first serve (19 Dec 2026) ---------- */
  var sdf = $("#sdf");
  if (sdf) {
    var sdfv = function (id) { var el = $("#" + id); return el ? +el.value : 0; };
    var sdfplan = function (p1, w1, p2, w2) {
      p1 /= 100; w1 /= 100; p2 /= 100; w2 /= 100;
      return { won: (p1 * w1 + (1 - p1) * p2 * w2) * 100, df: (1 - p1) * (1 - p2) * 100, sec: (1 - p1) * 100 };
    };
    var sdfr = function () {
      $$("input[type=range]", sdf).forEach(function (r) { var o = $("#" + r.id + "-v"); if (o) o.textContent = r.value + (r.dataset.u || ""); });
      var s2 = sdfv("sdf-s2"), sw = sdfv("sdf-sw"), n = sdfv("sdf-n");
      var a = sdfplan(sdfv("sdf-a1"), sdfv("sdf-aw"), s2, sw), b = sdfplan(sdfv("sdf-b1"), sdfv("sdf-bw"), s2, sw);
      var line = function (x) { return x.won.toFixed(1) + " serve points won per 100. " + x.df.toFixed(1) + " double faults per 100 (about " + (x.df * n / 100).toFixed(1) + " a match). " + Math.round(x.sec) + "% of points on a second serve."; };
      $("#sdf-ra").textContent = line(a);
      $("#sdf-rb").textContent = line(b);
      var d = b.won - a.won, pm = Math.abs(d) * n / 100;
      var h = $("#sdf-h"), v = $("#sdf-v"), t = $("#sdf-t");
      if (Math.abs(d) < 0.5) { h.textContent = "About the same"; v.textContent = "The two plans win almost the same number of serve points (" + Math.abs(d).toFixed(1) + " per 100). Pick the safer one: fewer double faults and less pressure on big points."; }
      else if (d > 0) { h.textContent = "Plan B: the bigger first serve"; v.textContent = "It wins " + d.toFixed(1) + " more serve points per 100, about " + pm.toFixed(1) + " a match, even with " + (b.df - a.df).toFixed(1) + " more double faults per 100. Only true if it really wins that many more points when it lands in."; }
      else { h.textContent = "Plan A: the safe first serve"; v.textContent = "It wins " + (-d).toFixed(1) + " more serve points per 100, about " + pm.toFixed(1) + " a match. The extra points of the big serve do not pay for the extra second serves."; }
      t.textContent = s2 < 85 ? "Tip: your second serve lands under 85% of the time. Make it slower and deeper before you change your first serve." : "Tip: on big points (40-40, set point), the safer plan usually makes more sense even if the numbers are close.";
    };
    $$("input[type=range]", sdf).forEach(function (r) { r.addEventListener("input", sdfr); });
    sdfr();
  }

  /* ---------- who serves now finder (13 Dec 2026; FIP 5.1, 6.5, 6.8, 8.2, rule 1 options 2-3) ---------- */
  var ssb = $("#sso");
  if (ssb) {
    var ssv = { f: "a", d: "adv" };
    var ssname = function (id, def) { var v = ($(id).value || "").trim(); return v || def; };
    var ssrender = function () {
      var a1 = ssname("#sso-a1", "Our first server"), a2 = ssname("#sso-a2", "Our second server");
      var b1 = ssname("#sso-b1", "Their first server"), b2 = ssname("#sso-b2", "Their second server");
      var ga = +$("#sso-ga").value, gb = +$("#sso-gb").value, pts = +$("#sso-p").value;
      var r = $("#sso-r"), w = $("#sso-w"), x = $("#sso-x"), en = $("#sso-e"), nt = $("#sso-n"), out = $("#sso-out");
      var hi = Math.max(ga, gb), lo = Math.min(ga, gb);
      var over = (hi === 6 && lo <= 4) || (hi === 7 && (lo === 5 || lo === 6));
      var bad = hi === 7 && lo < 5;
      x.textContent = ""; en.textContent = ""; nt.textContent = "";
      if (bad) { out.className = "result fault"; r.textContent = "Check the score"; w.textContent = "A set ends at 6 games with a 2-game lead, or 7-5, or 7-6 after a tie-break. " + ga + "-" + gb + " is not possible."; return; }
      if (over) { out.className = "result let"; r.textContent = "The set is over (" + ga + "-" + gb + ")"; w.textContent = "Before the next set, each pair may choose again which partner serves first (rule 6.8), and the receivers may swap sides (rule 8.3)."; nt.textContent = "After a tie-break, the pair that did not serve first in the tie-break starts the next set."; return; }
      if (ga === 6 && gb === 6) { out.className = "result let"; r.textContent = "6-6: tie-break"; w.textContent = "The next player in your order serves one point from the right, then each player serves two points in turn. Change ends every 6 points."; nt.textContent = "Track it point by point with the tie-break tracker (link below the table)."; return; }
      var order = ssv.f === "a" ? [[a1, "a"], [b1, "b"], [a2, "a"], [b2, "b"]] : [[b1, "b"], [a1, "a"], [b2, "b"], [a2, "a"]];
      var g = ga + gb + 1, sv = order[(g - 1) % 4];
      var deuce = pts === 6, decider = deuce && ssv.d !== "adv";
      var side = pts % 2 === 0 ? "right" : "left";
      out.className = "result good";
      r.textContent = sv[0] + (sv[0] === "You" ? " serve" : " serves") + " game " + g;
      if (decider) {
        w.textContent = (ssv.d === "gold" ? "Golden point: " : "Star Point (if this is the deciding 40-40): ") + "the receiving pair chooses whether to receive on the right or the left, and " + sv[0] + " serves to that player. The receivers cannot change positions for this point.";
      } else {
        w.textContent = "Serve from the " + side + " half, diagonally into the box opposite. " + (pts === 0 ? "This is the first point of the game." : "Points played so far in this game: " + pts + ".");
        x.textContent = side === "right" ? "Receiver: the player in " + (sv[1] === "a" ? "their" : "your") + " pair who received the first point of this game (the same player every game this set)." : "Receiver: the partner of the player who took the first point of this game.";
      }
      var nxt = order[g % 4][0];
      en.textContent = (g % 2 === 1 ? "Change ends after this game" + (g === 1 ? " (no rest after game 1)." : " (up to 90 seconds).") : "No change of ends after this game.") + " Next game: " + nxt + (nxt === "You" ? " serve." : " serves.");
      if (ssv.d === "star" && deuce) nt.textContent = "Star Point: the first two deuces are played with advantage; only the third 40-40 is a deciding point.";
    };
    choose($("#sso-f"), function (v) { ssv.f = v; ssrender(); });
    choose($("#sso-d"), function (v) { ssv.d = v; ssrender(); });
    ["#sso-a1", "#sso-a2", "#sso-b1", "#sso-b2"].forEach(function (id) { $(id).addEventListener("input", ssrender); });
    ["#sso-ga", "#sso-gb", "#sso-p"].forEach(function (id) { $(id).addEventListener("change", ssrender); });
    ssrender();
  }

  /* ---------- return of serve picker ---------- */
  var rpb = $("#rtp");
  if (rpb) {
    var rv = { tgt: "glass", spin: "flat", srv: "net" };
    var rrender = function () {
      var stand = { flat: "between the back glass and the service line (about 1 m from the glass against a strong server, up to just behind the service line against a soft one), near the side glass", side: "a little further from the side glass, so the ball can come in to you", slice: "a little closer to the glass, knees bent early, ready for a low ball", fast: "a little deeper than usual, racket back early" }[rv.spin];
      var h, p;
      if (rv.tgt === "glass") { h = "Let it off the glass, then block it back"; p = "A good serve into the side glass is hard to attack. Let it come off the glass, then play a simple, controlled return deep to the server" + (rv.srv === "net" ? ", or low at their feet as they come in." : "."); }
      else if (rv.tgt === "t") { h = "Lob, to buy time"; p = "A serve down the middle gives you little angle. A high lob over the net player is the safest return" + (rv.srv === "net" ? ". Better players can also play a soft ball at the server's feet." : ". The server stayed back, so you can also play low and deep and come in."); }
      else if (rv.tgt === "body") { h = "Step aside and block"; p = "Move your feet out of the way first, then play a short, firm block deep down the middle. Do not try a big swing at a ball into your body."; }
      else { h = "Attack it and take the net"; p = rv.srv === "net" ? "An easy serve is your chance. Step in and play low at the feet of the server coming in (a chiquita), or lob over the net player, then move up to the net with your partner." : "An easy serve and nobody at the net: play deep and come in, so your pair takes the net first."; }
      if (rv.spin === "slice") p += " With slice, keep it slow and deep, or lob: do not hit a low ball hard.";
      if (rv.spin === "fast") p += " Speed does not change direction, only time: prepare early.";
      $("#rtp-h").textContent = h; $("#rtp-p").textContent = p;
      $("#rtp-t").innerHTML = "Stand " + stand + ". Remember: the serve must bounce first. Rules: " + lbl("serve-rules", "serve rules checker");
    };
    $$("[data-rtp]", rpb).forEach(function (g) { choose(g, function (v) { rv[g.dataset.rtp] = v; rrender(); }); });
    rrender();
  }

  /* ---------- after the return: net or stay back (26 Dec 2026) ---------- */
  var atb = $("#atn");
  if (atb) {
    var AF = {}; try { AF = JSON.parse(atb.getAttribute("data-af")); } catch (err) { AF = {}; }
    var av = { ret: "lob", q: "good", pt: "back" };
    var arender = function () {
      var r = AF[av.ret + "|" + av.q]; if (!r) return;
      var pill = { go: "Go to the net", wait: "Read, then decide", stay: "Stay back" }[r[0]];
      $("#atn-pill").textContent = pill; $("#atn-h").textContent = r[1]; $("#atn-p").textContent = r[2];
      var t;
      if (r[0] === "go") t = av.pt === "up" ? "Your partner is already up: join them side by side." : "Your partner moves up with you, side by side.";
      else if (r[0] === "stay") t = av.pt === "up" ? "Your partner is up on their own: they should drop back in line with you." : "You are both back, in line: good. Wait for a deep lob or a low ball to move in.";
      else t = av.pt === "up" ? "Your partner is already up: if you stop, they hold their spot and cover the middle." : "Your partner moves with you, step for step.";
      $("#atn-t").innerHTML = t + " Where to stop: " + lbl("positioning", "where to stand in padel");
    };
    $$("[data-atn]", atb).forEach(function (g) { choose(g, function (v) { av[g.dataset.atn] = v; arender(); }); });
    arender();
  }

  /* ---------- shots: padel shots by level (27 Dec 2026) ---------- */
  var slb = $("#slv");
  if (slb && $("#slv-out")) {
    var SG = {}, SS = [];
    try { SG = JSON.parse(slb.getAttribute("data-g")); SS = JSON.parse(slb.getAttribute("data-s")); } catch (err) { SG = {}; SS = []; }
    var SKEY = "pgb-shot-levels";
    var sOn = store.get(SKEY, {}); if (!sOn || typeof sOn !== "object") sOn = {};
    var sl = function (f, t) { var a = f.split("#"); return '<a href="' + (location.protocol === "file:" ? a[0] : "/" + a[0].replace(/\.html$/, "")) + (a[1] ? "#" + a[1] : "") + '" style="color:#e8f84a">' + t + "</a>"; };
    var boxes = $$("[data-slv]", slb);
    var srender = function () {
      var have = {}, tot = {}, miss = {};
      SS.forEach(function (st) { have[st[0]] = 0; tot[st[0]] = 0; miss[st[0]] = []; });
      Object.keys(SG).forEach(function (k) { var st = SG[k][0]; tot[st]++; if (sOn[k]) have[st]++; else miss[st].push(k); });
      var done = 0;
      for (var i = 0; i < SS.length; i++) { var n = SS[i][0]; if (have[n] >= tot[n] - 1) done = n; else break; }
      var any = Object.keys(sOn).some(function (k) { return sOn[k]; });
      var pill = $("#slv-pill"), h = $("#slv-h"), p = $("#slv-p"), nx = $("#slv-next");
      if (!any) { pill.textContent = "Your shots"; h.textContent = "Tick the shots you can play"; p.textContent = "Start with the first group: the four shots every new player needs."; nx.innerHTML = ""; return; }
      if (done === 0) { pill.textContent = "Stage 1 in progress"; h.textContent = "Starting out"; p.textContent = "You are building the first shots. Level guides put this at about level 1 on 1 to 7 club scales."; }
      else { var st = SS[done - 1]; pill.textContent = "Stage " + done + " of " + SS.length; h.textContent = st[1]; p.textContent = done === SS.length ? "Your shots match an advanced club player (" + st[2] + " on 1 to 7 club scales). Next: consistency over a whole match, and fewer gaps." : "Your shots match the " + st[1].toLowerCase() + " stage, " + st[2] + " on 1 to 7 club scales. The next stage is " + SS[done][1].toLowerCase() + "."; }
      var next = [], gaps = [];
      SS.forEach(function (stg) { var n = stg[0]; if (n <= done) gaps = gaps.concat(miss[n]); else if (n === done + 1) next = miss[n].slice(); });
      var list = gaps.concat(next).slice(0, 3);
      if (!list.length) { nx.innerHTML = ""; return; }
      nx.innerHTML = '<p style="margin:10px 0 6px"><b>' + (gaps.length ? "Fix first, then learn next:" : "Learn next:") + "</b></p><ul style=\"margin:0;padding-left:18px\">" + list.map(function (k) { var g = SG[k]; return "<li>" + g[1] + " (" + sl(g[2], g[3]) + ")" + (gaps.indexOf(k) > -1 ? " <i>gap below your stage</i>" : "") + "</li>"; }).join("") + "</ul>";
    };
    boxes.forEach(function (b) {
      var k = b.getAttribute("data-slv"); b.checked = !!sOn[k];
      b.addEventListener("change", function () { sOn[k] = b.checked; store.set(SKEY, sOn); srender(); });
    });
    var sr = $("#slv-reset"); if (sr) sr.addEventListener("click", function () { sOn = {}; store.set(SKEY, sOn); boxes.forEach(function (b) { b.checked = false; }); srender(); });
    srender();
  }

  /* ---------- shots: are trick shots legal? (2 Jan 2027) ---------- */
  var trk = $("#trk");
  if (trk && $("#trk-out") && $("#trk-o")) {
    var TK = {};
    try { TK = JSON.parse(trk.getAttribute("data-t")); } catch (err) { TK = {}; }
    var tcol = { ok: "#1f8a4c", warn: "#b7791f", no: "#c0392b" };
    var trender = function (k) {
      var t = TK[k]; if (!t) return;
      var pill = $("#trk-pill");
      pill.textContent = t[2]; pill.style.background = tcol[t[1]] || ""; pill.style.color = "#fff";
      $("#trk-h").textContent = t[0];
      $("#trk-p").textContent = t[4];
      $("#trk-tip").innerHTML = "<b>Tip:</b> " + t[5].replace(/&/g, "&amp;").replace(/</g, "&lt;");
      $("#trk-r").textContent = "FIP Rules of Padel (2026): " + t[3];
    };
    choose($("#trk-o"), trender);
    var first = $("#trk-o button"); if (first) trender(first.dataset.v);
  }

  /* ---------- positioning: can we go to the net now? (27 Dec 2026) ---------- */
  var gtb = $("#gtn");
  if (gtb && $("#gtn-out")) {
    var GT = {}; try { GT = JSON.parse(gtb.getAttribute("data-g")); } catch (err) { GT = {}; }
    var gv = { opp: "net", shot: "lob", pt: "back" };
    var gl = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var grender = function () {
      var r = GT[gv.opp + "|" + gv.shot]; if (!r) return;
      $("#gtn-pill").textContent = { go: "Go to the net", wait: "Read, then decide", stay: "Stay back" }[r[0]];
      $("#gtn-h").textContent = r[1]; $("#gtn-p").textContent = r[2];
      var t;
      if (r[0] === "go") t = gv.pt === "up" ? "Your partner is already moving: go with them, side by side, about 3 m apart." : "Tell your partner \"up\" and move together, side by side, about 3 m apart.";
      else if (r[0] === "stay") t = gv.pt === "up" ? "Your partner has started forward: call \"stay\" so they drop back in line with you." : "You are both back and in line: good. Wait for a deep lob to move in.";
      else t = gv.pt === "up" ? "Your partner is already moving: if you stop, they stop too, level with you." : "Move with your partner, step for step, and split step together.";
      var more = gv.shot === "lob" || gv.shot === "short" ? gl("padel-lob", "how to hit a deep lob") : gv.shot === "feet" ? gl("padel-chiquita", "the chiquita") : gl("padel-defence", "padel defence");
      $("#gtn-t").innerHTML = t + " More: " + more;
    };
    $$("[data-gtn]", gtb).forEach(function (g) { choose(g, function (v) { gv[g.dataset.gtn] = v; grender(); }); });
    grender();
  }

  /* ---------- side glass and double walls: two-wall path viewer (26 Dec 2026) ---------- */
  var swb = $("#swv");
  if (swb && $("#swv-svg")) {
    var SW = {}; try { SW = JSON.parse(swb.getAttribute("data-sw")); } catch (err) { SW = {}; }
    var sw = { k: "open", side: "left", hand: "right" };
    var swrender = function () {
      var d = SW[sw.k]; if (!d) return;
      var fx = function (x) { return sw.side === "right" ? 400 - x : x; };
      var P = d.pts.map(function (q) { return [fx(q[0]), q[1]]; });
      $("#swv-in").setAttribute("d", "M" + P[0][0] + " " + P[0][1] + "L" + P[1][0] + " " + P[1][1]);
      $("#swv-out").setAttribute("d", "M" + P.slice(1).map(function (q) { return q[0] + " " + q[1]; }).join("L"));
      $("#swv-b").setAttribute("cx", P[1][0]); $("#swv-b").setAttribute("cy", P[1][1]);
      $("#swv-hits").innerHTML = d.hits.map(function (i) { return '<circle cx="' + P[i][0] + '" cy="' + P[i][1] + '" r="6" fill="none" stroke="#e8f84a" stroke-width="2"/>'; }).join("");
      $("#swv-c").setAttribute("cx", fx(d.c[0])); $("#swv-c").setAttribute("cy", d.c[1]);
      $("#swv-w").setAttribute("cx", fx(d.w[0])); $("#swv-w").setAttribute("cy", d.w[1]);
      var wallBh = (sw.side === "left") === (sw.hand === "right");
      var bh = d.wing === "side" ? wallBh : !wallBh;
      var wing = bh ? "Backhand" : "Forehand";
      $("#swv-pill").textContent = sw.k === "corner" ? "Either wing, most often the " + wing.toLowerCase() : wing;
      $("#swv-h").textContent = d.h;
      $("#swv-p").textContent = d.p;
      $("#swv-s").textContent = "Shot: " + d.shot;
      $("#swv-t").innerHTML = "Spanish name: " + d.es + ". " + (sw.k === "open" ? "It ends near the middle: call it early so your partner knows. " : "") + "Rules for every wall: " + lbl("wall-rules", "padel wall rules");
    };
    $$("[data-swv]", swb).forEach(function (g) { choose(g, function (v) { sw[g.dataset.swv] = v; swrender(); }); });
    swrender();
  }

  /* ---------- answering a chiquita at the net (26 Dec 2026) ---------- */
  var cqab = $("#cqa");
  if (cqab) {
    var CQ = {}; try { CQ = JSON.parse(cqab.getAttribute("data-cq")); } catch (err) { CQ = {}; }
    var cv = { h: "low", o: "both" };
    var cqrender = function () {
      var r = CQ[cv.h + "|" + cv.o]; if (!r) return;
      $("#cqa-pill").textContent = { attack: "Attack", steady: "Keep the pressure", soft: "Play it soft", save: "Just get it back" }[r[0]];
      $("#cqa-h").textContent = r[1]; $("#cqa-p").textContent = r[2];
      var t = (cv.h === "feet" || cv.h === "low") ? "Bend with your knees, racket head up, a short block. Next time, step in earlier to meet it higher. " : "Stay balanced and keep it controlled: placement beats power. ";
      $("#cqa-t").innerHTML = t + "More on low volleys: " + lbl("padel-volley", "how to volley in padel");
    };
    $$("[data-cqa]", cqab).forEach(function (g) { choose(g, function (v) { cv[g.dataset.cqa] = v; cqrender(); }); });
    cqrender();
  }

  /* ---------- padel forehand drill session builder (26 Dec 2026) ---------- */
  var fhdb = $("#fhd");
  if (fhdb) {
    var FD = []; try { FD = JSON.parse(fhdb.getAttribute("data-fd")); } catch (err) { FD = []; }
    var fdv = { who: "1", foc: "cons", min: "20" };
    var FOCN = { cons: "keep it in play", glass: "play off the glass", choice: "bounce or glass", height: "contact at hip height" };
    var fdPlan = function () {
      var who = +fdv.who, left = +fdv.min, plan = [];
      var ok = FD.filter(function (d) { return d[2] <= who; });
      var warm = ok.filter(function (d) { return d[0] === "shadow"; })[0];
      if (warm) { plan.push([warm, 2]); left -= 2; }
      var main = ok.filter(function (d) { return d[0] !== "shadow"; });
      main.sort(function (a, b) {
        var fa = a[3].indexOf(fdv.foc) > -1 ? 0 : 1, fb = b[3].indexOf(fdv.foc) > -1 ? 0 : 1;
        if (fa !== fb) return fa - fb;
        return b[2] - a[2];
      });
      for (var i = 0; i < main.length && left >= 3; i++) {
        var m = Math.min(main[i][4], left);
        plan.push([main[i], m]); left -= m;
      }
      if (left > 0 && plan.length) plan[plan.length > 1 ? 1 : 0][1] += left;
      return plan;
    };
    var fdRender = function () {
      var plan = fdPlan();
      $("#fhd-h").textContent = fdv.min + " minutes: " + FOCN[fdv.foc];
      var ol = $("#fhd-list"); ol.innerHTML = "";
      plan.forEach(function (x) {
        var li = document.createElement("li");
        var b = document.createElement("strong"); b.textContent = x[0][1] + " (" + x[1] + " min)";
        li.appendChild(b); li.appendChild(document.createTextNode(": " + x[0][5] + " Target: " + x[0][6] + "."));
        ol.appendChild(li);
      });
      var hit = plan.some(function (x) { return x[0][0] !== "shadow" && x[0][3].indexOf(fdv.foc) > -1; });
      $("#fhd-t").textContent = hit ? "Do the drills in this order. Speed up only when you reach a target twice in a row." : "No drill for this focus with this many players: these are the closest. Bring a partner for more choice.";
    };
    $$("[data-fhd]", fhdb).forEach(function (g) { choose(g, function (v) { fdv[g.dataset.fhd] = v; fdRender(); }); });
    var fdc = $("#fhd-copy");
    if (fdc) fdc.addEventListener("click", function () {
      var txt = "Padel forehand session, " + $("#fhd-h").textContent + "\n" + $$("#fhd-list li").map(function (li, i) { return (i + 1) + ". " + li.textContent; }).join("\n");
      try { navigator.clipboard.writeText(txt).then(function () { fdc.textContent = "Copied"; setTimeout(function () { fdc.textContent = "Copy session"; }, 1500); }); } catch (err) { fdc.textContent = "Copy not available"; }
    });
    fdRender();
  }

  /* ---------- padel defence mistakes checker (26 Dec 2026) ---------- */
  var dffb = $("#dff");
  if (dffb) {
    var DF = {}; try { DF = JSON.parse(dffb.getAttribute("data-df")); } catch (err) { DF = {}; }
    var dfrender = function (k) {
      var r = DF[k]; if (!r) return;
      $("#dff-h").textContent = r[0];
      $("#dff-c").textContent = "Usual cause: " + r[1];
      $("#dff-f").textContent = "Fix: " + r[2];
      $("#dff-d").textContent = "Drill: " + r[3];
    };
    $$("[data-dff]", dffb).forEach(function (g) { choose(g, dfrender); });
    dfrender("short");
  }

  /* ---------- intermediate mistakes check on /fix-my-padel (28 Dec 2026) ---------- */
  var imcb = $("#imc");
  if (imcb) {
    var IM = {}; try { IM = JSON.parse(imcb.getAttribute("data-imc")); } catch (err) { IM = {}; }
    var imKeys = Object.keys(IM);
    var imVal = {};
    var imRender = function () {
      var ol = $("#imc-l"); if (!ol) return;
      var list = imKeys.map(function (k, i) { return { k: k, v: imVal[k] || 0, i: i }; });
      var clean = list.filter(function (x) { return x.v === 0; }).length;
      var top = list.filter(function (x) { return x.v > 0; }).sort(function (a, b) { return b.v - a.v || a.i - b.i; }).slice(0, 3);
      ol.innerHTML = "";
      if (!top.length) {
        $("#imc-h").textContent = "No big leaks: nice work";
        $("#imc-s").textContent = "You marked all 7 habits as rare. Check it in a real match with the tracker, or film a set and watch where you stand after each lob.";
        return;
      }
      var often = list.filter(function (x) { return x.v === 2; }).length;
      $("#imc-h").textContent = often ? "Start with this one: " + IM[top[0].k][0] : "Small leaks: start with the first one below";
      $("#imc-s").textContent = clean + " of 7 habits clean, " + often + " marked often. Your top " + top.length + (top.length === 1 ? " fix:" : " fixes, most costly first:");
      top.forEach(function (x) {
        var r = IM[x.k];
        var li = document.createElement("li");
        var b = document.createElement("strong"); b.textContent = r[0] + (x.v === 2 ? " (often)" : " (sometimes)");
        var p1 = document.createElement("span"); p1.textContent = " Fix: " + r[2] + " Drill: " + r[3] + " ";
        var a = document.createElement("a"); a.href = r[4]; a.textContent = r[5]; a.style.color = "inherit";
        li.appendChild(b); li.appendChild(p1); li.appendChild(a);
        ol.appendChild(li);
      });
    };
    $$("[data-imc]", imcb).forEach(function (g) {
      var k = g.getAttribute("data-imc");
      var on = $("[aria-pressed=true]", g); imVal[k] = on ? parseInt(on.dataset.v, 10) : 0;
      choose(g, function (v) { imVal[k] = parseInt(v, 10); imRender(); });
    });
    imRender();
  }

  /* ---------- back glass rebound picker ---------- */
  var bgb = $("#bgp");
  if (bgb) {
    var bv = { spd: "med", ht: "mid", wall: "back", opp: "net" };
    var brender = function () {
      var where = { fast: "Stand well away from the glass: a fast, flat ball comes out a long way.", med: "Stand about a big step and a half from the glass and adjust with small steps.", slow: "Move in closer: a slow lob drops near the wall." }[bv.spd];
      if (bv.wall === "sb") where += " Side then back glass: it will come out towards the middle, so check who takes it with your partner.";
      if (bv.wall === "bs") where += " Back then side glass: it runs along the side wall towards the net. Follow it.";
      var h, p;
      if (bv.ht === "high" && bv.wall === "back") { h = bv.opp === "net" ? "Bajada: attack it low" : "Bajada, deep"; p = "The ball comes off high, so you can attack. Take it on the way down at about shoulder height with a compact swing and drive it " + (bv.opp === "net" ? "low, at the feet of the net player or through the middle. Then move up." : "deep through the middle, then take the net."); }
      else if (bv.ht === "low" || bv.wall !== "back") { h = "Safe lift: high lob"; p = (bv.ht === "low" ? "A low rebound is a defensive ball. Get down early and lift it " : "Double-wall balls are awkward, so keep it simple: lift it ") + (bv.opp === "net" ? "into a high, deep lob over the net pair, cross-court." : "high and deep, back into a neutral rally."); }
      else { h = bv.opp === "net" ? "Lob or low ball at the feet" : "Deep, steady drive"; p = bv.opp === "net" ? "At waist height you have a choice. The lob is the safer shot and moves them back. If they are very close to the net, a low, slow ball at their feet can work." : "They are back too, so a lob only gives them the net. Play a steady ball deep through the middle and look to come in."; }
      $("#bgp-h").textContent = h; $("#bgp-p").textContent = p; $("#bgp-t").textContent = where;
    };
    $$("[data-bgp]", bgb).forEach(function (g) { choose(g, function (v) { bv[g.dataset.bgp] = v; brender(); }); });
    brender();
  }

  /* ---------- smash or not: lob picker ---------- */
  var smb = $("#smp");
  if (smb) {
    var sv = { dep: "mid", ht: "high", bal: "fwd", out: "n" };
    var srender = function () {
      var h, p, t;
      if (sv.ht === "head" || sv.bal === "back") {
        if (sv.dep === "deep") { h = "Let it come off the glass"; p = "A deep lob you can only reach while moving back is not an overhead. Turn, run back, let it bounce and come off the back glass, then lob or play a low ball."; t = lbl("padel-back-glass", "How to play off the back glass"); }
        else { h = sv.bal === "back" ? "Bandeja" : "Víbora or bandeja"; p = sv.bal === "back" ? "Moving backwards, a smash is a gamble. Play a controlled bandeja deep into the corner and keep the net." : "At head height you cannot hit down hard. A bandeja is the safe choice; a víbora adds side spin and pace if you are comfortable."; t = lbl("bandeja-vs-vibora", "Bandeja vs víbora vs smash"); }
      } else if (sv.dep === "short") {
        if (sv.out === "y") { h = "Smash: flat at the feet or an angle"; p = "A short, high lob is the one to finish. On a court where they can run outside, an x3 or x4 can be chased, so a flat smash at a player's feet or a sharp angle is often safer."; }
        else { h = "Smash: x3 is on"; p = "Short, high and you are moving forward: the best ball for an x3. Topspin it to bounce about a metre before their service line, so it flies out over the side wall. Or play a flat smash at their feet."; }
        t = "After the smash, move straight back to the net.";
      } else if (sv.dep === "mid") {
        h = "Kick smash or bandeja"; p = "Around the service line you can smash, but an x3 is hard from here. A kick smash with heavy topspin keeps them back; a bandeja is the safer option if you are not sure."; t = lbl("bandeja-vs-vibora", "Compare overheads");
      } else {
        h = "Bandeja, deep"; p = "Too deep to smash, even above your head. A smash from here usually comes back off their glass. Play a bandeja into the corner and hold the net."; t = lbl("bandeja-vs-vibora", "Bandeja vs víbora vs smash");
      }
      $("#smp-h").textContent = h; $("#smp-p").textContent = p; $("#smp-t").innerHTML = t;
    };
    $$("[data-smp]", smb).forEach(function (g) { choose(g, function (v) { sv[g.dataset.smp] = v; srender(); }); });
    srender();
  }

  /* ---------- chiquita or lob picker ---------- */
  var cqb = $("#cqp");
  if (cqb) {
    var cv = { pos: "mid", opp: "normal", ball: "easy" };
    var crender = function () {
      var h, p, t = "Mix it with lobs so they never know which is coming.";
      if (cv.pos === "back" || cv.ball === "hard") { h = "Lob"; p = cv.pos === "back" ? "Pinned near the back glass you cannot get forward after a chiquita. Play a high, deep lob, cross-court, and wait for the next chance." : "On a fast or awkward ball a soft chiquita is hard to control. Lift it into a high, deep lob."; t = lbl("padel-lob", "How to hit a lob"); }
      else if (cv.opp === "close") { h = "Lob over them"; p = "They are very close to the net, so a chiquita gives them an easy volley down. A lob over their heads is the better ball, then come forward."; t = lbl("padel-lob", "How to hit a lob"); }
      else if (cv.pos === "glass") { h = cv.opp === "back" ? "Chiquita or bajada" : "Bajada or chiquita"; p = "A high rebound off the glass gives you time. Drive it low with a bajada, or take pace off and drop a chiquita at their feet, then move in."; t = lbl("padel-back-glass", "Playing off the back glass"); }
      else { h = "Chiquita"; p = cv.opp === "back" ? "They are stepping back for your lob. Catch them out: a soft, low ball at their feet, then move in with your partner." : "A good chance. Play it soft and low at the feet of the net player or through the middle, then move forward at once."; }
      $("#cqp-h").textContent = h; $("#cqp-p").textContent = p; $("#cqp-t").innerHTML = t;
    };
    $$("[data-cqp]", cqb).forEach(function (g) { choose(g, function (v) { cv[g.dataset.cqp] = v; crender(); }); });
    crender();
  }

  /* ---------- chiquita practice tracker (padel-chiquita, 11 Dec 2026) ---------- */
  (function () {
    var aimSeg = $("#cqt-aim"), hh = $("#cqt-h"), rows = $("#cqt-rows"), tip = $("#cqt-tip");
    if (!aimSeg || !hh || !rows || !tip) return;
    var KEY = "pgb-chiquita-tracker", st = { aim: "mid", r: [] };
    try { var sv = JSON.parse(localStorage.getItem(KEY) || "null"); if (sv && sv.r && sv.r.length !== undefined) st = sv; } catch (e) {}
    function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
    function pct(a, n) { return n ? Math.round(a * 100 / n) + "%" : "-"; }
    var NAMES = { mid: "Middle", cross: "Cross-court feet", line: "Down the line" };
    function render() {
      $$("button", aimSeg).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === st.aim ? "true" : "false"); });
      var n = st.r.length, c = { good: 0, high: 0, net: 0, long: 0 }, by = {}, run = 0, best = 0;
      st.r.forEach(function (x) {
        c[x.k] = (c[x.k] || 0) + 1;
        by[x.a] = by[x.a] || { n: 0, g: 0 }; by[x.a].n++;
        if (x.k === "good") { by[x.a].g++; run++; if (run > best) best = run; } else run = 0;
      });
      if (!n) { hh.textContent = "Log your first chiquita"; rows.innerHTML = ""; tip.textContent = "Pick your target, then tap what happened after each chiquita."; return; }
      hh.textContent = pct(c.good, n) + " of your chiquitas made them hit up";
      var list = [["Chiquitas logged", n], ["At their feet", c.good + " (" + pct(c.good, n) + ")"], ["Too high", c.high + " (" + pct(c.high, n) + ")"], ["Into the net", c.net + " (" + pct(c.net, n) + ")"], ["Too long or too fast", c.long + " (" + pct(c.long, n) + ")"], ["Best run in a row", best], ["Current run", run]];
      ["mid", "cross", "line"].forEach(function (a) { if (by[a]) list.push([NAMES[a], by[a].g + " of " + by[a].n + " good (" + pct(by[a].g, by[a].n) + ")"]); });
      rows.innerHTML = list.map(function (r) { return '<tr><th scope="row">' + r[0] + "</th><td>" + r[1] + "</td></tr>"; }).join("");
      var t;
      if (n < 5) t = "Log at least 10 for a fair picture.";
      else if (c.high / n >= 0.3) t = "Too many float up. Take pace off and aim to clear the net by a hand, not a metre. A little slice helps it drop.";
      else if (c.net / n >= 0.25) t = "Too many in the net. Bend your knees more and lift the ball from below with a smooth swing; aim at the middle, where the net is lowest.";
      else if (c.long / n >= 0.25) t = "Too fast or too long: it reaches them at waist height. Shorten the swing; think 'place it', not 'hit it'.";
      else if (c.good / n < 0.6) t = "Getting there. Practise to the middle until 6 in 10 are good, then try the cross-court feet.";
      else if (best < 10) t = "Good touch. Now go for 10 in a row, and move forward after every one as you would in a match.";
      else t = "Great chiquitas. Next step: disguise it like a lob so the net pair cannot read it, and mix both in practice games.";
      tip.textContent = t;
    }
    $$("button", aimSeg).forEach(function (b) { b.addEventListener("click", function () { st.aim = b.dataset.v; save(); render(); }); });
    $$("[data-cqt]").forEach(function (b) { b.addEventListener("click", function () { st.r.push({ k: b.dataset.cqt, a: st.aim }); save(); render(); }); });
    var u = $("#cqt-undo"); if (u) u.addEventListener("click", function () { st.r.pop(); save(); render(); });
    var rs = $("#cqt-reset"); if (rs) rs.addEventListener("click", function () { st.r = []; save(); render(); });
    render();
  })();

  /* ---------- smash tracker (padel-smash, 25 Dec 2026) ---------- */
  (function () {
    var tSeg = $("#smt-type"), hh = $("#smt-h"), rows = $("#smt-rows"), tip = $("#smt-tip");
    if (!tSeg || !hh || !rows || !tip) return;
    var KEY = "pgb-smash-tracker", st = { t: "flat", r: [] };
    try { var sv = JSON.parse(localStorage.getItem(KEY) || "null"); if (sv && sv.r && sv.r.length !== undefined) st = sv; } catch (e) {}
    function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
    function pct(a, n) { return n ? Math.round(a * 100 / n) + "%" : "-"; }
    var NAMES = { flat: "Flat", kick: "Kick", x3: "x3 (por tres)", x4: "x4 (por cuatro)" };
    function render() {
      $$("button", tSeg).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === st.t ? "true" : "false"); });
      var n = st.r.length, c = { win: 0, back: 0, net: 0, wall: 0, low: 0 }, by = {}, run = 0, best = 0;
      st.r.forEach(function (x) {
        c[x.k] = (c[x.k] || 0) + 1;
        by[x.t] = by[x.t] || { n: 0, g: 0 }; by[x.t].n++;
        if (x.k === "win") { by[x.t].g++; run++; if (run > best) best = run; } else run = 0;
      });
      if (!n) { hh.textContent = "Log your first smash"; rows.innerHTML = ""; tip.textContent = "Pick the smash you tried, then tap what happened after each one."; return; }
      hh.textContent = pct(c.win, n) + " of your smashes were good";
      var list = [["Smashes logged", n], ["Won it or weak reply", c.win + " (" + pct(c.win, n) + ")"], ["Came back off the glass", c.back + " (" + pct(c.back, n) + ")"], ["Into the net", c.net + " (" + pct(c.net, n) + ")"], ["Glass or fence first, or out", c.wall + " (" + pct(c.wall, n) + ")"], ["Should have been a bandeja", c.low + " (" + pct(c.low, n) + ")"], ["Best run in a row", best], ["Current run", run]];
      ["flat", "kick", "x3", "x4"].forEach(function (a) { if (by[a]) list.push([NAMES[a], by[a].g + " of " + by[a].n + " good (" + pct(by[a].g, by[a].n) + ")"]); });
      rows.innerHTML = list.map(function (r) { return '<tr><th scope="row">' + r[0] + "</th><td>" + r[1] + "</td></tr>"; }).join("");
      var t;
      if (n < 5) t = "Log at least 10 for a fair picture.";
      else if (c.low / n >= 0.25) t = "You are smashing balls that are too low or too deep. Smash only short lobs you can hit above your head moving forward; play a bandeja on the rest.";
      else if (c.net / n >= 0.25) t = "Too many in the net: you meet the ball too low or too far to the side. Move back earlier with side steps and hit above and in front of your head.";
      else if (c.wall / n >= 0.2) t = "Too many hit their glass or fence before the ground. Aim to bounce it in the middle of their service box and use more topspin, not more speed.";
      else if (c.back / n >= 0.3) t = "Your smashes stay in and come back. Aim at the feet or an angle instead of straight into the glass, or bounce x3s about 1 m before their service line.";
      else if (c.win / n < 0.7) t = "Getting there. Keep to flat and kick smashes until 7 in 10 are good, then add x3s.";
      else t = "Strong smashing. Next: practise the x3 cross-court with new balls, and run back to the net after every smash.";
      tip.textContent = t;
    }
    $$("button", tSeg).forEach(function (b) { b.addEventListener("click", function () { st.t = b.dataset.v; save(); render(); }); });
    $$("[data-smt]").forEach(function (b) { b.addEventListener("click", function () { st.r.push({ k: b.dataset.smt, t: st.t }); save(); render(); }); });
    var u = $("#smt-undo"); if (u) u.addEventListener("click", function () { st.r.pop(); save(); render(); });
    var rs = $("#smt-reset"); if (rs) rs.addEventListener("click", function () { st.r = []; save(); render(); });
    render();
  })();

  /* ---------- middle lob picker (bandeja-vs-vibora, 26 Dec 2026) ---------- */
  (function () {
    var out = $("#ohw"), hh = $("#ohw-h"), pp = $("#ohw-p"), cc = $("#ohw-c");
    if (!out || !hh || !pp || !cc) return;
    var st = { side: "left", me: "R", pt: "R", lob: "mid", bal: "ok" };
    // forehand toward the middle? left-side player: middle is on their right; right-side player: on their left
    function fhMid(side, hand) { return side === "left" ? hand === "R" : hand === "L"; }
    function shot(fh, bal) {
      if (bal === "back") return "Play a slow bandeja deep, or let it reach the back glass and play it after the bounce. Don't run backwards to force a smash.";
      return fh ? "It is on your forehand: bandeja deep, a víbora into the corner if the lob is short, or smash if it is easy and close to the net." : "It is on your backhand side: a safe bandeja-style backhand overhead or a soft gancho, or let it go to the glass. Keep it deep.";
    }
    function render() {
      $$("[data-ohw]").forEach(function (g) { $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === st[g.dataset.ohw] ? "true" : "false"); }); });
      var pside = st.side === "left" ? "right" : "left";
      var myFh = fhMid(st.side, st.me), ptFh = fhMid(pside, st.pt), h, p, c;
      if (st.lob === "mine") {
        var fhOut = !myFh; // outside of my body is the opposite side to the middle
        h = "Your ball";
        p = shot(fhOut, st.bal);
        c = "Call \"mine\" early. Your partner moves to cover the middle.";
      } else if (st.lob === "his") {
        h = "Your partner's ball";
        p = "Let them take it. Step towards the middle and back a little, ready for the next ball.";
        c = "If they call \"yours\" because they are stuck, it becomes your ball: play a safe bandeja or let it go to the glass.";
      } else if (myFh && !ptFh) {
        h = "Your ball, on your forehand";
        p = shot(true, st.bal);
        c = "Call \"mine\". The middle is on your forehand and your partner's backhand.";
      } else if (!myFh && ptFh) {
        h = "Your partner's ball";
        p = "The middle is on their forehand and your backhand. Let them take it and cover the gap they leave.";
        c = "Only take it if they call \"yours\" or they are clearly out of position.";
      } else if (myFh && ptFh) {
        h = st.bal === "ok" ? "Yours if you are better placed" : "Probably your partner's";
        p = st.bal === "ok" ? "You both have the forehand in the middle. The player further forward and balanced usually takes it. " + shot(true, "ok") : "You both have the forehand in the middle, and you are moving back, so your partner is likely better placed.";
        c = "Agree this before the match, then call early. Silence is how both of you leave it.";
      } else {
        h = st.bal === "ok" ? "Yours, played safe" : "Let it go to the glass";
        p = st.bal === "ok" ? "The middle is on both of your backhands. Whoever is balanced takes it with a safe backhand overhead or soft gancho, deep." : "The middle is on both backhands and you are moving back. Let it bounce and come off the back glass, then lob or play a bajada.";
        c = "Call early. Many pairs with this setup let deep middle lobs reach the glass.";
      }
      hh.textContent = h; pp.textContent = p; cc.textContent = c;
    }
    $$("[data-ohw]").forEach(function (g) { $$("button", g).forEach(function (b) { b.addEventListener("click", function () { st[g.dataset.ohw] = b.dataset.v; render(); }); }); });
    render();
  })();

  /* ---------- position trainer (positioning, 11 Dec 2026) ---------- */
  (function () {
    var svg = $("#pt-court"), q = $("#pt-q"), fb = $("#pt-fb"), nx = $("#pt-next"), ag = $("#pt-again"), sc = $("#pt-score"), stp = $("#pt-step");
    if (!svg || !q || !fb || !nx || !ag || !sc || !stp) return;
    var NS = "http://www.w3.org/2000/svg", gz = $("#pt-zone"), gp = $("#pt-players"), gt = $("#pt-tap");
    var px = function (x) { return 20 + x * 30; }, py = function (y) { return 20 + y * 30; };
    var mk = function (tag, a) { var n = document.createElementNS(NS, tag); for (var k in a) n.setAttribute(k, a[k]); return n; };
    // metres: x 0-10 left to right, y 0 (far glass) to 20 (your glass), net at 10. z = good zone for "you" [x1, y1, x2, y2]
    var M = [
      { q: "Your partner serves from the right. Where do you wait?", o: [[2.6, 18.8], [7.2, 16]], pr: [7, 17.2], b: [7, 17.2], z: [1.2, 11.4, 4.6, 13.0],
        w: "At the net on your half, about 2 metres from it. You are ready to volley the return, and your partner joins you after the serve." },
      { q: "You receive the serve on your half. Where do you stand?", o: [[7.2, 1.6], [2.6, 7.8]], pr: [7.2, 18.6], b: [7.2, 1.6], z: [0.8, 18.2, 4.6, 19.4], fl: true,
        w: "About 1 metre in front of your back glass, a little towards the side wall. Most serves bounce and reach the glass, so give the ball room." },
      { q: "Both pairs are at the net. The ball is on your side (left). Where are you?", o: [[2.8, 7.8], [7.2, 8.2]], pr: [6.8, 12.9], b: [2.6, 8.4], z: [1.2, 11.4, 4.2, 12.9], fl: true,
        w: "Close to the net on your half, about 2 metres from it, covering your line. Your partner stays half a step back, nearer the middle." },
      { q: "The opponents hold the net. You and your partner defend. Where are you?", o: [[2.9, 7.7], [7.1, 7.9]], pr: [7.2, 18.6], b: [3.3, 8.2], z: [0.8, 17.9, 4.6, 19.4], fl: true,
        w: "About 1 to 1.5 metres in front of the back glass, level with your partner. Too close and the ball comes off the glass into your body." },
      { q: "Your deep lob has gone over both net players and they are running back. Where do you go?", o: [[2.8, 1.6], [7.2, 1.8]], pr: [7.2, 12.6], b: [3, 0.8], z: [1.2, 11.4, 4.6, 13.2], fl: true,
        w: "Up to the net together, about 2 to 2.5 metres from it. A good lob is your ticket forward: take the net while they defend." },
      { q: "You are both at the net. A lob goes over your partner and they run back. Where do you go?", o: [[2.8, 1.2], [7.2, 1.3]], pr: [6.8, 17.6], b: [6.9, 18], z: [0.8, 17.2, 4.6, 19.4], fl: true,
        w: "Back with your partner. One up and one back leaves a gap down the diagonal, so you both defend from the back, then move up again together." },
      { q: "Both at the net, the ball is on your partner's side (right). Where are you now?", o: [[2.8, 7.8], [7.2, 8.0]], pr: [7.2, 12.2], b: [7.4, 8.4], z: [3.0, 11.8, 5.2, 13.5], fl: true,
        w: "Shade towards the middle and half a step back. Your partner covers the line; you cover the middle and the lob." }
    ];
    var KEY = "pgb-pos-trainer", best = 0;
    try { best = +(localStorage.getItem(KEY) || 0) || 0; } catch (e) {}
    var i = 0, got = 0, done = false;
    function dot(x, y, col, lab) {
      var g = mk("g", { transform: "translate(" + px(x) + " " + py(y) + ")" });
      g.appendChild(mk("circle", { r: 12, fill: col, stroke: "#0b1530", "stroke-width": 2.5 }));
      if (lab) { var t = mk("text", { y: 28, "text-anchor": "middle", fill: "#fff", "font-family": "sans-serif", "font-size": 12, "font-weight": 700 }); t.textContent = lab; g.appendChild(t); }
      gp.appendChild(g);
    }
    function scoreLine() { sc.textContent = "Score: " + got + " of " + (i + (done ? 1 : 0)) + (best ? " · your best: " + best + " of 7" : ""); }
    function show() {
      var m = M[i]; done = false;
      gz.textContent = ""; gp.textContent = ""; gt.textContent = "";
      m.o.forEach(function (p) { dot(p[0], p[1], "#ff8a5c", ""); });
      dot(m.pr[0], m.pr[1], "#fff", "Partner");
      var b = mk("circle", { cx: px(m.b[0]), cy: py(m.b[1]), r: 6, fill: "#e8f84a", stroke: "#fff", "stroke-width": 2 }); gp.appendChild(b);
      stp.textContent = "Moment " + (i + 1) + " of " + M.length;
      q.textContent = m.q; fb.textContent = "Tap the court where you would stand.";
      nx.disabled = true; nx.textContent = i === M.length - 1 ? "See your score" : "Next moment";
      scoreLine();
    }
    function tap(ev) {
      if (done) return;
      var pt = svg.createSVGPoint(), src = ev.changedTouches ? ev.changedTouches[0] : ev;
      pt.x = src.clientX; pt.y = src.clientY;
      var ctm = svg.getScreenCTM(); if (!ctm) return;
      var p = pt.matrixTransform(ctm.inverse()), x = (p.x - 20) / 30, y = (p.y - 20) / 30;
      if (x < -0.3 || x > 10.3 || y < -0.3 || y > 20.3) return;
      if (y < 10) { fb.textContent = "That is the opponents' side. Your team is at the bottom of the court."; return; }
      var m = M[i], z = m.z;
      var dx = Math.max(z[0] - x, 0, x - z[2]), dy = Math.max(z[1] - y, 0, y - z[3]), d = Math.sqrt(dx * dx + dy * dy);
      var ok = d < 0.35;
      done = true; if (ok) got++;
      gz.appendChild(mk("rect", { x: px(z[0]), y: py(z[1]), width: (z[2] - z[0]) * 30, height: (z[3] - z[1]) * 30, rx: 10, fill: "rgba(232,248,74,0.2)", stroke: "#e8f84a", "stroke-width": 2, "stroke-dasharray": "5 5" }));
      var g = mk("g", { transform: "translate(" + px(x) + " " + py(y) + ")" });
      g.appendChild(mk("circle", { r: 12, fill: "#e8f84a", stroke: ok ? "#0b1530" : "#ff8a5c", "stroke-width": 3 }));
      var t = mk("text", { y: 28, "text-anchor": "middle", fill: "#fff", "font-family": "sans-serif", "font-size": 12, "font-weight": 700 }); t.textContent = "You"; g.appendChild(t);
      gt.appendChild(g);
      var nml = y > 13.5 && y < 16.6 && !ok ? " You are in no man's land (between the service line and the net): don't stop there." : "";
      fb.textContent = (ok ? "Good spot. " : "Not quite: about " + d.toFixed(1) + " m from the good zone." + nml + " ") + m.w;
      nx.disabled = false;
      if (i === M.length - 1) { if (got > best) { best = got; try { localStorage.setItem(KEY, String(best)); } catch (e) {} } }
      scoreLine();
    }
    svg.addEventListener("click", tap);
    nx.addEventListener("click", function () {
      if (i < M.length - 1) { i++; show(); return; }
      q.textContent = "You scored " + got + " of " + M.length;
      fb.innerHTML = got >= 6 ? "Great positioning. Next, practise the movement between spots with the " + '<a href="' + lk2("padel-footwork") + '">footwork trainer</a>.' : got >= 4 ? "Good base. Read the moments you missed again, then try once more." : "Use the court above to see each moment, then try again. Most misses come from standing too close to the glass or stopping in no man's land.";
      nx.disabled = true; sc.textContent = "Final score: " + got + " of 7 · your best: " + best + " of 7";
    });
    ag.addEventListener("click", function () { i = 0; got = 0; show(); });
    function lk2(s) { return location.protocol === "file:" ? s + ".html" : "/" + s; }
    show();
  })();

  /* ---------- smash defence tracker (padel-defence, 11 Dec 2026) ---------- */
  (function () {
    var tSeg = $("#dft-type"), hh = $("#dft-h"), rows = $("#dft-rows"), tip = $("#dft-tip");
    if (!tSeg || !hh || !rows || !tip) return;
    var KEY = "pgb-defence-tracker", st = { t: "flat", r: [] };
    try { var sv = JSON.parse(localStorage.getItem(KEY) || "null"); if (sv && sv.r && sv.r.length !== undefined) st = sv; } catch (e) {}
    function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
    function pct(a, n) { return n ? Math.round(a * 100 / n) + "%" : "-"; }
    var NAMES = { flat: "Flat smash", band: "Bandeja", vib: "Víbora", x3: "Smash for x3 / x4" };
    function alive(k) { return k === "lob" || k === "low" || k === "they"; }
    function render() {
      $$("button", tSeg).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === st.t ? "true" : "false"); });
      var n = st.r.length, c = { lob: 0, low: 0, err: 0, win: 0, they: 0 }, by = {}, run = 0, best = 0;
      st.r.forEach(function (x) {
        c[x.k] = (c[x.k] || 0) + 1;
        by[x.t] = by[x.t] || { n: 0, g: 0 }; by[x.t].n++;
        if (alive(x.k)) { by[x.t].g++; run++; if (run > best) best = run; } else run = 0;
      });
      if (!n) { hh.textContent = "Log your first overhead"; rows.innerHTML = ""; tip.textContent = "Pick the shot they hit, then tap what happened."; return; }
      var ok = c.lob + c.low + c.they;
      hh.textContent = pct(ok, n) + " of overheads survived";
      var list = [["Overheads logged", n], ["Kept alive with a lob", c.lob + " (" + pct(c.lob, n) + ")"], ["Kept alive with a block or low ball", c.low + " (" + pct(c.low, n) + ")"], ["They missed", c.they + " (" + pct(c.they, n) + ")"], ["I missed", c.err + " (" + pct(c.err, n) + ")"], ["Winners past me", c.win + " (" + pct(c.win, n) + ")"], ["Best run survived", best]];
      ["flat", "band", "vib", "x3"].forEach(function (t) { if (by[t]) list.push([NAMES[t], by[t].g + " of " + by[t].n + " survived (" + pct(by[t].g, by[t].n) + ")"]); });
      rows.innerHTML = list.map(function (r) { return '<tr><th scope="row">' + r[0] + "</th><td>" + r[1] + "</td></tr>"; }).join("");
      var t, worst = null;
      ["flat", "band", "vib", "x3"].forEach(function (k) { if (by[k] && by[k].n >= 3 && (!worst || by[k].g / by[k].n < by[worst].g / by[worst].n)) worst = k; });
      if (n < 5) t = "Log at least 10 overheads for a fair picture.";
      else if (c.err / n >= 0.25) t = "Too many of your own misses. Swing less: block or touch the ball over, and let fast balls come off the glass first.";
      else if (c.win / n >= 0.3) t = "Too many winners past you. Start a step further back, turn side-on early and stay level with your partner behind the service line.";
      else if (c.low > c.lob * 2 && n >= 10) t = "You keep it alive mostly with blocks. When the ball comes off the glass with time, lob high and deep instead to win back the net.";
      else if (worst && by[worst].g / by[worst].n < 0.5) t = "Your weak spot is the " + NAMES[worst].toLowerCase() + ". Use the picker above for that shot and drill it.";
      else t = "Solid defence. Next step: turn more of these into deep lobs and move up to the net together after each one.";
      tip.textContent = t;
    }
    $$("button", tSeg).forEach(function (b) { b.addEventListener("click", function () { st.t = b.dataset.v; save(); render(); }); });
    $$("[data-dft]").forEach(function (b) { b.addEventListener("click", function () { st.r.push({ k: b.dataset.dft, t: st.t }); save(); render(); }); });
    var u = $("#dft-undo"); if (u) u.addEventListener("click", function () { st.r.pop(); save(); render(); });
    var rs = $("#dft-reset"); if (rs) rs.addEventListener("click", function () { st.r = []; save(); render(); });
    render();
  })();

  /* ---------- padel weather checker ---------- */
  var wxb = $("#wxc");
  if (wxb) {
    var wv = { court: "out", rain: "dry", temp: "mild", wind: "calm", storm: "no" };
    var wrender = function () {
      var lvl = 0, h, p, kit = [], t = "Always follow your club's decision on court closures.";
      var open = wv.court !== "in";
      var reasons = [];
      if (wv.storm === "yes" && wv.court !== "in") { lvl = 3; reasons.push("Thunder or lightning: stop now and go inside a building or a closed car. Wait 30 minutes after the last thunder. An open-sided roof is not shelter."); }
      if (wv.court === "out") {
        if (wv.rain === "snow" || wv.rain === "pool") { lvl = Math.max(lvl, 3); reasons.push(wv.rain === "snow" ? "Snow or ice: the ball won't bounce properly and the turf is dangerous." : "Standing water: slips happen and the bounce is random."); }
        else if (wv.rain === "rain") { lvl = Math.max(lvl, 2); reasons.push("Steady rain: wet glass and turf are slippery and the ball skids low. Wait, or move indoors."); }
        else if (wv.rain === "drizzle") { lvl = Math.max(lvl, 1); reasons.push("Light drizzle: often playable on a well-drained court if the venue allows it. Stop if anyone slips."); kit.push("A towel for the glass, your grip and the ball"); }
        else if (wv.rain === "after") { lvl = Math.max(lvl, 1); reasons.push("Just after rain: do the towel test near the service line. Wet towel = wait 15 to 30 minutes more."); kit.push("A towel to test the turf and wipe the glass"); }
      } else if (wv.court === "cov" && (wv.rain === "rain" || wv.rain === "pool" || wv.rain === "snow")) { lvl = Math.max(lvl, 1); reasons.push("Covered court: rain can still blow in at the sides. Check the corners and back glass are dry."); kit.push("A towel for any wet glass"); }
      if (open && wv.temp === "freeze") { lvl = Math.max(lvl, 1); reasons.push("Below 5°C: balls go dead and cold muscles strain easily. Watch for frost on the turf."); }
      if (open && (wv.temp === "freeze" || wv.temp === "cold")) { kit.push("Layers you can take off, plus a spare dry top"); kit.push("A fresh tube of balls, kept warm in your bag"); kit.push("A 15-minute warm-up, including wrist and elbow"); }
      if (open && wv.temp === "hot") { lvl = Math.max(lvl, 1); reasons.push("Above 32°C: glass courts get very hot. Book early or late, drink often and rest in the shade at change of ends."); }
      if (open && (wv.temp === "warm" || wv.temp === "hot")) { kit.push("More water than you think"); kit.push("Lower lobs: balls fly further in the heat"); }
      if (open && wv.wind === "strong") { lvl = Math.max(lvl, 1); reasons.push("Strong gusts: lobs and smashes drift above the glass. Keep the ball low and let more balls come off the glass."); }
      else if (open && wv.wind === "breeze") { kit.push("Keep lobs a little lower than usual"); }
      if (wv.rain !== "dry" && open) kit.push("Shoes with good tread; dry them at room temperature after");
      if (!kit.length) kit.push("Your usual kit: balls, water, overgrip");
      var pills = ["Play", "Play with care", "Wait", "Don't play"];
      h = ["Good to play", "Playable, with care", "Wait or move indoors", "Don't play now"][lvl];
      p = reasons.length ? reasons.join(" ") : (wv.court === "in" ? "Indoors the weather doesn't affect the court. Enjoy it." : "No weather problems. Normal game, normal bounce.");
      $("#wxc-pill").textContent = pills[lvl];
      $("#wxc-pill").className = "pill " + ["b", "i", "a", "a"][lvl];
      $("#wxc-h").textContent = h; $("#wxc-p").textContent = p;
      $("#wxc-kit").innerHTML = kit.filter(function (x, i, a) { return a.indexOf(x) === i; }).map(function (x) { return "<li>" + x + "</li>"; }).join("");
      $("#wxc-t").innerHTML = t + " Next: " + lbl("padel-balls", "when to change balls") + " · " + lbl("warm-up", "warm-up timer");
    };
    $$("[data-wxc]", wxb).forEach(function (g) { choose(g, function (v) { wv[g.dataset.wxc] = v; wrender(); }); });
    wrender();
  }

  /* ---------- padel elbow arm-load check ---------- */
  var peb = $("#pec");
  if (peb) {
    var pv = { wt: "x", bal: "x", core: "med", grip: "relax", late: "some", bh: "turn", load: "same", pain: "no" };
    var prender = function () {
      var f = [];
      if (pv.load === "more") f.push([3, "Build up more slowly: add one session a week at a time and keep rest days. A sudden jump is a classic trigger."]);
      if (pv.late === "often") f.push([3, "Meet the ball in front of you. Off the back glass, step back and let it come to you, so your legs and shoulders do the work."]);
      else if (pv.late === "some") f.push([1, "Work on meeting the ball in front of your body, especially after the back glass."]);
      if (pv.bh === "wrist") f.push([3, "Turn your shoulders on the backhand and keep the wrist firm. A wrist flick loads the outside of the elbow."]);
      if (pv.grip === "tight") f.push([2, "Relax your grip between shots (about 3 or 4 out of 10). Fit a fresh overgrip so you don't need to squeeze."]);
      if (pv.wt === "heavy") f.push([2, "Your racket is heavy. Try about 340 to 360 g, as long as you can still swing smoothly."]);
      if (pv.bal === "high") f.push([2, "A head-heavy racket loads the arm on every swing. Look for low balance, under about 260 mm, often a round shape."]);
      if (pv.core === "hard") f.push([2, "A stiff racket passes on more shock. A soft foam core absorbs more."]);
      if (pv.wt === "x" || pv.bal === "x") f.push([0, "Check your racket's weight and balance on the maker's page, or weigh it on a kitchen scale."]);
      f.sort(function (a, b) { return b[0] - a[0]; });
      var score = f.reduce(function (s, x) { return s + x[0]; }, 0);
      var lvl = score >= 7 ? 2 : score >= 3 ? 1 : 0;
      var h = ["Low arm load", "Some arm load", "High arm load"][lvl];
      var p = ["Your racket and habits look arm-friendly. Keep warming up the forearm and use fresh balls.", "A few habits add load to your elbow. Start with the first change below.", "Several things add up. Change the top two first; gear alone won't fix technique."][lvl];
      if (pv.pain === "yes") p = "You have pain during play or daily life: rest from what hurts. The NHS advises seeing a GP if it is no better after 2 weeks of self-care. Then work on the changes below. " + p;
      else if (pv.pain === "some") p = "Pain after playing is an early warning. Cut back for a while and make the changes below. " + p;
      $("#pec-pill").textContent = "Load score " + score;
      $("#pec-pill").className = "pill " + ["b", "i", "a"][lvl];
      $("#pec-h").textContent = h; $("#pec-p").textContent = p;
      $("#pec-list").innerHTML = (f.length ? f : [[0, "Nothing to change. Keep rest days and warm up properly."]]).map(function (x) { return "<li>" + x[1] + "</li>"; }).join("");
      $("#pec-t").innerHTML = "Next: " + lbl("racket-finder", "racket finder") + " · " + lbl("padel-injuries", "padel injuries guide") + " · " + lbl("warm-up", "warm-up timer");
    };
    $$("[data-pec]", peb).forEach(function (g) { choose(g, function (v) { pv[g.dataset.pec] = v; prender(); }); });
    prender();
  }

  /* ---------- return-to-padel planner on /padel-elbow (28 Dec 2026) ---------- */
  var rtpb = $("#ept");
  if (rtpb && $("#ept-out")) {
    var RTS = []; try { RTS = JSON.parse(rtpb.getAttribute("data-steps")); } catch (err) { RTS = []; }
    var rtpv = {};
    var rtRender = function () {
      var pill = "", h = "", p = "", li = [];
      var step = parseInt(rtpv.step || "0", 10);
      var next = Math.min(step + 1, RTS.length);
      var stepTxt = function (n) { return RTS[n - 1] ? "Step " + n + ", " + RTS[n - 1][0] + ": " + RTS[n - 1][1] : ""; };
      if (rtpv.flag === "yes" || rtpv.pain === "night") {
        pill = "See someone first"; h = "Get it checked before you play";
        p = rtpv.flag === "yes" ? "Numbness, weakness or pain spreading down the arm are reasons NHS leaflets give to see a GP or physio. Do not return to padel until it has been checked." : "Pain at rest or at night is worth checking with a GP or physio before you go back to padel.";
        li = ["Rest the arm from gripping and lifting that hurts.", "Book a GP or physio appointment and mention that you play padel.", "Keep your legs and fitness going without loading the arm."];
      } else if (rtpv.pain === "daily" || rtpv.ex === "worse" || rtpv.ex === "no") {
        pill = "Stage 0: settle and strengthen"; h = "No padel yet: calm it down and start the exercises";
        p = rtpv.pain === "daily" ? "Everyday tasks still hurt, so the tendon is not ready for a racket." : rtpv.ex === "worse" ? "Your exercises are making it worse: do fewer reps, a lighter weight, or rest them for a couple of days." : "Start the forearm exercises first. Go back to the racket when they feel easy and daily gripping does not hurt.";
        li = ["Do the exercises in the table below 2 to 3 times a day. Mild discomfort is fine if it settles soon after.", "Rest from what hurts: hard gripping, lifting with the palm down, padel.", rtpv.dur === "new" ? "NHS self-care: painkillers or a gel, and a hot or cold pack. See a GP if it is no better after 2 weeks." : "You have had it for a while: if you have not seen a GP or physio yet, now is a good time."];
      } else if (rtpv.hit === "sore") {
        var back = Math.max(step - 1, 0);
        pill = "Step back"; h = back ? "Go back to step " + back : "Pause the hitting for a few days";
        p = "Soreness the next day means the last session was too much. Keep doing the exercises and drop one step.";
        li = ["Take 2 to 3 days off hitting.", back ? stepTxt(back) : "Then restart with " + stepTxt(1), "Shorter sessions and a fresh overgrip so you do not squeeze."];
      } else if (step >= 6 && rtpv.hit === "fine") {
        pill = "Step 7"; h = "You are ready for full matches";
        p = "You have played a practice match without pain. Build back to your usual amount slowly.";
        li = ["Add one session a week at a time, with rest days between.", "Keep the exercises going for a few more weeks.", "Check your racket and habits with the arm-load check above so it does not come back."];
      } else {
        var go = rtpv.hit === "fine" ? next : Math.max(step, 1);
        if (rtpv.ex === "ache" && go > 2) go = Math.max(step, 1);
        pill = "Step " + go + " of 7"; h = "This week: step " + go + ", " + (RTS[go - 1] ? RTS[go - 1][0].toLowerCase() : "");
        p = rtpv.hit === "fine" ? "Your last step felt fine during play and the next morning, so move up one step." : "Start low on the ladder and see how the arm feels the next morning.";
        if (rtpv.ex === "ache") p += " Your exercises still cause some ache, so stay on the early steps until they feel easy.";
        if (rtpv.pain === "light") p += " Gripping hard still hurts a little: keep sessions short.";
        li = [stepTxt(go), "Play it 2 or 3 times with a rest day in between before you move up.", "Move up only if it felt fine during play and the next morning; if not, go back one step."];
      }
      if (rtpv.dur === "long" && rtpv.flag !== "yes") li.push("After more than 3 months, NHS leaflets say recovery can take longer. A physio can tailor the exercises.");
      $("#ept-pill").textContent = pill; $("#ept-pill").className = "pill " + (pill.indexOf("Step 7") === 0 ? "b" : pill.indexOf("Step") === 0 ? "i" : "a");
      $("#ept-h").textContent = h; $("#ept-p").textContent = p;
      var ol = $("#ept-l"); ol.innerHTML = "";
      li.forEach(function (t) { var x = document.createElement("li"); x.textContent = t; ol.appendChild(x); });
    };
    $$("[data-ept]", rtpb).forEach(function (g) {
      var k = g.getAttribute("data-ept");
      var on = $("[aria-pressed=true]", g); rtpv[k] = on ? on.dataset.v : "";
      choose(g, function (v) { rtpv[k] = v; rtRender(); });
    });
    rtRender();
  }

  /* ---------- compare two padel rackets ---------- */
  var rcb = $("#rc-out");
  if (rcb && $("#rc-rows")) {
    var rv = { lvl: "int", style: "both", arm: "ok", ashape: "round", acore: "soft", aface: "glass", bshape: "diamond", bcore: "hard", bface: "carbon" };
    var SH = { round: "Round", tear: "Teardrop", diamond: "Diamond" }, CO = { soft: "Soft", med: "Medium", hard: "Hard" }, FA = { glass: "Fibreglass", mix: "Carbon + glass", carbon: "Carbon" };
    var num = function (id) { var v = parseFloat(($("#" + id) || {}).value); return isNaN(v) ? null : v; };
    var ideal = function () {
      var L = rv.lvl, S = rv.style, sore = rv.arm === "sore";
      var shape = sore || L === "beg" ? "round" : (S === "pow" && L === "adv" ? "diamond" : (S === "ctrl" ? "round" : "tear"));
      if (L === "int" && S === "pow" && !sore) shape = "tear";
      var core = sore || L === "beg" ? "soft" : (L === "adv" && S === "pow" ? "hard" : "med");
      var face = sore || L === "beg" ? "glass" : (L === "adv" ? "carbon" : "mix");
      var w = sore ? [340, 360] : (L === "beg" ? [345, 360] : (L === "int" ? [350, 370] : [355, 375]));
      var b = sore || S === "ctrl" || L === "beg" ? [245, 260] : (S === "pow" ? [265, 280] : [255, 268]);
      return { shape: shape, core: core, face: face, w: w, b: b };
    };
    var ORD = { shape: ["round", "tear", "diamond"], core: ["soft", "med", "hard"], face: ["glass", "mix", "carbon"] };
    var dist = function (k, v, t) { return Math.abs(ORD[k].indexOf(v) - ORD[k].indexOf(t)); };
    var rdist = function (v, r) { return v === null ? null : (v < r[0] ? (r[0] - v) : (v > r[1] ? (v - r[1]) : 0)); };
    var rcrender = function () {
      var I = ideal(), sa = 0, sb = 0, rows = [], na = (($("#rc-a-name") || {}).value || "").trim() || "A", nb = (($("#rc-b-name") || {}).value || "").trim() || "B";
      var esc = function (s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
      na = esc(na); nb = esc(nb);
      var add = function (lab, va, vb, mean, wgt, da, db) {
        if (da !== null && db !== null) { sa += wgt * da; sb += wgt * db; }
        var fit = function (d, o) { return d === null || o === null || d === o ? "" : (d < o ? " ✓" : ""); };
        rows.push("<tr><td>" + lab + "</td><td>" + va + fit(da, db) + "</td><td>" + vb + fit(db, da) + "</td><td>" + mean + "</td></tr>");
      };
      var sA = rv.ashape, sB = rv.bshape, msh;
      if (sA === sB) msh = "Same shape: the sweet spot sits in a similar place.";
      else msh = (ORD.shape.indexOf(sB) > ORD.shape.indexOf(sA) ? nb : na) + " has the higher, smaller sweet spot: more power on overheads when you hit it right, less forgiving on mishits.";
      add("Shape", SH[sA], SH[sB], msh, 5, dist("shape", sA, I.shape), dist("shape", sB, I.shape));
      var bA = num("rc-a-b"), bB = num("rc-b-b"), mb;
      if (bA === null || bB === null) mb = "Add both balance numbers (from the same shop) to compare. Above about 265 mm is head-heavy, below about 255 mm feels quick.";
      else if (Math.abs(bA - bB) < 5) mb = "Under 5 mm apart: they will feel similar in balance.";
      else mb = (bA > bB ? na : nb) + " is " + Math.abs(bA - bB) + " mm more head-heavy: more weight behind smashes, slower at the net and more load on the arm.";
      var dbA = rdist(bA, I.b), dbB = rdist(bB, I.b);
      add("Balance", bA === null ? "–" : bA + " mm", bB === null ? "–" : bB + " mm", mb, 4, dbA === null ? null : dbA / 5, dbB === null ? null : dbB / 5);
      var cA = rv.acore, cB = rv.bcore;
      add("Core", CO[cA], CO[cB], cA === cB ? "Same core feel." : (ORD.core.indexOf(cA) < ORD.core.indexOf(cB) ? na : nb) + " is softer: easier power at slow speeds and kinder on the arm. The harder one needs fast swings to come alive.", 3, dist("core", cA, I.core), dist("core", cB, I.core));
      var fA = rv.aface, fB = rv.bface;
      add("Face", FA[fA], FA[fB], fA === fB ? "Same face material." : (ORD.face.indexOf(fA) < ORD.face.indexOf(fB) ? na : nb) + " is more forgiving and comfortable; the other is stiffer and more precise, with more vibration.", 2, dist("face", fA, I.face), dist("face", fB, I.face));
      var wA = num("rc-a-w"), wB = num("rc-b-w"), mw;
      if (wA === null || wB === null) mw = "Add both weights to compare. Under 5 g apart doesn't matter; 15 to 20 g you will feel.";
      else if (Math.abs(wA - wB) < 6) mw = "Only " + Math.abs(wA - wB) + " g apart: rackets of one model vary this much. Ignore it.";
      else mw = (wA > wB ? na : nb) + " is " + Math.abs(wA - wB) + " g heavier: more stable and solid, but slower to swing and more tiring for the arm.";
      var dwA = rdist(wA, I.w), dwB = rdist(wB, I.w);
      add("Weight", wA === null ? "–" : wA + " g", wB === null ? "–" : wB + " g", mw, 1, dwA === null ? null : dwA / 8, dwB === null ? null : dwB / 8);
      $("#rc-rows").innerHTML = rows.join("");
      $("#rc-ha").innerHTML = na; $("#rc-hb").innerHTML = nb;
      var gap = Math.abs(sa - sb), win = sa < sb ? na : nb, pill, h, p;
      var who = { beg: "a beginner", int: "an improving player", adv: "an advanced player" }[rv.lvl] + { ctrl: " who likes control", both: " with an all-round game", pow: " who likes power" }[rv.style] + (rv.arm === "sore" ? " with a sore arm" : "");
      if (gap < 1.5) { pill = "Close call"; h = "Both could suit you"; p = "For " + who + ", these two are close on paper. Try both if you can, or pick the one that feels better after a few games."; }
      else { pill = gap > 5 ? "Clear winner" : "Leans one way"; h = win + " suits you better"; p = "For " + who + ", " + win + " is closer to the shape, balance, core and face we would suggest (" + SH[I.shape].toLowerCase() + ", " + I.b[0] + " to " + I.b[1] + " mm balance, " + CO[I.core].toLowerCase() + " core, " + I.w[0] + " to " + I.w[1] + " g). A ✓ marks the better fit on each spec."; }
      $("#rc-pill").textContent = pill; $("#rc-pill").className = "pill " + (gap < 1.5 ? "i" : "b");
      $("#rc-h").innerHTML = h; $("#rc-p").innerHTML = p;
      $("#rc-t").innerHTML = "Shape and balance count most, weight least. Next: " + lbl("racket-balance", "draw both to scale") + " · " + lbl("racket-finder", "racket finder");
      store.set("pgb-rc", { v: rv, aw: wA, bw: wB, ab: bA, bb: bB });
    };
    var saved = store.get("pgb-rc", null);
    if (saved && saved.v) {
      Object.keys(saved.v).forEach(function (k) { rv[k] = saved.v[k]; });
      [["rc-a-w", saved.aw], ["rc-b-w", saved.bw], ["rc-a-b", saved.ab], ["rc-b-b", saved.bb]].forEach(function (x) { if (x[1] !== null && x[1] !== undefined && $("#" + x[0])) $("#" + x[0]).value = x[1]; });
      $$("[data-rc]").forEach(function (g) { var val = rv[g.dataset.rc]; $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === val ? "true" : "false"); }); });
    }
    $$("[data-rc]").forEach(function (g) { choose(g, function (v) { rv[g.dataset.rc] = v; rcrender(); }); });
    ["rc-a-w", "rc-b-w", "rc-a-b", "rc-b-b", "rc-a-name", "rc-b-name"].forEach(function (id) { var el = $("#" + id); if (el) el.addEventListener("input", rcrender); });
    var rcc = $("#rc-copy");
    if (rcc) rcc.addEventListener("click", function () {
      var txt = $("#rc-h").textContent + "\n" + $$("#rc-rows tr").map(function (tr) { return $$("td", tr).map(function (td) { return td.textContent; }).join(" | "); }).join("\n") + "\n" + location.href;
      try { navigator.clipboard.writeText(txt).then(function () { toast("Comparison copied"); }); } catch (e) { toast("Copy not available"); }
    });
    rcrender();
  }

  /* ---------- split-step reaction trainer ---------- */
  var fwb = $("#fwt");
  if (fwb) {
    var fv = { pace: "med", len: String(store.get("pgb-fw-len", "60")), mode: "net", beep: "on" };
    $$("[data-fwt]", fwb).forEach(function (g) { if (g.dataset.fwt === "len") $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === fv.len ? "true" : "false"); }); });
    var DIRS = { net: ["← Left volley", "Right volley →", "↑ Lob! Turn and go back"], back: ["← Left", "Right →", "↓ Short ball: move in", "Glass: step back and wait"] };
    DIRS.all = DIRS.net.concat(DIRS.back.slice(2));
    var PACE = { slow: [5000, 7000], med: [3500, 5000], fast: [2500, 3500] };
    var ftimer = null, fend = 0, freps = 0, fnext = null, actx = null;
    var fmt = function (s) { s = Math.max(0, Math.ceil(s)); return Math.floor(s / 60) + ":" + ("0" + (s % 60)).slice(-2); };
    var beep = function () {
      if (fv.beep !== "on") return;
      try { actx = actx || new (window.AudioContext || window.webkitAudioContext)(); var o = actx.createOscillator(), g = actx.createGain(); o.frequency.value = 880; g.gain.value = 0.15; o.connect(g); g.connect(actx.destination); o.start(); o.stop(actx.currentTime + 0.12); } catch (e) {}
    };
    var cue = $("#fwt-cue"), dir = $("#fwt-dir"), stage = $("#fwt-stage");
    var fstop = function (done) {
      clearInterval(ftimer); clearTimeout(fnext); ftimer = null;
      $("#fwt-go").disabled = false; $("#fwt-stop").disabled = true; stage.classList.remove("on", "hit");
      cue.textContent = done ? "Done" : "Stopped"; dir.textContent = freps + " split steps. " + (done ? "Rest 1 minute, then go again." : "");
    };
    var frep = function () {
      if (!ftimer) return;
      var list = DIRS[fv.mode], p = PACE[fv.pace];
      stage.classList.add("hit"); cue.textContent = "Split"; dir.textContent = ""; beep();
      setTimeout(function () { if (!ftimer) return; stage.classList.remove("hit"); cue.textContent = "Go"; dir.textContent = list[Math.floor(Math.random() * list.length)]; }, 380);
      freps++; $("#fwt-reps").textContent = freps + " reps";
      fnext = setTimeout(frep, p[0] + Math.random() * (p[1] - p[0]));
    };
    $$("[data-fwt]", fwb).forEach(function (g) { choose(g, function (v) { fv[g.dataset.fwt] = v; if (g.dataset.fwt === "len") { store.set("pgb-fw-len", v); if (!ftimer) $("#fwt-time").textContent = fmt(+v); } }); });
    $("#fwt-time").textContent = fmt(+fv.len);
    $("#fwt-go").addEventListener("click", function () {
      freps = 0; $("#fwt-reps").textContent = "0 reps"; fend = Date.now() + (+fv.len) * 1000 + 3000;
      $("#fwt-go").disabled = true; $("#fwt-stop").disabled = false; stage.classList.add("on");
      cue.textContent = "Get ready"; dir.textContent = "Ready position, racket up";
      ftimer = setInterval(function () { var left = (fend - Date.now()) / 1000; $("#fwt-time").textContent = fmt(Math.min(left, +fv.len)); if (left <= 0) fstop(true); }, 250);
      fnext = setTimeout(frep, 3000);
    });
    $("#fwt-stop").addEventListener("click", function () { fstop(false); });
  }

  /* ---------- split-step timing test (27 Dec 2026) ---------- */
  var sstb = $("#sst");
  if (sstb) {
    var sdot = $("#sst-dot"), strack = $("#sst-track"), smsg = $("#sst-msg"), sgo = $("#sst-go"), sland = $("#sst-land");
    var srun = false, sphase = "idle", sreps = 0, sres = [], sraf = null, swait = null, sT0 = 0, sDur = 0, sPause = 0, sContact = 0, sDone = false;
    var SN = 10, START = 4, MARK = 80;
    var srate = function (dt) { if (dt < -120) return "early"; if (dt <= 250) return "ok"; if (dt <= 400) return "bit"; return "late"; };
    var sfmt = function (ms) { return (ms >= 0 ? "+" : "-") + (Math.abs(ms) / 1000).toFixed(2) + " s"; };
    var spos = function (now) {
      var t = now - sT0, half = sDur / 2;
      if (sPause && t > half) t = t < half + sPause ? half : t - sPause;
      return START + (MARK - START) * Math.min(t / sDur, 1.25);
    };
    var supd = function () { $("#sst-rep").textContent = sreps + " / " + SN; $("#sst-ok").textContent = sres.filter(function (r) { return r.r === "ok"; }).length + " on time"; };
    var sfinish = function () {
      srun = false; sphase = "idle"; sland.disabled = true; sgo.disabled = false; sgo.textContent = "Go again";
      var ok = sres.filter(function (r) { return r.r === "ok"; }).length;
      var timed = sres.filter(function (r) { return r.dt !== null && r.dt > -999; });
      var avg = timed.length ? timed.reduce(function (s, r) { return s + r.dt; }, 0) / timed.length : 0;
      var spread = timed.length ? timed.reduce(function (s, r) { return s + Math.abs(r.dt - avg); }, 0) / timed.length : 0;
      var early = sres.filter(function (r) { return r.r === "early"; }).length, late = sres.filter(function (r) { return r.r === "late" || r.r === "bit"; }).length;
      var h, p, pill;
      if (ok >= 8) { pill = "Great timing"; h = ok + " of 10 on time"; p = "You land as they hit. Now keep it going in a real rally, on every opponent shot, not only the easy ones."; }
      else if (early > late) { pill = "Too early"; h = ok + " of 10 on time: you land before the hit"; p = "You guess the moment and land too soon, so you are flat-footed again when the ball comes. Watch the racket until it starts its forward swing, and only then hop."; }
      else if (late > 0) { pill = "A bit late"; h = ok + " of 10 on time: you land after the hit"; p = "You start the hop as you see the ball leave, which is too late at the net. Start your hop as their racket starts to move forward, not when the ball comes off."; }
      else { pill = "Keep practising"; h = ok + " of 10 on time"; p = "Your timing jumps around. Do two more rounds and try to keep the same rhythm each swing."; }
      $("#sst-pill").textContent = pill; $("#sst-h").textContent = h;
      $("#sst-p").textContent = p + (timed.length ? " Average: " + sfmt(avg) + " from contact. Spread: " + (spread / 1000).toFixed(2) + " s (smaller is more consistent)." : "");
      var best = +store.get("pgb-sst-best", "0"); if (ok > best) { best = ok; store.set("pgb-sst-best", String(ok)); }
      $("#sst-best").textContent = "Your best on this device: " + best + " of 10 on time.";
      $("#sst-res").hidden = false; smsg.textContent = "Done. " + ok + " of 10 on time.";
    };
    var snext, srecord = function (dt, why) {
      cancelAnimationFrame(sraf); clearTimeout(swait);
      var r = dt === null ? "late" : srate(dt);
      sres.push({ dt: dt, r: r }); sreps++; supd(); sphase = "gap";
      var txt = { ok: "On time", bit: "A little late", late: "Late", early: "Early" }[r];
      smsg.textContent = why || (txt + " (" + sfmt(dt) + ")");
      strack.classList.remove("hit");
      swait = setTimeout(function () { if (sreps >= SN) sfinish(); else snext(); }, 1000);
    };
    var sframe = function (now) {
      if (!srun || sphase !== "swing") return;
      sdot.style.left = spos(now) + "%";
      if (now >= sContact) strack.classList.add("hit");
      if (now > sContact + 700) { srecord(null, "Late: no landing by 0.7 s after the hit"); return; }
      sraf = requestAnimationFrame(sframe);
    };
    snext = function () {
      sphase = "wait"; sdot.style.left = START + "%"; smsg.textContent = "Ready…";
      swait = setTimeout(function () {
        sDur = 650 + Math.random() * 650; sPause = Math.random() < 0.3 ? 300 + Math.random() * 250 : 0;
        sT0 = performance.now(); sContact = sT0 + sDur + sPause; sphase = "swing"; smsg.textContent = "Swing " + (sreps + 1);
        sraf = requestAnimationFrame(sframe);
      }, 700 + Math.random() * 900);
    };
    var stap = function () {
      if (!srun) return;
      if (sphase === "wait") { srecord(-999, "Early: there was no swing yet. Wait for the racket to move."); return; }
      if (sphase === "swing") srecord(Math.round(performance.now() - sContact));
    };
    sgo.addEventListener("click", function () {
      srun = true; sreps = 0; sres = []; supd(); $("#sst-res").hidden = true;
      sgo.disabled = true; sland.disabled = false; sland.focus(); snext();
    });
    sland.addEventListener("pointerdown", function (ev) { ev.preventDefault(); stap(); });
    sland.addEventListener("keydown", function (ev) { if (ev.key === " " || ev.key === "Enter") { ev.preventDefault(); stap(); } });
    document.addEventListener("keydown", function (ev) { if (srun && ev.key === " " && document.activeElement !== sland && !/INPUT|TEXTAREA|SELECT/.test((document.activeElement || {}).tagName || "")) { ev.preventDefault(); stap(); } });
  }

  /* ---------- footwork step picker (11 Dec 2026) ---------- */
  var fwpb = $("#fwp");
  if (fwpb) {
    var fpv = { where: "net", ball: "near" };
    var lkf = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var FW = {
      near: { t: "Side shuffle", d: "Usually 1 to 2 m", s: ["Split step as the opponent hits.", "Turn your shoulders a little towards the ball.", "Shuffle: push off the far foot, step with the near foot first, feet never cross.", "Small last step so the ball is in front of you, then hit.", "Shuffle straight back to your spot."], a: "Reaching with your arm instead of moving your feet. Stretched shots float up.", l: ["padel-volley", "how to volley"] },
      wide: { t: "Crossover, then small steps", d: "Usually 2 to 4 m", s: ["Split step as the opponent hits.", "Turn your hips towards the side wall.", "One crossover step to cover ground fast.", "Shuffle or small steps to set your distance.", "Hit, then crossover back towards the middle."], a: "Running straight at the ball. Arrive a little behind and to the side of it so you can swing.", l: ["positioning", "where to stand"] },
      lob: { t: "Turn sideways and go back", d: "Usually 3 to 6 m back", s: ["Split step, read the lob early.", "Turn sideways at once (shoulder to the net).", "Move back with side steps or crossover steps, eyes on the ball.", "If you get under it: bandeja or víbora. If not, keep turning and let it come off the back glass.", "Move forward again with your partner if you hit a good overhead."], a: "Backpedalling on your heels while facing the net. It is slow and you can fall.", l: ["padel-lob", "how to deal with lobs"] },
      short: { t: "Run in, then brake", d: "Usually 2 to 4 m forward", s: ["Split step as the opponent hits.", "Push off fast with short running steps.", "Take a longer last step to brake, knees bent, low.", "Play it soft or deep: you are now close to the net.", "Keep moving forward to the net, or back if you are alone up there."], a: "Arriving upright and hitting the ball up. Get low with the last step.", l: ["padel-chiquita", "low balls and the chiquita"] },
      body: { t: "Step out of the way", d: "Half a step to 1 m", s: ["Split step as the opponent hits.", "Small step to the side so the ball comes to your forehand or backhand.", "If there is no time, block it in front of your chest with the racket face.", "Reset to the ready position."], a: "Freezing. A ball that hits you loses the point, so even a half step helps.", l: ["padel-defence", "how to defend"] }
    };
    var WH = {
      net: "At the net the ball comes fast: keep the split step small, almost a bounce on your toes, about 2 to 2.5 m from the net.",
      mid: "Between the service line and the net you are in no man's land. Split as they hit, play the ball, and keep going forward or go back: do not stop here.",
      back: "At the back, stand about 1 to 1.5 m in front of the glass. Split as they hit, read whether the ball will reach the glass, and leave it room."
    };
    var fprender = function () {
      var b = FW[fpv.ball], steps = b.s.slice();
      if (fpv.where === "back" && fpv.ball === "lob") steps = ["Split step and read the lob over the net player.", "Turn sideways and move back towards the glass with side steps.", "Let the ball come off the back glass, staying about 1 m away from it.", "Hit it as it drops, usually a lob back or a low drive.", "Recover to your defending spot with your partner."];
      if (fpv.where === "net" && fpv.ball === "short") steps[3] = "From the net it is usually an easy ball: step in and put it away, or play it at their feet.";
      $("#fwp-pill").textContent = (fpv.where === "back" && fpv.ball === "lob") ? "Usually 1 to 3 m back" : b.d;
      $("#fwp-h").textContent = b.t;
      $("#fwp-steps").innerHTML = steps.map(function (x) { return "<li>" + x + "</li>"; }).join("");
      $("#fwp-avoid").innerHTML = "<b>Avoid:</b> " + b.a + " " + WH[fpv.where];
      $("#fwp-link").innerHTML = "More: " + lkf(b.l[0], b.l[1]) + " · train it with the " + '<a href="#fwt" style="color:#e8f84a">split-step trainer</a>';
    };
    $$("[data-fwp]", fwpb).forEach(function (g) { choose(g, function (v) { fpv[g.dataset.fwp] = v; fprender(); }); });
    fprender();
  }


  /* ---------- forehand picker (12 Dec 2026) ---------- */
  var fhpb = $("#fhp");
  if (fhpb) {
    var fhv = { h: "hip", w: "bounce", o: "net" };
    var lkh = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var OPP = { back: [[60, 180], [160, 180]], net: [[60, 60], [160, 60]], split: [[60, 60], [160, 180]] };
    var fhcalc = function () {
      var h = fhv.h, w = fhv.w, o = fhv.o, r;
      if (o === "net") {
        if (h === "low" && w === "bounce") r = { n: "Soft, low forehand to their feet", t: "Flat or a little slice, slow", a: "Low over the net, landing at the feet of the net player cross-court", c: [60, 70, 30, 14], y: "Both opponents are at the net and the ball is low, so you cannot hit down. A slow ball that dips at their feet makes them volley up. If it sits up, they will put it away.", l: ["padel-chiquita", "the chiquita"] };
        else r = { n: "Forehand lob", t: "Flat or slightly open face, slow swing", a: "High and deep, landing past the service line, cross-court", c: [60, 190, 34, 16], y: "Both opponents hold the net. A deep lob pushes them back and lets you and your partner take the net. A short lob gives them an easy smash, so aim deep.", l: ["padel-lob", "how to hit a lob"] };
      } else if (o === "back") {
        if (h === "chest") r = { n: "Sliced forehand", t: "Slice, firm wrist", a: "Deep cross-court, staying low after the bounce", c: [60, 175, 34, 18], y: "At chest height topspin is hard to control. Slice keeps the ball low so it does not sit up off their glass.", l: ["padel-volley", "slice and the volley"] };
        else if (h === "hip" && w === "bounce") r = { n: "Flat or light topspin drive", t: "Flat, or a light brush of topspin", a: "Deep cross-court, then move up to the net with your partner", c: [60, 180, 34, 18], y: "An easy ball in front of you with both opponents back is your chance to take the net. Keep the pace controlled: depth matters more than speed.", l: ["positioning", "where to stand at the net"] };
        else if (w === "glass") r = { n: "Flat forehand off the glass", t: "Flat, no topspin", a: "Deep cross-court, well over the net", c: [60, 180, 34, 18], y: "Balls coming off the back glass are hard to put topspin on. Let the ball drop, then push it flat and deep to keep the rally going.", l: ["padel-back-glass", "playing off the back glass"] };
        else r = { n: "Lifted flat forehand", t: "Flat or a little slice, lift the ball", a: "Deep cross-court, 1 m or more over the net", c: [60, 175, 34, 18], y: "From a low ball you have to hit up. Aim for safe height and depth rather than pace.", l: ["padel-chiquita", "low balls"] };
      } else {
        if (h === "chest" || w === "glass") r = { n: "Lob over the net player", t: "Flat or slightly open face", a: "Deep, over the net player, landing past the service line", c: [60, 190, 34, 16], y: "With one opponent at the net and you under some pressure, a deep lob over the net player is the safer choice. Keep it cross-court for more room.", l: ["padel-lob", "how to hit a lob"] };
        else r = { n: "Low forehand to the net player's feet", t: "Flat or light topspin", a: "Low, at the feet of the net player", c: [60, 70, 30, 14], y: "The net player has the least time to react. Keep the ball low so they have to volley up; avoid feeding the player at the back an easy ball.", l: ["padel-tactics", "padel tactics"] };
      }
      return r;
    };
    var fhrender = function () {
      var r = fhcalc();
      $("#fhp-h").textContent = r.n;
      $("#fhp-spec").innerHTML = "<dt>Type</dt><dd>" + r.t + "</dd><dt>Aim</dt><dd>" + r.a + "</dd>";
      $("#fhp-why").textContent = r.y;
      $("#fhp-link").innerHTML = "More: " + lkh(r.l[0], r.l[1]) + " · problems with it? Try the " + '<a href="#fixer" style="color:#e8f84a">fault fixer</a>';
      var t = $("#fhp-t"); t.setAttribute("cx", r.c[0]); t.setAttribute("cy", r.c[1]); t.setAttribute("rx", r.c[2]); t.setAttribute("ry", r.c[3]);
      $("#fhp-opp").innerHTML = OPP[fhv.o].map(function (q) { return '<circle cx="' + q[0] + '" cy="' + q[1] + '" r="8"/>'; }).join("");
    };
    $$("[data-fhp]", fhpb).forEach(function (g) { choose(g, function (v) { fhv[g.dataset.fhp] = v; fhrender(); }); });
    fhrender();
  }

  /* ---------- backhand picker (12 Dec 2026) ---------- */
  var bhpb = $("#bhp");
  if (bhpb) {
    var bhv = { h: "low", w: "bounce", o: "net" };
    var lkb = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var OPB = { back: [[60, 180], [160, 180]], net: [[60, 60], [160, 60]], split: [[60, 180], [160, 60]] };
    var bhcalc = function () {
      var h = bhv.h, w = bhv.w, o = bhv.o;
      if (o === "net") {
        if (h === "low" && w === "bounce") return { n: "Backhand chiquita to their feet", t: "Flat, soft, short block", a: "Low over the net, dipping at the feet of the cross-court net player", c: [160, 70, 30, 14], y: "Both opponents hold the net and the ball is below your waist, so you cannot hit down. A soft flat ball at their feet makes them volley up. Do not slice it: a sliced low ball floats.", l: ["padel-chiquita", "the chiquita"] };
        return { n: "Backhand lob", t: "Slightly open face, slow swing", a: "High and deep, landing past the service line, cross-court", c: [160, 190, 34, 16], y: "Both opponents are at the net and you have no easy ball to attack. A deep lob pushes them back so you and your partner can take the net. Aim deep: a short lob gets smashed.", l: ["padel-lob", "how to hit a lob"] };
      }
      if (o === "back") {
        if (w === "glass" && h === "chest") return { n: "Sliced backhand off the glass", t: "Slice, firm wrist", a: "Deep cross-court, staying low after the bounce", c: [160, 182, 34, 18], y: "The ball has come off the glass and is still above your waist. Slice keeps it low so it does not sit up off their glass. Wait for it to drop if you have time.", l: ["padel-back-glass", "playing off the back glass"] };
        if (w === "glass") return { n: "Flat backhand off the glass", t: "Flat, short swing", a: "Deep cross-court, well over the net", c: [160, 182, 34, 18], y: "Let the ball drop beside your front hip, then push it flat and deep. The glass ball is about getting back into the rally, not winning it.", l: ["padel-back-glass", "playing off the back glass"] };
        if (h === "chest") return { n: "Sliced backhand", t: "Slice, slightly open face", a: "Deep cross-court, or into space towards their back glass", c: [160, 182, 34, 18], y: "Above the waist, slice gives control and keeps the ball low. With both opponents back, a deep slice lets you move up to the net.", l: ["positioning", "where to stand at the net"] };
        return { n: "Flat backhand, lifted deep", t: "Flat, elbow slightly bent", a: "Deep cross-court, 1 m or more over the net", c: [160, 182, 34, 18], y: "Below the waist you have to hit up, so play it flat with safe height and depth, then follow your ball to the net with your partner.", l: ["positioning", "where to stand at the net"] };
      }
      if (h === "chest" || w === "glass") return { n: "Backhand lob over the net player", t: "Slightly open face, slow swing", a: "Deep, over the net player, landing past the service line", c: [160, 190, 34, 16], y: "One opponent is at the net and you are under some pressure. A deep lob over the net player is the safer choice and keeps the ball away from their volley.", l: ["padel-lob", "how to hit a lob"] };
      return { n: "Low flat backhand at the net player's feet", t: "Flat, short block", a: "Low, at the feet of the net player", c: [160, 70, 30, 14], y: "The net player has the least time to react. Keep it low so they have to volley up; avoid feeding the player at the back an easy ball.", l: ["padel-tactics", "padel tactics"] };
    };
    var bhrender = function () {
      var r = bhcalc();
      $("#bhp-h").textContent = r.n;
      $("#bhp-spec").innerHTML = "<dt>Type</dt><dd>" + r.t + "</dd><dt>Aim</dt><dd>" + r.a + "</dd>";
      $("#bhp-why").textContent = r.y;
      $("#bhp-link").innerHTML = "More: " + lkb(r.l[0], r.l[1]) + " · problems with it? Try the " + '<a href="#fixer" style="color:#e8f84a">fault fixer</a>';
      var t = $("#bhp-t"); t.setAttribute("cx", r.c[0]); t.setAttribute("cy", r.c[1]); t.setAttribute("rx", r.c[2]); t.setAttribute("ry", r.c[3]);
      $("#bhp-opp").innerHTML = OPB[bhv.o].map(function (q) { return '<circle cx="' + q[0] + '" cy="' + q[1] + '" r="8"/>'; }).join("");
    };
    $$("[data-bhp]", bhpb).forEach(function (g) { choose(g, function (v) { bhv[g.dataset.bhp] = v; bhrender(); }); });
    bhrender();
  }

  /* ---------- tennis to padel backhand switch helper (27 Dec 2026) ---------- */
  var t2pb = $("#t2p");
  if (t2pb) {
    var t2v = { bh: "t2", p: "glass" };
    var t2lk = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f.replace(/(#|$)/, ".html$1") : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var T2B = {
      t2: { n: "From a two-handed topspin backhand", c: ["Learn a one-handed backhand for wide balls and balls off the glass. Keep two hands only for balls close to your body when you have time.", "Swap the brush-up topspin for a flat backhand below the waist and a slice above it."], k: "Your stable two-handed contact on balls at body height." },
      t1: { n: "From a one-handed topspin backhand", c: ["Move to the continental grip and keep it for every shot, so you never change grip in a rally.", "Cut the big loop: racket back early, no higher than your shoulder, then push through the back of the ball."], k: "Your reach and early shoulder turn: both work well in padel." },
      ts: { n: "From a slice backhand", c: ["Keep your slice for balls above the waist: it is one of the best padel shots.", "Learn the flat backhand for balls below the waist. A sliced low ball floats up for an easy volley."], k: "Your slice. It already stays low off their glass." }
    };
    var T2P = {
      glass: { c: "If the ball bounces past the service line, let it hit the glass. Turn side-on, move forward with it and hit when it drops to about waist height.", d: "\u201cYellow card, red card\u201d (LTA Padel): play points where letting a deep ball bounce without using the glass costs a warning, then the point.", l: ["padel-back-glass", "playing off the back glass"] },
      long: { c: "Take pace off. In padel a hard ball hits their glass and comes back to them. Aim to bounce it well before their back glass.", d: "Cross-court backhand rally: 20 balls each that must bounce between their service line and back glass without touching the glass first.", l: ["padel-lob", "deep lobs that land in"] },
      float: { c: "Close the racket face a little and meet the ball beside your front hip, not late. Below the waist, play it flat, not sliced.", d: "Cross-court rally on the backhand diagonal: count how many in a row you keep below shoulder height on their side.", l: ["padel-chiquita", "low balls to the feet"] },
      net: { c: "At the net, use one hand and block: no backswing, firm wrist, racket out in front. Let the ball's pace do the work.", d: "Volley block drill: a partner feeds from the back, you block 20 backhand volleys deep, then 20 low to the feet.", l: ["padel-volley", "how to volley"] }
    };
    var t2render = function () {
      var b = T2B[t2v.bh], q = T2P[t2v.p];
      $("#t2p-h").textContent = b.n;
      $("#t2p-list").innerHTML = b.c.concat([q.c]).map(function (x) { return "<li>" + x + "</li>"; }).join("");
      $("#t2p-spec").innerHTML = "<dt>Keep</dt><dd>" + b.k + "</dd><dt>First drill</dt><dd>" + q.d + "</dd>";
      $("#t2p-link").innerHTML = "Next: " + t2lk(q.l[0], q.l[1]) + " · check a fault with the " + '<a href="#fixer" style="color:#e8f84a">fault fixer</a>';
    };
    $$("[data-t2p]", t2pb).forEach(function (g) { choose(g, function (v) { t2v[g.dataset.t2p] = v; t2render(); }); });
    t2render();
  }

  /* ---------- middle ball decider ---------- */
  var pcb = $("#pcd");
  if (pcb) {
    var cv2 = { hands: "rr", ball: "low", pos: "net" };
    var pcrender = function () {
      var H = cv2.hands, B = cv2.ball, P = cv2.pos, who, why, call = "Mine", pill = "Rule of thumb";
      var fhMid = { rr: "left", ll: "right", lr: "both", ll2: "none" }[H];
      if (P === "split" && B !== "glass") {
        if (B === "lob") { who = "The player at the back"; why = "The net player can't reach it, so the back player takes it and the net player moves back too, or across if needed."; call = "Switch / yours"; }
        else { who = "The net player, if they can reach it"; why = "Anything the net player can volley comfortably is theirs. Whatever passes them belongs to the player at the back. Then get level again: both up or both back."; }
      } else if (B === "serve") {
        who = "The net player, if it is within reach"; why = "On a return down the middle, the server's partner at the net is closer and should volley it. The server is still moving in and takes what passes."; call = "Mine (net player)";
      } else if (fhMid === "left" || fhMid === "right") {
        var side = fhMid === "left" ? "left-side" : "right-side";
        who = "The " + side + " player";
        why = "The middle is their forehand side" + (B === "lob" ? ", so they can take a middle lob with a bandeja or smash. Exception: if their partner is clearly better placed, the partner calls it early." : (B === "glass" ? ". Off the back glass the forehand has more room to turn and hit." : ". Forehand volleys are usually stronger and easier to aim down the middle."));
      } else if (fhMid === "both") {
        pill = "Agree first"; who = B === "lob" ? "The player with the better overhead" : "The player further forward, or whoever calls first";
        why = "With a lefty on the right, both forehands meet in the middle. That is a strength, but both of you will want it. Agree before the match who takes it, call very early, and the other player covers behind.";
      } else {
        pill = "Agree first"; who = B === "lob" ? "The player with the better backhand overhead" : "The player who is closer, or whoever calls first";
        why = "With a lefty on the left, both backhands meet in the middle, which is the weak spot opponents aim for. Agree a rule before the match and call every middle ball early. Many pairs like this switch sides so both forehands face the middle.";
      }
      $("#pcd-pill").textContent = pill; $("#pcd-pill").className = "pill " + (pill === "Agree first" ? "i" : "b");
      $("#pcd-h").textContent = who; $("#pcd-p").textContent = why + " Call: \"" + call + "\", before the ball crosses the net.";
      $("#pcd-t").innerHTML = "Your pair's own agreed rule always wins. Next: " + lbl("which-side-padel", "left or right side quiz") + " · " + lbl("positioning", "where to stand");
    };
    $$("[data-pcd]", pcb).forEach(function (g) { choose(g, function (v) { cv2[g.dataset.pcd] = v; pcrender(); }); });
    pcrender();
  }

  /* ---------- padel rules quiz ---------- */
  var rqb = $("#rq");
  if (rqb) {
    var rlk = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var qs = $$(".rq-q", rqb), cur = 0, right = 0, done = 0, wrong = [];
    var rqshow = function () {
      $("#rq-h").textContent = right + " / " + done;
      $("#rq-bar").style.width = Math.round(done / qs.length * 100) + "%";
    };
    qs.forEach(function (q, i) {
      $$("button", q).forEach(function (b) {
        b.addEventListener("click", function () {
          if (q.dataset.done) return;
          q.dataset.done = "1"; done++;
          var c = q.dataset.c, ok = b.dataset.v === c;
          $$("button", q).forEach(function (x) {
            x.disabled = true;
            x.style.opacity = "1"; x.style.cursor = "default"; if (x.dataset.v === c) { x.style.background = "#eef9b8"; x.style.borderColor = "#9fb400"; x.style.color = "#0b1530"; x.textContent = "✓ " + x.textContent; }
            else if (x === b) { x.textContent = "✗ " + x.textContent; x.style.borderColor = "#ff9b78"; }
          });
          if (ok) right++; else wrong.push(q.dataset.l);
          var why = $(".rq-why", q); why.hidden = false;
          why.innerHTML = "<strong>" + (ok ? "Right." : "Not quite.") + "</strong> " + why.textContent;
          $("#rq-p").textContent = ok ? "Correct. Read why, then go on." : "That one catches a lot of players. Read why, then go on.";
          $("#rq-t").innerHTML = "Full rule: " + rlk(q.dataset.l, q.dataset.l.replace(/-/g, " "));
          rqshow();
          if (i < qs.length - 1) { $("#rq-next").hidden = false; $("#rq-next").focus(); }
          else {
            var pct = right / qs.length, msg;
            if (pct === 1) msg = "Perfect. You could referee your club's next tournament.";
            else if (pct >= 0.8) msg = "Very good. You know the rules better than most club players.";
            else if (pct >= 0.5) msg = "Not bad. A few rules still trip you up: worth a quick read before your next match.";
            else msg = "Plenty to learn, and that is normal for new players. Start with the rules page below.";
            $("#rq-pill").textContent = "Final score";
            $("#rq-p").textContent = msg;
            var seen = {}, rev = wrong.filter(function (x) { if (seen[x]) return false; seen[x] = 1; return true; });
            $("#rq-t").innerHTML = rev.length ? "Read again: " + rev.map(function (x) { return rlk(x, x.replace(/-/g, " ")); }).join(" · ") : "Next: " + rlk("rules", "all padel rules") + " · " + rlk("golden-point-star-point", "golden point and Star Point");
            $("#rq-copy").hidden = false; $("#rq-again").hidden = false;
          }
        });
      });
    });
    $("#rq-next").addEventListener("click", function () {
      qs[cur].hidden = true; cur++; qs[cur].hidden = false; $("#rq-next").hidden = true;
      var f = $("button", qs[cur]); if (f) f.focus();
    });
    $("#rq-again").addEventListener("click", function () { location.reload(); });
    $("#rq-copy").addEventListener("click", function () {
      var txt = "I scored " + right + "/" + qs.length + " on the padel rules quiz. Can you beat it? " + location.href.split("#")[0];
      try { navigator.clipboard.writeText(txt).then(function () { toast("Score copied"); }, function () { toast(txt); }); } catch (e) { toast(txt); }
    });
    rqshow();
  }

  /* ---------- junior padel planner ---------- */
  var jpb = $("#jp-out");
  if (jpb) {
    var jlk = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var jv = store.get("pgb-jp", { age: "u12", exp: "new", goal: "fun", where: "uk" });
    var jprender = function () {
      var A = jv.age, X = jv.exp, G = jv.goal, W = jv.where;
      var rk = { u8: "Lightest junior racket, well under 300 g", u12: "About 260 to 330 g, round, soft core", u14: "About 300 to 355 g, round or teardrop", u18: "Light adult racket, about 340 to 360 g" }[A];
      var ball = (A === "u8" || (A === "u12" && X === "new")) ? "Foam or low-compression balls" : (A === "u12" ? "Low-compression, moving to normal balls" : "Normal padel balls");
      var sess = A === "u8" ? "30 to 45 minutes" : (A === "u18" && X === "reg" && G !== "fun" ? "60 to 90 minutes" : "About 60 minutes");
      var score = X === "new" ? "Rally scoring, double bounce allowed at first" : (X === "some" ? "Short games to 7 or 11, then normal scoring" : "Normal padel scoring with golden point");
      var freq = G === "fun" ? "Once a week, with friends" : (G === "better" ? "One group lesson plus one play session a week" : "Two or more sessions a week, plus matches");
      var comp;
      if (W === "uk") comp = (X === "new" || G === "fun") ? "LTA Team Challenge at your local venue: fun team matches" : (A === "u8" ? "Club games first; UK junior nationals start at 12U" : "LTA Youth Tour (half-day events, LTA ranking points), then the Junior National Championships (12U to 18U)");
      else if (W === "us") comp = (X === "new" || G === "fun") ? "A club junior programme or clinic" : "USPA junior tournaments once they are match-play ready";
      else comp = (X === "new" || G === "fun") ? "A club junior group" : "Your national federation's junior events; FIP runs international junior tournaments";
      var head = { u8: "Play first, rules later", u12: "Build the rallies", u14: "Learn the walls and the net", u18: "Ready for the full game" }[A];
      var intro = { u8: "At 5 to 7, short, game-based sessions with soft balls matter more than technique.", u12: "At 8 to 11, small groups and mini-rallies build skills fast.", u14: "At 12 to 13, most children can play the full court and start learning the walls.", u18: "At 14 to 17, teenagers can play with adults and enter age-group events." }[A];
      if (G === "comp" && X === "new") intro += " Give them a few months of regular play before the first tournament.";
      $("#jp-h").textContent = head; $("#jp-p").textContent = intro;
      var rows = [["Racket", rk], ["Ball", ball], ["Session", sess], ["Group", "4 to 8 children per coach"], ["Scoring", score], ["How often", freq], ["Next step", comp]];
      $("#jp-spec").innerHTML = rows.map(function (r) { return "<dt>" + r[0] + "</dt><dd>" + r[1] + "</dd>"; }).join("");
      $("#jp-t").innerHTML = "Exact racket weight: " + jlk("padel-racket-for-kids", "junior racket finder") + " · Learn the rules: " + jlk("padel-rules-quiz", "rules quiz");
      store.set("pgb-jp", jv);
    };
    $$("[data-jp]").forEach(function (g) {
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === jv[g.dataset.jp] ? "true" : "false"); });
      choose(g, function (v) { jv[g.dataset.jp] = v; jprender(); });
    });
    $("#jp-copy").addEventListener("click", function () {
      var txt = $("#jp-h").textContent + "\n" + $$("#jp-spec dt").map(function (d) { return d.textContent + ": " + d.nextSibling.textContent; }).join("\n");
      try { navigator.clipboard.writeText(txt).then(function () { toast("Plan copied"); }, function () { toast("Copy failed"); }); } catch (e) { toast("Copy failed"); }
    });
    jprender();
  }

  /* ---------- bandeja fault fixer ---------- */
  var bjb = $("#bjf");
  if (bjb) {
    var BJ = {
      net: ["Ball into the net", "You let it drop too low, or swung straight down like a smash.", "Hit it higher, about eye height, in front of you. Swing forward and across your body, not down."],
      long: ["Ball flies long into their back glass hard", "Too much pace, or the racket face is open and flat.", "Slow the swing, slice under the ball and aim just past their service line. The bandeja is not meant to win the point."],
      short: ["Ball sits up short in the middle", "Hit too softly, or contact too far behind your head.", "Turn sideways earlier so the ball stays in front, and push through towards the target. Aim deep, past the service line."],
      late: ["Always late, ball behind my head", "You face the net and step back too late.", "Turn your body side-on the moment you see the lob, racket up like holding a tray, and move back with side steps."],
      stuck: ["I stay back after the shot", "You watch the ball instead of moving.", "Let the swing carry your weight forward and walk back up to the net, level with your partner."],
      arm: ["It hurts my shoulder or elbow", "You are muscling it with the arm only.", "Use the body turn and keep the swing smooth and slow. If pain lasts, rest and see a physio; check the arm-load tips on padel elbow."]
    };
    var bjrender = function (k) {
      var r = BJ[k];
      $("#bjf-h").textContent = r[0]; $("#bjf-p").innerHTML = "<strong>Why:</strong> " + r[1] + "<br><strong>Fix:</strong> " + r[2];
    };
    choose($("[data-bjf]"), bjrender);
    bjrender("net");
  }

  /* ---------- back glass rebound viewer (simple model) ---------- */
  var rbvb = $("#rbv-svg");
  if (rbvb) {
    var RBP = { lob: { xb: 2, vx: 3.5, vy: 9.5 }, med: { xb: 3.6, vx: 12, vy: 6 }, fast: { xb: 5, vx: 19, vy: 5 } };
    var RBS = { none: { fx: 0.8, e: 0.75 }, top: { fx: 0.9, e: 0.72 }, slice: { fx: 0.8, e: 0.6 } };
    var rbv = { spd: "med", spin: "none" };
    var PX = function (m) { return 40 + m * 75; }, PY = function (h) { return 200 - h * 55; };
    var f1 = function (n) { return (Math.round(n * 10) / 10).toFixed(1).replace(".0", ""); };
    var rbrender = function () {
      var P = RBP[rbv.spd], S = RBS[rbv.spin], g = 9.81, dt = 0.004, i;
      var inPts = [];
      for (var t = 0.6; t >= 0; t -= 0.02) {
        var xi = P.xb + P.vx * t, yi = P.vy * t - 0.5 * g * t * t;
        if (xi <= 7.4 && yi >= 0 && yi <= 3.2) inPts.push(PX(xi).toFixed(1) + " " + PY(yi).toFixed(1));
      }
      inPts.push(PX(P.xb).toFixed(1) + " " + PY(0));
      var x = P.xb, y = 0, vx = -P.vx * S.fx, vy = P.vy * S.e, hit = false, gy = 0;
      var out = [PX(x).toFixed(1) + " " + PY(0)], zs = null, ze = null, maxAfter = 0, x2 = 0;
      for (i = 0; i < 2000; i++) {
        x += vx * dt; vy -= g * dt; y += vy * dt;
        if (!hit && x <= 0) { x = 0; vx = -vx * 0.6; vy *= 0.9; hit = true; gy = y; }
        if (y <= 0 && i > 2) { y = 0; x2 = x; out.push(PX(x).toFixed(1) + " " + PY(0)); break; }
        if (i % 4 === 0) out.push(PX(x).toFixed(1) + " " + PY(y).toFixed(1));
        if (hit) {
          if (y > maxAfter) maxAfter = y;
          if (vy <= 0 && y >= 0.45 && y <= 1.35 && x >= 0.4) { if (zs === null) zs = x; ze = x; }
        }
      }
      $("#rbv-in").setAttribute("d", "M" + inPts.join("L"));
      $("#rbv-out").setAttribute("d", "M" + out.join("L"));
      var b1 = $("#rbv-b1"); b1.setAttribute("cx", PX(P.xb)); b1.setAttribute("cy", PY(0));
      var gc = $("#rbv-g"); gc.setAttribute("cx", PX(0) - 2); gc.setAttribute("cy", PY(gy));
      var b2 = $("#rbv-b2"); b2.setAttribute("cx", PX(x2)); b2.setAttribute("cy", PY(0));
      var zr = $("#rbv-zone");
      if (zs !== null) { var a = Math.min(zs, ze), b = Math.max(zs, ze); zr.setAttribute("x", PX(a)); zr.setAttribute("width", Math.max(6, PX(b) - PX(a))); }
      else { zr.setAttribute("width", 0); }
      var h, p, tip;
      if (zs === null) { h = "It stays below the knee"; p = "In this example the ball never comes up above knee height after the glass. Bend your knees early, keep the racket low and lift it high and deep: a lob is the safe choice."; }
      else {
        var lo = Math.min(zs, ze), hi = Math.max(zs, ze);
        var best = lo + (hi - lo) * 0.6;
        h = "Best contact: about " + f1(best) + " m from the glass";
        p = "The ball hits the glass about " + f1(gy) + " m high, drops between knee and shoulder height " + f1(lo) + " to " + f1(hi) + " m out (green) and would bounce again about " + f1(x2) + " m out. Wait side-on a little closer to the glass than that, then step forward into the ball.";
      }
      if (rbv.spd === "fast") tip = "Fast and flat: it keeps a lot of speed, so give it more room than feels right and use a short, smooth swing.";
      else if (rbv.spd === "lob") tip = "Slow lob: it drops close to the wall. Move in, get low and lift it high and deep.";
      else tip = "Medium ball: about 1 to 1.5 m of space is a good start. Play low to the feet or lob.";
      if (maxAfter > 1.5) tip += " It comes off high: a chance for a bajada if you are set.";
      if (rbv.spin === "slice") tip += " Slice keeps it lower: bend your knees early.";
      if (rbv.spin === "top") tip += " Topspin pushes it further out: start a step further from the glass.";
      $("#rbv-h").textContent = h; $("#rbv-p").textContent = p; $("#rbv-t").textContent = tip;
    };
    $$("[data-rbv]").forEach(function (gr) { choose(gr, function (v) { rbv[gr.dataset.rbv] = v; rbrender(); }); });
    rbrender();
  }

  /* ---------- overhead contact point viewer ---------- */
  var ohcb = $("#ohc");
  if (ohcb && window.OHC) {
    var ohcNames = { bandeja: "Bandeja", vibora: "Víbora", smash: "Flat smash" };
    var ohcRender = function (k) {
      var c = window.OHC[k]; if (!c) return;
      var ball = $("#ohc-ball"), arm = $("#ohc-arm"), fin = $("#ohc-fin");
      if (ball) { ball.setAttribute("cx", c.x + 6); ball.setAttribute("cy", c.y - 3); }
      if (arm) arm.setAttribute("d", "M100 112L" + c.x + " " + c.y);
      if (fin) fin.setAttribute("d", "M" + c.x + " " + c.y + "Q" + (c.x + 10) + " " + Math.round((c.y + c.fy) / 2 + 20) + " " + c.fx + " " + c.fy);
      $("#ohc-h").textContent = ohcNames[k];
      var rows = [["Contact height", c.h], ["Part of the ball", c.ball], ["Swing", c.sw], ["Finish", c.fin], ["Spin", c.sp]];
      $("#ohc-dl").innerHTML = rows.map(function (r) { return "<dt><strong>" + r[0] + "</strong></dt><dd style=\"margin:0 0 8px\">" + r[1] + "</dd>"; }).join("");
    };
    choose($("[data-ohc]"), ohcRender);
    ohcRender("bandeja");
  }

  /* ---------- court surface checker ---------- */
  var csb = $("#cs-out");
  if (csb) {
    var clk = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var cv = store.get("pgb-cs", { where: "out", sand: "some", fib: "dk", cond: "dry" });
    var csrender = function () {
      var name, speed, bounce, sole, tip, why;
      if (cv.fib === "flat") {
        name = "Porous concrete or cement"; speed = "Fast"; bounce = "High and true";
        sole = "Hard-court or hybrid sole, well cushioned"; tip = "The ball comes through quickly off the floor and glass: shorter backswings, and attack high balls.";
        why = "A hard floor with no fibres. Allowed by the rules, now mostly found on older courts.";
      } else {
        var mono = cv.fib === "mono", fibr = cv.fib === "fibr";
        var sc = (cv.sand === "lots" ? 2 : cv.sand === "some" ? 1 : 0) + (mono ? 1 : fibr ? -1 : 0) + (cv.cond === "damp" ? 1 : 0) + (cv.cond === "worn" ? 1 : 0) + (cv.where === "in" ? -0.5 : 0);
        name = (mono ? "Monofilament" : fibr ? "Fibrillated" : "Sand-filled") + " artificial grass" + (cv.sand === "none" ? ", low sand" : cv.sand === "lots" ? ", heavy sand" : "");
        if (sc >= 2.5) { speed = "Slow"; bounce = "Low, can skid"; tip = "Be patient: lob more, play deep and low, and finish at the net. Hard flat hits sit up less here."; }
        else if (sc >= 1) { speed = "Medium"; bounce = "Medium, even"; tip = "A normal club court: mix lobs and low balls to the feet, and use the back glass."; }
        else { speed = "Fast"; bounce = "Higher and livelier"; tip = "Shorter swings and earlier preparation. Smashes and fast balls off the glass come back quicker."; }
        sole = cv.sand === "none" ? "Omni (small studs) or hybrid" : (cv.sand === "lots" ? "Herringbone (zig-zag)" : "Herringbone or hybrid");
        why = mono ? "Straight, separate fibres usually mean a newer monofilament turf: even bounce and good grip." : fibr ? "Flat, split fibres are fibrillated turf: a bit faster and livelier, and it wears sooner." : "Most club courts are sand-filled grass. Look closer at the fibres to narrow it down.";
        if (cv.sand === "lots") why += " Lots of loose sand slows the ball and your feet slide more until it settles.";
        if (cv.sand === "none") why += " Very little sand can mean texturised low-sand turf, or a court that needs topping up.";
      }
      if (cv.cond === "damp") { why += " A damp or just-dried court plays heavy and slow; balls get heavy too."; }
      if (cv.cond === "worn") { why += " Worn, flat fibres make the ball skid or die and bald spots are slippery. Tell the club."; }
      if (cv.where === "out") why += " Outdoors, check rain, cold and wind before you play.";
      $("#cs-h").textContent = name;
      $("#cs-p").textContent = why;
      var rows = [["Speed", speed], ["Bounce", bounce], ["Shoes", sole], ["Tactic", tip]];
      $("#cs-spec").innerHTML = rows.map(function (r) { return "<dt>" + r[0] + "</dt><dd>" + r[1] + "</dd>"; }).join("");
      $("#cs-t").innerHTML = "Shoes: " + clk("padel-shoes", "shoe finder") + " · " + (cv.where === "out" ? "Weather: " + clk("padel-weather", "weather checker") : "Balls: " + clk("padel-balls", "dead ball checker")) + " · Slow court: " + clk("padel-lob", "the lob");
      store.set("pgb-cs", cv);
    };
    $$("[data-cs]").forEach(function (g) {
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === cv[g.dataset.cs] ? "true" : "false"); });
      choose(g, function (v) { cv[g.dataset.cs] = v; csrender(); });
    });
    $("#cs-copy").addEventListener("click", function () {
      var txt = "My padel court: " + $("#cs-h").textContent + "\n" + $$("#cs-spec dt").map(function (d) { return d.textContent + ": " + d.nextSibling.textContent; }).join("\n");
      try { navigator.clipboard.writeText(txt).then(function () { toast("Result copied"); }, function () { toast("Copy failed"); }); } catch (e) { toast("Copy failed"); }
    });
    csrender();
  }

  /* ---------- rest timer (rules page) ---------- */
  var rtb = $("#rt");
  if (rtb) {
    var rtT = null, rtLeft = 0, rac = null, seg = $(".opts", rtb);
    var rbeep = function (f, d) { try { rac = rac || new (window.AudioContext || window.webkitAudioContext)(); var o = rac.createOscillator(), g = rac.createGain(); o.frequency.value = f; o.connect(g); g.connect(rac.destination); g.gain.setValueAtTime(0.2, rac.currentTime); g.gain.exponentialRampToValueAtTime(0.001, rac.currentTime + d); o.start(); o.stop(rac.currentTime + d); } catch (e) {} };
    var fmt = function (n) { return Math.floor(n / 60) + ":" + ("0" + (n % 60)).slice(-2); };
    var rstop = function (msg) { clearInterval(rtT); rtT = null; $("#rt-msg").textContent = msg; };
    choose(seg, function (v) {
      clearInterval(rtT); rtLeft = +v; $("#rt-clock").textContent = fmt(rtLeft); $("#rt-msg").textContent = "Running...";
      rbeep(660, 0.1);
      rtT = setInterval(function () {
        rtLeft--; $("#rt-clock").textContent = fmt(Math.max(0, rtLeft));
        if (rtLeft === 5) rbeep(660, 0.12);
        if (rtLeft <= 0) { rbeep(990, 0.5); rstop("Time! Play the next point."); }
      }, 1000);
    });
    $("#rt-stop").addEventListener("click", function () { $$("button", seg).forEach(function (x) { x.setAttribute("aria-pressed", "false"); }); rstop("Stopped. Pick a break to start."); });
  }

  /* ---------- generic step timer (solo practice, workout) ---------- */
  function pgbStepTimer(px, getSteps, doneName, doneHow) {
    var W = { snd: store.get("pgb-" + px + "-snd", "on"), i: 0, left: 0, run: false }, tick = null, ac = null, lock = null, S = getSteps();
    var fmt = function (s) { s = Math.max(0, Math.ceil(s)); return Math.floor(s / 60) + ":" + ("0" + (s % 60)).slice(-2); };
    var beep = function (f, d) {
      if (W.snd !== "on") return;
      try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); var o = ac.createOscillator(), g = ac.createGain(); o.frequency.value = f; o.connect(g); g.connect(ac.destination); g.gain.setValueAtTime(0.18, ac.currentTime); g.gain.exponentialRampToValueAtTime(0.001, ac.currentTime + d); o.start(); o.stop(ac.currentTime + d); } catch (e) {}
    };
    var wake = function (on) {
      try { if (on && navigator.wakeLock && !lock) navigator.wakeLock.request("screen").then(function (l) { lock = l; l.addEventListener("release", function () { lock = null; }); }, function () {}); else if (!on && lock) { lock.release(); lock = null; } } catch (e) {}
    };
    var list = $("#" + px + "-list"), el = function (k) { return $("#" + px + "-" + k); };
    var total = function () { return S.reduce(function (a, s) { return a + s.t; }, 0); };
    var buildList = function () {
      list.innerHTML = S.map(function (s, n) { return '<li data-n="' + n + '"><b>' + (n + 1) + ". " + s.n + '</b><span class="pill">' + s.ph + '</span><span class="wu-t">' + fmt(s.t) + "</span><p>" + s.d + "</p></li>"; }).join("");
      $$("li", list).forEach(function (li) { li.addEventListener("click", function () { go(+li.dataset.n); }); });
      el("sum").textContent = S.length + " steps · " + Math.round(total() / 60) + " min";
    };
    var render = function () {
      var s = S[W.i], done = 0;
      for (var k = 0; k < W.i; k++) done += S[k].t;
      done += s.t - W.left;
      el("clock").textContent = fmt(W.left);
      el("of").textContent = "Step " + (W.i + 1) + " of " + S.length;
      el("ph").textContent = s.ph; el("name").textContent = s.n; el("how").textContent = s.d;
      el("next").textContent = W.i + 1 < S.length ? "Next: " + S[W.i + 1].n : "Last step. Nearly done!";
      el("arc").setAttribute("stroke-dashoffset", (326.7 * (1 - W.left / s.t)).toFixed(1));
      el("prog").style.width = (done / total() * 100) + "%";
      el("left").textContent = fmt(total() - done) + " left in total";
      el("go").textContent = W.run ? "Pause" : (W.left < s.t || W.i ? "Resume" : "Start");
      $$("li", list).forEach(function (li, n) { li.classList.toggle("on", n === W.i); li.classList.toggle("done", n < W.i); });
      $$("#" + px + "-snd button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === W.snd ? "true" : "false"); });
    };
    var stop = function () { W.run = false; clearInterval(tick); tick = null; wake(false); };
    var finish = function () {
      stop(); beep(880, 0.6);
      el("clock").textContent = "0:00"; el("name").textContent = doneName; el("how").textContent = doneHow;
      el("next").textContent = ""; el("prog").style.width = "100%"; el("left").textContent = ""; el("go").textContent = "Start again";
      $$("li", list).forEach(function (li) { li.classList.remove("on"); li.classList.add("done"); });
      W.i = 0; W.left = S[0].t; W.end = true;
    };
    var go = function (n) { W.end = false; W.i = Math.max(0, Math.min(S.length - 1, n)); W.left = S[W.i].t; W.last = Date.now(); render(); };
    var step = function () {
      var now = Date.now(); W.left -= (now - W.last) / 1000; W.last = now;
      var c = Math.ceil(W.left);
      if (c !== W.shown && c <= 3 && c > 0) beep(660, 0.12);
      W.shown = c;
      if (W.left <= 0) { if (W.i + 1 >= S.length) return finish(); beep(990, 0.35); go(W.i + 1); return; }
      render();
    };
    el("go").addEventListener("click", function () {
      if (W.run) { stop(); render(); return; }
      if (W.end) go(0);
      W.run = true; W.last = Date.now(); beep(990, 0.2); wake(true); tick = setInterval(step, 250); render();
    });
    el("skip").addEventListener("click", function () { if (W.i + 1 >= S.length) finish(); else go(W.i + 1); });
    el("back").addEventListener("click", function () { go(W.left < S[W.i].t - 2 ? W.i : W.i - 1); });
    $$("#" + px + "-snd button").forEach(function (b) { b.addEventListener("click", function () { W.snd = b.dataset.v; store.set("pgb-" + px + "-snd", W.snd); render(); }); });
    document.addEventListener("visibilitychange", function () { if (!document.hidden && W.run) wake(true); });
    buildList(); go(0);
    return { reload: function () { stop(); S = getSteps(); buildList(); go(0); } };
  }
  function pgbSegSet(px, keys, st, onChange) {
    keys.forEach(function (k) {
      var g = $("#" + px + "-" + k); if (!g) return;
      var mark = function () { $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === st[k] ? "true" : "false"); }); };
      $$("button", g).forEach(function (b) { b.addEventListener("click", function () { if (st[k] === b.dataset.v) return; st[k] = b.dataset.v; mark(); onChange(); }); });
      mark();
    });
  }
  function pgbRR(items, tagOf) {
    var groups = {}, order = [], out = [];
    items.forEach(function (x) { var t = tagOf(x); if (!groups[t]) { groups[t] = []; order.push(t); } groups[t].push(x); });
    var more = true;
    while (more) { more = false; order.forEach(function (t) { if (groups[t].length) { out.push(groups[t].shift()); more = true; } }); }
    return out;
  }

  /* ---------- solo practice planner ---------- */
  if ($("#sp") && window.SP) (function () {
    var st = store.get("pgb-sp", { where: "c", focus: "all", len: "20" });
    var build = function () {
      var L = +st.len * 60, warm = Object.assign({}, window.SP.warm, { t: st.len === "10" ? 120 : 180 }), cool = Object.assign({}, window.SP.cool, { t: st.len === "10" ? 60 : 120 });
      var budget = L - warm.t - cool.t;
      var cand = window.SP.pool.filter(function (d) { return d.w.indexOf(st.where) >= 0; });
      var has = function (d, t) { return (" " + d.f + " ").indexOf(" " + t + " ") >= 0; };
      var ordered;
      if (st.focus === "all") ordered = pgbRR(cand, function (d) { return d.ph; });
      else ordered = cand.filter(function (d) { return has(d, st.focus); }).concat(pgbRR(cand.filter(function (d) { return !has(d, st.focus); }), function (d) { return d.ph; }));
      var pick = [], used = 0, pass = 0;
      while (used < budget - 45 && pass < 3) {
        ordered.forEach(function (d) {
          if (used + d.t <= budget) { pick.push(pass ? Object.assign({}, d, { n: d.n + " (again)" }) : d); used += d.t; }
        });
        pass++;
      }
      if (pick.length && budget - used > 0) pick[pick.length - 1] = Object.assign({}, pick[pick.length - 1], { t: pick[pick.length - 1].t + (budget - used) });
      if (st.focus !== "all") {
        var foc = pick.filter(function (d) { return has(d, st.focus); });
        if (!foc.length) pick.unshift({ n: "Tip: this focus needs a court or wall", ph: "Note", t: 15, d: "There are no drills for this focus in a home space, so the session mixes ball control, shadow swings and footwork instead.", w: "cwh", f: "" });
      }
      store.set("pgb-sp", st);
      return [warm].concat(pick, [cool]);
    };
    var T = pgbStepTimer("sp", build, "Session done. Nice work!", "Write down your best wall rally or serve score, and try to beat it next time.");
    pgbSegSet("sp", ["where", "focus", "len"], st, function () { T.reload(); });
  })();

  /* ---------- padel workout builder ---------- */
  if ($("#wo") && window.WO) (function () {
    var st = store.get("pgb-wo", { kit: "h", focus: "all", len: "25", lvl: "new" });
    var build = function () {
      var work = st.lvl === "reg" ? 45 : 40, rest = 60 - work;
      var plan = { "15": [5, 2], "25": [6, 3], "35": [7, 4] }[st.len] || [6, 3], N = plan[0], R = plan[1];
      var cand = window.WO.pool.filter(function (x) { return x.k.indexOf(st.kit) >= 0; });
      var has = function (x, t) { return (" " + x.f + " ").indexOf(" " + t + " ") >= 0; };
      var ordered = st.focus === "all" ? pgbRR(cand, function (x) { return x.f.split(" ")[0]; }) :
        cand.filter(function (x) { return has(x, st.focus); }).concat(pgbRR(cand.filter(function (x) { return !has(x, st.focus); }), function (x) { return x.f.split(" ")[0]; }));
      if (st.focus !== "all") { var f = ordered.filter(function (x) { return has(x, st.focus); }).slice(0, N - 1), o = ordered.filter(function (x) { return !has(x, st.focus); }); ordered = f.concat(o); }
      var ex = ordered.slice(0, N);
      var S = [{ n: "Warm up: march, arm circles, easy squats", ph: "Warm up", t: 180, d: "March or jog on the spot, big arm circles both ways, trunk turns, then 10 slow half squats and 5 lunges each leg." }];
      for (var r = 0; r < R; r++) {
        ex.forEach(function (x, i) {
          S.push({ n: x.n + (R > 1 ? " · round " + (r + 1) + " of " + R : ""), ph: x.ph, t: work, d: x.d });
          var last = i === ex.length - 1;
          if (!last) S.push({ n: "Rest", ph: "Rest", t: rest, d: "Breathe. Next: " + ex[i + 1].n + "." });
          else if (r < R - 1) S.push({ n: "Round rest", ph: "Rest", t: 60, d: "Drink some water. Next round starts with " + ex[0].n + "." });
        });
      }
      S.push({ n: "Stretch: calves, thighs, hips, forearm", ph: "Cool down", t: 120, d: "Slow, held stretches of 20 to 30 seconds. The full routine is on the cool-down timer page." });
      store.set("pgb-wo", st);
      return S;
    };
    var T = pgbStepTimer("wo", build, "Workout done. Great job!", "Two sessions a week is the target. Next time add a few reps, or a little weight when 12 clean reps feel easy.");
    pgbSegSet("wo", ["kit", "focus", "len", "lvl"], st, function () { T.reload(); });
  })();


  /* ---------- backhand fault fixer ---------- */
  if ($("#pbh-out")) pgbPicker("pbh", "pgb-pbh", { prob: "float", where: "back", hands: "one", bg: "new" }, function (v) {
    var P = {
      float: ["It floats up", "A floating backhand gives the net pair an easy volley or smash. It nearly always comes from an open face or hitting late, under the ball.", ["Close the racket face a little, so it points slightly down at contact.", "Meet the ball in front of your front foot, not next to your body.", "Aim low over the net and cross-court, away from the net player."], "Slightly closed face"],
      net: ["Into the net", "Backhands in the net come from letting the ball drop too low, a face that is too closed or stopping the swing at contact.", ["Bend your knees and get down to the ball instead of dropping the racket head.", "Keep a smooth swing through contact; do not slow down.", "Give yourself a safety margin over the net, then let the ball drop."], "Get low, swing through"],
      late: ["Late or cramped", "If you turn only when the ball arrives, it gets too close to your body and you hit it late.", ["Turn your shoulders as soon as you know it is a backhand, free hand on the throat.", "Keep the backswing short, no higher than your shoulder.", "Split step as they hit, then small steps to keep the ball at your side."], "Early turn, short backswing"],
      glass: ["Missed off the back glass", "Glass backhands go wrong when you stay too close to the wall or hit the ball on the way up.", ["Follow the ball to the glass and turn sideways as soon as it passes you.", "Move towards the net with it so it comes back to the side of your body.", "Wait until it drops to about waist height, then play a short, deep, safe ball."], "Move with it, let it drop"],
      weak: ["No depth or pace", "A short, slow backhand usually means an arm-only hit with no step and a slowing racket.", ["Step across with the front foot so your weight moves into the ball.", "Keep the wrist firm and the swing smooth all the way to the target.", "Against a pair at the net, lob over them instead of forcing pace."], "Step in, firm wrist"],
      arm: ["Sore elbow or wrist", "Backhand pain often comes from reaching with the arm, a floppy wrist or a racket that is too heavy or head-heavy.", ["Move your feet so you never stretch for the ball with a straight arm.", "Keep the wrist firm and let the shoulder turn drive the swing.", "Check your racket weight and balance, and see a doctor or physio if pain lasts."], "Feet first, firm wrist"]
    };
    var W = { back: "Off the bounce at the back: only if it bounced before the service line. After the line, let the glass play it.", glass: "After the glass: be patient. You are trying to get back into the point, so deep and safe beats hard.", net: "At the net: keep the backhand volley short, a punch or block with the face slightly open, and no backswing at all." };
    var H;
    if (v.where === "net") H = "One hand: volleys are faster one-handed.";
    else if (v.prob === "glass") H = v.hands === "two" ? "Try one hand off the glass: it reaches further when the ball comes back close to the wall." : "One hand: it reaches further off the glass.";
    else if (v.hands === "two" || v.bg === "t2") H = "Two hands is fine on balls close to you when you have time. Switch to one hand when you must reach or play off the wall.";
    else H = "One hand, the usual padel backhand.";
    var B = { new: "New to racket sports: rally slowly on the backhand diagonal before you add pace.", t2: "From tennis (two hands): keep it for slow balls close to the body, but learn a one-handed slice for the glass and the net.", t1: "From tennis (one hand): drop the big backswing and the topspin. Shorter, flatter and a little slice wins more padel points." };
    var p = P[v.prob] || P.float;
    $("#pbh-h").textContent = p[0];
    $("#pbh-p").textContent = p[1];
    $("#pbh-fix").innerHTML = p[2].concat([W[v.where] || W.back]).map(function (f) { return "<li>" + f + "</li>"; }).join("");
    pgbSpec("#pbh-spec", [["Key idea", p[3]], ["Grip", "Continental"], ["Hands", H], ["For you", B[v.bg] || B.new]]);
    $("#pbh-t").innerHTML = (v.prob === "arm" ? "Arm: " + pgbLk("padel-elbow", "padel elbow check") + " · Weight: " + pgbLk("padel-racket-weight", "weight calculator") : "Glass: " + pgbLk("padel-back-glass", "back glass guide") + " · Forehand: " + pgbLk("padel-forehand", "forehand fixer")) + " · More: " + pgbLk("fix-my-padel", "fix my padel");
  });

  /* ---------- padel team generator ---------- */
  (function () {
    var out = $("#tg-out"), ta = $("#tg-names");
    if (!out || !ta) return;
    var courtsEl = $("#tg-courts"), err = $("#tg-err"), cnt = $("#tg-count"), last = null;
    var st = store.get("pgb-tg", { mode: "bal", names: "", courts: 2 });
    ta.value = st.names || ""; courtsEl.value = st.courts || 2;
    $$("[data-tg] button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === st.mode ? "true" : "false"); });
    choose($("[data-tg=mode]"), function (v) { st.mode = v; save(); if (last) run(); });
    function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
    function save() { st.names = ta.value; st.courts = +courtsEl.value || 1; store.set("pgb-tg", st); }
    function parse() {
      var ps = [];
      ta.value.split(/\n/).forEach(function (l) {
        l = l.trim(); if (!l) return;
        var m = l.match(/^(.*?)[,;\t ]+(\d+(?:[.,]\d+)?)$/), lv = null, nm = l;
        if (m && m[1].trim()) { nm = m[1].trim(); lv = parseFloat(m[2].replace(",", ".")); if (!(lv >= 0 && lv <= 10)) lv = null; }
        ps.push({ n: nm, l: lv });
      });
      var has = ps.filter(function (p) { return p.l !== null; });
      var avg = has.length ? has.reduce(function (a, p) { return a + p.l; }, 0) / has.length : 3;
      ps.forEach(function (p) { p.g = p.l === null; if (p.g) p.l = Math.round(avg * 2) / 2; });
      return ps;
    }
    function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
    function count() { var n = parse().length; cnt.textContent = n ? n + " player" + (n === 1 ? "" : "s") + (n >= 4 ? " · " + Math.floor(n / 4) + " full court" + (Math.floor(n / 4) === 1 ? "" : "s") + (n % 4 ? ", " + (n % 4) + " extra" : "") : "") : ""; }
    function run() {
      save(); var ps = parse(), courts = Math.max(1, Math.min(12, +courtsEl.value || 1));
      if (ps.length < 4) { err.textContent = "Add at least 4 players."; return; }
      err.textContent = "";
      var slots = Math.min(Math.floor(ps.length / 4), courts) * 4, play, rest;
      if (st.mode === "rnd") { shuffle(ps); play = ps.slice(0, slots); rest = ps.slice(slots); }
      else {
        // who sits out: random, but rest spread fairly by drawing from a shuffled list
        shuffle(ps); rest = ps.slice(slots); play = ps.slice(0, slots);
        play.forEach(function (p) { p.k = p.l + (Math.random() - 0.5) * 0.6; });
        play.sort(function (a, b) { return b.k - a.k; });
      }
      var pairs = [];
      if (st.mode === "rnd") for (var i = 0; i < play.length; i += 2) pairs.push([play[i], play[i + 1]]);
      else for (var j = 0; j < play.length / 2; j++) pairs.push([play[j], play[play.length - 1 - j]]);
      pairs.forEach(function (p) { p.t = p[0].l + p[1].l; });
      if (st.mode !== "rnd") pairs.sort(function (a, b) { return b.t - a.t; }); else shuffle(pairs);
      var matches = [];
      for (var k = 0; k < pairs.length; k += 2) matches.push([pairs[k], pairs[k + 1]]);
      last = { matches: matches, rest: rest };
      var anyLv = ps.some(function (p) { return !p.g; });
      var h = "<h2>Teams</h2>";
      matches.forEach(function (m, c) {
        var gap = Math.abs(m[0].t - m[1].t);
        h += '<div style="margin:10px 0;padding:12px 14px;border-radius:14px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.22)"><span class="pill b">Court ' + (c + 1) + "</span>" +
          '<p style="margin:8px 0 2px"><strong>' + esc(m[0][0].n) + " &amp; " + esc(m[0][1].n) + "</strong></p><p class=\"muted\" style=\"margin:0\">v</p>" +
          '<p style="margin:2px 0 6px"><strong>' + esc(m[1][0].n) + " &amp; " + esc(m[1][1].n) + "</strong></p>" +
          (anyLv && st.mode !== "rnd" ? '<p style="margin:0;font-size:.85rem;opacity:.8">Pair levels ' + m[0].t.toFixed(1) + " v " + m[1].t.toFixed(1) + (gap <= 1 ? " · close match" : " · gap " + gap.toFixed(1)) + "</p>" : "") + "</div>";
      });
      if (rest.length) h += "<p><strong>Sit out first:</strong> " + rest.map(function (p) { return esc(p.n); }).join(", ") + ". Swap in after a set; press Draw again for the next round.</p>";
      if (ps.length > courts * 4 && ps.length >= 4 && Math.floor(ps.length / 4) > courts) h += '<p class="muted" style="font-size:.85rem">More players than court places: add a court or rotate.</p>';
      h += '<p class="muted" style="font-size:.85rem">Next: ' + pgbLk("americano", "Americano") + " · " + pgbLk("round-robin", "round robin") + " · " + pgbLk("king-of-the-court", "King of the Court") + "</p>";
      out.innerHTML = h;
    }
    function text() {
      if (!last) return "";
      var t = "Padel teams\n";
      last.matches.forEach(function (m, c) { t += "Court " + (c + 1) + ": " + m[0][0].n + " & " + m[0][1].n + " v " + m[1][0].n + " & " + m[1][1].n + "\n"; });
      if (last.rest.length) t += "Sit out first: " + last.rest.map(function (p) { return p.n; }).join(", ") + "\n";
      return t + "Made with padelglassbox.com/padel-team-generator";
    }
    ta.addEventListener("input", function () { count(); save(); });
    courtsEl.addEventListener("change", save);
    $("#tg-go").addEventListener("click", run);
    $("#tg-again").addEventListener("click", run);
    $("#tg-demo").addEventListener("click", function () { ta.value = "Sam, 4\nPriya, 3.5\nOmar, 2\nLucia, 5\nBen, 3\nAisha, 4.5\nTom, 2.5\nNoor, 3"; count(); run(); });
    $("#tg-copy").addEventListener("click", function () {
      var t = text(); if (!t) { toast("Make the teams first"); return; }
      try { navigator.clipboard.writeText(t).then(function () { toast("Teams copied"); }, function () { toast("Copy failed"); }); } catch (e) { toast("Copy failed"); }
    });
    count(); if (parse().length >= 4) run();
  })();

  /* ---------- benefits: weekly activity check ---------- */
  if ($("#bn-out")) pgbPicker("bn", "pgb-bn", { n: "2", len: "90", int: "mod", str: "0" }, function (v) {
    var share = { easy: 0.6, mod: 0.75, hard: 0.85 }[v.int] || 0.75;
    var court = (+v.n) * (+v.len), act = Math.round(court * share), eq = v.int === "hard" ? act * 2 : act;
    var pct = Math.min(97, eq / 300 * 100);
    var met = eq >= 150, str = +v.str >= 2;
    $("#bn-h").textContent = met && str ? "Guideline met, both parts" : (met ? "Activity met, add strength" : "Not there yet");
    $("#bn-dot").style.left = Math.max(3, pct) + "%";
    var need = Math.max(0, 150 - eq);
    $("#bn-p").textContent = met ? ("Your padel gives about " + eq + " moderate-equivalent minutes a week" + (eq >= 300 ? ", at the top of the range the WHO links with extra benefit." : ". Going towards 300 minutes adds more benefit.")) + (str ? "" : " The WHO also asks for muscle-strengthening on 2 days a week.") : "You are about " + need + " minutes short. One more session, a longer booking or a brisk walk on other days would close the gap.";
    pgbSpec("#bn-spec", [["Court time", court + " min a week"], ["Active time (estimate)", act + " min"], ["Counts as", eq + " moderate min" + (v.int === "hard" ? " (vigorous x2)" : "")], ["Strength days", v.str === "2" ? "2+ (met)" : v.str + " of 2"]]);
    $("#bn-t").innerHTML = "Calories: " + pgbLk("padel-calories", "calories calculator") + " · Strength: " + pgbLk("padel-workout", "workout builder") + " · Safety: " + pgbLk("padel-injuries", "injury prevention");
  });

  /* ---------- padel league: divisions, fixtures, table, promotion ---------- */
  (function () {
    var root = $("#lg-setup"); if (!root || !$("#lg-divs")) return;
    var ta = $("#lg-names"), err = $("#lg-err"), live = $("#lg-live"), box = $("#lg-divs");
    var cfg = store.get("pgb-lg-cfg", { size: "5", legs: "1", pts: "4321", move: "1" });
    var L = store.get("pgb-lg", null);
    function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
    function names() { return ta.value.split("\n").map(function (s) { return s.trim(); }).filter(Boolean); }
    function count() { var n = names().length; $("#lg-count").textContent = n ? n + " pairs" : ""; }
    function sync() { $$("[data-lg] button", root).forEach(function (b) { b.setAttribute("aria-pressed", String(cfg[b.parentNode.dataset.lg] === b.dataset.v)); }); }
    $$("[data-lg]", root).forEach(function (g) { choose(g, function (v) { cfg[g.dataset.lg] = v; store.set("pgb-lg-cfg", cfg); }); });
    function split(list, size) {
      var d = Math.max(1, Math.round(list.length / size)); while (d > 1 && Math.floor(list.length / d) < 3) d--;
      var out = [], base = Math.floor(list.length / d), extra = list.length % d, i = 0;
      for (var k = 0; k < d; k++) { var s = base + (k < extra ? 1 : 0); out.push(list.slice(i, i + s)); i += s; }
      return out;
    }
    function rounds(n, legs) {
      var ids = []; for (var i = 0; i < n; i++) ids.push(i); if (n % 2) ids.push(-1);
      var m = ids.length, R = [];
      for (var r = 0; r < m - 1; r++) {
        var wk = [];
        for (var j = 0; j < m / 2; j++) { var a = ids[j], b = ids[m - 1 - j]; if (a >= 0 && b >= 0) wk.push(r % 2 ? [b, a] : [a, b]); }
        R.push(wk); ids.splice(1, 0, ids.pop());
      }
      if (legs === "2") R = R.concat(R.map(function (wk) { return wk.map(function (p) { return [p[1], p[0]]; }); }));
      return R;
    }
    function build(list, season) {
      var divs = split(list, +cfg.size).map(function (ps) { return { p: ps, w: rounds(ps.length, cfg.legs), s: {} }; });
      return { cfg: JSON.parse(JSON.stringify(cfg)), season: season || 1, divs: divs };
    }
    function parse(t) {
      var sets = (t || "").match(/\d+\s*[-:]\s*\d+/g); if (!sets) return null;
      var r = { a: 0, b: 0, ga: 0, gb: 0 };
      sets.forEach(function (s) { var x = s.split(/[-:]/).map(function (n) { return +n.trim(); }); if (x[0] === x[1]) return; if (x[0] > x[1]) r.a++; else r.b++; r.ga += x[0]; r.gb += x[1]; });
      return r.a + r.b ? r : null;
    }
    function pts(w, l, sys) {
      if (w === l) return sys === "3" ? [1, 1] : [2, 2];
      if (sys === "3") return [3, 0];
      return [l === 0 ? 4 : 3, l === 0 ? 1 : 2];
    }
    function table(d) {
      var T = d.p.map(function (n, i) { return { i: i, n: n, P: 0, W: 0, L: 0, sf: 0, sa: 0, gf: 0, ga: 0, pt: 0 }; });
      d.w.forEach(function (wk, wi) { wk.forEach(function (m, mi) {
        var r = parse(d.s[wi + "-" + mi]); if (!r) return;
        var A = T[m[0]], B = T[m[1]], hi = Math.max(r.a, r.b), lo = Math.min(r.a, r.b), p = pts(hi, lo, L.cfg.pts);
        A.P++; B.P++; A.sf += r.a; A.sa += r.b; B.sf += r.b; B.sa += r.a; A.gf += r.ga; A.ga += r.gb; B.gf += r.gb; B.ga += r.ga;
        if (r.a > r.b) { A.W++; B.L++; A.pt += p[0]; B.pt += p[1]; } else if (r.b > r.a) { B.W++; A.L++; B.pt += p[0]; A.pt += p[1]; } else { A.pt += p[0]; B.pt += p[1]; }
      }); });
      return T.sort(function (x, y) { return y.pt - x.pt || (y.sf - y.sa) - (x.sf - x.sa) || (y.gf - y.ga) - (x.gf - x.ga) || y.gf - x.gf || x.i - y.i; });
    }
    function moveN(d) { return Math.min(+L.cfg.move, Math.floor(d.p.length / 2) - 1 || 1); }
    function tblHtml(d, k) {
      var T = table(d), n = moveN(d), last = L.divs.length - 1, any = T.some(function (r) { return r.P > 0; });
      var h = '<div style="overflow-x:auto"><table class="mt mt-plain"><thead><tr><th scope="col">#</th><th scope="col">Pair</th><th scope="col">P</th><th scope="col">W</th><th scope="col">L</th><th scope="col">Sets +/-</th><th scope="col">Games +/-</th><th scope="col">Pts</th></tr></thead><tbody>';
      T.forEach(function (r, i) {
        var tag = "";
        if (any && k > 0 && i < n) tag = ' <span class="pill b" style="font-size:.7rem">up</span>';
        if (any && k < last && i >= T.length - n) tag = ' <span class="pill" style="font-size:.7rem">down</span>';
        if (any && k === 0 && i === 0) tag = ' <span class="pill b" style="font-size:.7rem">top</span>';
        var sd = r.sf - r.sa, gd = r.gf - r.ga;
        h += "<tr><td>" + (i + 1) + "</td><td>" + esc(r.n) + tag + "</td><td>" + r.P + "</td><td>" + r.W + "</td><td>" + r.L + "</td><td>" + (sd > 0 ? "+" : "") + sd + "</td><td>" + (gd > 0 ? "+" : "") + gd + "</td><td><strong>" + r.pt + "</strong></td></tr>";
      });
      return h + "</tbody></table></div>";
    }
    function draw() {
      if (!L) { live.hidden = true; root.hidden = false; return; }
      root.hidden = true; live.hidden = false;
      var played = 0, total = 0;
      var h = "";
      L.divs.forEach(function (d, k) {
        h += '<div class="card" style="margin-top:14px" data-div="' + k + '"><h2 style="font-size:1.3rem">Division ' + (k + 1) + '</h2><div class="lg-tbl">' + tblHtml(d, k) + "</div>";
        d.w.forEach(function (wk, wi) {
          h += '<h3 style="margin:16px 0 6px;font-size:1rem">Week ' + (wi + 1) + "</h3>";
          if (!wk.length) h += '<p class="muted">No match.</p>';
          wk.forEach(function (m, mi) {
            var key = wi + "-" + mi, v = d.s[key] || ""; total++; if (parse(v)) played++;
            h += '<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:6px 0"><span style="flex:1 1 220px">' + esc(d.p[m[0]]) + " <span class=\"muted\">v</span> " + esc(d.p[m[1]]) + '</span><input class="search" style="flex:0 1 160px;min-width:0;margin:0;padding:8px 10px" data-k="' + key + '" value="' + esc(v) + '" placeholder="6-4 3-6 10-7" aria-label="Score: ' + esc(d.p[m[0]]) + " v " + esc(d.p[m[1]]) + '" inputmode="text"></div>';
          });
          var rest = d.p.length % 2 ? d.p.filter(function (_, i) { return !wk.some(function (m) { return m[0] === i || m[1] === i; }); }) : [];
          if (rest.length) h += '<p class="muted" style="margin:2px 0;font-size:.85rem">Rest week: ' + esc(rest.join(", ")) + "</p>";
        });
        h += "</div>";
      });
      box.innerHTML = h;
      var weeks = Math.max.apply(null, L.divs.map(function (d) { return d.w.length; }));
      $("#lg-sum").textContent = "Season " + L.season + " · " + L.divs.length + " division" + (L.divs.length > 1 ? "s" : "") + " · " + weeks + " weeks · " + played + "/" + total + " played";
      $$("input[data-k]", box).forEach(function (inp) {
        inp.addEventListener("input", function () {
          var k = +inp.closest("[data-div]").dataset.div, d = L.divs[k];
          d.s[inp.dataset.k] = inp.value; store.set("pgb-lg", L);
          inp.closest("[data-div]").querySelector(".lg-tbl").innerHTML = tblHtml(d, k);
          var pl = 0, tt = 0; L.divs.forEach(function (dd) { dd.w.forEach(function (wk, wi) { wk.forEach(function (m, mi) { tt++; if (parse(dd.s[wi + "-" + mi])) pl++; }); }); });
          $("#lg-sum").textContent = "Season " + L.season + " · " + L.divs.length + " division" + (L.divs.length > 1 ? "s" : "") + " · " + weeks + " weeks · " + pl + "/" + tt + " played";
        });
      });
    }
    $("#lg-start").addEventListener("click", function () {
      var n = names();
      if (n.length < 4) { err.textContent = "Add at least 4 pairs, one per line."; return; }
      if (n.length > 36) { err.textContent = "Up to 36 pairs, please."; return; }
      err.textContent = ""; L = build(n, 1); store.set("pgb-lg", L); draw(); window.scrollTo(0, live.offsetTop - 80);
    });
    $("#lg-demo").addEventListener("click", function () {
      ta.value = "Sam & Priya\nOmar & Lucia\nBen & Aisha\nTom & Noor\nLeo & Mia\nRaj & Ella\nKai & Zoe\nDan & Fatima\nJon & Ines\nAli & Grace"; count();
    });
    $("#lg-new").addEventListener("click", function () { if (!confirm("Start a new league? This clears the current one on this device.")) return; L = null; store.set("pgb-lg", null); draw(); });
    $("#lg-next").addEventListener("click", function () {
      var tabs = L.divs.map(function (d) { return table(d).map(function (r) { return r.n; }); });
      for (var k = 0; k < tabs.length - 1; k++) {
        var n = Math.min(moveN(L.divs[k]), moveN(L.divs[k + 1])), up = tabs[k + 1].splice(0, n), down = tabs[k].splice(tabs[k].length - n, n);
        tabs[k] = tabs[k].concat(up); tabs[k + 1] = down.concat(tabs[k + 1]);
      }
      var season = L.season + 1, old = cfg; cfg = L.cfg;
      var nl = { cfg: L.cfg, season: season, divs: tabs.map(function (ps) { return { p: ps, w: rounds(ps.length, L.cfg.legs), s: {} }; }) };
      cfg = old; L = nl; store.set("pgb-lg", L); draw(); toast("Season " + season + " ready");
    });
    $("#lg-copy").addEventListener("click", function () {
      var t = "Padel league, season " + L.season + "\n";
      L.divs.forEach(function (d, k) { t += "\nDivision " + (k + 1) + "\n"; table(d).forEach(function (r, i) { t += (i + 1) + ". " + r.n + " " + r.pt + " pts (P" + r.P + " W" + r.W + ")\n"; }); });
      t += "\nMade with padelglassbox.com/padel-league";
      try { navigator.clipboard.writeText(t).then(function () { toast("Tables copied"); }, function () { toast("Copy failed"); }); } catch (e) { toast("Copy failed"); }
    });
    ta.addEventListener("input", count);
    sync(); count(); draw();
  })();

  /* ---------- padel match length calculator ---------- */
  (function () {
    var root = $("#ml"), out = $("#ml-out"); if (!root || !out) return;
    var cfg = store.get("pgb-ml", { fmt: "3", deuce: "gp", lvl: "club", even: "even", warm: "5" });
    $$("[data-ml]", root).forEach(function (g) {
      var k = g.dataset.ml;
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === cfg[k] ? "true" : "false"); });
      choose(g, function (v) { cfg[k] = v; store.set("pgb-ml", cfg); calc(); });
    });
    var seed = 7;
    function rnd() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
    function game(p, deuce) {
      var a = 0, b = 0, d = 0;
      for (;;) {
        if (rnd() < p) a++; else b++;
        if (a >= 3 && b >= 3 && a === b) {
          d++;
          if (deuce === "gp" || (deuce === "star" && d >= 3)) return [rnd() < p ? 1 : 0, a + b + 1];
        }
        if (a >= 4 && a - b >= 2) return [1, a + b];
        if (b >= 4 && b - a >= 2) return [0, a + b];
      }
    }
    function tb(pA, pB, to) {
      var a = 0, b = 0, n = 0;
      for (;;) {
        var p = (Math.floor((n + 1) / 2) % 2 === 0) ? pA : 1 - pB;
        if (rnd() < p) a++; else b++;
        n++;
        if ((a >= to || b >= to) && Math.abs(a - b) >= 2) return [a > b ? 1 : 0, n];
      }
    }
    function match(fmt, deuce, pA, pB, pt) {
      var sets = [0, 0], pts = 0, games = 0, rest = 0, setsn = 0, srv = 0, need = fmt === "1" ? 1 : 2;
      while (Math.max(sets[0], sets[1]) < need) {
        if (setsn > 0) rest += 120;
        if (fmt === "stb" && sets[0] === 1 && sets[1] === 1) { var t = tb(pA, pB, 10); pts += t[1]; sets[t[0] ? 0 : 1]++; setsn++; continue; }
        var g = [0, 0], gi = 0;
        for (;;) {
          if (g[0] === 6 && g[1] === 6) { var r = tb(pA, pB, 7); pts += r[1]; g[r[0] ? 0 : 1]++; games++; break; }
          var w = game(srv === 0 ? pA : pB, deuce); pts += w[1]; games++; gi++;
          var win = srv === 0 ? (w[0] ? 0 : 1) : (w[0] ? 1 : 0);
          g[win]++; srv = 1 - srv;
          if ((Math.max(g[0], g[1]) >= 6 && Math.abs(g[0] - g[1]) >= 2) || Math.max(g[0], g[1]) === 7) break;
          if (gi % 2 === 1 && gi > 1) rest += 90;
        }
        sets[g[0] > g[1] ? 0 : 1]++; setsn++;
      }
      return [(pts * pt + rest) / 60, pts, games];
    }
    function calc() {
      var L = { "new": [0.52, 20], club: [0.55, 22], adv: [0.6, 26] }[cfg.lvl];
      var edge = { even: 0, mid: 0.06, one: 0.12 }[cfg.even], warm = +cfg.warm;
      seed = 7; var N = 2000, m = [], pts = 0, games = 0;
      for (var i = 0; i < N; i++) { var r = match(cfg.fmt, cfg.deuce, L[0] + edge, L[0] - edge, L[1]); m.push(r[0] + warm); pts += r[1]; games += r[2]; }
      m.sort(function (a, b) { return a - b; });
      var avg = m.reduce(function (a, b) { return a + b; }, 0) / N, lo = m[Math.floor(N * 0.1)], hi = m[Math.floor(N * 0.9)];
      function fit(x) { var c = 0; for (var j = 0; j < N; j++) if (m[j] <= x) c++; return Math.round(c / N * 100); }
      var f60 = fit(60), f90 = fit(90), f120 = fit(120);
      var tip = f90 >= 85 ? "A 90-minute booking is plenty." : f120 >= 85 ? "Book 2 hours, or play a super tie-break instead of a third set to fit 90 minutes." : "Long match: book 2 hours or more, or switch to golden point and a super tie-break.";
      out.innerHTML = "<h2>About " + Math.round(avg) + " minutes</h2><p>Most matches like this take <strong>" + Math.round(lo) + " to " + Math.round(hi) + " minutes</strong>" + (warm ? " including the " + warm + "-minute warm-up" : "") + ".</p>" +
        '<dl class="spec"><dt>Points played</dt><dd>About ' + Math.round(pts / N) + '</dd><dt>Games played</dt><dd>About ' + Math.round(games / N) + '</dd><dt>Fits 60 min</dt><dd>' + f60 + '% of matches</dd><dt>Fits 90 min</dt><dd>' + f90 + '% of matches</dd><dt>Fits 120 min</dt><dd>' + f120 + '% of matches</dd></dl><p>' + tip + "</p>" + others(L, edge, warm);
    }
    /* same level, every format: which one fits the booking (29 Dec 2026) */
    function others(L, edge, warm) {
      var F = [["1", "gp", "One set"], ["stb", "gp", "2 sets + super TB, golden point"], ["stb", "adv", "2 sets + super TB, advantage"], ["3", "gp", "Best of 3, golden point"], ["3", "adv", "Best of 3, advantage"]];
      var rows = F.map(function (f) {
        seed = 11; var n = 600, c60 = 0, c90 = 0, sum = 0;
        for (var i = 0; i < n; i++) { var t = match(f[0], f[1], L[0] + edge, L[0] - edge, L[1])[0] + warm; sum += t; if (t <= 60) c60++; if (t <= 90) c90++; }
        var on = f[0] === cfg.fmt && f[1] === cfg.deuce;
        return "<tr" + (on ? ' style="font-weight:700"' : "") + "><td>" + f[2] + "</td><td>" + Math.round(sum / n) + " min</td><td>" + Math.round(c60 / n * 100) + "%</td><td>" + Math.round(c90 / n * 100) + "%</td></tr>";
      }).join("");
      return '<h3 style="margin-top:14px">Same players, other formats</h3><div class="tbl"><table class="mt mt-plain" style="min-width:0"><thead><tr><th scope="col">Format</th><th scope="col">Average</th><th scope="col">Fits 60</th><th scope="col">Fits 90</th></tr></thead><tbody>' + rows + '</tbody></table></div><p class="muted">More: <a href="#booking">how long to book</a> · <a href="#units">game and tie-break times</a></p>';
    }
    calc();
  })();

  /* ---------- pickleball serve checker ---------- */
  (function () {
    var root = $("#ps"), out = $("#ps-out"); if (!root || !out) return;
    var A = { type: "v", feet: "ok", arc: "y", wrist: "n", waist: "low", drop: "drop", spin: "n", land: "in" };
    $$("[data-ps]", root).forEach(function (g) { choose(g, function (v) { A[g.dataset.ps] = v; calc(); }); });
    function calc() {
      $("#ps-v").hidden = A.type !== "v"; $("#ps-d").hidden = A.type !== "d";
      var f = [];
      if (A.feet === "line") f.push("Foot fault: both feet must stay behind the baseline until the ball is hit.");
      if (A.feet === "wide") f.push("Foot fault: the server must stand between the centreline and the sideline, imagined back behind the baseline.");
      if (A.type === "v") {
        if (A.arc === "n") f.push("The paddle must clearly be moving in an upward arc at contact (rule 7.C.1).");
        if (A.wrist === "y") f.push("The top of the paddle head must clearly not be above the wrist at contact (rule 7.C.2).");
        if (A.waist === "high") f.push("The ball must clearly be no higher than the waist at contact (rule 7.C.3).");
      } else if (A.drop === "toss") f.push("On a drop serve the ball must simply be dropped: no tossing it up, throwing it down or bouncing it.");
      if (A.spin === "y") f.push("No spin may be added with the hand when releasing the ball (rule 7.B.2). Spin from the paddle is fine.");
      if (A.land === "kline") f.push("The kitchen line is part of the kitchen, so the serve did not clear it.");
      if (A.land === "k") f.push("The serve must clear the kitchen (non-volley zone).");
      if (A.land === "out") f.push("The serve must land in the service court diagonally opposite.");
      if (f.length) {
        out.className = "result fault";
        out.innerHTML = "<h2>Fault</h2><ul><li>" + f.join("</li><li>") + "</li></ul><p>There is no second serve: the serve passes to the partner, or to the other side.</p>";
      } else {
        out.className = "result good";
        out.innerHTML = "<h2>Legal serve</h2><p>" + (A.land === "net" ? "Touching the net is fine: there are no service lets, so the ball is in play. " : A.land === "line" ? "Sidelines, the centreline and the baseline are in on the serve. " : "") + "Play on. Remember the two-bounce rule: the return must bounce, and so must the serving side's next shot.</p>";
      }
    }
    calc();
  })();

  /* ---------- padel knee pain checker ---------- */
  (function () {
    var root = $("#kn"), out = $("#kn-out"); if (!root || !out) return;
    var cfg = store.get("pgb-kn", { where: "front", how: "slow" });
    $$("[data-kn]", root).forEach(function (g) {
      var k = g.dataset.kn;
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === cfg[k] ? "true" : "false"); });
      choose(g, function (v) { cfg[k] = v; store.set("pgb-kn", cfg); calc(); });
    });
    var flags = $$("#kn-flags input", root);
    flags.forEach(function (c) { c.addEventListener("change", calc); });
    var R = {
      front_slow: ["Front-of-knee pain (patellofemoral pain)", "The most common padel knee problem. It usually comes from playing more than your legs are used to.", "Cut back for a week or two, then build leg strength with wall sits and split squats. Add sessions slowly."],
      below_slow: ["Jumper's knee (patellar tendinopathy)", "Pain on the tendon just below the kneecap, often from lots of jumping and smashing.", "Fewer jumps and smashes for a while. Tendons like steady, gradual loading: a physio can give you a plan."],
      inside_slow: ["Overload or early cartilage (meniscus) wear", "Slow pain on the inside joint line can be overload, or a meniscus problem, more often in older players.", "Ease off and build strength. If it catches, swells or lasts a few weeks, see a physio or GP."],
      outside_slow: ["Overload of the outer knee", "Slow pain on the outside of the knee often means the tissues are overloaded by too much play.", "Ease off, check your shoes, and build hip and thigh strength. See a physio if it lasts."],
      back_slow: ["Back-of-knee pain", "This has many possible causes, from a tight or overloaded hamstring tendon to a fluid swelling called a Baker's cyst.", "Ease off. If it lasts a few weeks or you see swelling, get it checked."],
      all_slow: ["A swollen knee", "Swelling that builds without an injury needs a proper look, as it can come from the joint itself.", "Rest it and see a GP, especially if it is hot or red."],
      front_twist: ["Kneecap or ligament strain", "A sudden twist can strain the tissues around the kneecap, and sometimes the kneecap slips out of place.", "Stop playing and ice it. If the kneecap moved, it swells or gives way, get it checked."],
      below_twist: ["Tendon strain below the kneecap", "A sudden landing can strain the tendon below the kneecap.", "Stop playing, ice it and rest. If you can't straighten the leg or it swells fast, get urgent advice."],
      inside_twist: ["Possible MCL sprain or meniscus tear", "The inside ligament (MCL) and the inner meniscus are often hurt when the foot stays planted while you turn.", "Stop playing. Ice wrapped in a towel and take weight off it. Get it checked by a physio or doctor."],
      outside_twist: ["Possible meniscus tear or ligament sprain", "A twist can tear the outer meniscus or sprain a ligament.", "Stop playing and get it checked, sooner if it catches, locks or swells."],
      back_twist: ["Possible hamstring or ligament injury", "A sudden pain at the back of the knee on a lunge can be a hamstring strain or a ligament injury.", "Stop playing and get it checked."],
      all_twist: ["Possible ligament (ACL) or meniscus injury", "Fast swelling after a twist can mean bleeding in the joint from a ligament or meniscus injury.", "Get urgent advice today."],
      knock: ["Bruise from the knock", "Running into the glass, fence or net post often bruises the knee.", "Ice and rest. Get it checked if the swelling lasts more than 2 days or you can't bend it."]
    };
    function calc() {
      var red = flags.some(function (c) { return c.checked; });
      var r = cfg.how === "knock" ? R.knock : (R[cfg.where + "_" + cfg.how] || R.front_slow);
      var h = red ? '<span class="pill a">Get advice now</span><h2 style="margin-top:10px">Get it checked today</h2><p>What you ticked can mean a more serious injury. In the UK call <strong>NHS 111</strong> or go to an urgent treatment centre; go to A&amp;E if the pain is very bad or sudden, or the knee is badly swollen or out of shape. Elsewhere, see a doctor today.</p><p class="muted" style="color:#9fb0e0">Pattern you picked: ' + r[0] + '.</p>'
        : '<span class="pill b">Often linked with</span><h2 style="margin-top:10px">' + r[0] + '</h2><p>' + r[1] + '</p><p><strong>What helps:</strong> ' + r[2] + '</p><p class="muted" style="color:#9fb0e0">At home: take weight off it and use ice wrapped in a towel for up to 20 minutes every 2 to 3 hours. See a GP or physio if it is not better within a few weeks. This is not a diagnosis.</p>';
      out.innerHTML = h;
    }
    calc();
  })();

  /* ---------- Premier Padel Finals countdown, local times, tickets ---------- */
  (function () {
    var left = $("#ppf-left"), tz = $("#ppf-tz");
    if (left) {
      var start = new Date("2026-12-10T13:00:00+01:00").getTime(), end = new Date("2026-12-13T23:00:00+01:00").getTime();
      var tick = function () {
        var n = Date.now(), d = start - n;
        if (n > end) { left.textContent = "The 2026 Finals are over"; return; }
        if (d <= 0) { left.textContent = "On now in Barcelona"; return; }
        var dd = Math.floor(d / 864e5), hh = Math.floor(d % 864e5 / 36e5), mm = Math.floor(d % 36e5 / 6e4);
        left.textContent = dd + " days " + hh + " h " + mm + " min";
      };
      tick(); setInterval(tick, 30000);
    }
    if (tz) {
      try {
        var mine = Intl.DateTimeFormat().resolvedOptions().timeZone;
        if (mine && !$$("option", tz).some(function (o) { return o.value === mine; })) {
          var o = document.createElement("option"); o.value = mine; o.textContent = "Your device (" + mine.replace(/_/g, " ") + ")"; tz.insertBefore(o, tz.firstChild);
        }
        tz.value = store.get("pgb-pf-tz", mine || "Europe/London");
        if (!tz.value) tz.value = "Europe/London";
      } catch (e) {}
      var draw = function () {
        $$("#ppf-sess tr").forEach(function (r) {
          var c = $(".ppf-loc", r);
          try {
            c.textContent = new Date(r.dataset.t).toLocaleString("en-GB", { timeZone: tz.value, weekday: "short", day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
          } catch (e) {}
        });
      };
      tz.addEventListener("change", function () { store.set("pgb-pf-tz", tz.value); draw(); });
      draw();
    }
    var out = $("#ppf-out"); if (!out) return;
    var ids = ["p", "s", "a", "k", "u"];
    function num(i) { var v = parseFloat($("#ppf-" + i).value); return isNaN(v) || v < 0 ? 0 : v; }
    function calc() {
      var p = num("p"), s = Math.max(1, Math.round(num("s"))), a = Math.round(num("a")), k = Math.round(num("k")), u = Math.round(num("u"));
      var per = a * p + k * p / 2, tot = per * s, n = a + k + u;
      var h = '<h2>€' + Math.round(tot).toLocaleString() + '</h2><p>' + n + ' ticket' + (n === 1 ? "" : "s") + ' per session (' + a + ' adult, ' + k + ' half price, ' + u + ' free) for ' + s + ' session' + (s === 1 ? "" : "s") + '. €' + Math.round(per).toLocaleString() + ' per session.</p>';
      if (n > 10) h += '<p><strong>Note:</strong> the official site allows up to 10 tickets per purchase, so you need more than one order.</p>';
      if ((k + u) > 0 && a === 0) h += '<p><strong>Note:</strong> under-16s must be with an adult.</p>';
      h += '<p class="muted" style="color:#9fb0e0">A guide only. Check the real price for your zone on the official site.</p>';
      out.innerHTML = h;
    }
    ids.forEach(function (i) { $("#ppf-" + i).addEventListener("input", calc); });
    calc();
  })();

  /* ---------- padel for over 50s starter planner ---------- */
  (function () {
    var root = $("#sr"), out = $("#sr-out"); if (!root || !out) return;
    var cfg = store.get("pgb-sr", { age: "60", act: "some", goal: "social" });
    $$("[data-sr]", root).forEach(function (g) {
      var k = g.dataset.sr;
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === cfg[k] ? "true" : "false"); });
      choose(g, function (v) { cfg[k] = v; store.set("pgb-sr", cfg); calc(); });
    });
    var js = $$("#sr-j input", root);
    js.forEach(function (c) { c.addEventListener("change", calc); });
    function calc() {
      var j = js.map(function (c) { return c.checked; });
      var low = cfg.act === "low", old = cfg.age === "70";
      var per = low ? "1 session a week" : (cfg.act === "fit" && cfg.goal !== "social" ? "2 to 3 sessions a week" : "1 to 2 sessions a week");
      var mins = low || old ? "45 to 60 minutes" : (cfg.act === "fit" ? "60 to 90 minutes" : "60 minutes");
      var fmt = low ? "a beginner lesson or club intro session (rackets are usually lent)" : cfg.goal === "comp" ? "a club league or graded age-group event (grade 5 is for new competitors)" : cfg.goal === "fit" ? "lessons plus friendly matches with players of your level" : "a social session or Americano for your age group";
      var h = '<span class="pill b">Your start</span><h2 style="margin-top:10px">' + per + ', ' + mins + '</h2>';
      h += '<p><strong>Start with:</strong> ' + fmt + '. Rest a day between sessions and add one more only when you feel fine the next day.</p>';
      h += '<p><strong>Racket:</strong> round, about ' + (old || j[2] ? "340 to 355 g" : "340 to 360 g") + ', low balance, soft core' + (j[2] ? ", fibreglass face (kinder to a sore elbow or shoulder)" : "") + '. <strong>Shoes:</strong> padel shoes, not running shoes.</p>';
      var tips = [];
      if (j[0]) tips.push("Knees: warm up 10 minutes, use small steps instead of big lunges, and add wall sits on other days.");
      if (j[1]) tips.push("Back: bend your knees for low balls instead of your back, and let lobs go off the back glass if turning hurts.");
      if (j[2]) tips.push("Elbow or shoulder: relax your grip, skip hard smashes at first and use a light racket.");
      if (j[3]) tips.push("Balance: stay away from the glass on fast balls and practise single-leg balance on non-padel days.");
      if (j[4]) tips.push("Heart or lungs: ask your GP before you start and keep the first sessions gentle.");
      if (tips.length) h += '<ul class="check">' + tips.map(function (t) { return "<li>" + t + "</li>"; }).join("") + '</ul>';
      var sess = low ? 1 : (cfg.act === "fit" && cfg.goal !== "social" ? 2.5 : 1.5);
      var m = Math.round(sess * (low || old ? 52 : cfg.act === "fit" ? 75 : 60) * 0.6);
      h += '<p class="muted" style="color:#9fb0e0">Weekly activity check: about ' + m + ' active minutes of padel a week (about 60% of court time is active play). The WHO advises 150 to 300 moderate minutes a week, plus strength work on 2 or more days' + (cfg.age !== "50" ? ' and, from 65, balance and strength activities on 3 or more days' : '') + '. ' + (m >= 150 ? "Padel covers it." : "Add walks, cycling or a strength session to reach it.") + '</p>';
      out.innerHTML = h;
    }
    calc();
  })();

  /* ---------- padel match-day nutrition planner ---------- */
  (function () {
    var root = $("#nu"), out = $("#nu-out"), t = $("#nu-t"); if (!root || !out || !t) return;
    var cfg = store.get("pgb-nu", { len: "90", heat: "cool", next: "no", t: "18:00" });
    t.value = cfg.t || "18:00";
    $$("[data-nu]", root).forEach(function (g) {
      var k = g.dataset.nu;
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === cfg[k] ? "true" : "false"); });
      choose(g, function (v) { cfg[k] = v; store.set("pgb-nu", cfg); calc(); });
    });
    t.addEventListener("input", function () { cfg.t = t.value; store.set("pgb-nu", cfg); calc(); });
    function fmt(m) { m = ((m % 1440) + 1440) % 1440; var hh = Math.floor(m / 60), mm = m % 60; return (hh < 10 ? "0" : "") + hh + ":" + (mm < 10 ? "0" : "") + mm; }
    function calc() {
      var p = (t.value || "18:00").split(":"), s = parseInt(p[0], 10) * 60 + parseInt(p[1] || "0", 10);
      if (isNaN(s)) s = 1080;
      var day = cfg.len === "day", len = day ? 0 : parseInt(cfg.len, 10), end = s + len;
      var meal = s - 180, mealTo = s - 120;
      var mealName = meal < 600 ? "breakfast" : meal < 900 ? "lunch" : "an early dinner or big snack";
      var ideas = meal < 600 ? "Porridge with fruit, cereal with banana, or toast or a muffin with eggs" : "Pasta salad with chicken, rice with chicken or fish, or a tuna wrap";
      var rows = [];
      if (s < 480) rows.push([fmt(s - 60), "Early start: no time for a big meal, so have a light breakfast now", "A banana, toast with honey, or yoghurt and fruit"]);
      else rows.push([fmt(meal) + " to " + fmt(mealTo), "Main meal: " + mealName + ", mostly carbohydrate", ideas + ". Not too fatty or high in fibre"]);
      if (s >= 480) rows.push([fmt(s - 60), "Small snack if hungry", "A banana, yoghurt, or a rice cake with honey"]);
      rows.push([fmt(s - 30), "Drink", cfg.heat === "hot" ? "A glass of water; fill two bottles for court" : "A few sips of water; fill a bottle for court"]);
      if (day) {
        rows.push([fmt(s), "First match", "Sip water at every change of ends"]);
        rows.push(["Between matches", "Snack and drink", "Banana, dried fruit, cereal bar or a jam sandwich; water" + (cfg.heat !== "cool" ? " and a sports drink to replace salts" : "")]);
        rows.push(["After the last match", "Recovery meal", "Carbs plus protein: chicken with rice, an egg or tuna sandwich, or flavoured milk and fruit"]);
      } else {
        rows.push([fmt(s) + " to " + fmt(end), "On court", "Sip water at each change of ends" + (len >= 120 || cfg.heat === "hot" ? "; a banana or a few dried fruits at a set break" : "") + (cfg.heat === "hot" ? "; use shade at breaks" : "")]);
        rows.push([fmt(end) + " to " + fmt(end + 60), cfg.next === "yes" ? "Recovery: eat soon, you play again" : "Recovery meal or snack", "Carbs plus protein: chicken with rice, an egg or tuna sandwich, or yoghurt and fruit; drink water" + (len >= 90 && cfg.heat !== "cool" ? " and something with salts" : "")]);
      }
      var h = '<h2>Your match-day plan</h2><div class="tbl"><table><thead><tr><th>Time</th><th>What</th><th>Ideas</th></tr></thead><tbody>' + rows.map(function (r) { return "<tr><td>" + r[0] + "</td><td>" + r[1] + "</td><td>" + r[2] + "</td></tr>"; }).join("") + '</tbody></table></div>';
      if (cfg.next === "yes") h += '<p><strong>Playing again soon:</strong> recovery food straight after counts most. There may be only about 12 hours between matches.</p>';
      if (cfg.heat === "hot") h += '<p><strong>Hot day:</strong> start well hydrated (pale yellow pee). Stop and cool down if you feel dizzy, sick or confused.</p>';
      h += '<p class="muted" style="color:#9fb0e0">A guide for healthy adults. Try any new gel or sports drink in training first.</p>';
      out.innerHTML = h;
    }
    calc();
  })();

  /* ---------- padel defence picker ---------- */
  (function () {
    var root = $("#df"), out = $("#df-out"); if (!root || !out) return;
    var cfg = store.get("pgb-df", { "in": "flat", time: "little" });
    $$("[data-df]", root).forEach(function (g) {
      var k = g.dataset.df;
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === cfg[k] ? "true" : "false"); });
      choose(g, function (v) { cfg[k] = v; store.set("pgb-df", cfg); calc(); });
    });
    var D = {
      flat: { lots: ["Let it off the glass, then lob", "Stand about a metre off the back glass, or a step further back. Let the smash bounce and come off the glass, then lob high and deep.", "Running forward to block it early.", "padel-back-glass"],
              little: ["Block it", "Relax your grip, no backswing: just put the racket face in the way. Aim low and deep, or at the net players' feet. If it bounces over the side wall, chase it only where out-of-court play is allowed.", "Swinging hard at a fast smash.", "padel-back-glass"] },
      band: { lots: ["Deep lob", "A bandeja is slow and sliced, so you have time. Hold near the service line, let it come off the glass if it gets there, and lob high to the back corner.", "Blocking it: a soft block lets them stay at the net.", "padel-lob"],
              little: ["Soft low ball at their feet", "Step forward into the rebound and play a soft ball low at the feet of the net players, so they must volley up. Then look for a lob.", "Trying a winner through them.", "padel-chiquita"] },
      vib: { lots: ["Move wide, then lob", "A víbora kicks sideways off the side glass. Move wider, to where it will come out, not where it lands. Then lob deep.", "Standing in the middle and getting jammed by the glass.", "padel-back-glass"],
             little: ["Move wide and block", "Get width early, let it come off the side glass, and block it low and deep down the line or the middle.", "Waiting in the middle until it is too late.", "padel-back-glass"] },
      drive: { lots: ["Block volley into space", "Racket up and in front, short punch, aim at the open space or a corner. Then get ready for the next ball.", "A big swing at the net.", "padel-volley"],
               little: ["Block volley", "Racket in front of your chest, relaxed grip, no backswing. Let the pace of the ball do the work and aim at the middle or the feet.", "Pulling the racket back.", "padel-volley"] },
      corner: { lots: ["Wait for both walls, then lob", "Let the ball hit the back glass and the side glass. Stay low and patient, and hit after it comes out: a lob is the safest reply.", "Hitting it before it comes off the second wall.", "padel-back-glass"],
                little: ["Lift it high and deep", "Get the racket under the ball and lift it high and deep. A high ball gives your team time to recover.", "Trying a fast low shot from the corner.", "padel-lob"] },
      low: { lots: ["Soft ball back, or a lob", "Bend your knees, open the racket face a little and play a soft ball low over the net, or lob if they come close.", "Hitting up hard: it gives them an easy volley.", "padel-chiquita"],
             little: ["Lift it safely", "Bend your knees, keep the face open and lift the ball high and deep. Get back in position with your partner.", "Bending at the back instead of the knees.", "padel-lob"] }
    };
    var names = { "padel-back-glass": "playing off the back glass", "padel-lob": "how to hit a lob", "padel-chiquita": "the chiquita", "padel-volley": "how to volley" };
    function calc() {
      var r = (D[cfg["in"]] || D.flat)[cfg.time] || D.flat.little;
      var pre = location.protocol === "file:" ? "" : "/", ext = location.protocol === "file:" ? ".html" : "";
      var h = '<span class="pill b">Best answer</span><h2 style="margin-top:10px">' + r[0] + '</h2><p>' + r[1] + '</p>';
      h += '<p><strong>Avoid:</strong> ' + r[2] + '</p>';
      h += '<p><strong>Partner:</strong> the player the ball is aimed at commits; the partner covers the middle and calls early.</p>';
      h += '<p class="muted" style="color:#9fb0e0">Learn it step by step: <a href="' + pre + r[3] + ext + '">' + names[r[3]] + '</a>.</p>';
      out.innerHTML = h;
    }
    calc();
  })();

  /* ---------- padel racket lifespan checker ---------- */
  (function () {
    var root = $("#rl"), out = $("#rl-out"), age = $("#rl-age"); if (!root || !out || !age) return;
    var cfg = store.get("pgb-rl", { freq: "2", style: "social", core: "dk", face: "dk", store: "good", age: 6 });
    age.value = cfg.age != null ? cfg.age : 6;
    $$("[data-rl]", root).forEach(function (g) {
      var k = g.dataset.rl;
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === cfg[k] ? "true" : "false"); });
      choose(g, function (v) { cfg[k] = v; store.set("pgb-rl", cfg); calc(); });
    });
    age.addEventListener("input", function () { cfg.age = age.value; store.set("pgb-rl", cfg); calc(); });
    var ss = $$("#rl-s input", root);
    ss.forEach(function (c) { c.addEventListener("change", calc); });
    function calc() {
      var base = { "1": [24, 36], "2": [12, 18], "4": [6, 12] }[cfg.freq] || [12, 18];
      var f = 1;
      if (cfg.style === "comp") f *= 0.7;
      if (cfg.core === "soft") f *= 0.85;
      if (cfg.face === "fg") f *= 0.9;
      if (cfg.store === "bad") f *= 0.8;
      var lo = Math.max(3, Math.round(base[0] * f)), hi = Math.max(lo + 2, Math.round(base[1] * f));
      var m = parseFloat(age.value); if (isNaN(m) || m < 0) m = 0;
      var s = ss.map(function (c) { return c.checked; });
      var broken = s[0] || s[1] || s[2] || s[3], tired = s[4] || s[5];
      var verdict, pill;
      if (broken) { pill = "Replace"; verdict = "Stop using it and replace it. A crack, rattle, soft spot or open edge can get worse fast and the racket may break. If it is young, ask the shop about the warranty first."; }
      else if (tired && m >= lo) { pill = "Near the end"; verdict = "It is in the normal age range to replace and feels tired. Start looking for the next one."; }
      else if (tired) { pill = "Check it"; verdict = "It feels tired early. Check the balls first (dead balls feel like a dead racket), then ask a shop or coach to try it."; }
      else if (m > hi) { pill = "Past typical life"; verdict = "Older than most rackets last at your level, but with no signs it is fine to keep playing. Hit with a new racket in the shop to compare."; }
      else { pill = "Keep playing"; verdict = "No warning signs and within its typical life. Keep it in a cover and check it every month."; }
      var left = Math.max(0, lo - m), left2 = Math.max(0, hi - m);
      var h = '<span class="pill b">' + pill + '</span><h2 style="margin-top:10px">Typical life: ' + lo + ' to ' + hi + ' months</h2>';
      h += '<p>' + (m > hi ? "It is " + Math.round(m) + " months old: past the typical range." : "At " + Math.round(m) + " months, about " + (left === 0 ? "0" : left) + " to " + left2 + " months left in the typical range.") + '</p>';
      h += '<p><strong>Verdict:</strong> ' + verdict + '</p>';
      if (s[6] && !broken) h += '<p><strong>Smooth face:</strong> less spin, but not a reason to replace by itself.</p>';
      var tips = [];
      if (cfg.store === "bad") tips.push("Keep it out of the car: heat and cold are hard on the foam.");
      if (cfg.style === "comp") tips.push("Hard hitters wear the core faster; some keep a second racket for matches.");
      if (cfg.core === "soft") tips.push("Soft cores feel great but can soften sooner than hard ones.");
      if (tips.length) h += '<ul class="check">' + tips.map(function (t) { return "<li>" + t + "</li>"; }).join("") + '</ul>';
      h += '<p class="muted" style="color:#9fb0e0">An estimate from racket shop ranges, adjusted for your answers. Real rackets vary.</p>';
      out.innerHTML = h;
    }
    calc();
  })();

  /* ---------- best padel rackets 2026 shortlist ---------- */
  (function () {
    var root = $("#br"), out = $("#br-out"); if (!root || !out || !window.BR) return;
    var cfg = store.get("pgb-br", { lv: "imp", st: "all", bud: "200" });
    $$("[data-br]", root).forEach(function (g) {
      var k = g.dataset.br;
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === cfg[k] ? "true" : "false"); });
      choose(g, function (v) { cfg[k] = v; store.set("pgb-br", cfg); calc(); });
    });
    var near = { beg: ["imp"], imp: ["beg", "adv"], adv: ["imp"] };
    var shop = { Round: "padel-round-rackets", Teardrop: "padel-teardrop-rackets", Diamond: "padel-diamond-rackets" };
    function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
    function calc() {
      var max = cfg.bud === "any" ? 1e9 : parseInt(cfg.bud, 10);
      var list = window.BR.map(function (r) {
        var sc = 0;
        if (r.lv.indexOf(cfg.lv) === 0) sc += 4; else if (r.lv.indexOf(cfg.lv) > 0) sc += 3; else if (r.lv.some(function (l) { return (near[cfg.lv] || []).indexOf(l) >= 0; })) sc += 1; else sc -= 5;
        if (r.st === cfg.st) sc += 2; else if (r.st === "all" || cfg.st === "all") sc += 1;
        if (cfg.lv === "beg" && r.st === "power") sc -= 3;
        return { r: r, sc: sc, ok: r.p <= max };
      });
      var fit = list.filter(function (x) { return x.ok && x.sc > 0; }).sort(function (a, b) { return b.sc - a.sc || a.r.p - b.r.p; }).slice(0, 3);
      var h = '<span class="pill b">Your shortlist</span>';
      if (!fit.length) {
        h += '<h2 style="margin-top:10px">Nothing in that budget</h2><p>None of the rackets the reviews agree on fit this level and budget. Try a higher budget, or see <a href="' + (location.protocol === "file:" ? "cheap-padel-rackets.html" : "/cheap-padel-rackets") + '">cheap padel rackets</a>.</p>';
        out.innerHTML = h; return;
      }
      h += '<ol style="padding-left:18px;margin:10px 0 0">';
      fit.forEach(function (x) {
        var r = x.r;
        h += '<li style="margin-bottom:12px"><strong>' + esc(r.n) + '</strong><br><span class="muted" style="color:#9fb0e0">' + r.sh + ', ' + esc(r.w) + ', ' + esc(r.pt) + '</span><br>' + esc(r.why) + '<br><a href="/go/' + shop[r.sh] + '" rel="sponsored nofollow noopener" target="_blank">See ' + r.sh.toLowerCase() + ' rackets</a></li>';
      });
      h += '</ol>';
      if (cfg.lv === "beg") h += '<p><strong>Tip:</strong> many clubs rent rackets. Try one before you buy your first.</p>';
      if (cfg.st === "power" && cfg.lv !== "adv") h += '<p><strong>Note:</strong> hard, head-heavy power rackets are tough on the elbow until you hit cleanly.</p>';
      h += '<p class="aff-note">Shop links are affiliate links: we may earn a commission at no extra cost to you. Prices change often.</p>';
      out.innerHTML = h;
    }
    calc();
  })();

  /* ---------- is padel an olympic sport: games checker ---------- */
  (function () {
    var root = $("#og"), out = $("#og-out"); if (!root || !out || !window.OG) return;
    var g = $("[data-og]", root); if (!g) return;
    var lab = { yes: "Yes", no: "No", tbc: "Not decided yet", long: "Long shot: decision in April 2027" };
    function show(id) {
      var r = window.OG.filter(function (x) { return x.id === id; })[0]; if (!r) return;
      out.innerHTML = '<span class="pill b">' + lab[r.s] + '</span><h2 style="margin-top:10px">' + r.n + '</h2><p><strong>' + r.h + '</strong> (' + r.w + ')</p><p>' + r.d + '</p>';
    }
    choose(g, show);
    var on = $('button[aria-pressed="true"]', g); show(on ? on.dataset.v : window.OG[0].id);
  })();

  /* ---------- padel fitness test tracker ---------- */
  (function () {
    var root = $("#ft"), out = $("#ft-out"); if (!root || !out || !window.FT) return;
    var hist = store.get("pgb-ft", []);
    var clock = $("#ft-clock"), timer = null, t0 = 0;
    function stop() { if (timer) { clearInterval(timer); timer = null; } }
    function run(limit) {
      stop(); t0 = Date.now();
      timer = setInterval(function () {
        var el = (Date.now() - t0) / 1000;
        if (limit) { var left = Math.max(0, limit - el); clock.textContent = left.toFixed(1) + " s"; if (left <= 0) { stop(); clock.textContent = "Time!"; } }
        else clock.textContent = el.toFixed(1) + " s";
      }, 100);
    }
    var sw = $("#ft-sw");
    $("#ft-t30").addEventListener("click", function () { sw.textContent = "Stopwatch"; run(30); });
    $("#ft-t60").addEventListener("click", function () { sw.textContent = "Stopwatch"; run(60); });
    sw.addEventListener("click", function () {
      if (timer && sw.textContent === "Stop") { stop(); sw.textContent = "Stopwatch"; }
      else { run(0); sw.textContent = "Stop"; }
    });
    function fmt(v) { return Math.round(v * 10) / 10; }
    function render() {
      if (!hist.length) { out.innerHTML = '<h2>Your results</h2><p>Enter a score for any test and save it. Your history stays on this device.</p>'; return; }
      var last = hist[hist.length - 1], prev = hist.length > 1 ? hist[hist.length - 2] : null;
      var h = '<span class="pill b">Saved ' + hist.length + ' test day' + (hist.length > 1 ? 's' : '') + '</span><h2 style="margin-top:10px">Latest: ' + last.d + '</h2><ul style="padding-left:18px">';
      window.FT.forEach(function (t) {
        if (last.v[t.id] == null) return;
        var line = '<li><strong>' + t.n + ':</strong> ' + fmt(last.v[t.id]) + ' ' + t.u;
        if (prev && prev.v[t.id] != null) {
          var diff = last.v[t.id] - prev.v[t.id], better = t.b === "lower" ? diff < 0 : diff > 0;
          line += diff === 0 ? ' (same as last time)' : ' (' + (diff > 0 ? '+' : '') + fmt(diff) + ', ' + (better ? 'better' : 'worse') + ' than ' + prev.d + ')';
        }
        h += line + '</li>';
      });
      h += '</ul><p>Retest in 6 to 8 weeks, after the same warm-up.</p>';
      out.innerHTML = h;
    }
    $("#ft-save").addEventListener("click", function () {
      var v = {}, any = false;
      $$("[data-ft]", root).forEach(function (i) { var n = parseFloat(i.value); if (!isNaN(n) && n >= 0) { v[i.dataset.ft] = n; any = true; } });
      if (!any) { out.innerHTML = '<h2>Nothing to save</h2><p>Enter at least one score first.</p>'; return; }
      hist.push({ d: new Date().toISOString().slice(0, 10), v: v }); hist = hist.slice(-20); store.set("pgb-ft", hist); render();
    });
    $("#ft-clear").addEventListener("click", function () { hist = []; store.set("pgb-ft", hist); render(); });
    render();
  })();

  /* ---------- padel mental game: pressure plan + reset timer ---------- */
  (function () {
    var root = $("#mg"), out = $("#mg-out"); if (!root || !out || !window.MG) return;
    var st = { sit: "big", sym: "tight" };
    function render() {
      var a = window.MG.sit[st.sit], b = window.MG.sym[st.sym]; if (!a || !b) return;
      out.innerHTML = '<span class="pill b">Your plan</span><h2 style="margin-top:10px">' + a.h + '</h2><p>' + a.p + '</p>' +
        '<p><strong>Shot choice:</strong> ' + a.t + '</p><p><strong>' + b.h + ':</strong> ' + b.p + '</p>' +
        '<p><strong>Between points:</strong> use the 15-second reset below (let go, breathe, plan, ready).</p>';
    }
    $$("[data-mg]", root).forEach(function (g) { choose(g, function (v) { st[g.dataset.mg] = v; render(); }); });
    render();
    var go = $("#mgt-go"), stopb = $("#mgt-stop"), step = $("#mgt-step"), clock = $("#mgt-clock"), tm = null;
    if (!go || !stopb) return;
    var steps = [[0, "Let go: turn away"], [4, "Breathe out slowly"], [8, "Plan with your partner"], [12, "Ready: cue word"]];
    function halt(msg) { if (tm) { clearInterval(tm); tm = null; } step.textContent = msg; }
    go.addEventListener("click", function () {
      halt("Let go: turn away"); var t0 = Date.now();
      tm = setInterval(function () {
        var el = (Date.now() - t0) / 1000, left = Math.max(0, 15 - el);
        clock.textContent = Math.ceil(left);
        for (var i = steps.length - 1; i >= 0; i--) { if (el >= steps[i][0]) { step.textContent = steps[i][1]; break; } }
        if (left <= 0) { halt("Play!"); clock.textContent = "0"; }
      }, 200);
    });
    stopb.addEventListener("click", function () { halt("Ready"); clock.textContent = "15"; });
  })();

  /* ---------- padel trivia quiz ---------- */
  (function () {
    var box = $("#tv"); if (!box) return;
    var lk = function (f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + "</a>"; };
    var all = $$(".tv-q", box), qs = all, cur = 0, right = 0, done = 0, wrong = [];
    function show() { $("#tv-h").textContent = right + " / " + done; $("#tv-bar").style.width = Math.round(done / qs.length * 100) + "%"; }
    function start(cat) {
      qs = all.filter(function (q) { return cat === "all" || q.dataset.cat === cat; });
      all.forEach(function (q) { q.hidden = true; });
      qs.forEach(function (q, i) { $(".tv-n", q).textContent = i + 1; $(".tv-of", q).textContent = qs.length; });
      cur = 0; qs[0].hidden = false; $("#tv-next").hidden = true; show();
    }
    var cg = $("#tv-cat");
    choose(cg, function (v) { if (done) { location.hash = v; location.reload(); return; } start(v); });
    all.forEach(function (q) {
      $$(".opts button", q).forEach(function (b) {
        b.addEventListener("click", function () {
          if (q.dataset.done) return;
          q.dataset.done = "1"; done++;
          $$("button", cg).forEach(function (x) { x.disabled = true; });
          var c = q.dataset.c, ok = b.dataset.v === c;
          $$(".opts button", q).forEach(function (x) {
            x.disabled = true; x.style.opacity = "1"; x.style.cursor = "default";
            if (x.dataset.v === c) { x.style.background = "#eef9b8"; x.style.borderColor = "#9fb400"; x.style.color = "#0b1530"; x.textContent = "✓ " + x.textContent; }
            else if (x === b) { x.textContent = "✗ " + x.textContent; x.style.borderColor = "#ff9b78"; }
          });
          if (ok) right++; else wrong.push(q.dataset.l);
          var why = $(".tv-why", q); why.hidden = false;
          why.innerHTML = "<strong>" + (ok ? "Right." : "Not quite.") + "</strong> " + why.textContent;
          $("#tv-p").textContent = ok ? "Correct. Read the story, then go on." : "That one catches a lot of players. Read why, then go on.";
          $("#tv-t").innerHTML = "Learn more: " + lk(q.dataset.l, q.dataset.l.replace(/-/g, " "));
          show();
          var idx = qs.indexOf(q);
          if (idx < qs.length - 1) { $("#tv-next").hidden = false; $("#tv-next").focus(); }
          else {
            var pct = right / qs.length, msg;
            if (pct === 1) msg = "Perfect score. You are the padel expert at your club.";
            else if (pct >= 0.75) msg = "Great. You know padel better than most players.";
            else if (pct >= 0.5) msg = "Not bad. A few facts to pick up.";
            else msg = "Plenty of new facts to learn: start with the history of padel.";
            $("#tv-pill").textContent = "Final score"; $("#tv-p").textContent = msg;
            var seen = {}, rev = wrong.filter(function (x) { if (seen[x]) return false; seen[x] = 1; return true; });
            $("#tv-t").innerHTML = rev.length ? "Read more: " + rev.map(function (x) { return lk(x, x.replace(/-/g, " ")); }).join(" · ") : "Next: " + lk("padel-rules-quiz", "padel rules quiz");
            $("#tv-copy").hidden = false; $("#tv-again").hidden = false;
          }
        });
      });
    });
    $("#tv-next").addEventListener("click", function () {
      qs[cur].hidden = true; cur++; qs[cur].hidden = false; $("#tv-next").hidden = true;
      var f = $(".opts button", qs[cur]); if (f) f.focus();
    });
    $("#tv-again").addEventListener("click", function () { location.reload(); });
    $("#tv-copy").addEventListener("click", function () {
      var txt = "I scored " + right + "/" + qs.length + " on the padel trivia quiz. Can you beat it? " + location.href.split("#")[0];
      try { navigator.clipboard.writeText(txt).then(function () { toast("Score copied"); }, function () { toast(txt); }); } catch (e) { toast(txt); }
    });
    var h = (location.hash || "").slice(1);
    var hb = h ? $$("button", cg).filter(function (x) { return x.dataset.v === decodeURIComponent(h); })[0] : null;
    if (hb) { hb.click(); } else start("all");
  })();

  /* ---------- padel coach route planner + readiness checklist ---------- */
  (function () {
    var root = $("#pc"), out = $("#pc-out"); if (!root || !out || !window.PC) return;
    var st = { where: "uk", goal: "club" };
    function render() {
      var r = window.PC.r[st.where], g = window.PC.g[st.goal]; if (!r) return;
      out.innerHTML = '<span class="pill b">Your route</span><h2 style="margin-top:10px">' + r.h + '</h2><ol style="padding-left:20px;margin:8px 0">' +
        r.steps.map(function (x) { return '<li style="margin-bottom:6px">' + x + '</li>'; }).join("") + '</ol><p><strong>For your goal:</strong> ' + g + '</p><p class="muted" style="font-size:.85rem">' + r.src + '</p>';
    }
    $$("[data-pc]", root).forEach(function (g) { choose(g, function (v) { st[g.dataset.pc] = v; render(); }); });
    render();
    var list = $("#pc-list"), sc = $("#pc-score");
    if (list && sc) list.addEventListener("change", function () {
      var all = $$("input", list), n = all.filter(function (x) { return x.checked; }).length;
      sc.textContent = n + " of " + all.length + " ticked" + (n === all.length ? ": you look ready to book a course." : n >= 4 ? ": nearly there." : ": keep playing and helping at sessions first.");
    });
  })();

  /* ---------- level scales converter (MATCHi vs LTA) ---------- */
  (function () {
    var sel = $("#lvc-pick"), out = $("#lvc-out"), t = $("#lvc-t"); if (!sel || !out || !t) return;
    var rows = $$("tbody tr", t);
    function hit(v) {
      var kind = v.charAt(0), val = v.slice(1), row = null;
      rows.forEach(function (r) {
        var ok = kind === "m" ? r.dataset.m === val : r.dataset.l.split(" to ").indexOf(val) > -1 ||
          (r.dataset.l.indexOf(" to ") > -1 && parseFloat(val) > parseFloat(r.dataset.l) && parseFloat(val) < parseFloat(r.dataset.l.split(" to ")[1]));
        r.style.background = ok ? "rgba(232,248,74,.18)" : ""; if (ok && !row) row = r;
      });
      if (!row) { out.textContent = ""; return; }
      var c = row.children;
      out.textContent = kind === "m" ? "MATCHi " + val + " is roughly LTA " + c[1].textContent + " (" + c[2].textContent + ")." : "LTA " + val + " is roughly MATCHi " + c[0].textContent + " (" + c[2].textContent + ").";
    }
    sel.addEventListener("change", function () { hit(sel.value); });
    sel.value = "m5"; hit("m5");
  })();

  /* ---------- smash aim map (padel-smash) ---------- */
  (function () {
    var seg = $("#sam-t"), dyn = $("#sam-dyn"), h = $("#sam-h"), rows = $("#sam-rows"); if (!seg || !dyn || !h || !rows) return;
    // court coords: x 20..220 = 10 m wide; y 20 = their back wall, y 220 = net, 20 px per metre
    var X = function (m) { return 20 + m * 20; }, Y = function (dNet) { return 220 - dNet * 20; };
    var T = {
      flat: { name: "Flat smash", hit: [3, -3], b: [5, 3.5, 1.2], after: [[5, 0.4]], out: false,
        rows: [["Hit it from", "Inside your service box, ball well above your head"], ["Bounce it", "Middle of their service box, or at the feet of the nearer player"], ["Spin", "Little: a hard, flat hit"], ["Next", "Stays in the court and comes back off the back glass if they wait. Angle beats speed."], ["Rule", "Must bounce before touching their glass or fence (FIP 13.1)"]] },
      kick: { name: "Kick smash", hit: [3, -6], b: [4.5, 6.3, 1.1], after: [[4.2, 9.8], [4, 7.6]], out: false,
        rows: [["Hit it from", "Around your service line"], ["Bounce it", "Deep, near their service line"], ["Spin", "Heavy topspin"], ["Next", "Kicks up high off the back glass. Keeps them back; rarely an outright winner."], ["Rule", "If it spins back over the net they may reach over to play it (FIP 14.1(g))"]] },
      x3: { name: "x3 smash (por tres)", hit: [3, -2], b: [8.5, 5.8, 0.9], after: [[9.4, 9.4], [10, 8.6], [10.8, 7.8]], out: true,
        rows: [["Hit it from", "Close to the net, off a short, comfortable lob"], ["Bounce it", "About 1 m before their service line, towards the side, 1 to 2 m from the side fence (cross-court is easier)"], ["Spin", "Topspin, face a little open, brush up and over"], ["Next", "Hits the back glass near the corner and flies out over the 3 m side wall"], ["Rule", "Your point, unless out-of-court play is allowed and they reach it before its 2nd bounce outside (FIP 13.1(e))"]] },
      x4: { name: "x4 smash (por cuatro)", hit: [3.5, -1.2], b: [5, 2, 1.1], after: [[5.2, 10.3]], out: true,
        rows: [["Hit it from", "Very close to the net"], ["Bounce it", "Close to the net on their side, driven steeply down"], ["Spin", "Flat and hard: the steep angle makes it bounce high"], ["Next", "Bounces high and leaves over the 4 m back wall (3 m glass + 1 m mesh)"], ["Rule", "Your point on every court, even with out-of-court play (FIP 13.1(e))"]] }
    };
    function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }
    function render(k) {
      var t = T[k], hx = X(t.hit[0]), hy = Y(t.hit[1]), bx = X(t.b[0]), by = Y(t.b[1]), r = t.b[2] * 20;
      var path = "M" + bx + " " + by; t.after.forEach(function (pt) { path += " L" + X(pt[0]) + " " + Y(pt[1]); });
      var last = t.after[t.after.length - 1];
      var g = '<line x1="' + hx + '" y1="' + hy + '" x2="' + bx + '" y2="' + by + '" stroke="#e8f84a" stroke-width="2.5"/>' +
        '<circle cx="' + bx + '" cy="' + by + '" r="' + r + '" fill="rgba(232,248,74,.25)" stroke="#e8f84a" stroke-width="2.5"/>' +
        '<circle cx="' + bx + '" cy="' + by + '" r="3" fill="#e8f84a"/>' +
        '<path d="' + path + '" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="5 4"/>' +
        '<circle cx="' + X(last[0]) + '" cy="' + Y(last[1]) + '" r="4" fill="' + (t.out ? "#e8f84a" : "#fff") + '" stroke="#0e2468" stroke-width="1.5"/>' +
        '<circle cx="' + hx + '" cy="' + hy + '" r="7" fill="#e8f84a" stroke="#0e2468" stroke-width="2"/>';
      if (t.out) g += '<text x="' + (X(last[0]) > 200 ? X(last[0]) - 2 : X(last[0]) + 8) + '" y="' + (X(last[0]) > 200 ? Y(last[1]) + 18 : Y(last[1]) + 4) + '" text-anchor="' + (X(last[0]) > 200 ? "end" : "start") + '" font-size="10" font-weight="700" fill="' + "#0e2468" + '">out</text>';
      dyn.innerHTML = g;
      h.textContent = t.name;
      rows.innerHTML = t.rows.map(function (rw) { return "<tr><th scope=\"row\">" + esc(rw[0]) + "</th><td>" + esc(rw[1]) + "</td></tr>"; }).join("");
      $$("button", seg).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === k ? "true" : "false"); });
    }
    $$("button", seg).forEach(function (b) { b.addEventListener("click", function () { render(b.dataset.v); }); });
    render("flat");
  })();

  /* ---------- smash speed converter ---------- */
  (function () {
    var inp = $("#smspd-in"), seg = $("#smspd-u"), out = $("#smspd-out"); if (!inp || !seg || !out) return;
    var unit = "kmh";
    function render() {
      var v = parseFloat(inp.value);
      if (!(v > 0) || v > 400) { out.textContent = "Type a speed between 20 and 250."; return; }
      var kmh = unit === "kmh" ? v : v * 1.609344, mph = kmh / 1.609344, ms = kmh / 3.6, t = 10 / ms;
      var cmp = kmh >= 133 ? "faster than the semi-pro average in the study (133 km/h)" :
        kmh >= 121 ? "between the semi-pro average with opponents (121) and without (133 km/h)" :
        kmh >= 105 ? "in the amateur range from the study (105 to 125 km/h)" :
        "below the amateur average with opponents (105 km/h): a controlled smash or a bandeja speed";
      out.textContent = Math.round(kmh) + " km/h = " + Math.round(mph) + " mph = " + ms.toFixed(1) + " m/s. The ball crosses 10 m in about " + t.toFixed(2) + " seconds. That is " + cmp + ".";
    }
    $$("button", seg).forEach(function (b) {
      b.addEventListener("click", function () {
        if (b.dataset.v === unit) return;
        var v = parseFloat(inp.value);
        if (v > 0) inp.value = Math.round(b.dataset.v === "mph" ? v / 1.609344 : v * 1.609344);
        unit = b.dataset.v;
        $$("button", seg).forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        render();
      });
    });
    inp.addEventListener("input", render);
    render();
  })();

  /* ---------- padel statistics: growth chart + calculator ---------- */
  (function () {
    var box = $("#pst"); if (!box || !window.PST) return;
    var set = $("#pst-set"), ch = $("#pst-chart"), a = $("#pst-a"), b = $("#pst-b"), out = $("#pst-out"), rows = $("#pst-rows"), cur = "gbp";
    function fmt(n) { return n >= 1e6 ? String(Number((n / 1e6).toFixed(2))) + "M" : n.toLocaleString("en-GB"); }
    function draw() {
      var d = window.PST[cur], p = d.pts, n = p.length, W = 640, H = 250, top = 26, bot = 34, gap = 10;
      var max = Math.max.apply(null, p.map(function (x) { return x[2]; })), bw = (W - gap * (n + 1)) / n;
      var svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" role="img" style="display:block;max-width:100%;height:auto">';
      svg += '<line x1="0" y1="' + (H - bot) + '" x2="' + W + '" y2="' + (H - bot) + '" stroke="#0e2468" stroke-opacity=".25"/>';
      p.forEach(function (x, i) {
        var h = Math.max(2, (H - top - bot) * x[2] / max), X = gap + i * (bw + gap), Y = H - bot - h;
        svg += '<rect x="' + X.toFixed(1) + '" y="' + Y.toFixed(1) + '" width="' + bw.toFixed(1) + '" height="' + h.toFixed(1) + '" rx="5" fill="' + (i === n - 1 ? "#1e46c8" : "#7a8ba8") + '"/>';
        svg += '<text x="' + (X + bw / 2).toFixed(1) + '" y="' + (Y - 7).toFixed(1) + '" text-anchor="middle" font-size="' + (n > 8 ? 12 : 14) + '" font-weight="700" fill="#0b1a46">' + fmt(x[2]) + '</text>';
        svg += '<text x="' + (X + bw / 2).toFixed(1) + '" y="' + (H - 12) + '" text-anchor="middle" font-size="' + (n > 8 ? 11 : 13) + '" fill="#4d5d80">' + x[0] + '</text>';
      });
      ch.innerHTML = svg + "</svg>";
      $("#pst-title").textContent = d.name; $("#pst-note").textContent = d.note;
      rows.innerHTML = p.map(function (x) { return "<tr><td>" + x[0] + "</td><td>" + x[2].toLocaleString("en-GB") + " " + d.unit + "</td></tr>"; }).join("");
      var opts = p.map(function (x, i) { return '<option value="' + i + '">' + x[0] + "</option>"; }).join("");
      a.innerHTML = opts; b.innerHTML = opts; a.value = "0"; b.value = String(n - 1); calc();
    }
    function calc() {
      var d = window.PST[cur], p = d.pts, x = p[+a.value], y = p[+b.value];
      if (+a.value >= +b.value) { out.textContent = "Pick a 'To' date after the 'From' date."; return; }
      var ratio = y[2] / x[2], yrs = y[1] - x[1], pct = (ratio - 1) * 100, cagr = (Math.pow(ratio, 1 / yrs) - 1) * 100;
      out.textContent = d.name + ": " + fmt(x[2]) + " (" + x[0] + ") to " + fmt(y[2]) + " (" + y[0] + ") = " + ratio.toFixed(ratio < 10 ? 1 : 0) + " times bigger, +" + Math.round(pct).toLocaleString("en-GB") + "% in about " + yrs.toFixed(1) + " years" + (yrs >= 0.9 ? ", about +" + Math.round(cagr) + "% a year on average." : ".");
    }
    $$("button", set).forEach(function (btn) {
      btn.addEventListener("click", function () {
        cur = btn.dataset.v;
        $$("button", set).forEach(function (z) { z.setAttribute("aria-pressed", z === btn ? "true" : "false"); });
        draw();
      });
    });
    a.addEventListener("change", calc); b.addEventListener("change", calc);
    draw();
    var cp = $("#pst-copy");
    if (cp) cp.addEventListener("click", function () {
      var t = $("#pst-cite").textContent, m = $("#pst-copied");
      try { navigator.clipboard.writeText(t).then(function () { m.textContent = "Copied."; }, function () { m.textContent = "Select the text above and copy it."; }); }
      catch (err) { m.textContent = "Select the text above and copy it."; }
    });
  })();

  // Christmas Americano round planner (americano page)
  (function () {
    var rows = document.getElementById("xm-rows");
    if (!rows) return;
    var pl = document.getElementById("xm-players"), co = document.getElementById("xm-courts"), mi = document.getElementById("xm-mins"), note = document.getElementById("xm-note");
    function num(el, lo, hi, d) { var v = parseInt(el.value, 10); if (isNaN(v)) v = d; return Math.max(lo, Math.min(hi, v)); }
    function calc() {
      var n = num(pl, 4, 24, 12), c = num(co, 1, 6, 3), m = num(mi, 45, 300, 120);
      var used = Math.min(Math.floor(n / 4), c), onCourt = used * 4, rest = n - onCourt, play = m - 10;
      rows.innerHTML = [12, 16, 21, 24, 32].map(function (p) {
        var r = Math.max(0, Math.floor(play / (p * 0.5 + 3)));
        var each = r * onCourt / n;
        return "<tr><td>" + p + " points</td><td>" + r + " rounds</td><td>" + (rest ? "about " + (Math.round(each * 10) / 10) : r) + "</td></tr>";
      }).join("");
      note.textContent = onCourt + " players on " + used + (used === 1 ? " court" : " courts") + " each round" + (rest ? ", " + rest + " resting each round (the draw shares the rests)." : ", nobody rests.") + (c > used ? " You only need " + used + (used === 1 ? " court." : " courts.") : "");
    }
    [pl, co, mi].forEach(function (el) { el.addEventListener("input", calc); });
    calc();
  })();

  // Americano rest planner (americano page, 28 Dec 2026)
  (function () {
    var out = document.getElementById("amr-out");
    if (!out) return;
    var pe = document.getElementById("amr-p"), ce = document.getElementById("amr-c"), re = document.getElementById("amr-r"), note = document.getElementById("amr-note");
    function num(el, lo, hi, d) { var v = parseInt(el.value, 10); if (isNaN(v)) v = d; return Math.max(lo, Math.min(hi, v)); }
    function gcd(a, b) { return b ? gcd(b, a % b) : a; }
    function pl(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }
    function calc() {
      var n = num(pe, 4, 24, 10), c = num(ce, 1, 6, 2), r = num(re, 1, 30, 7);
      var used = Math.min(c, Math.floor(n / 4)), play = used * 4, rest = n - play;
      var slots = r * play, lo = Math.floor(slots / n), hi = Math.ceil(slots / n), nHi = slots - lo * n;
      var cycle = rest ? n / gcd(n, rest) : 1;
      var fair = []; for (var k = cycle; k <= 30 && fair.length < 4; k += cycle) fair.push(k);
      var rows = [
        ["Each round", play + " play on " + pl(used, "court") + (rest ? ", " + rest + " rest" : ", nobody rests")],
        ["Matches each in " + pl(r, "round"), lo === hi ? "Everyone plays " + pl(lo, "match") : (n - nHi) + " players play " + lo + ", " + nHi + " play " + hi],
        ["Rests each", rest ? (r - hi === r - lo ? pl(r - lo, "rest") + " for everyone" : "Between " + (r - hi) + " and " + (r - lo)) : "None"],
        ["Rounds that make it equal", rest ? fair.join(", ") + (fair.length ? "" : "none up to 30") : "Any number"],
        ["Rounds to partner everyone once", "At least " + (n - 1) + (rest ? " (more with rests)" : "")]
      ];
      out.innerHTML = rows.map(function (x) { return "<tr><th scope=\"row\">" + x[0] + "</th><td>" + x[1] + "</td></tr>"; }).join("");
      var msg = lo === hi ? "Fair: everyone plays the same number of matches, so total points decide the winner." : "Not equal: rank by points per match (this tool does it for you), or play " + fair[0] + " rounds" + (fair[1] ? " or " + fair[1] : "") + ".";
      if (c > used) msg += " You only need " + pl(used, "court") + ".";
      note.textContent = msg;
    }
    [pe, ce, re].forEach(function (el) { el.addEventListener("input", calc); });
    calc();
  })();

  /* ---------- World Cup team tie scorer ---------- */
  (function () {
    var root = $("#wt"), out = $("#wt-out"); if (!root || !out) return;
    var ids = []; [1, 2, 3].forEach(function (m) { [1, 2, 3].forEach(function (k) { ids.push("wt-" + m + "-" + k); }); });
    function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
    function parse(v) { var m = String(v || "").trim().match(/^(\d{1,2})\s*[-:\/ ]\s*(\d{1,2})/); return m ? [+m[1], +m[2]] : null; }
    function calc() {
      var A = ($("#wt-a").value || "Your team").trim(), B = ($("#wt-b").value || "Opponents").trim();
      var wa = 0, wb = 0, sa = 0, sb = 0, ga = 0, gb = 0, lines = [], open = [];
      [1, 2, 3].forEach(function (m) {
        var a = 0, b = 0, any = false;
        [1, 2, 3].forEach(function (k) { var p = parse($("#wt-" + m + "-" + k).value); if (!p) return; any = true; ga += p[0]; gb += p[1]; if (p[0] > p[1]) a++; else if (p[1] > p[0]) b++; });
        sa += a; sb += b;
        if (!any) { open.push(m); lines.push("Match " + m + ": not played"); return; }
        if (a >= 2 || (a > b && a + b >= 2)) { wa++; lines.push("Match " + m + ": " + esc(A) + " (" + a + "-" + b + " sets)"); }
        else if (b >= 2 || (b > a && a + b >= 2)) { wb++; lines.push("Match " + m + ": " + esc(B) + " (" + b + "-" + a + " sets)"); }
        else { open.push(m); lines.push("Match " + m + ": not finished (" + a + "-" + b + " sets)"); }
      });
      var h, txt;
      if (wa >= 2 || wb >= 2) {
        var W = wa > wb ? A : B; h = esc(W) + " win " + Math.max(wa, wb) + "-" + Math.min(wa, wb);
        txt = (wa + wb === 2 && open.length ? "Two matches won, so the tie is decided and match " + open.join(" and ") + " is usually not played." : "Decided in the third match.");
        out.className = "result good";
      } else if (wa + wb === 0) { h = "Enter scores"; txt = "Type the set scores of each match, your team first (e.g. 6-4)."; out.className = "result"; }
      else { h = "Tie level or open: " + wa + "-" + wb; txt = "A team needs two match wins. Keep going."; out.className = "result mid"; }
      out.innerHTML = '<span class="pill b">Tie result</span><h2 style="margin-top:10px">' + h + "</h2><p>" + txt + '</p><dl class="spec"><dt>Matches</dt><dd>' + wa + "-" + wb + "</dd><dt>Sets</dt><dd>" + sa + "-" + sb + "</dd><dt>Games</dt><dd>" + ga + "-" + gb + "</dd></dl><p>" + lines.join("<br>") + "</p>";
    }
    ids.concat(["wt-a", "wt-b"]).forEach(function (i) { $("#" + i).addEventListener("input", calc); });
    $("#wt-demo").addEventListener("click", function () {
      var d = { "wt-a": "Spain", "wt-b": "Argentina", "wt-1-1": "5-7", "wt-1-2": "7-5", "wt-1-3": "6-2", "wt-2-1": "1-6", "wt-2-2": "2-6", "wt-2-3": "", "wt-3-1": "6-3", "wt-3-2": "6-2", "wt-3-3": "" };
      Object.keys(d).forEach(function (k) { $("#" + k).value = d[k]; }); calc();
    });
    $("#wt-clear").addEventListener("click", function () { ids.forEach(function (i) { $("#" + i).value = ""; }); calc(); });
    calc();
  })();

  /* ---------- world cup country record finder (#wcf) ---------- */
  (function () {
    var root = $("#wcf"), t = $("#wcf-t"), out = $("#wcf-out"); if (!root || !t || !out) return;
    var rows = $$("tbody tr", t);
    function yrs(a) { return a.length ? a.join(", ") : "none"; }
    function run(c) {
      if (c === "all") {
        rows.forEach(function (r) { r.style.background = ""; r.style.opacity = ""; });
        out.innerHTML = "<p style=\"margin:0\"><strong>All editions:</strong> 17 men's titles awarded (no final in 2018). Argentina 12, Spain 5.</p>";
        return;
      }
      var g = [], s = [], b = [];
      rows.forEach(function (r) {
        var y = r.dataset.y, hit = false;
        if (r.dataset.g === c) { g.push(y); hit = true; }
        if (r.dataset.s === c) { s.push(y); hit = true; }
        if (r.dataset.b === c) { b.push(y); hit = true; }
        r.style.background = hit ? "rgba(212,245,60,.22)" : "";
        r.style.opacity = hit ? "" : ".45";
      });
      var n = g.length + s.length + b.length;
      var line = g.length ? c + " has won the men's World Cup " + g.length + " time" + (g.length === 1 ? "" : "s") + ", most recently in " + g[0] + "." : c + " has not won the men's World Cup yet; its best finish is " + (s.length ? "silver (" + s[0] + ")." : "bronze (" + b[0] + ").");
      out.innerHTML = "<p style=\"margin:0 0 6px\"><strong>" + c + ": " + n + " medal" + (n === 1 ? "" : "s") + "</strong> &middot; " + line + "</p>" +
        "<p class=\"muted\" style=\"margin:0\">Gold: " + yrs(g) + "<br>Silver: " + yrs(s) + "<br>Bronze: " + yrs(b) + "</p>";
    }
    $$("[data-wcf]", root).forEach(function (grp) { choose(grp, run); });
  })();

  /* ---------- world cup 2026 country path (#wcp) ---------- */
  (function () {
    var root = $("#wcp"), sel = $("#wcp-c"), out = $("#wcp-out"); if (!root || !sel || !out) return;
    var data; try { data = JSON.parse(root.getAttribute("data-wcp")); } catch (err) { return; }
    var ORD = ["", "1st", "2nd", "3rd", "4th"];
    function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }
    function block(name, ev, d, miss) {
      if (!d) return "<div class=\"card\" style=\"padding:12px 14px\"><h3 style=\"margin:0 0 4px\">" + name + "</h3><p class=\"muted\" style=\"margin:0\">" + (miss && miss[ev] ? esc(miss[ev]) : "Did not play this event in 2026.") + "</p></div>";
      var through = d.p <= 2 ? "went through to the quarter-finals (places 1-8)" : "went into the draw for places 9-16";
      var steps = d.after.length ? "<ol style=\"margin:8px 0 0;padding-left:20px\">" + d.after.map(function (a) { return "<li>" + esc(a) + "</li>"; }).join("") + "</ol>" : "";
      return "<div class=\"card\" style=\"padding:12px 14px\"><h3 style=\"margin:0 0 4px\">" + name + "</h3>" +
        (d.q ? "<p style=\"margin:0 0 6px\"><span class=\"pill\">How it got in</span> " + esc(d.q) + "</p>" : "") +
        "<p style=\"margin:0\">Group " + d.g + ": finished <strong>" + ORD[d.p] + "</strong> and " + through + ".</p>" +
        "<p class=\"muted\" style=\"margin:4px 0 0;font-size:.9rem\">Group rivals: " + d.mates.map(esc).join(", ") + "</p>" + steps + "</div>";
    }
    function run() {
      var c = sel.value;
      if (!c || !data[c]) { out.innerHTML = "<p class=\"muted\" style=\"margin:0\">Choose a country to see its 2026 World Cup.</p>"; return; }
      var d = data[c], both = d.m && d.w;
      var intro = both ? "played both the men's and women's events" : (d.m ? "played the men's event only" : (d.w ? "played the women's event only" : "tried to qualify but did not reach Doha"));
      out.innerHTML = "<p style=\"margin:0 0 10px\"><strong>" + esc(c) + "</strong> " + intro + ".</p>" +
        "<div class=\"grid\" style=\"gap:10px\">" + block("Men", "m", d.m, d.miss) + block("Women", "w", d.w, d.miss) + "</div>" +
        "<p class=\"muted\" style=\"margin:10px 0 0;font-size:.9rem\">All-time men's medals: use the <a href=\"#wcf\">country record finder</a> below.</p>";
      try { localStorage.setItem("pgb-wcp", c); } catch (err) {}
    }
    sel.addEventListener("change", run);
    try { var saved = localStorage.getItem("pgb-wcp"); if (saved && data[saved]) sel.value = saved; } catch (err) {}
    run();
  })();

  /* ---------- world cup 2026 finals player finder (#wcpl) ---------- */
  (function () {
    var root = $("#wcpl"), sel = $("#wcpl-s"), out = $("#wcpl-out"); if (!root || !sel || !out) return;
    var data; try { data = JSON.parse(root.getAttribute("data-wcpl")); } catch (err) { return; }
    function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }
    function rk(r) { return r ? "No." + String(r).replace("*", "") : "outside the top 20"; }
    function num(r) { return r ? parseInt(r, 10) : 21; }
    function run() {
      var i = sel.value;
      if (i === "" || !data[+i]) { out.innerHTML = "<p class=\"muted\" style=\"margin:0\">Choose a player to see their World Cup final.</p>"; return; }
      var d = data[+i], name = d[0], c = d[1], ev = d[2], m = d[3], pa = d[4], op = d[5], res = d[6], r = d[7];
      var mate = null, opp = [];
      data.forEach(function (x) {
        if (x[0] === pa && x[2] === ev) mate = x;
        if (x[2] === ev && x[3] === m && x[1] !== c) opp.push(x);
      });
      var mine = num(r) + (mate ? num(mate[7]) : 21), theirs = opp.reduce(function (t, x) { return t + num(x[7]); }, 0);
      var won = res.indexOf("Won") === 0, note;
      if (opp.length !== 2 || !mate) note = "";
      else if (mine === theirs) note = "The two pairs were level on our ranking count.";
      else if ((mine < theirs) === won) note = won ? "As expected on paper: this was the higher-ranked pair." : "As expected on paper: the opponents were the higher-ranked pair.";
      else note = won ? "An upset on paper: this pair was lower-ranked than the opponents and still won." : "An upset on paper: this pair was higher-ranked but lost.";
      out.innerHTML = "<div class=\"card\" style=\"padding:12px 14px\"><h3 style=\"margin:0 0 6px\">" + esc(name) + " (" + esc(c) + ")</h3>" +
        "<p style=\"margin:0 0 6px\"><span class=\"pill\">" + esc(ev) + "'s final, match " + m + "</span> " + "<strong>" + esc(res) + "</strong></p>" +
        "<p style=\"margin:0\">Partner: " + esc(pa) + (mate ? " (" + rk(mate[7]) + ")" : "") + ". Opponents: " + esc(op) + (opp.length === 2 ? " (" + rk(opp[0][7]) + " and " + rk(opp[1][7]) + ")" : "") + ".</p>" +
        "<p style=\"margin:6px 0 0\">" + esc(name) + " was " + rk(r) + " in the FIP ranking of 14 Dec 2026." + (note ? " " + note : "") + "</p>" +
        "<p class=\"muted\" style=\"margin:6px 0 0;font-size:.85rem\">How we compare: we add the two players' ranks (outside the top 20 counts as 21). Lower total = higher-ranked pair. It is a rough guide, not an official seeding.</p></div>";
      try { localStorage.setItem("pgb-wcpl", i); } catch (err) {}
    }
    sel.addEventListener("change", run);
    try { var saved = localStorage.getItem("pgb-wcpl"); if (saved && data[+saved]) sel.value = saved; } catch (err) {}
    run();
  })();

  /* ---------- senior age group finder (#sag) ---------- */
  (function () {
    var root = $("#sag"), y = $("#sag-y"), out = $("#sag-out"); if (!root || !y || !out) return;
    var yr = 2027, FIP = [40, 45, 50, 55, 60], LTA = [40, 50, 60];
    function upto(list, age) { return list.filter(function (g) { return g <= age; }); }
    function next(list, age) { for (var i = 0; i < list.length; i++) if (list[i] > age) return list[i]; return null; }
    function fmt(a) { return a.length ? a.map(function (g) { return g + "+"; }).join(", ") : "none yet"; }
    function run() {
      var b = parseInt(y.value, 10);
      if (!b || b < 1920 || b > yr) { out.innerHTML = "<h2>Your age groups</h2><p>Enter a year of birth between 1920 and " + yr + ".</p>"; return; }
      var age = yr - b, f = upto(FIP, age), l = upto(LTA, age), nf = next(FIP, age), h = "";
      h += "<h2>You reach " + age + " in " + yr + "</h2>";
      if (age < 35) {
        h += "<p>You are too young for senior groups in " + yr + ". Play open events and social games. Senior events start at 35+ in the UK (the year you turn " + 35 + ": " + (b + 35) + ").</p>";
      } else {
        h += "<p style=\"margin:0 0 6px\"><strong>FIP senior groups (as in 2026):</strong> " + fmt(f) + (f.length ? " &middot; your own group: <strong>" + f[f.length - 1] + "+</strong>" : "") + "</p>";
        h += "<p style=\"margin:0 0 6px\"><strong>LTA Padel senior rankings:</strong> " + fmt(l) + "</p>";
        h += "<p style=\"margin:0 0 6px\"><strong>LTA age-group events:</strong> run from 35+ up to 80+; you meet the age rule for any group of " + age + " or younger (check each event's groups).</p>";
        if (nf) h += "<p class=\"muted\" style=\"margin:0\">Next FIP group: " + nf + "+ in " + (b + nf) + ".</p>";
        else h += "<p class=\"muted\" style=\"margin:0\">You are in the oldest FIP group (60+).</p>";
      }
      out.innerHTML = h;
    }
    $$("[data-sag]", root).forEach(function (g) { choose(g, function (v) { yr = parseInt(v, 10); run(); }); });
    y.addEventListener("input", run);
    run();
  })();

  /* ---------- senior weekly padel planner (#swp) ---------- */
  (function () {
    var root = $("#swp"), out = $("#swp-out"), dayBox = $("#swp-days"); if (!root || !out || !dayBox) return;
    var NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
    var v = { age: "65", len: "60", eff: "social", stage: "new" }, days = [1, 5];
    try { var sv = JSON.parse(localStorage.getItem("pgb-swp") || "null"); if (sv && sv.v && sv.days) { v = sv.v; days = sv.days; } } catch (err) {}
    function sync() {
      $$("button", dayBox).forEach(function (b) { b.setAttribute("aria-pressed", days.indexOf(+b.dataset.d) > -1 ? "true" : "false"); });
      $$("[data-swp]", root).forEach(function (g) { var k = g.getAttribute("data-swp"); $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === v[k] ? "true" : "false"); }); });
    }
    function run() {
      try { localStorage.setItem("pgb-swp", JSON.stringify({ v: v, days: days })); } catch (err) {}
      var n = days.length, plan = [], i;
      if (!n) { out.innerHTML = "<h2>Your padel week</h2><p>Tap at least one day you play padel.</p>"; return; }
      for (i = 0; i < 7; i++) plan.push(days.indexOf(i) > -1 ? "padel" : "");
      var free = []; for (i = 0; i < 7; i++) if (!plan[i]) free.push(i);
      var needStr = 2, needBal = v.age === "65" ? 3 : 0, str = 0, bal = 0;
      // strength + balance on free days, not right before a padel day if possible
      var order = free.slice().sort(function (a, b) { return (plan[(a + 1) % 7] === "padel") - (plan[(b + 1) % 7] === "padel"); });
      order.forEach(function (d) {
        if (str < needStr && plan[(d + 6) % 7] !== "str") { plan[d] = "str"; str++; }
      });
      order.forEach(function (d) { if (str < needStr && !plan[d]) { plan[d] = "str"; str++; } });
      bal = str;
      var rest = 0;
      free.forEach(function (d) { if (!plan[d]) { if (bal < needBal) { plan[d] = "bal"; bal++; } else if (rest < 1) { plan[d] = "rest"; rest++; } else plan[d] = "walk"; } });
      if (bal < needBal) { // not enough free days: add short balance work after padel
        for (i = 0; i < 7 && bal < needBal; i++) if (plan[i] === "padel") { plan[i] = "padel+bal"; bal++; }
      }
      var back = [], len = +v.len;
      for (i = 0; i < 7; i++) if (days.indexOf(i) > -1 && days.indexOf((i + 1) % 7) > -1) back.push(NAMES[i] + "-" + NAMES[(i + 1) % 7]);
      var share = v.eff === "comp" ? 0.85 : 0.75, act = Math.round(n * len * share), eq = v.eff === "comp" ? act * 2 : act;
      var walks = plan.filter(function (x) { return x === "walk" || x === "bal"; }).length, total = eq + walks * 30;
      var LAB = { padel: ["Padel", len + " min, warm up first"], "padel+bal": ["Padel", len + " min + 10 min balance after"], str: ["Strength + balance", "20 to 30 min: squats, calf raises, one-leg stands"], bal: ["Balance + walk", "10 min balance, 30 min brisk walk"], walk: ["Walk", "30 min brisk walk"], rest: ["Rest", "Easy day, gentle stretching"] };
      var h = "<h2>" + n + " padel day" + (n > 1 ? "s" : "") + " a week</h2>";
      h += "<ol style=\"list-style:none;padding:0;margin:10px 0;display:grid;gap:6px\">";
      for (i = 0; i < 7; i++) { var L = LAB[plan[i]] || LAB.rest; h += "<li style=\"display:grid;grid-template-columns:3.2em 1fr;gap:8px\"><strong style=\"color:" + (plan[i].indexOf("padel") === 0 ? "var(--ball)" : "#9fb0e0") + "\">" + NAMES[i] + "</strong><span><strong>" + L[0] + "</strong> &middot; " + L[1] + "</span></li>"; }
      h += "</ol><dl class=\"spec\">";
      h += "<dt>Activity</dt><dd>About " + total + " moderate min (" + (total >= 150 ? "meets 150" : (150 - total) + " short of 150") + ")</dd>";
      h += "<dt>Strength days</dt><dd>" + str + " of 2" + (str >= 2 ? " (met)" : "") + "</dd>";
      if (needBal) h += "<dt>Balance days (65+)</dt><dd>" + Math.min(bal, 7) + " of 3" + (bal >= 3 ? " (met)" : "") + "</dd>";
      h += "</dl>";
      if (n >= 5) h += "<p><strong>That is a lot of padel.</strong> Keep at least one full rest day and make some games easy ones.</p>";
      if (back.length && v.stage === "new") h += "<p><strong>Back-to-back days:</strong> " + back.join(", ") + ". In your first months, leave a rest day between games so your calves and Achilles can recover.</p>";
      else if (back.length) h += "<p>Back-to-back days (" + back.join(", ") + "): fine if you feel good, but make the second game an easy one.</p>";
      if (total < 150) h += "<p>Add a game, a longer booking or more brisk walks to reach 150 minutes.</p>";
      h += "<p class=\"muted\" style=\"margin:0\">Next: " + pgbLk("padel-workout", "workout builder") + " &middot; " + pgbLk("warm-up", "warm-up timer") + "</p>";
      out.innerHTML = h;
    }
    $$("button", dayBox).forEach(function (b) {
      b.addEventListener("click", function () {
        var d = +b.dataset.d, k = days.indexOf(d);
        if (k > -1) days.splice(k, 1); else days.push(d);
        days.sort(); sync(); run();
      });
    });
    $$("[data-swp]", root).forEach(function (g) { var k = g.getAttribute("data-swp"); choose(g, function (x) { v[k] = x; run(); }); });
    sync(); run();
  })();

  /* ---------- back to padel after a hip or knee replacement (#jrp) ---------- */
  (function () {
    var root = $("#jrp"), out = $("#jrp-out"), box = $("#jrp-c"); if (!root || !out || !box) return;
    var v = { joint: "knee", time: "6m" };
    function has(k) { var i = $("input[value='" + k + "']", box); return !!(i && i.checked); }
    function run() {
      var J = v.joint === "hip" ? "hip" : "knee", t = v.time, h, steps = [];
      var early = t === "6w" || t === "3m";
      if (t === "6w") {
        h = "<h2>Recovery first: no padel yet</h2><p>The first weeks are for healing and your physio plan. Hospitals put a typical " + J + " recovery at about " + (J === "hip" ? "4 to 6" : "6 to 10") + " weeks before most everyday activity feels normal.</p>";
        steps = ["Do your physio exercises every day", "Short, regular walks, building up slowly", "Ask your surgeon when racket sports could be possible for you"];
      } else if (t === "3m") {
        h = "<h2>Rebuild: get fit for padel off court</h2><p>Hospitals often allow golf and exercise bikes from about 6 weeks and tennis from about 3 months. Use this time to get your legs ready.</p>";
        steps = ["Exercise bike, walking and your rehab strength work", "Practise lunges, split squats and side steps until they feel easy", "Book a check with your surgeon around 3 months"];
      } else if (!has("ok")) {
        h = "<h2>Ask your surgeon first</h2><p>Many people return to doubles racket sports 3 to 6 months after a " + J + " replacement, but your surgeon knows your operation and your joint. Ask: \"Can I play padel, a doubles racket sport like pickleball, with quick stops and lunges?\"</p>";
        steps = ["Ask your surgeon about padel at your next visit", "Keep up strength and balance work", "Come back to this checker once you have an answer"];
      } else if (!has("lunge") || !has("walk")) {
        h = "<h2>Almost there: finish the groundwork</h2><p>Your surgeon is happy, but padel needs " + (!has("walk") ? "pain-free walking" : "") + (!has("walk") && !has("lunge") ? " and " : "") + (!has("lunge") ? "easy lunges and side steps" : "") + " first. HSS physios say racket-style lunges and split squats should feel easy before you return.</p>";
        steps = ["Lunges, split squats and side steps 2 to 3 times a week", "Walk 30 minutes most days", "Start court time once both feel easy"];
      } else {
        h = "<h2>Ready for gentle doubles</h2><p>You have the clearances and the groundwork. Start slowly: sources say full strength can take up to a year.</p>";
        steps = [(has("before") ? "First session: 30 to 45 minutes of rallies with friends, no match" : "Book a beginner lesson first, so you learn to move well from the start"), "Then easy doubles, about 60 minutes, with a rest day between games", "Small steps instead of long stretches; let your partner take lobs over your head", "Stop if the " + J + " swells, hurts or feels unstable"];
      }
      h += "<ol style=\"margin:8px 0 10px 1.1em;padding:0\">" + steps.map(function (s) { return "<li>" + s + "</li>"; }).join("") + "</ol>";
      if (!early && !has("pt")) h += "<p><strong>Tip:</strong> ask your physio to add padel moves (lunges, turns, side steps) to your last rehab sessions.</p>";
      h += "<p class=\"muted\" style=\"margin:0\">A general guide, not medical advice. Next: " + pgbLk("warm-up", "warm-up timer") + " &middot; " + pgbLk("padel-shoes", "padel shoes") + "</p>";
      out.innerHTML = h;
    }
    $$("[data-jrp]", root).forEach(function (g) { var k = g.getAttribute("data-jrp"); choose(g, function (x) { v[k] = x; run(); }); });
    box.addEventListener("change", run);
    run();
  })();

  /* ---------- padel with arthritis: next-session adjuster (#oa) ---------- */
  (function () {
    var root = $("#oa"), out = $("#oa-out"); if (!root || !out) return;
    var v = { during: "fine", next: "same", now: "60" };
    var shorter = { "30": "20 to 30 minutes of easy rallies", "60": "about 40 minutes", "90": "about 60 minutes" };
    var longer = { "30": "about 45 minutes", "60": "up to 75 to 90 minutes if you enjoy it", "90": "the same 90 minutes; no need for more" };
    function run() {
      var h, steps;
      if (v.next === "swell") {
        h = "<h2>Rest it and get it checked</h2><p>A swollen or hot joint, or a knee that gives way, is not normal post-game ache. Hospital sports doctors say to get care if this happens.</p>";
        steps = ["No padel until it has been looked at", "Call your GP or physio and say it happened after padel", "Gentle movement and a cold pack wrapped in a cloth (up to about 15 to 20 minutes) can ease it meanwhile"];
      } else if (v.next === "worse" || v.during === "sharp") {
        h = "<h2>Ease off for now</h2><p>" + (v.during === "sharp" ? "Sharp or rising pain while you play means back off, not push on." : "Pain that is still worse after 2 days means the last game was too much for now.") + " Flare-ups usually settle in a few days.</p>";
        steps = ["Skip padel until the joint is back to its usual self", "Keep moving gently: walks, a bike and your strength exercises", "Next game: " + shorter[v.now] + ", doubles, no sprinting for lobs", "If it is still worse after a week, ask your GP or physio"];
      } else if (v.during === "ache" || v.next === "stiff") {
        h = "<h2>Normal: keep the same amount</h2><p>Some ache or stiffness that settles within a day or two is normal with arthritis and is not a sign of damage. Stay at this level until it feels easy.</p>";
        steps = ["Next game: the same length, with a rest day before it", "Warm up longer: 10 minutes of mini squats, calf raises and hip swings", "Strength work 2 to 3 times a week (sit-to-stand, bridges, heel raises)", "Add time only after 2 or 3 games with no extra ache"];
      } else {
        h = "<h2>Going well: build up slowly</h2><p>No pain during play and nothing the next day. You can add a little, one step at a time.</p>";
        steps = ["Next game: " + longer[v.now] + ", or one extra game a week, not both", "Keep a rest day between games", "Keep up the warm-up and leg strength work"];
      }
      h += "<ol style=\"margin:8px 0 10px 1.1em;padding:0\">" + steps.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ol>";
      h += "<p class=\"muted\" style=\"margin:0\">A general guide, not medical advice. Next: " + pgbLk("padel-knee-pain", "knee pain checker") + " &middot; " + pgbLk("warm-up", "warm-up timer") + "</p>";
      out.innerHTML = h;
    }
    $$("[data-oa]", root).forEach(function (g) { var k = g.getAttribute("data-oa"); choose(g, function (x) { v[k] = x; run(); }); });
    run();
  })();

  /* ---------- best players filter ---------- */
  (function () {
    var root = $("#bpl"), t = $("#bpl-t"); if (!root || !t) return;
    var F = { g: "all", era: "all" };
    $$("[data-bpl]", root).forEach(function (g) { choose(g, function (v) { F[g.dataset.bpl] = v; run(); }); });
    function run() {
      var n = 0;
      $$("tbody tr", t).forEach(function (r) {
        var ok = (F.g === "all" || r.dataset.g === F.g) && (F.era === "all" || (" " + r.dataset.era + " ").indexOf(" " + F.era + " ") > -1);
        r.hidden = !ok; if (ok) n++;
      });
      $("#bpl-n").textContent = "Showing " + n + " player" + (n === 1 ? "" : "s") + ".";
    }
    run();
  })();

  /* ---------- racket legal size checker (racket-balance #legal) ---------- */
  (function () {
    var out = $("#rz-out"); if (!out) return;
    var F = [["rz-len", "Length", 45.5, "cm", "45.5 cm"], ["rz-wid", "Width", 26, "cm", "26 cm"], ["rz-thk", "Thickness", 38 * 1.025, "mm", "38 mm (+2.5%)"], ["rz-cord", "Wrist cord", 35, "cm", "35 cm"]];
    function num(id) { var v = $("#" + id).value.trim(); return v === "" ? null : parseFloat(v); }
    function calc() {
      var rows = [], bad = 0, done = 0;
      F.forEach(function (f) {
        var v = num(f[0]); if (v === null || isNaN(v)) return; done++;
        var ok = v <= f[2] + 1e-9; if (!ok) bad++;
        rows.push("<dt>" + f[1] + "</dt><dd>" + v + " " + f[3] + (ok ? " &#10003; within " : " &#10007; over ") + f[4] + "</dd>");
      });
      var h = num("rz-hole");
      if (h !== null && !isNaN(h) && h > 0) { done++; var hok = h >= 9 && h <= 13; if (!hok) bad++; rows.push("<dt>Holes</dt><dd>" + h + " mm" + (hok ? " &#10003; within 9 to 13 mm" : " &#10007; outside 9 to 13 mm") + "</dd>"); }
      var t = num("rz-thk"), note = "";
      if (t !== null && !isNaN(t) && t <= 38.95) note = t >= 37.5 ? "A standard 38 mm profile: the most common adult size." : t >= 35.5 ? "A thinner profile: usually a little quicker to swing." : "A slim profile, common on junior rackets.";
      if (!done) { out.className = "result"; out.innerHTML = "<h2>Your check</h2><p>Enter your racket's sizes.</p>"; return; }
      out.className = bad ? "result bad" : "result";
      out.innerHTML = '<span class="pill ' + (bad ? "i" : "b") + '">Size check</span><h2 style="margin-top:10px">' + (bad ? bad + " size" + (bad > 1 ? "s" : "") + " outside the rules" : "Within the FIP size limits") + '</h2><dl class="spec">' + rows.join("") + "</dl><p>" + (bad ? "A racket outside these limits can't be used in official competition. Measure again at the widest or thickest point to be sure." : "Fine for club and tournament play on size. The rules set no weight or balance limit.") + (note ? " " + note : "") + '</p><p class="wr-src">Next: <a href="#thickness">36 vs 38 mm</a>, <a href="#measure">measure your balance</a> or the ' + pgbLk("racket-finder", "racket finder") + '.</p>';
    }
    ["rz-len", "rz-wid", "rz-thk", "rz-cord", "rz-hole"].forEach(function (i) { $("#" + i).addEventListener("input", calc); });
    calc();
  })();

  /* ---------- Finals qualifiers men/women toggle ---------- */
  (function () {
    var g = $("#ppq-seg"), m = $("#ppq-m"), w = $("#ppq-w"); if (!g || !m || !w) return;
    g.addEventListener("click", function (ev) {
      var b = ev.target.closest("button"); if (!b) return;
      $$("button", g).forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      m.hidden = b.dataset.v !== "m"; w.hidden = b.dataset.v !== "w";
    });
  })();

  /* ---------- racket database: filter + similar racket (padel-racket-database) ---------- */
  (function () {
    var root = $("#rdb"), t = $("#rdb-t"), dEl = $("#rdb-data"); if (!root || !t || !dEl) return;
    var D = []; try { D = JSON.parse(dEl.textContent); } catch (x) { return; }
    var F = { sh: "all", lv: "all", st: "all", w: "all" }, br = $("#rdb-br");
    $$("[data-rdb]", root).forEach(function (g) { choose(g, function (v) { F[g.dataset.rdb] = v; run(); }); });
    br.addEventListener("change", run);
    function run() {
      var n = 0;
      $$("tbody tr", t).forEach(function (r) {
        var ok = (F.sh === "all" || r.dataset.sh === F.sh) && (F.st === "all" || r.dataset.st === F.st) &&
          (F.lv === "all" || (" " + r.dataset.lv + " ").indexOf(" " + F.lv + " ") > -1) &&
          (F.w === "all" || +r.dataset.w <= +F.w) && (br.value === "all" || r.dataset.br === br.value);
        r.hidden = !ok; if (ok) n++;
      });
      $("#rdb-n").textContent = n ? "Showing " + n + " racket" + (n === 1 ? "" : "s") + "." : "No racket matches all of that. Try 'Any' on one filter.";
    }
    run();
    var me = $("#rdb-me"), out = $("#rdb-out"), wg = $('[data-rdb="want"]'), want = "same"; if (!me || !out || !wg) return;
    choose(wg, function (v) { want = v; sim(); }); me.addEventListener("change", sim);
    function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
    function dist(a, b) { return Math.abs(a.p - b.p) * 1.2 + Math.abs(a.l - b.l) * 1.5 + Math.abs(a.w - b.w) / 8 + (a.sh === b.sh ? 0 : 0.6); }
    function sim() {
      var a = null; D.forEach(function (r) { if (r.id === me.value) a = r; }); if (!a) return;
      var c = D.filter(function (r) { return r.id !== a.id; }), why;
      if (want === "control") { c = c.filter(function (r) { return r.p < a.p; }); why = "lower power score (shape + balance + style)"; }
      else if (want === "power") { c = c.filter(function (r) { return r.p > a.p; }); why = "higher power score (shape + balance + style)"; }
      else if (want === "light") { c = c.filter(function (r) { return r.w <= a.w - 5; }); why = "at least 5 g lighter on average"; }
      else if (want === "cheap") { c = a.eur ? c.filter(function (r) { return r.eur && r.eur < a.eur; }) : []; why = "lower typical euro price"; }
      else why = "closest overall";
      c.sort(function (x, y) { return dist(a, x) - dist(a, y); });
      var top = c.slice(0, 3), h = '<span class="pill b">' + esc(a.n) + "</span>";
      if (!top.length) {
        out.innerHTML = h + '<h2 style="margin-top:10px">Nothing in the list</h2><p>' + (want === "cheap" && !a.eur ? "We have no euro price for this racket yet, so we can't rank cheaper ones." : "No racket here goes further in that direction. It is already at the end of the range.") + '</p><p class="wr-src">Try the ' + pgbLk("racket-finder", "racket finder") + ".</p>";
        return;
      }
      out.innerHTML = h + '<h2 style="margin-top:10px">' + top.length + " nearest match" + (top.length > 1 ? "es" : "") + "</h2><ol style=\"padding-left:18px;margin:8px 0\">" + top.map(function (r) {
        return '<li style="margin-bottom:10px"><strong><a href="#r-' + r.id + '" style="color:#e8f84a">' + esc(r.n) + "</a></strong><br>" + esc(r.sh.charAt(0).toUpperCase() + r.sh.slice(1)) + ", " + esc(r.wt) + ", balance " + esc(r.bal.toLowerCase()) + ", " + esc(r.face) + ". " + esc(r.lvl) + (r.sty === "not stated" ? "" : ", " + esc(r.sty)) + ". " + esc(r.price) + (r.aff ? ' <a href="' + r.aff + '" rel="sponsored nofollow noopener" target="_blank" style="color:#e8f84a">Check price</a>' : "") + "</li>";
      }).join("") + '</ol><p style="font-size:.9rem">Ranked by ' + why + ', then by level and weight. Your racket: ' + esc(a.sh) + ", " + esc(a.wt) + ", " + esc(a.sty) + '.</p><p class="wr-src">Next: ' + pgbLk("compare-padel-rackets", "compare two rackets") + " or the " + pgbLk("racket-finder", "racket finder") + ".</p>";
    }
    sim();
  })();

  /* ---------- padel shoulder pain checker ---------- */
  (function () {
    var root = $("#sh"), out = $("#sh-out"); if (!root || !out) return;
    var cfg = store.get("pgb-sh", { where: "front", when: "over", how: "slow" });
    $$("[data-sh]", root).forEach(function (g) {
      var k = g.dataset.sh;
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === cfg[k] ? "true" : "false"); });
      choose(g, function (v) { cfg[k] = v; store.set("pgb-sh", cfg); calc(); });
    });
    var flags = $$("#sh-flags input", root), habits = $$("#sh-habits input", root);
    flags.concat(habits).forEach(function (c) { c.addEventListener("change", calc); });
    var HT = [
      "You play more than 2 months ago: hold your weekly load steady for a week or two, then add one session at a time.",
      "You skip the warm-up: do 15 to 20 minutes with arm circles, shoulder rotations and shadow swings before any smash.",
      "No shoulder strength work: add band rotations and T and Y raises 2 or 3 times a week (see the exercise table below).",
      "You smash most high balls: play more bandejas and lobs; save the smash for easy balls near the net.",
      "Heavy or head-heavy racket: a lighter or more even-balanced racket may ease the load while you recover."
    ];
    var R = {
      over: ["Rotator cuff overload or impingement", "Pain on overheads at the front, top or outside of the shoulder is the classic padel pattern. The cuff tendons get irritated by many high, fast swings.", "Stop smashes for 1 to 2 weeks and play high balls as lobs or soft bandejas. Keep the arm moving gently, then start band rotations and T and Y raises once it settles."],
      after: ["Tendon overload (rotator cuff tendinopathy)", "An ache after playing or the next morning usually means the tendons did more than they are ready for.", "Cut back overheads and total playing time for a week or two, then build up again slowly with strength work 2 or 3 times a week."],
      night: ["Irritated tendon or bursa", "Pain at night or lying on that side often goes with an irritated rotator cuff tendon or the bursa (a small fluid sac) above it.", "Rest from overheads, sleep on the other side or your back with a pillow under the arm, and see a GP or physio if it lasts more than 2 weeks."],
      all: ["Ongoing shoulder pain", "Pain most of the time is less typical of simple overload and is worth a proper check.", "Rest from padel and see a GP or physio, sooner if the shoulder is stiff in every direction or weak."],
      back: ["Shoulder-blade control or the back of the cuff", "Pain at the back of the shoulder or around the shoulder blade is often linked with tired shoulder-blade muscles or tightness at the back of the joint.", "Shoulder-blade exercises such as T and Y raises and pull-downs usually help. A physio can check your movement and may add a sleeper stretch."],
      deep: ["Possible joint or labrum problem", "Deep pain that is hard to point to, especially with clicking or catching, can come from inside the joint.", "Stop overheads and get it checked by a physio or doctor."],
      shot: ["Possible strain or tear", "Sudden pain on one shot can be a strained or torn rotator cuff tendon or a labrum injury, especially with weakness afterwards.", "Stop playing and ice it. If you can't lift the arm or it stays weak for more than a few days, get it checked."],
      fall: ["Possible sprain, AC joint injury or dislocation", "A fall or a hit against the glass can sprain the joint at the top of the shoulder or push it out of place.", "Stop playing. If it looks out of shape or you can't move it, go to A&amp;E. Otherwise ice it and get it checked if it isn't easing in a few days."]
    };
    function calc() {
      var red = flags.some(function (c) { return c.checked; });
      var chest = flags[flags.length - 1].checked;
      var r = cfg.how === "fall" ? R.fall : cfg.how === "shot" ? R.shot : cfg.where === "deep" ? R.deep : (cfg.where === "back" && (cfg.when === "over" || cfg.when === "after")) ? R.back : (R[cfg.when] || R.over);
      var tips = habits.map(function (c, i) { return c.checked ? "<li>" + HT[i] + "</li>" : ""; }).join("");
      var h;
      if (chest) h = '<span class="pill a">Emergency</span><h2 style="margin-top:10px">Call 999 now</h2><p>Chest pain, or pain that spreads to the arm, back, neck or jaw, can be a heart attack. In the UK call <strong>999</strong>; elsewhere call your emergency number. Don\'t drive yourself.</p>';
      else if (red) h = '<span class="pill a">Get advice now</span><h2 style="margin-top:10px">Get it checked today</h2><p>What you ticked can mean a more serious injury. In the UK go to A&amp;E if you can\'t move your arm, it changed shape or the pain is sudden and very bad; otherwise call <strong>NHS 111</strong>. Elsewhere, see a doctor today.</p><p class="muted" style="color:#9fb0e0">Pattern you picked: ' + r[0] + '.</p>';
      else h = '<span class="pill b">Often linked with</span><h2 style="margin-top:10px">' + r[0] + '</h2><p>' + r[1] + '</p><p><strong>What helps:</strong> ' + r[2] + '</p>' + (tips ? '<p><strong>From your habits:</strong></p><ul>' + tips + '</ul>' : '') + '<p class="muted" style="color:#9fb0e0">At home: keep it moving gently, ice wrapped in a towel for up to 20 minutes, and see a GP or physio if it is not better in about 2 weeks. This is not a diagnosis.</p>';
      out.innerHTML = h;
    }
    calc();
  })();

  /* ---------- padel wrist pain checker ---------- */
  (function () {
    var root = $("#wp"), out = $("#wp-out"); if (!root || !out) return;
    var cfg = store.get("pgb-wp", { where: "little", when: "hit", how: "slow" });
    $$("[data-wp]", root).forEach(function (g) {
      var k = g.dataset.wp;
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === cfg[k] ? "true" : "false"); });
      choose(g, function (v) { cfg[k] = v; store.set("pgb-wp", cfg); calc(); });
    });
    var flags = $$("#wp-flags input", root), habits = $$("#wp-habits input", root);
    flags.concat(habits).forEach(function (c) { c.addEventListener("change", calc); });
    var HT = [
      "You play more than 2 months ago: hold your weekly padel steady for a week or two, then add one session at a time.",
      "You squeeze hard: hold the racket loosely between shots and firm up only at contact.",
      "Thin or unchecked grip: add one or two overgrips so you don't have to squeeze to control the racket.",
      "Heavy, head-heavy or stiff racket: a lighter, more head-light racket can ease the wrist while it recovers.",
      "Wrist flicks: punch volleys with a firm wrist and make power from your body and shoulder. A coach can check it.",
      "Bent-wrist gym lifts: swap to neutral-grip or lighter versions of presses and press-ups until the wrist settles."
    ];
    var R = {
      little: ["Little-finger side: tendon or TFCC", "Pain on the little-finger side that is worse on forehands, twisting or pushing up is often a tendon on that side or the TFCC, a cartilage pad that cushions the wrist.", "Cut back on forehands with heavy topspin and on push-ups for a while, relax your grip and start light strength work. If it clicks, clunks or feels unstable, see a doctor or hand therapist."],
      thumb: ["Thumb side: tendon overload", "Thumb-side pain that is worse gripping and twisting usually means the tendons that run to the thumb are irritated, often after playing or lifting more.", "Ease off the shots and lifts that hurt, check your grip size, and start slow, light wrist and grip exercises. See a physio if it isn't better in about 2 weeks."],
      back: ["Back of the wrist: extensor tendons or a ganglion", "Pain on the back of the wrist, worse when you bend it back on volleys or press-ups, often comes from the tendons that lift the hand. A smooth lump there can be a ganglion cyst.", "Keep the wrist firm on volleys, avoid bent-wrist gym lifts for now and start extension curls with a very light weight. Have any new lump checked."],
      palm: ["Palm side with tingling: possible nerve irritation", "Tingling or numbness in the thumb and first fingers, often worse at night, can mean the median nerve is squeezed at the wrist (carpal tunnel).", "Don't play through numbness. Rest from long gripping and see a GP or physio."],
      shot: ["Possible sprain or tendon strain", "Sudden pain on one shot is often a sprain or a strained tendon, especially after a mishit or a sudden twist.", "Stop playing, ice it and protect it for a few days. If it is swollen, weak or not easing after a few days, get it checked."],
      fall: ["Possible sprain or fracture", "A fall onto an outstretched hand can sprain the wrist or break a small bone. Some wrist fractures don't show clearly at first.", "Stop playing and get it checked today, especially if the pain is on the thumb side or it is swollen. Don't strap it up and carry on."]
    };
    function calc() {
      var red = flags.some(function (c) { return c.checked; });
      var r = cfg.how === "fall" ? R.fall : cfg.how === "shot" ? R.shot : (R[cfg.where] || R.little);
      var when = { hit: "It hurts when you hit, so start by changing the shots and grip that load it.", grip: "It hurts when you grip or twist, which points to the tendons: a looser grip and a thicker handle help.", after: "It hurts after playing, which usually means the load was more than the wrist was ready for: cut back, then build up.", push: "It hurts pushing up, so take a break from press-ups and bent-wrist gym lifts too." }[cfg.when] || "";
      var tips = habits.map(function (c, i) { return c.checked ? "<li>" + HT[i] + "</li>" : ""; }).join("");
      var h;
      if (red) h = '<span class="pill a">Get advice now</span><h2 style="margin-top:10px">Get it checked soon</h2><p>What you ticked can mean a more serious injury. If it looks out of shape, is badly swollen after a fall or you can\'t move it, go to an emergency department today. Otherwise see a doctor, physio or hand therapist soon. In the UK, <strong>NHS 111</strong> can tell you where to go.</p><p class="muted" style="color:#9fb0e0">Pattern you picked: ' + r[0] + '.</p>';
      else h = '<span class="pill b">Often linked with</span><h2 style="margin-top:10px">' + r[0] + '</h2><p>' + r[1] + '</p>' + (cfg.how === "slow" && when ? '<p>' + when + '</p>' : '') + '<p><strong>What helps:</strong> ' + r[2] + '</p>' + (tips ? '<p><strong>From your habits:</strong></p><ul>' + tips + '</ul>' : '') + '<p class="muted" style="color:#9fb0e0">See a doctor or physio if it lasts more than about 2 weeks or comes back every time you play. This is not a diagnosis.</p><p class="wr-src">Next: the <a href="#exercises" style="color:#e8f84a">wrist exercises</a>, the <a href="#return" style="color:#e8f84a">return-to-play steps</a> or <a href="' + (location.protocol === "file:" ? "padel-grip.html" : "/padel-grip") + '" style="color:#e8f84a">check your grip</a>.</p>';
      out.innerHTML = h;
    }
    calc();
  })();

  /* ---------- padel lower back pain checker ---------- */
  (function () {
    var root = $("#bkp"), out = $("#bkp-out"); if (!root || !out) return;
    var cfg = store.get("pgb-bkp", { where: "one", when: "twist", how: "slow" });
    $$("[data-bkp]", root).forEach(function (g) {
      var k = g.dataset.bkp;
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === cfg[k] ? "true" : "false"); });
      choose(g, function (v) { cfg[k] = v; store.set("pgb-bkp", cfg); calc(); });
    });
    var flags = $$("#bkp-flags input", root), habits = $$("#bkp-habits input", root);
    flags.concat(habits).forEach(function (c) { c.addEventListener("change", calc); });
    var HT = [
      "You play more than 2 months ago: hold your weekly padel steady for a week or two, then add one session at a time.",
      "Long sitting: get up and move every half an hour, and warm up for at least 10 minutes before you play.",
      "Bending from the back: bend your knees and widen your stance for low balls, and squat to pick balls up.",
      "Arm-and-back swings: turn your hips and shoulders together so the legs make the power. A coach can check it.",
      "Little core work: bridges, bird dogs, planks and crunches at least twice a week.",
      "No warm-up or cool-down: use 10 minutes before and after. Try the warm-up and cool-down timers."
    ];
    var R = {
      one: ["Muscle or ligament strain", "Pain on one side of the low back that is worse when you move is most often a strained muscle or ligament. The ITF says about 95% of low back pain has no serious cause.", "Keep moving gently, use heat for stiffness, and start knee rolls and cat-cow after 2 or 3 days. Skip smashes and deep glass shots until it settles."],
      middle: ["Overloaded low back", "An ache across the middle of the low back after playing usually means the back muscles did more than they were ready for, often from many bends, twists and overheads.", "Keep active, use heat, and add bridges, bird dogs and planks twice a week. Cut back your padel for a week or two, then build up."],
      leg: ["Possible nerve irritation (sciatica)", "Back pain that spreads into the buttock or down one leg, sometimes with tingling, can mean a nerve is irritated, often by a disc bulge. Many of these settle over time.", "Keep gently active and avoid long bed rest. See a GP or physio soon, and straight away if both legs are affected or you have numbness around your bottom."],
      stiff: ["Stiff, overloaded back", "Stiffness that is worse in the morning or after sitting, and eases as you move, is common after a busy week of padel or long days at a desk.", "Move little and often, use heat, and do knee rolls and cat-cow daily. A longer warm-up before you play helps most."],
      shot: ["Possible acute strain", "Sudden pain on one shot or movement, often with the back muscles going into spasm, is usually an acute muscle or ligament strain.", "Stop playing. Keep moving gently, ice or heat wrapped in a towel, and no more than 2 days of bed rest. Get it checked if it isn't easing after a few days or pain goes down the leg."],
      fall: ["Get it checked", "Back pain after a fall or hard knock needs a check, especially if it is severe or you feel unwell.", "Stop playing. If the pain is severe, or after a serious accident, go to A&E. Otherwise see a GP or call NHS 111 for advice."]
    };
    function calc() {
      var red = flags.some(function (c) { return c.checked; });
      var r = cfg.how === "fall" ? R.fall : cfg.how === "shot" ? R.shot : (R[cfg.where] || R.one);
      var when = { twist: "It hurts when you twist, so move your feet early and turn hips and shoulders together on glass shots and serves.", bend: "It hurts bending low, so bend your knees, not your back, on low volleys and chiquitas.", arch: "It hurts arching back, so play bandejas instead of smashes on deep lobs for a while.", after: "It hurts after playing, which usually means the load was more than your back was ready for: cut back, then build up." }[cfg.when] || "";
      var tips = habits.map(function (c, i) { return c.checked ? "<li>" + HT[i] + "</li>" : ""; }).join("");
      var h;
      if (red) h = '<span class="pill a">Get advice now</span><h2 style="margin-top:10px">Get help today</h2><p>What you ticked can be a sign of something more serious. With numbness or weakness in both legs, numbness around your bottom or genitals, or bladder or bowel changes, call <strong>999</strong> or go to A&amp;E now. If you feel unwell or the pain is severe and getting worse, call <strong>NHS 111</strong> or get an urgent GP appointment. Outside the UK, use your local emergency service.</p><p class="muted" style="color:#9fb0e0">Pattern you picked: ' + r[0] + '.</p>';
      else h = '<span class="pill b">Often linked with</span><h2 style="margin-top:10px">' + r[0] + '</h2><p>' + r[1] + '</p>' + (cfg.how !== "fall" && when ? '<p>' + when + '</p>' : '') + '<p><strong>What helps:</strong> ' + r[2] + '</p>' + (tips ? '<p><strong>From your habits:</strong></p><ul>' + tips + '</ul>' : '') + '<p class="muted" style="color:#9fb0e0">See a GP or physio if it isn\'t better after a few weeks or comes back every time you play. This is not a diagnosis.</p><p class="wr-src">Next: the <a href="#exercises" style="color:#e8f84a">back exercises</a>, the <a href="#return" style="color:#e8f84a">return-to-play steps</a> or the <a href="' + (location.protocol === "file:" ? "warm-up.html" : "/warm-up") + '" style="color:#e8f84a">warm-up timer</a>.</p>';
      out.innerHTML = h;
    }
    calc();
  })();

  /* ---------- padel ankle sprain checker ---------- */
  (function () {
    var root = $("#ank"), out = $("#ank-out"); if (!root || !out) return;
    var cfg = store.get("pgb-ank", { what: "out", walk: "limp", swell: "some", when: "new" });
    $$("[data-ank]", root).forEach(function (g) {
      var k = g.dataset.ank;
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === cfg[k] ? "true" : "false"); });
      choose(g, function (v) { cfg[k] = v; store.set("pgb-ank", cfg); calc(); });
    });
    var flags = $$("#ank-flags input", root), habits = $$("#ank-habits input", root);
    flags.concat(habits).forEach(function (c) { c.addEventListener("change", calc); });
    var HT = [
      "Sprained it before: wear tape or a lace-up brace for padel for about 3 months, and keep single-leg balance work going twice a week.",
      "Shoes: padel or court shoes with a herringbone or omni sole for sand turf, and replace them when the sole is smooth.",
      "Loose balls: pocket spare balls or push them to the back fence before every point.",
      "No balance or calf work: single-leg stands (eyes closed when easy) and calf raises, 3 sets, twice a week.",
      "No warm-up: 10 to 15 minutes with side steps, split steps and quick feet before you play.",
      "Tired late on: shorter sessions or more breaks; most injuries happen late in matches."
    ];
    function lnk(f, t) { return '<a href="' + (location.protocol === "file:" ? f + ".html" : "/" + f) + '" style="color:#e8f84a">' + t + '</a>'; }
    function calc() {
      var red = flags.some(function (c) { return c.checked; }) || cfg.walk === "no";
      var score = (cfg.walk === "limp" ? 1 : 0) + (cfg.swell === "some" ? 1 : cfg.swell === "big" ? 2 : 0);
      var grade = score >= 3 ? ["Looks like a bad sprain", "Limping with big swelling and bruising usually means a partial or bigger ligament tear. Get it checked within a day or two to rule out a fracture, especially if pressing on the bones hurts."]
        : score >= 1 ? ["Looks like a moderate sprain", "A limp or clear swelling usually means the ligaments are partly torn, not just stretched. Most heal well with self-care and rehab, but it takes longer than a mild one."]
        : ["Looks like a mild sprain", "Walking almost normally with little swelling usually means the ligaments are stretched rather than torn. Most mild sprains feel better within about 2 weeks."];
      var side = { out: "Rolling the foot inwards hurts the outside ligaments: the most common padel sprain.", "in": "Pain on the inside of the ankle is less common (5 to 10% of sprains, says the ITF) and is worth a physio or doctor check.", ball: "Landing on a ball usually rolls the foot inwards onto the outside ligaments. Clear balls off court before each point.", twist: "Twisting on a planted foot can strain the ankle and the knee. If the knee hurts too, check it with the " + lnk("padel-knee-pain", "knee pain checker") + "." }[cfg.what] || "";
      var now = {
        "new": "<strong>Now (first 2 to 3 days):</strong> no padel. Compression bandage first, ice wrapped in a towel 10 to 20 minutes every 2 to 3 hours, and keep it raised. No heat, alcohol, running or massage yet. Walk a little as pain allows.",
        week: "<strong>Now (rehab):</strong> start the stage 1 exercises: ankle circles, band push-outs and single-leg balance. Add calf raises and quick feet when they are easy. No padel until you walk without a limp.",
        old: "<strong>Now (getting back):</strong> if you walk normally, work through jogging, side steps and short sprints, then easy hitting with tape or a brace. If it still hurts or swells after 2 weeks, see a GP or physio.",
        again: "<strong>Now:</strong> an ankle that keeps going over is usually under-trained, not unlucky. See a physio, keep balance and calf work going well after the pain has gone, and wear a lace-up brace or tape for padel."
      }[cfg.when];
      var tips = habits.map(function (c, i) { return c.checked ? "<li>" + HT[i] + "</li>" : ""; }).join("");
      var h;
      if (red) h = '<span class="pill a">Get it checked</span><h2 style="margin-top:10px">Get it checked today</h2><p>' + (cfg.walk === "no" ? "Not being able to take 4 steps" : "What you ticked") + ' can be a sign of a fracture or a bad tear. Go to an urgent treatment centre or A&amp;E, or call <strong>NHS 111</strong> for advice. Go straight away if the ankle looks out of shape or the foot is numb, cold, pale or blue. Until then: no weight on it, compression, ice wrapped in a towel and keep it raised. Outside the UK, use your local emergency service.</p><p class="wr-src">After a check: the ' + '<a href="#exercises" style="color:#e8f84a">rehab exercises</a> and <a href="#return" style="color:#e8f84a">return-to-play steps</a>.</p>';
      else h = '<span class="pill b">Most likely</span><h2 style="margin-top:10px">' + grade[0] + '</h2><p>' + grade[1] + '</p><p>' + side + '</p><p>' + now + '</p>' + (tips ? '<p><strong>From your habits:</strong></p><ul>' + tips + '</ul>' : '') + '<p class="muted" style="color:#9fb0e0">Back to matches only after about 2 weeks of practice games without problems, with tape or a brace for 3 months (ITF). This is not a diagnosis.</p><p class="wr-src">Next: the <a href="#exercises" style="color:#e8f84a">ankle exercises</a>, the <a href="#return" style="color:#e8f84a">return-to-play steps</a> or the ' + lnk("padel-footwork", "footwork trainer") + '.</p>';
      out.innerHTML = h;
    }
    calc();
  })();

  // ---- Padel court revenue calculator (5 Dec run 45) ----
  (function () {
    var root = document.getElementById("rv"), out = document.getElementById("rv-out");
    if (!root || !out) return;
    var IDS = ["n", "h", "d", "pp", "op", "ps", "ex", "b", "cv", "lt", "ls", "sf", "fe", "st", "rn", "ot", "occ", "yr"];
    var el = {}; IDS.forEach(function (k) { el[k] = document.getElementById("rv-" + k); });
    var cur = document.getElementById("rv-cur"), occv = document.getElementById("rv-occ-v"), err = document.getElementById("rv-err");
    var tb = document.querySelector("#rv-tbl tbody"), pres = $$("[data-rvocc]");
    var DEF = {}; IDS.forEach(function (k) { DEF[k] = el[k].value; }); DEF.cur = cur.value;
    var saved = store.get("pp-rv", null);
    if (saved) { IDS.forEach(function (k) { if (saved[k] != null && saved[k] !== "") el[k].value = saved[k]; }); if (saved.cur) cur.value = saved.cur; }
    function num(k, lo, hi) { var v = parseFloat(el[k].value); if (!isFinite(v)) v = 0; if (lo != null) v = Math.max(lo, v); if (hi != null) v = Math.min(hi, v); return v; }
    function money(v) { var c = cur.value; return (v < 0 ? "-" : "") + c + Math.round(Math.abs(v)).toLocaleString("en-GB"); }
    function model(occ) {
      var n = Math.max(1, Math.round(num("n", 1, 30))), hrs = num("h", 0, 24), days = num("d", 0, 366);
      var sold = n * hrs * days * occ / 100, ps = num("ps", 0, 100) / 100;
      var avg = num("pp", 0) * ps + num("op", 0) * (1 - ps);
      var court = sold * avg, extra = num("ex", 0) * 12 * n, inc = court + extra;
      var fixed = sold * num("ls", 0, 100) / 100 * num("lt", 0) + num("sf", 0) * n + (num("st", 0) + num("rn", 0) + num("ot", 0)) * 12;
      var run = fixed + inc * num("fe", 0, 50) / 100;
      var build = (num("b", 0) + num("cv", 0)) * n, prof = inc - run;
      return { n: n, sold: sold, avg: avg, court: court, extra: extra, inc: inc, run: run, fixed: fixed, build: build, prof: prof, pay: prof > 0 ? build / prof : Infinity };
    }
    // average price per court hour needed for a yearly profit of `target` (28 Dec 2026)
    function needPrice(r, target) {
      if (r.sold <= 0) return null;
      return Math.max(0, ((target + r.fixed) / (1 - num("fe", 0, 50) / 100) - r.extra) / r.sold);
    }
    function priceTxt(x) { return x == null ? "n/a" : money(x) + " an hour (" + cur.value + (x / 4).toFixed(2) + " each)"; }
    function payTxt(p) { return isFinite(p) ? (p < 1 ? "under 1 year" : p.toFixed(1) + " years") : "never at this level"; }
    function breakeven() {
      var lo = 0, hi = 100;
      if (model(100).prof <= 0) return null;
      for (var i = 0; i < 30; i++) { var m = (lo + hi) / 2; if (model(m).prof > 0) hi = m; else lo = m; }
      return hi;
    }
    function calc() {
      var occ = num("occ", 10, 100); occv.textContent = Math.round(occ) + "%";
      pres.forEach(function (b) { b.setAttribute("aria-pressed", String(+b.dataset.rvocc === Math.round(occ))); });
      var bad = num("h", 0) <= 0 || num("d", 0) <= 0;
      err.textContent = bad ? "Enter hours a day and days a year above zero." : "";
      var r = model(occ), be = breakeven();
      var cls = r.prof > 0 ? "b" : "a";
      out.innerHTML = '<h2>Your court numbers</h2>' +
        '<p><span class="pill ' + cls + '">' + (r.prof > 0 ? "Profit " : "Loss ") + money(r.prof) + ' a year</span></p>' +
        '<p><strong>' + Math.round(r.sold).toLocaleString("en-GB") + '</strong> court hours sold a year across ' + r.n + ' court' + (r.n > 1 ? "s" : "") + ', at an average of <strong>' + money(r.avg) + '</strong> an hour.</p>' +
        '<ul><li>Court hire: <strong>' + money(r.court) + '</strong></li><li>Other income: <strong>' + money(r.extra) + '</strong></li><li>Running costs: <strong>' + money(r.run) + '</strong></li><li>Build cost: <strong>' + money(r.build) + '</strong></li></ul>' +
        '<p>Payback: <strong>' + payTxt(r.pay) + '</strong>.</p>' +
        (function () { var y = Math.max(1, num("yr", 1, 30)); return '<p>Price you need at ' + Math.round(occ) + '% busy: <strong>' + priceTxt(needPrice(r, 0)) + '</strong> to break even, <strong>' + priceTxt(needPrice(r, r.build / y)) + '</strong> to pay back in ' + y + ' year' + (y === 1 ? "" : "s") + '. You charge ' + money(r.avg) + ' on average.</p>'; })() +
        '<p>' + (be == null ? "Even full courts would not cover your costs: lower costs or raise prices." : "Break-even: the courts must be at least <strong>" + Math.ceil(be) + "%</strong> busy to cover running costs.") + '</p>' +
        '<p class="muted" style="color:#9fb0e0">Before tax, loan repayments and depreciation. A planning aid, not financial advice.</p>';
      var rows = "";
      [30, 40, 50, 60, 70, 85].forEach(function (o) { var m = model(o); rows += "<tr" + (Math.round(occ) === o ? ' style="font-weight:700"' : "") + "><td>" + o + "%</td><td>" + money(m.inc) + "</td><td>" + money(m.prof) + "</td><td>" + payTxt(m.pay) + "</td></tr>"; });
      tb.innerHTML = rows;
      var sv = { cur: cur.value }; IDS.forEach(function (k) { sv[k] = el[k].value; }); store.set("pp-rv", sv);
    }
    IDS.forEach(function (k) { el[k].addEventListener("input", calc); });
    cur.addEventListener("change", calc);
    pres.forEach(function (b) { b.addEventListener("click", function () { el.occ.value = b.dataset.rvocc; calc(); }); });
    document.getElementById("rv-reset").addEventListener("click", function () { IDS.forEach(function (k) { el[k].value = DEF[k]; }); cur.value = DEF.cur; calc(); });
    document.getElementById("rv-copy").addEventListener("click", function () {
      var r = model(num("occ", 10, 100));
      var txt = "Padel court plan: " + r.n + " courts, " + Math.round(num("occ", 10, 100)) + "% busy. Income " + money(r.inc) + "/yr, running costs " + money(r.run) + "/yr, profit " + money(r.prof) + "/yr, build " + money(r.build) + ", payback " + payTxt(r.pay) + ". " + location.href;
      if (navigator.clipboard) navigator.clipboard.writeText(txt).then(function () { toast("Copied"); }, function () { toast("Copy failed"); }); else toast("Copy not supported");
    });
    calc();
  })();

  /* ---------- tactics board (5 Dec 2026 run 46) ---------- */
  (function () {
    var svg = document.getElementById("tk-court");
    if (!svg) return;
    var NS = "http://www.w3.org/2000/svg";
    var el = function (tag, a) { var n = document.createElementNS(NS, tag); for (var k in a) n.setAttribute(k, a[k]); return n; };
    var M = function (x, y) { return [Math.round(20 + x * 30), Math.round(20 + y * 30)]; };
    var COL = ["#e8f84a", "#ffffff", "#ff8a5c", "#ff8a5c"];
    var DEFN = ["You", "Partner", "Opp 1", "Opp 2"];
    var MAXS = 12;
    function startPos() { return [M(2.8, 12.4), M(7.2, 18.6), M(2.6, 1.2), M(7.2, 4.2), M(7, 17.4)]; }
    function blank() { return { names: DEFN.slice(), steps: [{ pos: startPos(), arrows: [], note: "" }], cur: 0 }; }
    function step(pos, arrows, note) { return { pos: pos, arrows: arrows || [], note: note || "" }; }
    function A(x1, y1, x2, y2, k) { var a = M(x1, y1), b = M(x2, y2); return { x1: a[0], y1: a[1], x2: b[0], y2: b[1], k: k }; }
    var PLAYS = {
      serve: { d: "Your partner serves diagonally from the right, then moves forward to join you at the net, about 2 to 2.5 m from it. The receiver returns; you both wait with rackets up.",
        s: [step([M(2.8, 12.4), M(7, 18.1), M(2.6, 1.2), M(7.2, 4.2), M(7, 17.6)], [A(7, 17.6, 3, 2.4, "ball"), A(7, 18.1, 7, 13.2, "run")], "Serve to the opponent's box diagonally opposite, then follow it in."),
          step([M(2.8, 12.4), M(7, 12.9), M(2.8, 2.2), M(7.2, 4.2), M(3, 2.4)], [A(3, 2.4, 6.5, 13.6, "ball")], "Both now at the net. The return comes back; the server volleys it."),
          step([M(2.8, 12.3), M(7, 12.6), M(3.2, 3.6), M(7, 5.5), M(6.6, 13.2)], [A(6.6, 13.2, 6.8, 2.2, "ball")], "Volley deep, away from the player coming in.")] },
      lobnet: { d: "The opponents hold the net. A deep lob over them makes them turn and run back, while your pair moves forward together to take the net.",
        s: [step([M(2.8, 18.9), M(7.2, 18.6), M(2.8, 7.8), M(7.2, 7.6), M(3, 18.2)], [A(3, 18.2, 3.6, 1.3, "ball")], "Lob high and deep over the player on the left."),
          step([M(2.8, 15.4), M(7.2, 15.2), M(3.2, 2.5), M(6.6, 3.4), M(3.6, 1.3)], [A(2.8, 15.4, 2.8, 12.4, "run"), A(7.2, 15.2, 7.2, 12.6, "run")], "They turn and chase it. You both walk forward as a pair."),
          step([M(2.8, 12.4), M(7.2, 12.6), M(3.2, 1.4), M(7, 1.8), M(3.2, 1.8)], [], "You now own the net and they defend from the back.")] },
      lobbed: { d: "A lob has gone over your heads. Both turn and go back together so you defend side by side, then look to win the net back.",
        s: [step([M(2.8, 12.3), M(7.2, 12.5), M(2.8, 1.2), M(7.2, 1.3), M(2.8, 1.6)], [A(2.8, 1.6, 3.4, 17.6, "ball")], "The opponent lobs over you."),
          step([M(3.1, 17.4), M(6.8, 17.6), M(2.8, 7.6), M(7.2, 7.7), M(3.4, 17.6)], [A(2.8, 12.3, 3.1, 17.4, "run"), A(7.2, 12.5, 6.8, 17.6, "run")], "Turn side-on and run back together. They move up."),
          step([M(2.8, 18.9), M(7.2, 18.6), M(2.8, 7.8), M(7.2, 7.8), M(3.2, 18.4)], [A(3.2, 18.4, 3.8, 1.5, "ball")], "Defend together, then lob back and move up as a pair.")] },
      middle: { d: "A ball between two net players. Agree a rule first; many pairs give it to the player whose forehand is in the middle, which for two right-handers is the player on the left.",
        s: [step([M(2.8, 12.3), M(7.2, 12.4), M(2.8, 1.4), M(7.2, 1.4), M(7.2, 1.8)], [A(7.2, 1.8, 5, 12.6, "ball")], "The ball comes down the middle."),
          step([M(4.3, 12.4), M(6.4, 12.9), M(2.8, 1.4), M(7.2, 1.4), M(5, 12.6)], [A(2.8, 12.3, 4.3, 12.4, "run"), A(5, 12.6, 1.2, 2.6, "ball")], "The left player (forehand in the middle) calls and takes it; the partner covers behind."),
          step([M(2.8, 12.3), M(7.2, 12.5), M(1.6, 2.6), M(6.4, 1.8), M(1.2, 2.6)], [], "Both recover to the normal net positions.")] },
      bandeja: { d: "A short lob does not have to push you back. Step back, play a controlled bandeja deep to the corner, and return to the net with your partner.", s: [] },
      chiquita: { d: "From the back, a soft low ball at the feet of a net player forces a weak volley up. Both of you move forward while they deal with it.",
        s: [step([M(2.8, 18.9), M(7.2, 18.6), M(2.8, 7.8), M(7.2, 7.6), M(3, 18.2)], [A(3, 18.2, 3.2, 8.6, "ball")], "Play a soft, low ball that dips at the net player's feet."),
          step([M(2.8, 15.2), M(7.2, 15), M(3.1, 8.2), M(7.2, 7.6), M(3.2, 8.6)], [A(2.8, 18.9, 2.8, 15.2, "run"), A(7.2, 18.6, 7.2, 15, "run"), A(3.2, 8.6, 4.5, 14.2, "ball")], "They have to volley up. You both move forward together."),
          step([M(2.8, 12.6), M(7.2, 12.8), M(2.8, 7.8), M(7.2, 7.6), M(4.4, 13.4)], [A(4.4, 13.4, 6.8, 6.2, "ball")], "Volley the weak ball at their feet or into the gap.")] }
    };
    PLAYS.bandeja.s = [
      step([M(2.8, 12.4), M(7.2, 12.6), M(2.8, 1.2), M(7.2, 1.4), M(2.8, 1.6)], [A(2.8, 1.6, 3.2, 15.2, "ball")], "The opponent plays a short lob towards you."),
      step([M(3, 14.9), M(6.6, 13.4), M(2.8, 1.2), M(7.2, 1.4), M(3.2, 15.2)], [A(2.8, 12.4, 3, 14.9, "run"), A(3.2, 15.2, 1.2, 2, "ball")], "Step back side-on and play a bandeja deep to the corner, not hard."),
      step([M(2.8, 12.4), M(7.2, 12.6), M(1.6, 1.4), M(6.8, 2), M(1.2, 2)], [A(3, 14.9, 2.8, 12.4, "run")], "Move straight back to the net. You keep the attack.")];

    var S = null;
    try { var h = location.hash.match(/^#b=(.+)$/); if (h) S = JSON.parse(decodeURIComponent(escape(atob(h[1])))); } catch (e) { S = null; }
    if (!S || !S.steps || !S.steps.length) S = store.get("pp-tb", null);
    if (!S || !S.steps || !S.steps.length) S = blank();
    S.cur = Math.min(S.cur || 0, S.steps.length - 1);
    S.names = (S.names || DEFN).slice(0, 4);

    var gA = document.getElementById("tk-arrows"), gP = document.getElementById("tk-pieces");
    var tool = "move", hist = [], nodes = [], labels = [], playing = false;
    function cs() { return S.steps[S.cur]; }
    function save() { store.set("pp-tb", S); }
    function snap() { hist.push(JSON.stringify(S)); if (hist.length > 60) hist.shift(); }
    for (var i = 0; i < 5; i++) {
      var g = el("g", { "class": "tk-pc", tabindex: "0", "data-i": i, role: "button" });
      if (i < 4) {
        g.appendChild(el("circle", { r: 14, fill: COL[i], stroke: "#0b1530", "stroke-width": 2.5 }));
        var tx = el("text", { y: 31, "text-anchor": "middle", fill: "#fff", "font-family": "sans-serif", "font-size": 12, "font-weight": 700, stroke: "#0b1530", "stroke-width": 3, "paint-order": "stroke" });
        g.appendChild(tx); labels.push(tx);
        g.setAttribute("aria-label", "Player " + (i + 1));
      } else {
        g.appendChild(el("circle", { r: 14, fill: "transparent" }));
        g.appendChild(el("circle", { r: 7, fill: "#e8f84a", stroke: "#fff", "stroke-width": 2 }));
        g.setAttribute("aria-label", "Ball");
      }
      gP.appendChild(g); nodes.push(g);
    }
    function place(pos) { pos.forEach(function (q, i) { nodes[i].setAttribute("transform", "translate(" + q[0] + " " + q[1] + ")"); }); }
    function drawArrows(arr) {
      gA.textContent = "";
      arr.forEach(function (a) {
        var ball = a.k === "ball";
        gA.appendChild(el("line", { x1: a.x1, y1: a.y1, x2: a.x2, y2: a.y2, stroke: ball ? "#e8f84a" : "#ffffff", "stroke-width": 3, "stroke-dasharray": ball ? "7 6" : "", "stroke-linecap": "round", "marker-end": "url(#tk-ar-" + (ball ? "ball" : "run") + ")" }));
      });
    }
    var stepsBox = document.getElementById("tk-steps"), note = document.getElementById("tk-note");
    function render() {
      var s = cs();
      place(s.pos); drawArrows(s.arrows);
      S.names.forEach(function (n, i) { labels[i].textContent = n; nodes[i].setAttribute("aria-label", (n || "Player") + ", position " + Math.round((s.pos[i][0] - 20) / 3) / 10 + " m across, " + Math.round((s.pos[i][1] - 20) / 3) / 10 + " m down"); var inp = document.getElementById("tk-n" + i); if (inp && document.activeElement !== inp) inp.value = n; });
      document.getElementById("tk-k0").textContent = S.names[0] || DEFN[0];
      document.getElementById("tk-k1").textContent = S.names[1] || DEFN[1];
      stepsBox.textContent = "";
      S.steps.forEach(function (st, i) {
        var b = document.createElement("button"); b.type = "button"; b.className = "opt"; b.textContent = "Step " + (i + 1);
        b.setAttribute("aria-pressed", i === S.cur ? "true" : "false");
        b.addEventListener("click", function () { if (playing) return; S.cur = i; save(); render(); });
        stepsBox.appendChild(b);
      });
      if (document.activeElement !== note) note.value = s.note || "";
      document.getElementById("tk-add").disabled = S.steps.length >= MAXS;
      document.getElementById("tk-del").disabled = S.steps.length <= 1;
    }
    function pt(ev) {
      var p = svg.createSVGPoint(); p.x = ev.clientX; p.y = ev.clientY;
      var r = p.matrixTransform(svg.getScreenCTM().inverse());
      return [Math.max(6, Math.min(334, Math.round(r.x))), Math.max(6, Math.min(634, Math.round(r.y)))];
    }
    var drag = null, line = null, lineStart = null;
    svg.addEventListener("pointerdown", function (ev) {
      if (playing) return;
      var pc = ev.target.closest ? ev.target.closest(".tk-pc") : null;
      if (tool === "move") {
        if (!pc) return;
        ev.preventDefault(); snap();
        drag = +pc.getAttribute("data-i"); svg.setPointerCapture(ev.pointerId); pc.classList.add("on");
      } else {
        ev.preventDefault();
        var p = pt(ev);
        if (pc) { var q = cs().pos[+pc.getAttribute("data-i")]; p = [q[0], q[1]]; }
        lineStart = p; svg.setPointerCapture(ev.pointerId);
        line = el("line", { x1: p[0], y1: p[1], x2: p[0], y2: p[1], stroke: tool === "ball" ? "#e8f84a" : "#fff", "stroke-width": 3, "stroke-dasharray": tool === "ball" ? "7 6" : "", opacity: 0.8 });
        gA.appendChild(line);
      }
    });
    svg.addEventListener("pointermove", function (ev) {
      if (drag !== null) { var p = pt(ev); cs().pos[drag] = p; nodes[drag].setAttribute("transform", "translate(" + p[0] + " " + p[1] + ")"); }
      else if (line) { var q = pt(ev); line.setAttribute("x2", q[0]); line.setAttribute("y2", q[1]); }
    });
    function end(ev) {
      if (drag !== null) { nodes[drag].classList.remove("on"); drag = null; save(); render(); }
      else if (line) {
        var q = pt(ev), dx = q[0] - lineStart[0], dy = q[1] - lineStart[1];
        if (Math.sqrt(dx * dx + dy * dy) > 14) { snap(); cs().arrows.push({ x1: lineStart[0], y1: lineStart[1], x2: q[0], y2: q[1], k: tool }); save(); }
        line = null; render();
      }
    }
    svg.addEventListener("pointerup", end);
    svg.addEventListener("pointercancel", end);
    nodes.forEach(function (n, i) {
      n.addEventListener("keydown", function (ev) {
        var d = ev.shiftKey ? 30 : 6, p = cs().pos[i], m = { ArrowLeft: [-d, 0], ArrowRight: [d, 0], ArrowUp: [0, -d], ArrowDown: [0, d] }[ev.key];
        if (!m || playing) return; ev.preventDefault(); snap();
        cs().pos[i] = [Math.max(6, Math.min(334, p[0] + m[0])), Math.max(6, Math.min(634, p[1] + m[1]))]; save(); render(); n.focus();
      });
    });
    $$("#tk-tools button").forEach(function (b) {
      b.addEventListener("click", function () { tool = b.dataset.tool; $$("#tk-tools button").forEach(function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); }); svg.classList.toggle("draw", tool !== "move"); });
    });
    document.getElementById("tk-undo").addEventListener("click", function () { if (!hist.length) { toast("Nothing to undo"); return; } S = JSON.parse(hist.pop()); save(); render(); });
    document.getElementById("tk-clear").addEventListener("click", function () { if (!cs().arrows.length) return; snap(); cs().arrows = []; save(); render(); });
    document.getElementById("tk-add").addEventListener("click", function () {
      if (S.steps.length >= MAXS) return; snap();
      var s = cs(); S.steps.splice(S.cur + 1, 0, { pos: s.pos.map(function (q) { return q.slice(); }), arrows: [], note: "" }); S.cur++; save(); render(); toast("Step " + (S.cur + 1) + " added");
    });
    document.getElementById("tk-del").addEventListener("click", function () { if (S.steps.length <= 1) return; snap(); S.steps.splice(S.cur, 1); S.cur = Math.max(0, S.cur - 1); save(); render(); });
    note.addEventListener("input", function () { cs().note = note.value.slice(0, 240); save(); });
    for (var k = 0; k < 4; k++) (function (k) {
      var inp = document.getElementById("tk-n" + k);
      inp.addEventListener("input", function () { S.names[k] = inp.value.slice(0, 10); save(); render(); });
    })(k);
    document.getElementById("tk-new").addEventListener("click", function () { snap(); S = blank(); save(); render(); document.getElementById("tk-play-note").innerHTML = "<p style=\"margin:0\">New board. Undo brings the old one back.</p>"; });
    var playBtn = document.getElementById("tk-play");
    playBtn.addEventListener("click", function () {
      if (playing) { playing = false; return; }
      if (S.steps.length < 2) { toast("Add a second step first"); return; }
      playing = true; playBtn.textContent = "Stop";
      var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      var i = 0, from = S.steps[0];
      S.cur = 0; render();
      function hold(cb) { setTimeout(function () { if (playing) cb(); else finish(); }, reduce ? 1400 : 1100); }
      function finish() { playing = false; playBtn.textContent = "Play"; render(); }
      function next() {
        if (i >= S.steps.length - 1) { finish(); return; }
        var to = S.steps[i + 1], t0 = null, dur = reduce ? 1 : 900;
        drawArrows(from.arrows);
        function frame(ts) {
          if (!playing) { finish(); return; }
          if (t0 === null) t0 = ts;
          var f = Math.min(1, (ts - t0) / dur), e = f < 0.5 ? 2 * f * f : 1 - Math.pow(-2 * f + 2, 2) / 2;
          place(from.pos.map(function (q, j) { return [q[0] + (to.pos[j][0] - q[0]) * e, q[1] + (to.pos[j][1] - q[1]) * e]; }));
          if (f < 1) requestAnimationFrame(frame);
          else { i++; from = to; S.cur = i; render(); hold(next); }
        }
        requestAnimationFrame(frame);
      }
      hold(next);
    });
    $$("#tk-plays .opt").forEach(function (b) {
      b.addEventListener("click", function () {
        var pl = PLAYS[b.dataset.play]; if (!pl || playing) return; snap();
        S.steps = JSON.parse(JSON.stringify(pl.s)); S.cur = 0; save(); render();
        $$("#tk-plays .opt").forEach(function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); });
        document.getElementById("tk-play-note").innerHTML = "<h3 style=\"margin-top:0\">" + b.textContent + "</h3><p style=\"margin:0\">" + pl.d + " Press <strong>Play</strong> to watch it.</p>";
      });
    });
    document.getElementById("tk-link").addEventListener("click", function () {
      var url;
      try { url = location.href.split("#")[0] + "#b=" + btoa(unescape(encodeURIComponent(JSON.stringify(S)))); } catch (e) { toast("Could not make a link"); return; }
      if (navigator.clipboard) navigator.clipboard.writeText(url).then(function () { toast("Link copied"); }, function () { window.prompt("Copy this link", url); });
      else window.prompt("Copy this link", url);
    });
    document.getElementById("tk-png").addEventListener("click", function () {
      var c = svg.cloneNode(true); c.setAttribute("width", 680); c.setAttribute("height", 1280); c.setAttribute("xmlns", NS);
      var nt = (cs().note || "").trim();
      var xml = new XMLSerializer().serializeToString(c), img = new Image();
      img.onload = function () {
        var cv = document.createElement("canvas"); cv.width = 680; cv.height = 1370;
        var x = cv.getContext("2d"); x.fillStyle = "#0e2468"; x.fillRect(0, 0, cv.width, cv.height); x.drawImage(img, 0, 0, 680, 1280);
        x.fillStyle = "#d6e0fb"; x.font = "600 20px sans-serif";
        x.fillText("Step " + (S.cur + 1) + " of " + S.steps.length + (nt ? ": " + nt.slice(0, 44) + (nt.length > 44 ? "…" : "") : ""), 24, 1316);
        x.font = "16px sans-serif"; x.fillStyle = "#9cb0e6"; x.fillText("padelglassbox.com/padel-tactics-board", 24, 1352);
        cv.toBlob(function (bl) {
          if (!bl) { toast("Could not save the picture"); return; }
          var a = document.createElement("a"); a.href = URL.createObjectURL(bl); a.download = "padel-play-step-" + (S.cur + 1) + ".png"; document.body.appendChild(a); a.click(); a.remove();
          setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000); toast("Picture saved");
        });
      };
      img.onerror = function () { toast("Could not save the picture"); };
      img.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(xml);
    });
    render();
  })();

  /* ---------- first padel tournament: event picker + day planner ---------- */
  var fpt = $("#fpt");
  if (fpt) (function () {
    var out = $("#fpt-out"), ans = store.get("pgb-fpt", {});
    var groups = $$("[data-fpt]", fpt);
    groups.forEach(function (g) {
      var k = g.dataset.fpt;
      if (ans[k]) $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === ans[k] ? "true" : "false"); });
      choose(g, function (v) { ans[k] = v; store.set("pgb-fpt", ans); render(); });
    });
    function val(k) { var b = $("[data-fpt='" + k + "'] [aria-pressed='true']", fpt); return b ? b.dataset.v : ""; }
    function render() {
      var where = val("where"), time = val("time"), games = val("games"), partner = val("partner"), goal = val("goal");
      var sc = (time === "mid" ? 1 : time === "long" ? 2 : 0) + (games === "1" ? 1 : games === "4" ? 2 : 0);
      var uk = where === "uk", name, why, steps = [], ready;
      if (sc <= 1) {
        ready = 35; name = "A club Americano or social event";
        why = "You are early in padel and have played few scored matches. An Americano gives you lots of short games against different people, with no knockout pressure, and you can usually enter on your own.";
        steps.push("Ask your club when the next Americano or beginners' social is on, or run one with friends using the <a href=\"" + lk("americano") + "\">Americano generator</a>.");
        steps.push("Play four or five full scored matches this month so the scoring feels normal.");
      } else if (sc <= 3) {
        ready = sc === 2 ? 60 : 75;
        name = uk ? "A club tournament beginner category, or an LTA Padel Grade 5 Local Tour event" : "A club tournament in the beginner or lowest category";
        why = "You know the game and have played some scored matches. A tournament with groups gives you at least two or three matches even if you lose the first." + (uk ? " Grade 5 is first come, first served and needs no ranking." : "");
        steps.push(uk ? "Create a free LTA Advantage account, then search the LTA competitions site for padel Grade 5 events near you." : "Check your club's notice board, its booking app and your national federation's website for beginner events.");
        steps.push("Check your level with the <a href=\"" + lk("level-calculator") + "\">level calculator</a> and choose the lower category if you are unsure.");
      } else {
        ready = 90;
        name = uk ? "LTA Padel Grade 5 now, then Grade 4 County Tour" : "A club tournament intermediate category, or your federation's entry grade";
        why = "You play often and have scored-match experience. Start one step lower than you think so your first day is about learning the routine, then move up." + (uk ? " Grade 4 entry is based on LTA Padel Rankings, so a few Grade 5 events first earns you a ranking." : "");
        steps.push(uk ? "Enter a Grade 5 event early (places go first come, first served), then look at Grade 4 once you have points." : "Look for events listed on your federation's site, since these are the ones that usually count for rankings.");
        steps.push("Plan sides and the middle ball with your partner on the <a href=\"" + lk("padel-tactics-board") + "\">tactics board</a>.");
      }
      if (partner === "no") { steps.push("No partner yet? Americanos let you enter alone, and many organisers pair up single players if you ask. Club group chats are the usual place to find one."); ready = Math.max(20, ready - 10); }
      else if (partner === "maybe") steps.push("Ask your partner soon and play at least two matches together before the event.");
      else steps.push("Play the event's format with your partner beforehand: same deuce rule, same number of sets.");
      if (goal === "rank") steps.push(uk ? "Only LTA Padel events count toward the LTA Padel Rankings, so choose a graded event rather than a club social." : "Ask the organiser whether the event counts for a ranking before you enter.");
      else if (goal === "fun") steps.push("Pick an event with a social part (food, prizes, mixed rounds) and enjoy it. Results come later.");
      else steps.push("Use the <a href=\"" + lk("padel-match-tracker") + "\">match tracker</a> on the day to see which points you lose most.");
      out.innerHTML = "<h2>Your first event</h2><p class=\"big\" style=\"font-size:1.25rem;font-weight:700;margin:.2em 0\">" + name + "</p>" +
        "<div class=\"prog\" style=\"margin:10px 0 4px\"><i style=\"width:" + ready + "%\"></i></div><p class=\"muted\" style=\"margin:0 0 10px\">Readiness for a full pairs tournament: " + (ready >= 80 ? "ready" : ready >= 55 ? "nearly there" : "build up first") + "</p>" +
        "<p>" + why + "</p><h3>Your next steps</h3><ol>" + steps.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ol>";
    }
    function lk(slug) { return location.protocol === "file:" ? slug + ".html" : "/" + slug; }
    render();
  })();

  var fpd = $("#fpd");
  if (fpd) (function () {
    var out = $("#fpd-out"), ids = ["start", "n", "f", "gap", "travel"], saved = store.get("pgb-fpd", {});
    ids.forEach(function (k) { var el = $("#fpd-" + k); if (saved[k]) el.value = saved[k]; el.addEventListener("change", run); el.addEventListener("input", run); });
    function hm(m) { m = ((m % 1440) + 1440) % 1440; var h = Math.floor(m / 60), mm = m % 60; return (h < 10 ? "0" : "") + h + ":" + (mm < 10 ? "0" : "") + mm; }
    function run() {
      var v = {}; ids.forEach(function (k) { v[k] = $("#fpd-" + k).value; }); store.set("pgb-fpd", v);
      var p = (v.start || "10:00").split(":"), s = (+p[0] || 0) * 60 + (+p[1] || 0), n = +v.n, f = +v.f, gap = +v.gap, tr = +v.travel;
      var arrive = s - 40, leave = arrive - tr, meal = Math.min(leave - 15, s - 150), rows = [];
      rows.push([hm(meal), "Eat a carb-based meal (porridge, toast, rice, pasta). About 2 to 3 hours before your first match."]);
      rows.push([hm(leave), "Leave for the venue with your bag and water."]);
      rows.push([hm(arrive), "Arrive and check in. Find your court and the order of play."]);
      rows.push([hm(s - 25), "Body warm-up off court: 10 to 15 minutes of jogging, side steps and moving stretches."]);
      var t = s, end = s;
      for (var i = 1; i <= n; i++) {
        var e2 = t + f; end = e2;
        rows.push([hm(t) + " to " + hm(e2), "<strong>Match " + i + "</strong>" + (i === 1 ? ": agree the deuce rule and format first." : ".")]);
        if (i < n) { rows.push([hm(e2 + 2), gap >= 60 ? "Report the score, drink, have a small snack and keep warm. Stretch lightly 10 minutes before the next match." : "Report the score, drink and have a small snack (banana or cereal bar)."]); t = e2 + gap; }
      }
      rows.push([hm(end + 5), "Report the final score, cool down for 5 to 10 minutes and eat carbs plus some protein."]);
      var hrs = Math.round((end + 10 - arrive) / 30) / 2;
      out.innerHTML = "<h2>Your day</h2><p>About <strong>" + hrs + " hours</strong> at the venue, " + n + " matches, finishing around <strong>" + hm(end) + "</strong> if you play every round.</p>" +
        "<div style=\"overflow-x:auto\"><table class=\"mt mt-plain\"><tbody>" + rows.map(function (r) { return "<tr><td style=\"white-space:nowrap;font-weight:700\">" + r[0] + "</td><td>" + r[1] + "</td></tr>"; }).join("") + "</tbody></table></div>" +
        "<p class=\"muted\" style=\"font-size:.88rem;margin-bottom:0\">Matches often start late when an earlier one runs long, so keep a snack and a warm layer ready.</p>";
    }
    run();
  })();

  /* ---------- shot picker (shots page, 7 Dec 2026) ---------- */
  var spk = $("#spk");
  if (spk) (function () {
    var out = $("#spk-out"), cfg = store.get("pgb-spk", { pos: "net", ball: "lobshort", opp: "back" });
    $$("[data-spk]", spk).forEach(function (g) {
      var k = g.dataset.spk;
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === cfg[k] ? "true" : "false"); });
      choose(g, function (v) { cfg[k] = v; store.set("pgb-spk", cfg); run(); });
    });
    function lk(slug) { return location.protocol === "file:" ? slug + ".html" : "/" + slug; }
    // [shot, how, aim, backup, guide slug, guide name]
    function pick(pos, ball, opp) {
      if (ball === "lobshort") {
        if (opp === "back") return ["Smash (or x3 / x4 if you can)", "A short, slow lob with both opponents back is the ball to attack. Only go for the x3 or x4 if the lob is really short and you are on balance.", "Flat and deep through the middle, or hard at an angle so it bounces out over the side fence.", "A firm bandeja to a back corner if the lob is not quite short enough.", "padel-smash", "how to smash, x3 and x4"];
        return ["Bandeja", "The lob is in your zone but not easy to kill. Turn side-on, hit with slice and keep your team at the net.", "Deep to the back glass, often to the corner or the middle.", "A víbora if you are strong and the ball is at shoulder height.", "bandeja-vs-vibora", "bandeja vs víbora"];
      }
      if (ball === "lobdeep") {
        if (pos === "net") return ["Let it go and run back", "A deep lob over your head is hard to hit well. Turn, run back beside the side glass and let the ball come off the back glass.", "Then lob it back high and deep to take the net again.", "If it is only just behind you, a gancho or safe bandeja to the middle.", "padel-back-glass", "playing off the back glass"];
        return ["Let it off the glass, then lob", "Wait for the rebound off the back glass, stay low and play it when it comes out.", "High and deep, close to the back glass.", "A contrapared into your own glass if it has got behind you.", "padel-back-glass", "playing off the back glass"];
      }
      if (ball === "low") {
        if (pos === "net") return ["Soft volley, deep", "Bend your knees, open the racket face a little and lift the ball softly. Don't try to win from below the net.", "Deep and down the middle, so they can't attack.", "A short block back to their feet if they rush in.", "padel-volley", "how to volley"];
        if (opp === "net") return ["Chiquita", "Play a soft ball that dips at the net players' feet so they must volley up, then move forward.", "Their feet, often down the middle.", "A lob if they stand very close to the net.", "padel-chiquita", "the chiquita"];
        return ["Deep groundstroke", "With both opponents back, keep it simple: a steady ball deep, then think about taking the net.", "Deep to the corners or the middle.", "A drop shot (dejada) if they stand far back near their glass.", "padel-forehand", "how to hit a forehand"];
      }
      if (ball === "mid") {
        if (pos === "net") return [opp === "back" ? "Drop shot or angled volley" : "Block volley", opp === "back" ? "Both opponents are back, so a soft dejada or an angled volley can win the point." : "Short punch, racket in front, no backswing.", opp === "back" ? "Just over the net, or a sharp angle to the side glass." : "The middle or the feet of the closest player.", "A deep volley to the middle if you are not sure.", "padel-volley", "how to volley"];
        return ["Volley and move in", "A ball you can take before the bounce at the back is a chance to step forward.", "Low and deep, then follow it to the net.", "Let it bounce and come off the glass if it is too fast.", "padel-volley", "how to volley"];
      }
      if (ball === "glasshigh") return ["Bajada", "The ball bounced high off your back glass. Meet it on the way down with a controlled overhead swing instead of just lobbing.", opp === "net" ? "Low at the net players' feet or into the corners." : "Deep and low, then move forward.", "A deep lob if you are late or off balance.", "padel-back-glass", "the bajada and back glass"];
      if (ball === "glasslow") return [opp === "net" ? "Lob" : "Groundstroke", "Let the ball come out of the glass, stay low and step with it.", opp === "net" ? "High and deep over the net players." : "Deep, or a chiquita if they come in.", "A chiquita to their feet if they are very close to the net.", "padel-lob", "how to hit a lob"];
      return ["Contrapared", "The ball has passed you and is close to your glass. Hit it up into your own back or side glass so it travels back over the net.", "High enough to clear the net; aim for depth, not pace.", "If there is room, step aside and let it come off the glass first, then lob.", "padel-back-glass", "playing off the back glass"];
    }
    function run() {
      var r = pick(cfg.pos, cfg.ball, cfg.opp);
      out.innerHTML = '<span class="pill b">Best shot</span><h2 style="margin-top:10px">' + r[0] + '</h2><p>' + r[1] + '</p><p><strong>Aim:</strong> ' + r[2] + '</p><p><strong>Safer backup:</strong> ' + r[3] + '</p><p class="muted" style="color:#9fb0e0">Learn it step by step: <a href="' + lk(r[4]) + '">' + r[5] + '</a>.</p>';
    }
    run();
  })();

  // 13 Dec 2026: name-the-shot quiz on /shots
  var snq = $("#snq");
  if (snq) (function () {
    function lk(slug) { return location.protocol === "file:" ? slug + ".html" : "/" + slug; }
    // [situation, answer, why, guide slug]
    var POOL = [
      ["You are at the net. A lob comes over at a comfortable height but you can't kill it. You hit a sliced overhead deep so your team stays at the net.", "Bandeja", "A controlled overhead with slice whose job is to keep the net, not to win at once.", "bandeja-vs-vibora"],
      ["You hit a fast overhead with sidespin that skids low off the side glass.", "Víbora", "The víbora is the attacking overhead with sidespin and slice.", "bandeja-vs-vibora"],
      ["From the back, you play a soft, low ball that dips at the feet of the two net players.", "Chiquita", "The chiquita makes the net players volley up so your team can move forward.", "padel-chiquita"],
      ["Both opponents are at the net. You send the ball high and deep over their heads.", "Lob", "The lob (globo) pushes them back so you can take the net.", "padel-lob"],
      ["The ball has got past you, so you hit it up into your own back glass and it goes over the net.", "Contrapared", "Hitting into your own glass is legal (FIP 14.1b) and is an escape shot.", "padel-back-glass"],
      ["A high ball bounces off your back glass. You meet it as it comes down and drive it low and deep.", "Bajada", "The bajada turns a ball off the back glass into an attack.", "padel-back-glass"],
      ["A short lob arrives and you smash it so hard it bounces out over the side fence.", "x3 smash", "Por tres: the ball leaves the court over the side fence.", "padel-smash"],
      ["Your smash bounces and flies back out over the opponents' back wall.", "x4 smash", "Por cuatro: the ball leaves the court over the back wall.", "padel-smash"],
      ["At the net, you hit the ball before it bounces with a short punch and no big swing.", "Volley", "A volley is hit before the bounce; keep it short and compact.", "padel-volley"],
      ["Both opponents are far back. At the net you play a soft backspin ball that dies just over the net.", "Drop shot (dejada)", "The dejada works best when both opponents are deep.", "padel-volley"],
      ["You smash with topspin across the court at the side fence, so the bounce is awkward.", "Rulo", "The rulo uses topspin and the side fence for a tricky bounce.", "padel-smash"],
      ["You bounce the ball behind the service line and hit it underhand into the diagonal box.", "Serve", "The padel serve is underhand, after a bounce, at or below the waist (FIP 6.2, 6.4).", "how-to-serve-padel"],
      ["The serve bounces in your box and you play the first shot of the rally, low to the server's feet.", "Return of serve", "You must let the serve bounce first (FIP 8.1).", "padel-return-of-serve"],
      ["The ball bounces, comes off the back glass on your forehand side and you play a steady ball deep after it.", "Forehand", "A ground shot after the bounce, often after the glass. Placement beats power.", "padel-forehand"]
    ];
    var NAMES = POOL.map(function (r) { return r[1]; });
    var qs, i, score, missed, best = store.get("pgb-snq-best", 0);
    var P = $("#snq-p"), Q = $("#snq-q"), O = $("#snq-o"), F = $("#snq-f"), N = $("#snq-n");
    function shuffle(a) { a = a.slice(); for (var k = a.length - 1; k > 0; k--) { var j = Math.floor(Math.random() * (k + 1)), t = a[k]; a[k] = a[j]; a[j] = t; } return a; }
    function start() { qs = shuffle(POOL).slice(0, 10); i = 0; score = 0; missed = []; show(); }
    function show() {
      var r = qs[i];
      P.textContent = "Question " + (i + 1) + " of 10 · Score " + score;
      Q.textContent = r[0];
      var opts = shuffle([r[1]].concat(shuffle(NAMES.filter(function (n) { return n !== r[1]; })).slice(0, 3)));
      O.innerHTML = opts.map(function (n) { return '<button type="button" class="opt" aria-pressed="false">' + n + '</button>'; }).join("");
      F.innerHTML = ""; N.hidden = true;
      $$("button", O).forEach(function (b) {
        b.addEventListener("click", function () {
          if (!N.hidden) return;
          var ok = b.textContent === r[1];
          if (ok) score++; else missed.push(r);
          $$("button", O).forEach(function (x) { x.disabled = true; if (x.textContent === r[1]) x.setAttribute("aria-pressed", "true"); });
          F.innerHTML = '<p class="et-fb ' + (ok ? "ok" : "no") + '"><strong>' + (ok ? "Right: " : "Not quite. It's the " + r[1] + ". ") + '</strong>' + r[2] + ' <a href="' + lk(r[3]) + '">Guide</a></p>';
          N.textContent = i === 9 ? "See my score" : "Next question";
          N.hidden = false; N.focus();
        });
      });
    }
    function end() {
      if (score > best) { best = score; store.set("pgb-snq-best", best); }
      P.textContent = "Quiz done";
      Q.textContent = "You named " + score + " of 10 shots" + (score >= 9 ? ". You know your padel shots." : score >= 6 ? ". Good: a few names to brush up." : ". Worth another go after reading the table above.");
      O.innerHTML = "";
      F.innerHTML = '<p class="muted">Best score on this device: ' + best + ' of 10.</p>' + (missed.length ? '<p><strong>Read up on:</strong> ' + missed.map(function (r) { return '<a href="' + lk(r[3]) + '">' + r[1] + '</a>'; }).join(", ") + '</p>' : "");
      N.textContent = "Play again"; N.hidden = false;
    }
    N.addEventListener("click", function () {
      if (P.textContent === "Quiz done") return start();
      i++; if (i >= 10) end(); else show();
    });
    start();
  })();

})();

  /* ---------- volley height checker (padel-volley) ---------- */
  (function () {
    var box = document.getElementById("vhd"), out = document.getElementById("vhd-out");
    if (!box || !out) return;
    var hI = document.getElementById("vhd-h"), dI = document.getElementById("vhd-d"), svg = document.getElementById("vhd-svg"), net = 0.88;
    function f(n, k) { return (+n).toFixed(k); }
    function run() {
      var h = +hI.value || 1.2, d = +dI.value || 2.5, n = net + 0.033, r, p, x = "", ang = 0, land = null;
      document.getElementById("vhd-hv").textContent = f(h, 2) + " m";
      document.getElementById("vhd-dv").textContent = f(d, 1) + " m";
      if (h <= n) {
        r = "You cannot hit down";
        p = "At " + f(h, 2) + " m you meet the ball below the top of the net (" + Math.round(net * 100) + " cm). It has to go up first. Play a slow, deep volley with a little slice and wait for a higher ball.";
        x = "To attack, take the ball higher: move in earlier, or let a dropping ball come off the glass.";
      } else {
        ang = Math.atan((h - n) / d) * 180 / Math.PI; land = n * d / (h - n);
        if (land > 10) { r = "Only a flat line: control it"; p = "The steepest line is " + f(ang, 1) + "° down. A hard, flat ball on it would land about " + f(land, 1) + " m past the net, beyond the back glass (10 m). Use a controlled push deep, not a hit."; }
        else if (land >= 6.95) { r = "You can hit down, deep"; p = "The steepest line is " + f(ang, 1) + "° down. A hard, flat ball lands about " + f(land, 1) + " m past the net, past the service line (6.95 m). A firm deep volley is on."; }
        else { r = "Attack: you can put it away"; p = "The steepest line is " + f(ang, 1) + "° down. A hard, flat ball lands about " + f(land, 1) + " m past the net, short of the service line. Aim at the feet or an open space."; }
        if (d > 1) { var a2 = Math.atan((h - n) / (d - 1)) * 180 / Math.PI; x = "One metre closer, the same ball allows " + f(a2, 1) + "° down."; }
        else x = "You are very close: watch out for the lob over your head.";
      }
      document.getElementById("vhd-r").textContent = r; document.getElementById("vhd-p").textContent = p; document.getElementById("vhd-x").textContent = x;
      // drawing: x from -7 to 11 m -> 10..370 px; y 0..2.4 m -> 135..15 px
      var X = function (m) { return 10 + (m + 7) * 20; }, Y = function (m) { return 135 - m * 50; };
      var g = '<line x1="' + X(-7) + '" y1="' + Y(0) + '" x2="' + X(10) + '" y2="' + Y(0) + '" stroke="#fff" stroke-width="2"/>' +
        '<line x1="' + X(10) + '" y1="' + Y(0) + '" x2="' + X(10) + '" y2="' + Y(2.4) + '" stroke="#9fb4e8" stroke-width="3"/>' +
        '<line x1="' + X(6.95) + '" y1="' + Y(0) + '" x2="' + X(6.95) + '" y2="' + (Y(0) + 6) + '" stroke="#d4f53c" stroke-width="2"/>' +
        '<line x1="' + X(0) + '" y1="' + Y(0) + '" x2="' + X(0) + '" y2="' + Y(net) + '" stroke="#d4f53c" stroke-width="3"/>' +
        '<g font-family="Onest, sans-serif" font-size="10" fill="#fff" text-anchor="middle"><text x="' + X(0) + '" y="' + (Y(net) - 6) + '">Net</text><text x="' + X(6.95) + '" y="148">Service line</text><text x="' + (X(10) - 14) + '" y="' + (Y(2.4) + 10) + '">Glass</text></g>';
      if (land !== null) {
        var ex = Math.min(land, 10), ey = land > 10 ? h - (h - n) * (10 + d) / d : 0;
        g += '<line x1="' + X(-d) + '" y1="' + Y(h) + '" x2="' + X(ex) + '" y2="' + Y(Math.max(ey, 0)) + '" stroke="#d4f53c" stroke-width="2" stroke-dasharray="5 3"/>';
      } else {
        g += '<path d="M' + X(-d) + ' ' + Y(h) + ' Q ' + X(0) + ' ' + Y(net + 0.9) + ' ' + X(7.5) + ' ' + Y(0) + '" fill="none" stroke="#d4f53c" stroke-width="2" stroke-dasharray="5 3"/>';
      }
      g += '<circle cx="' + X(-d) + '" cy="' + Y(h) + '" r="6" fill="#d4f53c" stroke="#0b1530" stroke-width="2"/>';
      svg.innerHTML = g;
    }
    [hI, dI].forEach(function (i) { i.addEventListener("input", run); });
    Array.prototype.slice.call(document.querySelectorAll("#vhd-n button")).forEach(function (b, k, all) {
      b.addEventListener("click", function () { all.forEach(function (x) { x.setAttribute("aria-pressed", "false"); }); b.setAttribute("aria-pressed", "true"); net = +b.dataset.v; run(); });
    });
    run();
  })();

/* ---------- rules page: rule finder (8 Dec 2026) ---------- */
(function () {
  var q = document.getElementById("rf-q");
  if (!q) return;
  var box = document.getElementById("rf"), topic = "all";
  var chips = Array.prototype.slice.call(box.querySelectorAll("[data-rf]"));
  var rows = Array.prototype.slice.call(box.querySelectorAll(".rf-t tbody tr"));
  var norm = function (t) { return (t || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); };
  function run() {
    var words = norm(q.value.trim()).split(/\s+/).filter(Boolean), n = 0;
    rows.forEach(function (tr) {
      var txt = norm(tr.textContent);
      var ok = (topic === "all" || tr.getAttribute("data-t") === topic) && words.every(function (w) { return txt.indexOf(w) > -1; });
      tr.hidden = !ok; if (ok) n++;
    });
    document.getElementById("rf-n").textContent = n ? n + (n === 1 ? " rule shown" : " rules shown") : "No match. Try a simpler word, like net, wall, serve or score.";
  }
  chips.forEach(function (b) {
    b.addEventListener("click", function () {
      topic = b.getAttribute("data-rf");
      chips.forEach(function (c) { c.setAttribute("aria-pressed", c === b ? "true" : "false"); });
      run();
    });
  });
  q.addEventListener("input", run);
})();

/* Tap-a-wall: wall calls by moment (wall-rules page, 9 Dec 2026) */
(function () {
  var box = document.getElementById("wz");
  if (!box || !window.WZ) return;
  var out = document.getElementById("wz-out"), st = { m: "af", z: null };
  function render() {
    box.querySelectorAll(".seg button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.m === st.m ? "true" : "false"); });
    box.querySelectorAll(".opt[data-z]").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.z === st.z ? "true" : "false"); });
    box.querySelectorAll(".wz-z").forEach(function (z) { z.classList.toggle("on", z.dataset.z === st.z); });
    if (!st.z) return;
    var r = window.WZ[st.z][st.m];
    var cls = r[0] === "lose" ? "fault" : (r[0] === "good" || r[0] === "win") ? "good" : "let";
    out.className = "result " + cls;
    out.innerHTML = "<h3>" + r[1] + "</h3><p>" + r[2] + "</p><p class=\"wr-src\">Based on " + r[3] + ".</p>";
  }
  box.querySelectorAll(".seg button").forEach(function (b) { b.addEventListener("click", function () { st.m = b.dataset.m; render(); }); });
  box.querySelectorAll(".opt[data-z]").forEach(function (b) { b.addEventListener("click", function () { st.z = b.dataset.z; render(); }); });
  box.querySelectorAll(".wz-z").forEach(function (z) {
    z.setAttribute("tabindex", "0");
    z.addEventListener("click", function () { st.z = z.dataset.z; render(); });
    z.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); st.z = z.dataset.z; render(); } });
  });
})();

/* ---------- rules page: match rules card (15 Dec 2026) ---------- */
(function () {
  var box = document.getElementById("mr"), out = document.getElementById("mr-out");
  if (!box || !out) return;
  var st = { d: "g", s: "6", t: "10", o: "n", w: "3" };
  var PRE = { club: { d: "g", s: "6", t: "10", o: "n", w: "5" }, short: { d: "g", s: "4", t: "7", o: "n", w: "3" }, pro: { d: "s", s: "6", t: "f", o: "y", w: "3" } };
  var D = { g: "golden point. One point decides the game and the receivers choose the side.", s: "Star Point. Play up to two advantages; at the third deuce one point decides and the receivers choose the side.", a: "advantage. Win two points in a row to take the game." };
  var T = { "10": "a super tie-break to 10 points, 2 clear.", "7": "a tie-break to 7 points, 2 clear.", f: "play a full third set." };
  var msg = document.getElementById("mr-msg");
  function lines() {
    return ["At 40-40: " + D[st.d],
      st.s === "6" ? "Sets: first to 6 games, 2 clear, tie-break at 6-6." : "Sets: mini sets, first to 4 games, 2 clear, tie-break at 4-4.",
      "At one set all: " + T[st.t],
      "Outside the court: " + (st.o === "y" ? "allowed. You may go out and play the ball before its second bounce." : "not allowed."),
      "Warm-up: " + st.w + " minutes."];
  }
  function text() { return "Our padel match rules\n- " + lines().join("\n- ") + "\nAll the rules: https://padelglassbox.com/rules"; }
  function render() {
    box.querySelectorAll("[data-mr]").forEach(function (g) {
      g.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === st[g.dataset.mr] ? "true" : "false"); });
    });
    out.innerHTML = lines().map(function (l) { return "<li>" + l + "</li>"; }).join("");
    document.getElementById("mr-wa").href = "https://wa.me/?text=" + encodeURIComponent(text());
    msg.textContent = "";
  }
  box.querySelectorAll("[data-mr] button").forEach(function (b) {
    b.addEventListener("click", function () { st[b.parentNode.dataset.mr] = b.dataset.v; render(); });
  });
  box.querySelectorAll("[data-mrp]").forEach(function (b) {
    b.addEventListener("click", function () { Object.assign(st, PRE[b.dataset.mrp]); render(); });
  });
  document.getElementById("mr-copy").addEventListener("click", function () {
    var no = function () { msg.textContent = "Copying is blocked here. Select the text instead."; };
    if (!navigator.clipboard) { no(); return; }
    navigator.clipboard.writeText(text()).then(function () { msg.textContent = "Copied. Paste it in your group chat."; }, no);
  });
  render();
})();

/* ---------- score page: read any padel result (17 Dec 2026) ---------- */
(function () {
  var inp = document.getElementById("srd-in"), out = document.getElementById("srd-out");
  if (!inp || !out) return;
  var P = ["the first pair", "the second pair"];
  function parse(txt) {
    var t = txt.toLowerCase().replace(/[\u2013\u2014\u2212:\/]/g, "-").replace(/\s*-\s*/g, "-").replace(/\s+\(/g, "(");
    var wo = /\bw\.?-?o\b|walk\s?over/.test(t), ret = /\bret\b|retired/.test(t), sets = [], m;
    var rest = t.replace(/\bw\.?-?o\b\.?|walk\s?over|\bret\b\.?|retired/g, " ");
    var re = /\[?(?:(\d{1,2})-(\d{1,2})|\b(\d)(\d)(?![\d-]))\]?(?:\((\d{1,2})(?:-(\d{1,2}))?\))?/g;
    while ((m = re.exec(rest))) {
      var s = { a: +(m[1] !== undefined ? m[1] : m[3]), b: +(m[2] !== undefined ? m[2] : m[4]), tb: null };
      if (m[5] !== undefined) s.tb = m[6] !== undefined ? Math.min(+m[5], +m[6]) : +m[5];
      s.raw = s.a + "-" + s.b + (m[5] !== undefined ? "(" + m[5] + (m[6] !== undefined ? "-" + m[6] : "") + ")" : "");
      sets.push(s);
    }
    var left = rest.replace(re, " ").replace(/[\s,;.]/g, "");
    return { wo: wo, ret: ret, sets: sets, left: left };
  }
  /* kind: set | mini | super | short | long | open | bad */
  function judge(s, third) {
    var w = Math.max(s.a, s.b), l = Math.min(s.a, s.b), d = w - l;
    if (third) {
      if (w === 1 && l === 0) return { k: "super", t: "on a super tie-break" + (s.tb !== null ? ", " + Math.max(10, s.tb + 2) + " points to " + s.tb : "") };
      if ((w === 10 && d >= 2) || (w > 10 && d === 2)) return { k: "super", t: "on a super tie-break to 10 points" };
      if (w === 7 && l <= 4) return { k: "short", t: "on a 7-point tie-break played instead of a third set" };
      if (w > 7 && d === 2) return { k: "long", t: "in a long last set with no tie-break, or on a 7-point tie-break that went past 7" };
    }
    if (w === 6 && d >= 2) return { k: "set", t: "" };
    if (w === 7 && l === 5) return { k: "set", t: "from 5-5" };
    if (w === 7 && l === 6) return { k: "set", tb: 1, t: "on a tie-break" + (s.tb !== null ? ", " + Math.max(7, s.tb + 2) + " points to " + s.tb : "") };
    if (w === 4 && d >= 2) return { k: "mini", t: "as a mini set to 4 games" };
    if (w === 5 && l === 3) return { k: "mini", t: "as a mini set to 4 games, from 3-3" };
    if (w === 5 && l === 4) return { k: "mini", tb: 1, t: "as a mini set, on the tie-break at 4-4" + (s.tb !== null ? ", " + Math.max(7, s.tb + 2) + " points to " + s.tb : "") };
    if (w <= 6) return { k: "open", t: w === 6 && l === 5 ? "not finished. Play one more game: 7-5, or 6-6 and a tie-break" : w === 6 ? "not finished. At 6-6 a tie-break is played" : "not finished. A set needs 6 games and a lead of 2 (or 4 games in a mini set)" };
    if (w === 7) return { k: "bad", t: "not possible. The set was already over at 6-" + l };
    return { k: "bad", t: "not possible before the last set. At 6-6 a tie-break ends the set 7-6" };
  }
  function show(cls, h, li, note) {
    out.className = "result " + cls;
    out.innerHTML = "<h3></h3>" + (li.length ? "<ul class=\"b-why\"></ul>" : "") + (note ? "<p></p>" : "");
    out.querySelector("h3").textContent = h;
    var ul = out.querySelector("ul");
    li.forEach(function (x) { var e = document.createElement("li"); e.textContent = x; ul.appendChild(e); });
    if (note) { var p = out.querySelector("p"); p.textContent = note; p.style.marginTop = "12px"; }
  }
  function run() {
    var r = parse(inp.value), n = r.sets.length;
    if (r.wo) { show("mid", "Walkover", [], "The match was not played. One pair goes through without hitting a ball."); return; }
    if (r.left) { show("let", "Check the typing", [], "I could not read part of that. Write sets like 6-4 3-6 7-6(5), with a space between them."); return; }
    if (!n) { show("let", r.ret ? "Retired" : "Type a result", [], r.ret ? "A pair stopped, so the other pair won." : "For example: 6-4 3-6 7-6(5)."); return; }
    if (n > 3) { show("fault", "Too many sets", [], "A padel match is best of three sets, so there can be no set 4."); return; }
    var won = [0, 0], games = [0, 0], li = [], bad = 0, open = 0, kinds = {}, over = 0, tbNote = "";
    r.sets.forEach(function (s, i) {
      var j = judge(s, i === 2), w = s.a > s.b ? 0 : 1, lab = "Set " + (i + 1) + ", " + s.raw + ": ";
      if (won[0] === 2 || won[1] === 2) over = 1;
      if (j.k === "bad" || j.k === "open") {
        if (r.ret && i === n - 1 && j.k === "open") li.push(lab + "in play when a pair stopped.");
        else { li.push(lab + j.t + "."); if (j.k === "bad") bad++; else open++; }
        return;
      }
      kinds[j.k] = 1; won[w]++;
      if (j.k === "set" || j.k === "mini") { games[0] += s.a; games[1] += s.b; }
      if (s.tb !== null && !j.tb && j.k !== "super") tbNote = "Brackets only belong on a tie-break set, so check " + s.raw + ".";
      li.push(lab + P[w] + " won it" + (j.t ? " " + j.t : "") + ".");
    });
    if (bad) { show("fault", "Not a possible result", li, "Check the numbers with the other pair before you send it."); return; }
    if (over) { show("fault", "One set too many", li, "The match was over after two sets, because one pair had already won both."); return; }
    if (r.ret && Math.max(won[0], won[1]) === 2) { show("let", "Already finished", li, "One pair has two sets, so the match was complete. RET does not belong here."); return; }
    if (r.ret) { show("mid", "Match ended early", li, "RET means a pair retired. The other pair won, whatever the score was."); return; }
    if (open) { show("let", "Not finished yet", li, ""); return; }
    if (tbNote) { show("let", "Check the brackets", li, tbNote); return; }
    if (kinds.set && kinds.mini) { show("let", "Two formats mixed", li, "One set was played to 6 games and another to 4. Check which format you agreed."); return; }
    if (n === 1) { show("good", "One set: " + P[won[0] ? 0 : 1] + " won it", li, "A full match is best of three, so this is a one-set match or one set of a longer one."); return; }
    if (won[0] === won[1]) { show("let", "One set each", li, "You still need a third set or, if agreed, a super tie-break to 10 points."); return; }
    var W = won[0] > won[1] ? 0 : 1, gt = " Games: " + games[0] + "-" + games[1] + (kinds.super || kinds.short ? ", without the last tie-break" : kinds.long ? ", without the last set" : "") + ".";
    var gw = games[W] < games[1 - W] ? " The winners won fewer games: only sets decide a match." : "";
    show("good", P[W].charAt(0).toUpperCase() + P[W].slice(1) + " won " + won[W] + "-" + won[1 - W] + " in sets", li, "A possible result." + gt + gw);
  }
  inp.addEventListener("input", run);
  document.querySelectorAll("#srd-ex button").forEach(function (b) { b.addEventListener("click", function () { inp.value = b.textContent; run(); }); });
  run();
})();

/* ---------- wall rules: check a shot touch by touch (17 Dec 2026) ---------- */
(function () {
  var box = document.getElementById("wp"), out = document.getElementById("wp-out");
  if (!box || !out) return;
  var kind = "rally", path = [];
  var btns = document.getElementById("wp-btns"), pathEl = document.getElementById("wp-path");
  if (!btns || !pathEl) return; /* #wp is also the wrist pain checker's id */
  var NAME = { net: "The net", mw: "My own glass", mf: "My own fence or its frame", mg: "My own ground", tg: "Their ground", tw: "Their glass", tf: "Their fence or its frame", ceil: "Ceiling or a light", opp: "An opponent", side: "Out over the side or door", back: "Out over the back wall", stuck: "Stuck in the fence or on top of the wall", box: "The correct service box", miss: "Outside the box", two: "Their ground again" };
  function judge(k, p) {
    var b = false, net = false, own = false, r = { c: "let", h: "Tap the first touch", t: "Start with the first thing the ball touched after your racket.", s: "", end: false, next: k === "serve" ? ["box", "net", "miss", "tw", "tf"] : ["tg", "net", "mw", "mf", "mg", "tw", "tf", "ceil", "opp", "side", "back"] };
    function end(c, h, t, s) { r = { c: c, h: h, t: t, s: s, end: true, next: [] }; }
    function go(c, h, t, s, n) { r = { c: c, h: h, t: t, s: s, end: false, next: n }; }
    for (var i = 0; i < p.length && !r.end; i++) {
      var x = p[i];
      if (k === "serve") {
        if (!b) {
          if (x === "net") { net = true; go("let", "Wait for the bounce", "A serve that clips the net is a let only if it then lands in the correct box.", "FIP 9.1(a)", ["box", "miss", "tw", "tf"]); }
          else if (x === "box") { b = true; if (net) go("let", "Let, unless it now hits the fence", "It clipped the net and landed in the box. Play the serve again, unless it touches the metal fence before its second bounce.", "FIP 9.1(a)", ["tw", "tf", "two"]); else go("good", "Good so far", "It landed in the correct box. The glass is fine now, but the metal fence before the second bounce makes it a fault.", "FIP 7.1(e)", ["tw", "tf", "two"]); }
          else end("fault", "Fault", x === "miss" ? "The serve must bounce in the correct service box first." : "The serve touched their glass or fence before it bounced in the box.", "the FIP serve rules (6 and 7.1)");
        } else if (x === "tw") { if (net) go("let", "Let, unless it now hits the fence", "The glass after the bounce changes nothing. Play the serve again, unless it goes on to touch the fence.", "FIP 9.1(a)", ["tf", "two"]); else go("good", "Still a good serve", "Glass after the bounce is allowed. The receiver must play it before the second bounce.", "FIP 7.1(e), which names only the fence", ["tf", "two"]); }
        else if (x === "tf") end("fault", "Fault", net ? "It clipped the net, so it would have been a let, but it touched the fence before the second bounce." : "It bounced in the box, then touched the metal fence before the second bounce. It makes no difference if it hit the glass first.", net ? "FIP 7.1(e) and 9.1(a)" : "FIP 7.1(e)");
        else if (net) end("let", "Let: serve again", "It clipped the net, landed in the box and never touched the fence. Replay this serve.", "FIP 9.1(a)");
        else end("good", "Ace: you win the point", "A good serve that the receiver did not hit before the second bounce.", "FIP 13.1(c)");
      } else if (!b) {
        if (x === "tg") { b = true; go("good", "Good shot, play on", "It bounced on their ground. Now it may hit their glass, frame or fence, and they must hit it before it bounces again.", net ? "FIP 14.1(e)" : own ? "FIP 14.1(b)" : "FIP 12.3 and 14.1(c)", ["tw", "tf", "tg", "side", "back", "stuck", "ceil"]); }
        else if (x === "net") { net = true; go("let", "Play on", "Touching the net is fine in a rally, if the ball then lands on their ground.", "FIP 14.1(e)", ["tg", "mg", "tw", "tf", "opp"]); }
        else if (x === "mw") { own = true; go("let", "Allowed, keep going", "You may use your own glass. The ball must now cross the net and bounce on their ground.", "FIP 14.1(b)", ["tg", "net", "mf", "mg", "tw", "tf", "ceil", "opp"]); }
        else if (x === "mf") end("fault", "You lose the point", "Your own shot touched the metal fence on your side. The frame around the mesh counts as fence too.", "FIP 13.1(l) and 12.4");
        else if (x === "mg") end("fault", "You lose the point", net ? "The ball came back down on your side, so it never reached their court." : "Your own shot touched the ground on your side.", "FIP 13.1(l)");
        else if (x === "opp") end("good", "You win the point", "It hit an opponent or their clothes before it bounced. (If it hit their racket and went back over, the rally goes on.)", "FIP 13.1(k)");
        else if (x === "ceil") end("fault", "You lose the point", "It touched the ceiling or a light before it bounced on their ground.", "FIP 13.1(g)");
        else if (x === "side" || x === "back") end("fault", "You lose the point", "It left the court before it bounced on their ground: out.", "FIP 13.1(g)");
        else end("fault", "You lose the point", (net ? "After the net it" : "It") + " touched their " + (x === "tw" ? "glass" : "fence") + " before it bounced on their ground.", net ? "FIP 13.1(h)" : "FIP 13.1(g)");
      } else {
        if (x === "tg") end("good", "You win the point", "It bounced a second time before they hit it.", "FIP 13.1(c)");
        else if (x === "tw" || x === "tf") go("good", "Still in play", "After the bounce it may hit their " + (x === "tw" ? "glass" : "fence or frame") + " as often as it likes. They must hit it before it bounces again.", "FIP 12.3 and 14.1(c)", ["tw", "tf", "tg", "side", "back", "stuck", "ceil"]);
        else if (x === "side") end("good", "Good shot: they may have to run", "Where out-of-court play is allowed they can go out and hit it before its second bounce. If it is not allowed, you win the point at once.", "FIP 13.1(d), 13.1(e) and 16");
        else if (x === "back") end("good", "You win the point", "It bounced on their side first, then left over the back wall.", "FIP 13.1(d) and 13.1(e)");
        else if (x === "stuck") end("good", "You win the point", "It bounced on their side, then stuck in the fence, went out through a hole or stayed on top of the wall.", "FIP 15.1");
        else end("good", "Good shot", "It bounced on their side first, then hit the ceiling or a light. That counts as a correct return.", "FIP 14.1(d)");
      }
    }
    return r;
  }
  function render() {
    var r = judge(kind, path);
    box.querySelectorAll(".wp-seg button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.k === kind ? "true" : "false"); });
    btns.innerHTML = r.end ? '<p style="margin:0">That settles it. Undo the last touch or start again.</p>' : r.next.map(function (n) { var t = n === "tg" && path.indexOf("tg") > -1 ? NAME.two : NAME[n]; return '<button class="opt" type="button" data-t="' + n + '">' + t + "</button>"; }).join("");
    var seen = false;
    pathEl.innerHTML = "Touches so far: " + (path.length ? path.map(function (n) { var t = n === "tg" && seen ? NAME.two : NAME[n]; if (n === "tg") seen = true; return "<b>" + t + "</b>"; }).join(" → ") : "none");
    out.className = "result " + (path.length ? r.c : "");
    out.innerHTML = "<h3>" + r.h + "</h3><p>" + r.t + "</p>" + (r.s ? '<p class="wr-src">Based on ' + r.s + ".</p>" : "");
  }
  btns.addEventListener("click", function (e) { var b = e.target.closest("[data-t]"); if (!b) return; path.push(b.dataset.t); render(); });
  box.querySelectorAll(".wp-seg button").forEach(function (b) { b.addEventListener("click", function () { kind = b.dataset.k; path = []; render(); }); });
  document.getElementById("wp-undo").addEventListener("click", function () { path.pop(); render(); });
  document.getElementById("wp-reset").addEventListener("click", function () { path = []; render(); });
  box.querySelectorAll("#wp-pre .opt").forEach(function (b) { b.addEventListener("click", function () { var a = b.dataset.p.split(":"); kind = a[0]; path = a[1].split(",").map(function (x) { return kind === "serve" && x === "tg" ? "two" : x; }); render(); }); });
  render();
})();

/* ---------- net reaction timer (padel-volley, 20 Dec 2026) ---------- */
(function () {
  var box = document.getElementById("vrt"), out = document.getElementById("vrt-out");
  if (!box || !out) return;
  var dI = document.getElementById("vrt-d"), vI = document.getElementById("vrt-v"), hit = 9, rt = 0.25;
  function f(n, k) { return (+n).toFixed(k); }
  function pick(id, cb) {
    var all = Array.prototype.slice.call(document.querySelectorAll("#" + id + " button"));
    all.forEach(function (b) {
      b.addEventListener("click", function () { all.forEach(function (x) { x.setAttribute("aria-pressed", "false"); }); b.setAttribute("aria-pressed", "true"); cb(+b.dataset.v); run(); });
    });
    return all;
  }
  var presets = pick("vrt-p", function (v) { vI.value = v; });
  pick("vrt-h", function (v) { hit = v; });
  pick("vrt-r", function (v) { rt = v; });
  function run() {
    var d = +dI.value || 2.5, kmh = +vI.value || 70, ms = kmh / 3.6, t = (hit + d) / ms, left = t - rt, a, x;
    document.getElementById("vrt-dv").textContent = f(d, 1) + " m";
    document.getElementById("vrt-vv").textContent = kmh + " km/h";
    presets.forEach(function (b) { b.setAttribute("aria-pressed", +b.dataset.v === kmh ? "true" : "false"); });
    document.getElementById("vrt-t").textContent = "The ball reaches you in " + f(t, 2) + " s";
    if (left <= 0.1) a = "After a " + f(rt, 2) + " s reaction you have " + (left > 0 ? "only " + f(left, 2) + " s" : "no time") + " left. Only a block works: the racket must already be up and in front, and you just hold it firm. Against balls like this, step back a little before they hit.";
    else if (left <= 0.35) a = "After a " + f(rt, 2) + " s reaction you have about " + f(left, 2) + " s left. Enough for a short, firm punch with a small step, but not for a backswing. Keep the racket up between shots.";
    else a = "After a " + f(rt, 2) + " s reaction you have about " + f(left, 2) + " s left. Time to step in, turn and pick your volley: deep, at the feet or a slice.";
    var more = 1 / ms;
    x = "Each metre further back gives you about " + f(more, 2) + " s more. ";
    x += d >= 5 ? "But from here you mostly hit up or flat: move in when you can." : (d <= 1.5 ? "This close, a lob goes over you easily." : "2 to 3 m is the usual balance between time and a steep volley.");
    document.getElementById("vrt-a").textContent = a;
    document.getElementById("vrt-x").textContent = x;
  }
  [dI, vI].forEach(function (i) { i.addEventListener("input", run); });
  run();
})();

/* ---------- shot check: what to practise next (shots, 21 Dec 2026) ---------- */
(function () {
  var box = document.getElementById("msh"), list = document.getElementById("msh-l");
  if (!box || !list) return;
  var rows = Array.prototype.slice.call(box.querySelectorAll(".msh-row")), KEY = "pgb-shotcheck", st = {}, txt = "";
  try { st = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { st = {}; }
  function val(r) { var v = st[r.dataset.k]; return v === 0 || v === 1 || v === 2 ? v : 1; }
  function run() {
    var got = 0, all = 0, gaps = [];
    rows.forEach(function (r) {
      var v = val(r), w = +r.dataset.w;
      r.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", +b.dataset.v === v ? "true" : "false"); });
      got += w * v / 2; all += w;
      if (v < 2) gaps.push({ n: r.dataset.n, u: r.dataset.u, w: w, g: w * (2 - v) / 2, v: v });
    });
    gaps.sort(function (a, b) { return b.g - a.g; });
    var pc = Math.round(100 * got / all), top = gaps.slice(0, 3);
    document.getElementById("msh-t").textContent = "Your shots cover about " + pc + "% of a match";
    document.getElementById("msh-a").textContent = !Object.keys(st).length ? "Every shot starts at \"Sometimes\". Change each one to match your game. For now, the order is:" : top.length ? "Practise these next, in this order:" : "All nine shots are reliable. Now work on where you place them and on your tactics.";
    list.textContent = "";
    if (top.length) {
      var ol = document.createElement("ol"); ol.style.paddingLeft = "20px";
      top.forEach(function (g) {
        var li = document.createElement("li"), a = document.createElement("a"); li.style.marginBottom = "8px";
        a.href = g.u; a.textContent = g.n; li.appendChild(a);
        li.appendChild(document.createTextNode(": about " + Math.round(g.w) + "% of all shots, rated \"" + (g.v ? "sometimes" : "not yet") + "\"."));
        ol.appendChild(li);
      });
      list.appendChild(ol);
    }
    document.getElementById("msh-x").textContent = top.length ? "Give the first one 10 minutes at the start of your next session, then rate yourself again in a few weeks." : "";
    txt = "My padel shot check: " + pc + "% of a match covered." + (top.length ? " Practise next: " + top.map(function (g) { return g.n; }).join(", ") + "." : "") + " https://padelglassbox.com/shots";
  }
  rows.forEach(function (r) {
    r.querySelectorAll("button").forEach(function (b) {
      b.addEventListener("click", function () { st[r.dataset.k] = +b.dataset.v; try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} run(); });
    });
  });
  var c = document.getElementById("msh-c");
  c.addEventListener("click", function () {
    function done(ok) { c.textContent = ok ? "Copied" : "Copy blocked here"; setTimeout(function () { c.textContent = "Copy my result"; }, 1800); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(function () { done(true); }, function () { done(false); }); else done(false);
  });
  run();
})();

/* ---------- rules page: one-page printable cheat sheet (24 Dec 2026) ---------- */
(function () {
  var sheet = document.getElementById("cs-sheet");
  if (!sheet) return;
  var tick = document.getElementById("cs-mr"), our = document.getElementById("cs-our"), ourL = document.getElementById("cs-our-l"), msg = document.getElementById("cs-msg");
  var src = document.getElementById("mr-out");
  function sync() {
    var on = tick && tick.checked && src && src.children.length;
    our.hidden = !on;
    ourL.innerHTML = on ? src.innerHTML : "";
  }
  if (src && window.MutationObserver) new MutationObserver(sync).observe(src, { childList: true, subtree: true });
  if (tick) tick.addEventListener("change", sync);
  sync();
  document.getElementById("cs-print").addEventListener("click", function () {
    sync();
    document.body.classList.add("print-cs");
    window.print();
    setTimeout(function () { document.body.classList.remove("print-cs"); }, 500);
  });
  document.getElementById("cs-copy").addEventListener("click", function () {
    var out = [];
    sheet.querySelectorAll("h3, h4, li").forEach(function (n) {
      if (n.closest("[hidden]")) return;
      var t = n.textContent.trim();
      out.push(n.tagName === "LI" ? "- " + t : (n.tagName === "H3" ? t : "\n" + t));
    });
    var text = out.join("\n").trim() + "\nAll the rules: https://padelglassbox.com/rules";
    var no = function () { msg.textContent = "Copying is blocked here. Select the sheet instead."; };
    if (!navigator.clipboard) { no(); return; }
    navigator.clipboard.writeText(text).then(function () { msg.textContent = "Copied. Paste it in your notes or group chat."; }, no);
  });
})();

/* ---------- serve page: spin viewer (25 Dec 2026) ---------- */
(function () {
  var box = document.getElementById("svs");
  if (!box) return;
  var side = document.getElementById("svs-side"), top = document.getElementById("svs-top"), out = document.getElementById("svs-out");
  // side view: x metres from the server's back glass (0) to the far back glass (20); net at 10
  var SX = function (m) { return 20 + m * 28; }, SY = function (h) { return 170 - h * 40; };
  // top view: same x; y metres across (0 = left wall, 10 = right wall, from the server's view)
  var TX = SX, TY = function (w) { return 10 + w * 28; };
  var S = {
    flat: { n: "Flat serve", b: 15.6, a: 1.1, g: 0.95, glass: 0.9, tw: 2.6, cv: 0, face: "Square to the target.",
      how: "Drop the ball beside your front foot, let it fall to about knee or thigh height and push through it with a short, low-to-high swing. Finish with the racket pointing at the target.",
      does: "Medium pace and a medium bounce. It is the easiest serve to repeat, but it sits up if you hit it soft.",
      use: "Learn this first. Later it is a safe second serve: steady pace, deep, toward the middle of the box." },
    slice: { n: "Slice serve (backspin)", b: 15.8, a: 1.05, g: 0.5, glass: 0.55, tw: 2.4, cv: 0, face: "Slightly open (tilted back).",
      how: "Same set-up as the flat serve, but swing forward and a little down so the strings brush under the back of the ball. Keep the contact at or below the waist and finish toward the target.",
      does: "The backspin keeps the ball low after the bounce and low off the back glass, so the receiver has to lift it.",
      use: "The most common first serve at club level. Use it deep, wide into the side glass or at the body." },
    side: { n: "Side-spin serve", b: 15.9, a: 1.05, g: 0.6, glass: 0.6, tw: 0.9, cv: 1, face: "Slightly open.",
      how: "Brush across the back of the ball rather than just under it, so it spins sideways as well as back. Aim a little inside the side line and let the spin take it wide.",
      does: "The ball curves toward the side, bounces, then kicks off the side glass at an awkward angle.",
      use: "A wide first serve once your slice lands 8 in 10. Do not aim too wide: if it bounces and then hits the fence, it is a fault." },
    top: { n: "Topspin serve", b: 15.4, a: 1.2, g: 1.45, glass: 1.4, tw: 2.6, cv: 0, face: "Slightly closed.",
      how: "Brush up the back of the ball from low to high, still hitting it at or below the waist.",
      does: "The ball jumps up after the bounce and comes off the glass high: right into the height where the receiver can attack it.",
      use: "Only now and then, as a surprise. Most coaches prefer serves that stay low." },
    body: { n: "Body serve", b: 15.2, a: 1.05, g: 0.7, glass: 0.7, tw: 3.4, cv: 0, body: 1, face: "Square or slightly open.",
      how: "Use your normal flat or slice serve, but aim at the receiver's hip on their racket side.",
      does: "The receiver has to step out of the way, so the return is often short or high.",
      use: "Any level, now and then. It works best when the receiver is waiting for a wide serve." }
  };
  function el(t, a) { var n = '<' + t; for (var k in a) n += ' ' + k + '="' + a[k] + '"'; return n + '/>'; }
  function txt(x, y, s, anchor) { return '<text x="' + x + '" y="' + y + '" font-size="13" fill="#e4eef6" text-anchor="' + (anchor || "middle") + '">' + s + '</text>'; }
  function draw(k) {
    var d = S[k];
    // side view
    var h = el("rect", { x: 0, y: 0, width: 600, height: 190, rx: 12, fill: "#132e80" });
    h += el("line", { x1: SX(0), y1: SY(0), x2: SX(20), y2: SY(0), stroke: "#fff", "stroke-width": 2 });
    h += el("line", { x1: SX(0), y1: SY(0), x2: SX(0), y2: SY(3), stroke: "#8fd3ff", "stroke-width": 4 });
    h += el("line", { x1: SX(20), y1: SY(0), x2: SX(20), y2: SY(3), stroke: "#8fd3ff", "stroke-width": 4 });
    h += el("line", { x1: SX(10), y1: SY(0), x2: SX(10), y2: SY(0.88), stroke: "#e4eef6", "stroke-width": 3 });
    h += el("line", { x1: SX(16.95), y1: SY(0) - 5, x2: SX(16.95), y2: SY(0) + 5, stroke: "#fff", "stroke-width": 2 });
    h += el("line", { x1: SX(3.05), y1: SY(0) - 5, x2: SX(3.05), y2: SY(0) + 5, stroke: "#fff", "stroke-width": 2 });
    var cx = 2.6, ch = 0.8, bx = d.b;
    var p = "M" + SX(cx) + " " + SY(ch) + " Q" + SX(8.6) + " " + SY(d.a * 2.1) + " " + SX(bx) + " " + SY(0);
    h += '<path d="' + p + '" fill="none" stroke="#e8f84a" stroke-width="3"/>';
    var rx = (bx + 20) / 2, ry = Math.max(d.g, d.glass) * 1.55;
    h += '<path d="M' + SX(bx) + ' ' + SY(0) + ' Q' + SX(rx) + ' ' + SY(ry) + ' ' + SX(20) + ' ' + SY(d.glass) + '" fill="none" stroke="#e8f84a" stroke-width="3" stroke-dasharray="6 5"/>';
    h += el("circle", { cx: SX(cx), cy: SY(ch), r: 6, fill: "#e8f84a" });
    h += el("circle", { cx: SX(20), cy: SY(d.glass), r: 6, fill: "#e8f84a", stroke: "#0b1530", "stroke-width": 1.5 });
    h += txt(SX(cx), SY(ch) + 26, "contact");
    h += txt(SX(10), SY(0) + 16, "net");
    h += txt(SX(bx), SY(0) + 16, "bounce");
    h += txt(SX(20) - 8, SY(d.glass) - 10, "glass: about " + d.glass.toFixed(1).replace(".0", "") + " m", "end");
    side.innerHTML = h;
    // top view
    var t = el("rect", { x: 0, y: 0, width: 600, height: 300, rx: 12, fill: "#132e80" });
    t += el("rect", { x: SX(10), y: TY(0), width: 28 * 6.95, height: 28 * 5, fill: "#e8f84a", opacity: 0.18 });
    t += el("rect", { x: SX(0), y: TY(0), width: 28 * 20, height: 28 * 10, fill: "none", stroke: "#8fd3ff", "stroke-width": 3 });
    t += el("line", { x1: SX(10), y1: TY(0), x2: SX(10), y2: TY(10), stroke: "#e4eef6", "stroke-width": 3 });
    t += el("line", { x1: SX(3.05), y1: TY(0), x2: SX(3.05), y2: TY(10), stroke: "#fff", "stroke-width": 1.5, opacity: 0.7 });
    t += el("line", { x1: SX(16.95), y1: TY(0), x2: SX(16.95), y2: TY(10), stroke: "#fff", "stroke-width": 1.5, opacity: 0.7 });
    t += el("line", { x1: SX(3.05), y1: TY(5), x2: SX(16.95), y2: TY(5), stroke: "#fff", "stroke-width": 1.5, opacity: 0.7 });
    var sx = 2.6, sy = 7.5, tx = bx, ty = d.body ? 2.8 : (d.cv ? 0.9 : d.tw);
    var mid = d.cv ? " Q" + SX(11) + " " + TY(4.8) + " " : " L";
    t += '<path d="M' + SX(sx) + ' ' + TY(sy) + mid + SX(tx) + ' ' + TY(ty) + '" fill="none" stroke="#e8f84a" stroke-width="3"/>';
    var ex, ey;
    if (d.cv) { ex = 18.2; ey = 0; } else if (d.body) { ex = 18.2; ey = 2.8; } else { ex = 20; ey = ty - (sy - ty) * (20 - tx) / (tx - sx); }
    t += '<path d="M' + SX(tx) + ' ' + TY(ty) + ' L' + SX(ex) + ' ' + TY(ey) + (d.cv ? ' L' + SX(19.6) + ' ' + TY(1.6) : '') + '" fill="none" stroke="#e8f84a" stroke-width="3" stroke-dasharray="6 5"/>';
    t += el("circle", { cx: SX(sx), cy: TY(sy), r: 7, fill: "#e8f84a" });
    t += el("circle", { cx: SX(18.2), cy: TY(2.8), r: 8, fill: "none", stroke: "#fff", "stroke-width": 2 });
    t += txt(SX(sx), TY(sy) + 24, "server");
    t += txt(SX(18.2), TY(2.8) + 26, "receiver");
    t += txt(SX(tx), TY(ty) - 10 < 18 ? TY(ty) + 22 : TY(ty) - 10, "bounce");
    top.innerHTML = t;
    out.innerHTML = '<h3 style="margin:0 0 6px">' + d.n + '</h3><p style="margin:0 0 6px"><strong>Racket face:</strong> ' + d.face + '</p><p style="margin:0 0 6px"><strong>How to hit it:</strong> ' + d.how + '</p><p style="margin:0 0 6px"><strong>What the ball does:</strong> ' + d.does + '</p><p style="margin:0"><strong>When to use it:</strong> ' + d.use + '</p>';
  }
  var btns = document.querySelectorAll("#svs-t button");
  Array.prototype.forEach.call(btns, function (b) {
    b.addEventListener("click", function () {
      Array.prototype.forEach.call(btns, function (x) { x.setAttribute("aria-pressed", "false"); });
      b.setAttribute("aria-pressed", "true"); draw(b.dataset.v);
    });
  });
  draw("slice");
})();

/* ---------- score page: padel vs tennis scoring picker (25 Dec 2026) ---------- */
(function () {
  var box = document.getElementById("vt");
  if (!box) return;
  var pick = document.getElementById("vt-pick"), out = document.getElementById("vt-out");
  var D = {
    points: { v: "Same", t: "Love, 15, 30, 40, game. You need four points to win a game.", p: "Exactly the same count: love, 15, 30, 40, game. Say the serving pair's score first.", tip: "Nothing new to learn here." },
    deuce: { v: "Different", t: "Deuce, then advantage: win two points in a row to win the game. Some events play no-ad instead: one deciding point at 40-40.", p: "The organiser picks one of three: advantage (as in tennis), golden point (one deciding point; the receiving pair chooses who receives it) or Star Point (advantage twice, then a deciding point if it reaches 40-40 a third time). The pro tours use Star Point from 2026.", tip: "Agree the deuce rule before the first serve. Most club matches use golden point." },
    tb: { v: "Same", t: "Tie-break: first to 7 points, 2 clear. The set ends 7-6.", p: "Tie-break: first to 7 points, 2 clear. The set ends 7-6. Change ends after every 6 points, with 20 seconds, not a full rest.", tip: "Serve order is the same idea too: one point, then two each." },
    third: { v: "Similar", t: "A normal match plays a full third set. ATP Tour doubles play a 10-point match tie-break instead, and Grand Slams play a 10-point tie-break at 6-6 in the last set.", p: "The normal match plays a full third set with a 7-point tie-break at 6-6. The FIP rules let the organiser use a 10-point super tie-break instead, and many amateur events and leagues do.", tip: "Ask the organiser: full third set or super tie-break?" },
    let: { v: "Nearly the same", t: "Let: the serve touched the net and landed in the box, so you serve again.", p: "Let as well, and you serve again. But if the ball lands in the box and then hits the metal fence before it bounces again, it is a fault.", tip: "Glass after the bounce is fine on the serve; fence is not." },
    ends: { v: "Same", t: "Change ends after odd games (1, 3, 5...). No sit-down after game 1; later changeovers are 90 seconds and 2 minutes between sets.", p: "Change ends after odd games (1, 3, 5...). No rest after game 1; later changes allow up to 90 seconds and up to 120 seconds between sets.", tip: "The score caller above tells you when the game count is odd." },
    server: { v: "Same", t: "In doubles each team chooses who serves first in each set, and the four players take turns game by game.", p: "Each pair chooses who serves first at the start of each set; the order then stays for the whole set, one game each in turn.", tip: "The server changes side after every point, starting from the right." },
    wall: { v: "Different", t: "There are no walls in play: the lines decide in or out.", p: "Your shot must bounce on their side first. After that it may hit the glass and stay in play. If it hits their glass or fence before bouncing, you lose the point.", tip: "This changes how a point is won, not how the score is counted." }
  };
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function show(k) {
    var d = D[k]; if (!d) return;
    var btns = pick.querySelectorAll("button");
    for (var i = 0; i < btns.length; i++) btns[i].setAttribute("aria-pressed", btns[i].getAttribute("data-v") === k ? "true" : "false");
    out.innerHTML = '<p style="margin:0 0 10px"><span class="pill">' + esc(d.v) + '</span></p>' +
      '<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px">' +
      '<div class="tile" style="min-height:0"><h3 style="margin:0 0 6px">Tennis</h3><p style="margin:0">' + esc(d.t) + '</p></div>' +
      '<div class="tile" style="min-height:0"><h3 style="margin:0 0 6px">Padel</h3><p style="margin:0">' + esc(d.p) + '</p></div></div>' +
      '<p class="muted" style="margin:10px 0 0">' + esc(d.tip) + '</p>';
  }
  pick.addEventListener("click", function (ev) {
    var b = ev.target.closest("button[data-v]"); if (b) show(b.getAttribute("data-v"));
  });
  show("deuce");
})();

/* Wall rules: leave it or play it? (ball hits a player), #lp */
(function () {
  var box = document.getElementById("lp"), out = document.getElementById("lp-out");
  if (!box || !out) return;
  var st = { go: "out", "do": "leave" };
  var C = {
    "out:leave": ["Point to you", "Their shot touched your glass or fence before it bounced on your ground, so they lose the point (FIP 13.1g)."],
    "out:body": ["Point to them", "The ball touched you before it reached the glass. It was still in play, so the player it hits loses the point (FIP 13.1k). Next time, duck or step aside."],
    "out:racket": ["Play on: it is now your shot", "The ball is in play and you chose to hit it. Your return must cross the net and bounce in their court first. If it doesn't, you lose the point. Had you left it, the point was yours (13.1g)."],
    "in:leave": ["Play on", "Let it bounce, then play it before it bounces a second time. It may hit your glass or fence after the bounce (12.3). If it bounces twice, you lose the point (13.1c)."],
    "in:body": ["Point to them", "Their shot touched your body or clothes, so you lose the point (FIP 13.1k). This also applies after the bounce and if it hits your partner."],
    "in:racket": ["Play on", "A normal volley or groundstroke. Hit it once, in one movement, and get it back into their court before it touches their walls (13.1g, 14.1h)."],
    "serve:leave": ["Wait for the bounce", "The receiver must let the serve bounce in the service box first (FIP 8.1). If it hits your glass or fence without bouncing in the box, it is a fault."],
    "serve:body": ["Point to the server", "A serve that hits either receiving player before it bounces is a point for the server (FIP 8.5)."],
    "serve:racket": ["Point to the server", "You may not volley the serve. Touching it with a racket before the bounce gives the point to the server (FIP 8.5)."]
  };
  function render() {
    var c = C[st.go + ":" + st["do"]];
    out.innerHTML = "<h3>" + c[0] + "</h3><p>" + c[1] + "</p>";
  }
  ["go", "do"].forEach(function (k) {
    var g = document.getElementById("lp-" + k); if (!g) return;
    g.addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-v]"); if (!b) return;
      st[k] = b.getAttribute("data-v");
      g.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      render();
    });
  });
  render();
})();
// Lob height calculator (/padel-lob #lbh): lowest lob over the net player's reach, simple no-drag estimate
(function () {
  var box = document.getElementById("lbh"); if (!box) return;
  var pIn = document.getElementById("lbh-p"), HIn = document.getElementById("lbh-H");
  var st = { j: 0, h: 8, L: 8.5, m: 0.5 };
  function calc(p, H) {
    var y0 = 0.8, h = st.h, L = st.L, R = 1.33 * H / 100 + 0.35 + st.j + st.m;
    function lin(x) { return y0 + (x + h) * (-y0 / (L + h)); }
    var k = Math.min.apply(null, [p, p + 1].map(function (xc) { return (R - lin(xc)) / ((xc + h) * (xc - L)); }));
    function y(x) { return lin(x) + k * (x + h) * (x - L); }
    var ax = -h, ay = -1, pts = [];
    for (var i = 0; i <= 80; i++) { var x = -h + i * (L + h) / 80, v = y(x); pts.push([x, v]); if (v > ay) { ay = v; ax = x; } }
    var t = (L + h) / Math.sqrt(9.81 / (-2 * k));
    return { R: R - st.m, apex: ay, ax: ax, net: y(0), t: t, pts: pts };
  }
  function X(x) { return 210 + x * 20; } function Y(v) { return 180 - Math.min(v, 9) * 20; }
  function render() {
    var p = parseFloat(pIn.value), H = parseFloat(HIn.value), r = calc(p, H);
    document.getElementById("lbh-pv").textContent = p.toFixed(1) + " m";
    document.getElementById("lbh-Hv").textContent = H + " cm";
    document.getElementById("lbh-t").textContent = "Lob at least " + r.apex.toFixed(1) + " m high";
    var where = r.ax < -0.5 ? Math.abs(r.ax).toFixed(1) + " m on your side of the net" : (r.ax > 0.5 ? r.ax.toFixed(1) + " m past the net" : "right over the net");
    document.getElementById("lbh-a").textContent = "Their reach with the racket is about " + r.R.toFixed(2) + " m. Your lob should peak at " + r.apex.toFixed(1) + " m, " + where + ", pass the net " + (r.net - 0.88).toFixed(1) + " m above the tape and stay in the air for about " + r.t.toFixed(1) + " s.";
    var x;
    if (r.apex > 6) x = "Over 6 m: indoors this can touch the ceiling or a light, which loses the point (FIP 13.1(g)). Land it shorter, or lob when they are closer to the net.";
    else if (r.apex > 5) x = "A high lob. Fine outdoors on a calm day and in tall halls; in a low hall, check the roof first.";
    else if (r.t < 1.75) x = "A fast, attacking lob: little time for them to turn, but little margin too. Follow it to the net with your partner.";
    else x = "A normal lob height. Add height if you are off balance or it is windy; the higher lob buys more time.";
    document.getElementById("lbh-x").textContent = x + " This is our estimate with no air drag, so add a little extra.";
    document.getElementById("lbh-path").setAttribute("points", r.pts.map(function (q) { return X(q[0]).toFixed(1) + "," + Y(q[1]).toFixed(1); }).join(" "));
    var np = document.getElementById("lbh-np"); np.setAttribute("x1", X(p)); np.setAttribute("x2", X(p)); np.setAttribute("y2", Y(r.R));
    var ap = document.getElementById("lbh-ap"); ap.setAttribute("cx", X(r.ax)); ap.setAttribute("cy", Y(r.apex));
    var at = document.getElementById("lbh-apt"); at.setAttribute("x", X(r.ax)); at.setAttribute("y", Y(r.apex) - 8); at.textContent = r.apex.toFixed(1) + " m";
  }
  [pIn, HIn].forEach(function (el) { el.addEventListener("input", render); });
  ["j", "h", "L", "m"].forEach(function (k) {
    var g = document.getElementById("lbh-" + k); if (!g) return;
    g.addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-v]"); if (!b) return;
      st[k] = parseFloat(b.getAttribute("data-v"));
      g.querySelectorAll("button").forEach(function (q) { q.setAttribute("aria-pressed", q === b ? "true" : "false"); });
      render();
    });
  });
  render();
})();

/* ---------- Star Point hold calculator (28 Dec 2026) ---------- */
(function () {
  var box = document.getElementById("spc"); if (!box) return;
  var inp = document.getElementById("spc-p"), tb = document.getElementById("spc-t");
  function D(p, f) { var q = 1 - p; if (f === "golden") return p; if (f === "adv") return p * p / (p * p + q * q); return p * p + 2 * p * q * (p * p + 2 * p * q * p); }
  function H(p, f) { var q = 1 - p; return Math.pow(p, 4) * (1 + 4 * q + 10 * q * q) + 20 * Math.pow(p, 3) * Math.pow(q, 3) * D(p, f); }
  function N(p, f) { var q = 1 - p; if (f === "golden") return 1; if (f === "adv") return 2 / (1 - 2 * p * q); return 2 + 2 * p * q * (2 + 2 * p * q); }
  function pc(x) { return (x * 100).toFixed(0) + "%"; }
  var F = [["adv", "Advantage"], ["golden", "Golden point"], ["star", "Star Point"]];
  function render() {
    var p = parseInt(inp.value, 10) / 100;
    document.getElementById("spc-pv").textContent = Math.round(p * 100) + "%";
    tb.innerHTML = F.map(function (f) { return "<tr><td>" + (f[0] === "star" ? "<b>" + f[1] + "</b>" : f[1]) + "</td><td>" + pc(D(p, f[0])) + "</td><td>" + pc(H(p, f[0])) + "</td><td>" + (f[0] === "adv" ? N(p, f[0]).toFixed(1) + " (no limit)" : N(p, f[0]).toFixed(1)) + "</td></tr>"; }).join("");
    var s = D(p, "star"), a = D(p, "adv"), g = D(p, "golden"), reach = Math.pow(2 * p * (1 - p), 2);
    document.getElementById("spc-h").textContent = pc(s) + " from deuce";
    var x;
    if (Math.abs(p - 0.5) < 0.005) x = "Two equal pairs: every format is a coin flip at 40-40. The formats only change how long the game lasts.";
    else if (p > 0.5) x = "The serving pair wins " + pc(s) + " of deuce games with Star Point, against " + pc(a) + " with advantage and " + pc(g) + " with golden point.";
    else x = "The receivers are the stronger pair here: they break " + pc(1 - s) + " of deuce games with Star Point, " + pc(1 - a) + " with advantage and " + pc(1 - g) + " with golden point.";
    x += " About " + pc(reach) + " of deuce games reach the Star Point itself.";
    document.getElementById("spc-x").textContent = x;
  }
  inp.addEventListener("input", render);
  render();
})();

// 29 Dec 2026: /padel-racket-shapes "shapes in real rackets" filter (#rsr)
(function () {
  var seg = document.getElementById("rsr"), tb = document.getElementById("rsr-t"), n = document.getElementById("rsr-n");
  if (!seg || !tb || !n) return;
  var names = { all: "all", round: "round", teardrop: "teardrop", hybrid: "hybrid", diamond: "diamond" };
  seg.addEventListener("click", function (ev) {
    var b = ev.target.closest("button[data-v]"); if (!b) return;
    var v = b.getAttribute("data-v"), c = 0;
    Array.prototype.forEach.call(seg.querySelectorAll("button"), function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
    Array.prototype.forEach.call(tb.querySelectorAll("tbody tr"), function (r) {
      var show = v === "all" || r.getAttribute("data-rs") === v; r.style.display = show ? "" : "none"; if (show) c++;
    });
    n.textContent = v === "all" ? "Showing all " + c + " rackets, round first, low balance first." : "Showing " + c + " " + names[v] + " racket" + (c === 1 ? "" : "s") + ", low balance first.";
  });
})();

// 29 Dec 2026: /which-side-padel pair set-up map (#pair-map)
(function () {
  var gl = document.getElementById("pm-l"), gr = document.getElementById("pm-r");
  if (!gl || !gr || !document.getElementById("pm-svg")) return;
  var T = {
    rr: ["Middle: left-side forehand", "Two right-handers: the left-side player has the forehand in the middle, so they take most middle balls and middle lobs. The right-side player's forehand covers the side glass.", "The usual set-up. Decide the sides by overhead, movement and consistency (quiz above)."],
    rl: ["Middle: two forehands", "Right-hander on the left, left-hander on the right: both forehands and both overheads face the middle. This is the set-up coaches recommend for a mixed-hand pair.", "Agree who takes the middle: for example the player the ball is moving towards, or the one with the better overhead. Call it every time."],
    ll: ["Middle: right-side forehand", "Two left-handers: everything is mirrored. The right-side player has the forehand in the middle and takes most middle balls and lobs.", "Put the finisher (better overhead, faster mover) on the right."],
    lr: ["Middle: two backhands", "Left-hander on the left, right-hander on the right: both forehands face the side glass and the middle is backhands only. Lobs down the middle are hard for both of you.", "Try swapping sides so the left-hander plays the right. Keep this only if it clearly works better for you."]
  };
  var get = function (g) { var b = g.querySelector('button[aria-pressed="true"]'); return b ? b.getAttribute("data-v") : "r"; };
  var render = function () {
    var l = get(gl), r = get(gr), t = T[l + r];
    var fl = document.getElementById("pm-fl"), fr = document.getElementById("pm-fr");
    fl.setAttribute("x", l === "r" ? 55 : 10); fr.setAttribute("x", r === "r" ? 145 : 100);
    document.getElementById("pm-tl").textContent = l.toUpperCase(); document.getElementById("pm-tr").textContent = r.toUpperCase();
    document.getElementById("pm-h").textContent = t[0]; document.getElementById("pm-t").textContent = t[1]; document.getElementById("pm-n").textContent = t[2];
  };
  [gl, gr].forEach(function (g) {
    g.addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-v]"); if (!b) return;
      Array.prototype.forEach.call(g.querySelectorAll("button"), function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      render();
    });
  });
  render();
})();

// 30 Dec 2026: /rules one rally shot by shot (#op)
(function () {
  var box = document.getElementById("op"), list = document.getElementById("op-list");
  if (!box || !list) return;
  var items = list.querySelectorAll("li");
  var P = { // players A1 A2 B1 B2 [x,y], path points, bounce marks b, wall hits w, hitter
    serve: { p: [[62, 165], [170, 60], [350, 55], [300, 160]], path: [[66, 160], [285, 62], [378, 40], [352, 52]], b: [[285, 62]], w: [[378, 40]], h: 0 },
    return: { p: [[62, 165], [170, 60], [350, 55], [300, 160]], path: [[350, 55], [175, 72]], b: [], w: [], h: 2 },
    volley: { p: [[70, 150], [170, 60], [345, 55], [300, 160]], path: [[172, 66], [300, 150]], b: [[300, 150]], w: [], h: 1 },
    lob: { p: [[70, 150], [170, 70], [330, 55], [305, 160]], path: [[303, 156], [120, 40], [50, 75], [22, 82], [48, 88]], b: [[50, 75]], w: [[22, 82]], h: 3 },
    contra: { p: [[42, 92], [165, 120], [330, 70], [320, 160]], path: [[44, 94], [22, 104], [290, 118]], b: [[290, 118]], w: [[22, 104]], h: 0 },
    end: { p: [[90, 100], [165, 120], [300, 115], [320, 160]], path: [[298, 113], [70, 18]], b: [], w: [[70, 18]], h: 2 }
  };
  var NS = "http://www.w3.org/2000/svg", names = ["A1", "A2", "B1", "B2"];
  var i = 0, guess = false, answered = {}, right = 0;
  var $ = function (id) { return document.getElementById(id); };
  var mk = function (tag, at) { var n = document.createElementNS(NS, tag); for (var k in at) n.setAttribute(k, at[k]); return n; };
  var draw = function (d) {
    var pl = $("op-players"), mks = $("op-marks");
    pl.innerHTML = ""; mks.innerHTML = "";
    $("op-path").setAttribute("points", d.path.map(function (q) { return q.join(","); }).join(" "));
    d.p.forEach(function (q, k) {
      var c = k < 2 ? "#e8f84a" : "#fff", g = mk("g", {});
      g.appendChild(mk("circle", { cx: q[0], cy: q[1], r: 11, fill: c, stroke: k === d.h ? "#ff5a5f" : "#0e2468", "stroke-width": k === d.h ? 3 : 1.5 }));
      var t = mk("text", { x: q[0], y: q[1] + 3, fill: "#0e2468" }); t.textContent = names[k]; g.appendChild(t);
      pl.appendChild(g);
    });
    d.b.forEach(function (q) { mks.appendChild(mk("circle", { cx: q[0], cy: q[1], r: 5, fill: "none", stroke: "#e8f84a", "stroke-width": 2 })); });
    d.w.forEach(function (q) { mks.appendChild(mk("path", { d: "M" + (q[0] - 5) + " " + (q[1] - 5) + "l10 10m0 -10l-10 10", stroke: "#ff5a5f", "stroke-width": 3 })); });
    var s = d.path[0]; mks.appendChild(mk("circle", { cx: s[0], cy: s[1], r: 4, fill: "#e8f84a" }));
  };
  var render = function () {
    var li = items[i], key = li.getAttribute("data-s"), call = li.querySelector(".op-call").textContent;
    var txt = li.cloneNode(true); txt.querySelector("strong").remove(); txt.querySelector(".op-call").remove(); var rr = txt.querySelector(".muted"); var rule = rr ? rr.textContent : ""; if (rr) rr.remove();
    $("op-h").textContent = li.querySelector("strong").textContent.replace(/\.$/, "");
    $("op-t").textContent = txt.textContent.trim();
    $("op-n").textContent = "Shot " + (i + 1) + " of " + items.length;
    draw(P[key]);
    Array.prototype.forEach.call(items, function (x, k) { x.classList.toggle("on", k === i); });
    var show = !guess || answered[i] !== undefined;
    $("op-ask").hidden = !guess || answered[i] !== undefined;
    $("op-c").textContent = show ? (guess && answered[i] !== undefined ? (answered[i] ? "Right: " : "Not quite: ") + call : call) : "";
    $("op-c").className = "op-res" + (show ? (li.getAttribute("data-call") === "end" ? " end" : " on") : "");
    $("op-r").textContent = show ? "FIP " + rule.replace(/[()]/g, "").replace(/^FIP /, "") : "";
    $("op-prev").disabled = i === 0; $("op-next").disabled = i === items.length - 1;
    $("op-score").textContent = guess ? "Your calls: " + right + " right out of " + Object.keys(answered).length + "." : "";
    Array.prototype.forEach.call($("op-ask").querySelectorAll("button"), function (b) { b.setAttribute("aria-pressed", "false"); });
  };
  $("op-ask").addEventListener("click", function (ev) {
    var b = ev.target.closest("button[data-g]"); if (!b || answered[i] !== undefined) return;
    var ok = b.getAttribute("data-g") === items[i].getAttribute("data-call");
    answered[i] = ok; if (ok) right++; render();
  });
  $("op-next").addEventListener("click", function () { if (i < items.length - 1) { i++; render(); } });
  $("op-prev").addEventListener("click", function () { if (i > 0) { i--; render(); } });
  $("op-reset").addEventListener("click", function () { i = 0; answered = {}; right = 0; render(); });
  $("op-guess").addEventListener("change", function () { guess = this.checked; answered = {}; right = 0; render(); });
  Array.prototype.forEach.call(items, function (x, k) { x.addEventListener("click", function () { i = k; render(); }); });
  render();
})();

/* ---------- serve page: conventional vs Australian formation viewer + picker (30 Dec 2026) ---------- */
(function () {
  var box = document.getElementById("svf");
  if (!box) return;
  var svg = document.getElementById("svf-svg"), out = document.getElementById("svf-out");
  var st = { f: "conv", s: "r" };
  // x = metres along the court (0 = our back glass, 10 = net, 20 = far glass); y = metres across, 0..10 (right box = y > 5 seen from our server)
  var X = function (m) { return 20 + m * 28; }, Y = function (m) { return 10 + m * 28; };
  function el(t, a) { var n = '<' + t; for (var k in a) n += ' ' + k + '="' + a[k] + '"'; return n + '/>'; }
  function txt(x, y, s, c) { return '<text x="' + x + '" y="' + y + '" font-size="13" font-weight="700" fill="' + (c || "#0b1530") + '" text-anchor="middle">' + s + '</text>'; }
  function dot(p, lab, fill) { return el("circle", { cx: X(p[0]), cy: Y(p[1]), r: 11, fill: fill, stroke: "#0b1530", "stroke-width": 1.5 }) + txt(X(p[0]), Y(p[1]) + 4.5, lab); }
  var T = {
    conv: { n: "Conventional formation",
      who: "Your partner waits at the net in the other half of the court. You serve from behind the service line, then run forward into your own half.",
      srv: "You cover the cross-court return: it comes back to your half.",
      par: "Your partner covers the down-the-line return and any easy ball in front of the net.",
      why: "The simple, default set-up. Each player ends the serve in the half they started in, so the server runs the least." },
    aus: { n: "Australian formation",
      who: "Your partner stands at the net in the same half as you. You start next to the centre line (the T), serve, then run across to the empty half.",
      srv: "You cover the down-the-line return in the half that was empty.",
      par: "Your partner is already in front of the cross-court return.",
      why: "Lets a player reach the side they prefer after serving, and shows the receiver a different picture. The cost is a longer, faster run for the server." }
  };
  function draw() {
    var r = st.s === "r", m = function (y) { return r ? y : 10 - y; };
    var aus = st.f === "aus";
    var S0 = aus ? [1.8, m(5.6)] : [1.8, m(7.3)], S1 = aus ? [5, m(3.2)] : [5, m(6.6)];
    var P = aus ? [7.5, m(7.2)] : [7.5, m(2.8)];
    var R = [18.2, m(2.8)], RP = [12.6, m(7.2)];
    var h = el("rect", { x: 0, y: 0, width: 600, height: 316, rx: 12, fill: "#132e80" });
    h += el("rect", { x: X(10), y: Y(Math.min(m(0), m(5))), width: 28 * 6.95, height: 28 * 5, fill: "#e8f84a", opacity: 0.14 });
    h += el("rect", { x: X(0), y: Y(0), width: 560, height: 280, fill: "none", stroke: "#8fd3ff", "stroke-width": 3 });
    h += el("line", { x1: X(10), y1: Y(0), x2: X(10), y2: Y(10), stroke: "#e4eef6", "stroke-width": 3 });
    [3.05, 16.95].forEach(function (v) { h += el("line", { x1: X(v), y1: Y(0), x2: X(v), y2: Y(10), stroke: "#fff", "stroke-width": 1.5, opacity: 0.7 }); });
    h += el("line", { x1: X(3.05), y1: Y(5), x2: X(16.95), y2: Y(5), stroke: "#fff", "stroke-width": 1.5, opacity: 0.7 });
    // returns
    h += el("line", { x1: X(R[0]), y1: Y(R[1]), x2: X(4), y2: Y(m(7.6)), stroke: "#ff9b78", "stroke-width": 2, "stroke-dasharray": "6 5" });
    h += el("line", { x1: X(R[0]), y1: Y(R[1]), x2: X(4), y2: Y(m(2.4)), stroke: "#ff9b78", "stroke-width": 2, "stroke-dasharray": "6 5" });
    h += '<text x="' + X(6.2) + '" y="' + (Y(m(7.6)) + (r ? 22 : -12)) + '" font-size="12" fill="#ffd2c2" text-anchor="middle">cross-court return</text>';
    h += '<text x="' + X(6.2) + '" y="' + (Y(m(2.4)) + (r ? -12 : 22)) + '" font-size="12" fill="#ffd2c2" text-anchor="middle">down the line</text>';
    // serve + server run
    h += el("line", { x1: X(S0[0]), y1: Y(S0[1]), x2: X(15.8), y2: Y(m(2.6)), stroke: "#fff", "stroke-width": 1.5, opacity: 0.55 });
    h += '<path d="M' + X(S0[0]) + ' ' + Y(S0[1]) + ' L' + X(S1[0]) + ' ' + Y(S1[1]) + '" fill="none" stroke="#e8f84a" stroke-width="3.5"/>';
    h += el("circle", { cx: X(S1[0]), cy: Y(S1[1]), r: 6, fill: "#e8f84a" });
    h += el("circle", { cx: X(S1[0]), cy: Y(S1[1]), r: 11, fill: "none", stroke: "#e8f84a", "stroke-width": 1.5, "stroke-dasharray": "3 3" });
    h += dot(S0, "S", "#e8f84a") + dot(P, "P", "#fff") + dot(R, "R", "#ff9b78") + dot(RP, "", "#ff9b78");
    h += '<text x="' + X(5) + '" y="307" font-size="12" fill="#cfe0ff" text-anchor="middle">your side</text><text x="' + X(15) + '" y="307" font-size="12" fill="#cfe0ff" text-anchor="middle">their side</text>';
    svg.innerHTML = h;
    svg.setAttribute("aria-label", T[st.f].n + ", serving from the " + (r ? "right" : "left") + " box");
    var d = T[st.f];
    out.innerHTML = '<h3 style="margin:0 0 6px">' + d.n + ', serving from the ' + (r ? "right" : "left") + ' box</h3><p style="margin:0 0 6px"><strong>Who stands where:</strong> ' + d.who + '</p><p style="margin:0 0 6px"><strong>Server:</strong> ' + d.srv + '</p><p style="margin:0 0 6px"><strong>Partner:</strong> ' + d.par + '</p><p style="margin:0"><strong>Why use it:</strong> ' + d.why + '</p>';
  }
  function group(id, key, fn) {
    var bs = document.querySelectorAll("#" + id + " button");
    Array.prototype.forEach.call(bs, function (b) {
      b.addEventListener("click", function () {
        Array.prototype.forEach.call(bs, function (x) { x.setAttribute("aria-pressed", "false"); });
        b.setAttribute("aria-pressed", "true"); fn(b.dataset.v);
      });
    });
  }
  group("svf-f", "f", function (v) { st.f = v; draw(); });
  group("svf-s", "s", function (v) { st.s = v; draw(); });
  draw();
  // picker
  var res = document.getElementById("svf-res");
  if (!res) return;
  var q = { a: "n", b: "b", c: "n" };
  function pick() {
    var h, p;
    if (q.b === "b") {
      h = "Stay conventional for now";
      p = "Beginners in the 2021 study used the conventional formation on 83.5% of points, and the Australian run was about 0.8 m longer. First make your serve land 8 in 10 and get to the net in your own half." + (q.a === "y" ? " Once that is easy, try the Australian formation on the games where it puts your stronger-side player back on their side." : "");
    } else if (q.a === "y" && q.c === "y") {
      h = "Use the Australian formation on some serves";
      p = "Use it when the server is serving from the box on their weaker side, so they finish the run on the side they play best. On the other points, the conventional formation already leaves each player on their own side. Tell your partner before the point, then switch back.";
    } else if (q.a === "y") {
      h = "Mostly conventional; try Australian in practice first";
      p = "It would help you get to your better side, but it only works if the server can reach the empty half before the return. Practise the run in a drill first: serve, then reach the far half in time for the first volley.";
    } else if (q.c === "y") {
      h = "Conventional, with the Australian as a change now and then";
      p = "You have no side to protect, so the conventional formation is the simple choice. Pros serve in the Australian formation on about half of points; using it now and then makes the receiver look at a different gap.";
    } else {
      h = "Conventional formation";
      p = "With no clear side preference and a server who cannot cross quickly, the conventional formation keeps the server's run short and the court covered.";
    }
    res.innerHTML = '<h3 style="margin:0 0 6px">' + h + '</h3><p style="margin:0">' + p + '</p>';
  }
  group("svf-q1", "a", function (v) { q.a = v; pick(); });
  group("svf-q2", "b", function (v) { q.b = v; pick(); });
  group("svf-q3", "c", function (v) { q.c = v; pick(); });
  pick();
})();
/* Wall rules: padel vs squash vs platform tennis (#ows on /wall-rules) */
(function () {
  var g = document.getElementById("ows-q"), out = document.getElementById("ows-out");
  if (!g || !out || !window.WO) return;
  g.addEventListener("click", function (ev) {
    var b = ev.target.closest("button[data-v]"); if (!b) return;
    var k = b.getAttribute("data-v"), row = null;
    window.WO.forEach(function (r) { if (r[0] === k) row = r; });
    if (!row) return;
    g.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
    var names = ["Padel", "Squash", "Platform tennis"];
    out.innerHTML = names.map(function (n, i) { return '<div class="tile"><h3>' + n + "</h3><p>" + row[i + 2] + "</p></div>"; }).join("");
  });
})();
/* Volley scorecard: your volley winners/errors vs pro data (#vws on /padel-volley) */
(function () {
  var box = document.getElementById("vws"), out = document.getElementById("vws-p");
  if (!box || !out) return;
  var B = {}; try { B = JSON.parse(box.getAttribute("data-b") || "{}"); } catch (err) { B = {}; }
  var tour = "men";
  var num = function (id) { var el = document.getElementById(id); var v = el ? parseInt(el.value, 10) : 0; return isNaN(v) || v < 0 ? 0 : v; };
  var fmt = function (x) { return (Math.round(x * 100) / 100).toFixed(2); };
  var side = function (name, w, er, b) {
    var pro = b[0] / b[1];
    if (w + er < 3) return name + ": only " + (w + er) + " volleys counted. Count at least three points that ended on this volley.";
    if (er === 0) return name + ": " + w + " winners and no errors. Better than the pros (" + fmt(pro) + " winners per error), keep it up.";
    var r = w / er;
    if (r >= pro) return name + ": " + fmt(r) + " winners per error, at or above the pro rate of " + fmt(pro) + ". Your finishing is fine here.";
    if (r >= pro / 2) return name + ": " + fmt(r) + " winners per error, a little below the pros (" + fmt(pro) + "). Normal for club level: aim deeper and through the middle to cut errors.";
    return name + ": " + fmt(r) + " winners per error, well below the pros (" + fmt(pro) + "). You are probably going for too much. Block it deep and wait for a higher ball.";
  };
  var run = function () {
    var b = B[tour]; if (!b) return;
    var fw = num("vws-fw"), fe = num("vws-fe"), bw = num("vws-bw"), be = num("vws-be");
    out.textContent = side("Forehand volley", fw, fe, b.fh) + " " + side("Backhand volley", bw, be, b.bh);
    var tot = fe + be, x = "";
    if (tot > 0) x = "Your backhand volley gave " + Math.round(be / tot * 100) + "% of your volley errors. ";
    x += "Pro " + (tour === "men" ? "men" : "women") + ": volleys ended " + b.end + "% of points (WPT 2021, golden-point games).";
    document.getElementById("vws-x").textContent = x;
  };
  ["vws-fw", "vws-fe", "vws-bw", "vws-be"].forEach(function (id) { var el = document.getElementById(id); if (el) el.addEventListener("input", run); });
  box.querySelectorAll("[data-vws] button").forEach(function (bt) {
    bt.addEventListener("click", function () {
      tour = bt.getAttribute("data-v");
      box.querySelectorAll("[data-vws] button").forEach(function (o) { o.setAttribute("aria-pressed", o === bt ? "true" : "false"); });
      run();
    });
  });
  run();
})();
/* Lob scorecard: your lobs vs pro lob data (#lbs on /padel-lob) */
(function () {
  var box = document.getElementById("lbs"), out = document.getElementById("lbs-pr");
  if (!box || !out) return;
  var B = {}; try { B = JSON.parse(box.getAttribute("data-b") || "{}"); } catch (err) { B = {}; }
  var tour = "men";
  var num = function (id) { var el = document.getElementById(id); var v = el ? parseInt(el.value, 10) : 0; return isNaN(v) || v < 0 ? 0 : v; };
  var pc = function (x) { return Math.round(x * 10) / 10; };
  var run = function () {
    var b = B[tour]; if (!b) return;
    var p = num("lbs-p"), r = num("lbs-r"), er = num("lbs-e"), n = p + r + er;
    var h = document.getElementById("lbs-h"), x = document.getElementById("lbs-x");
    var who = tour === "men" ? "men" : "women";
    if (n < 5) { h.textContent = "Count a few more lobs"; out.textContent = "You have " + n + " lobs so far. Count at least 5, ideally 20 or more, for a fair comparison."; x.textContent = "Pro " + who + ": " + b.pass + "% got past, " + b.reach + "% reached, " + b.err + "% errors (WPT Master Final 2021)."; return; }
    var pp = p / n * 100, rp = r / n * 100, ep = er / n * 100, msg;
    if (ep > Math.max(15, b.err * 2.5)) { h.textContent = "Too many lob errors"; msg = "You lose the point on " + pc(ep) + "% of your lobs, against " + b.err + "% for pro " + who + ". Swing slower, stay low and aim higher rather than longer: a safe, deep lob that gets reached is better than one that goes out."; }
    else if (pp < b.pass / 2) { h.textContent = "Your lobs are getting caught"; msg = "Only " + pc(pp) + "% of your lobs got past the net pair (pro " + who + ": " + b.pass + "%). They are probably too low or too short. Use the height calculator above, and lob when the net player is close to the net, not when they are already back."; }
    else if (pp >= b.pass) { h.textContent = "Pro-level lobbing"; msg = pc(pp) + "% of your lobs got past the net pair, at or above pro " + who + " (" + b.pass + "%), with " + pc(ep) + "% errors. Now make sure you follow your lob to the net."; }
    else { h.textContent = "Close to the pros"; msg = pc(pp) + "% of your lobs got past them (pro " + who + ": " + b.pass + "%) and " + pc(ep) + "% were errors (pros: " + b.err + "%). Normal for a good club player: a little more height and depth will move more lobs past them."; }
    out.textContent = msg;
    x.textContent = "Your split: " + pc(pp) + "% past, " + pc(rp) + "% reached, " + pc(ep) + "% errors from " + n + " lobs. A reached lob is fine if it lands deep: it forces a bandeja, not a winning smash.";
  };
  ["lbs-p", "lbs-r", "lbs-e"].forEach(function (id) { var el = document.getElementById(id); if (el) el.addEventListener("input", run); });
  box.querySelectorAll("[data-lbs] button").forEach(function (bt) {
    bt.addEventListener("click", function () {
      tour = bt.getAttribute("data-v");
      box.querySelectorAll("[data-lbs] button").forEach(function (o) { o.setAttribute("aria-pressed", o === bt ? "true" : "false"); });
      run();
    });
  });
  run();
})();
/* Out-of-court play: which courts allow it (#oct on /out-of-court-play) */
(function () {
  var box = document.getElementById("oct");
  if (!box) return;
  var h = document.getElementById("oct-h"), p = document.getElementById("oct-p"), l = document.getElementById("oct-l");
  var st = { d: "2", w: "3", o: "n", c: "y" };
  var run = function () {
    var no = [], maybe = [];
    if (st.d === "1") no.push("One opening per side: FIP needs two access points on each side for out-of-court play.");
    if (st.d === "s") no.push("Openings on one side only: FIP needs two access points on each side.");
    if (st.w === "0") no.push("Under 2 m of clear width: too little under both the 2017 (2 m) and 2026 (3 m) rules.");
    if (st.w === "2") maybe.push("2 m to under 3 m: enough in the 2017 text, short of the 3 m in the 2026 FIP rules. Only the organiser can allow it.");
    if (st.o === "p") no.push("A light pole in the clear area: FIP says out-of-court play is then not allowed.");
    if (st.o === "b") no.push("Something stands in the clear area: FIP says there may be no obstacles there. Move it or keep play inside.");
    if (st.c === "n") no.push("The club or organiser has switched it off. Their call stands.");
    if (st.c === "q") maybe.push("Nobody has said yet. Agree it with the other pair (or ask the referee) before the first point.");
    var title, text;
    if (no.length) { title = "No: keep play inside the court"; text = "Here a ball that bounces and leaves over the side wall or through the door is a winner for the team that hit it. You may not run out for it."; }
    else if (maybe.length) { title = "Maybe: ask before you play"; text = "The court nearly fits the FIP conditions, but one point needs a decision first. Until then, play every ball that leaves the court as a winner."; }
    else { title = "Yes: you may play outside"; text = "Two openings per side, a clear area of 3 m or more and nothing in it: this court meets the FIP conditions, and the organiser has said yes. A ball over the back wall still ends the point."; }
    h.textContent = title; p.textContent = text;
    l.innerHTML = "";
    no.concat(maybe).forEach(function (t) { var li = document.createElement("li"); li.textContent = t; l.appendChild(li); });
  };
  box.querySelectorAll("[data-g]").forEach(function (g) {
    g.addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-v]"); if (!b) return;
      st[g.getAttribute("data-g")] = b.getAttribute("data-v");
      g.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      run();
    });
  });
  run();
})();

/* Padel smash vs tennis smash: habit switcher (#tsm on /padel-smash) */
(function () {
  var box = document.getElementById("tsm");
  if (!box) return;
  var g = box.querySelector('[data-tsm="h"]');
  if (!g) return;
  g.addEventListener("click", function (ev) {
    var b = ev.target.closest("button[data-v]"); if (!b) return;
    var v = b.getAttribute("data-v");
    g.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
    box.querySelectorAll("[data-tsm-r]").forEach(function (r) { r.hidden = r.getAttribute("data-tsm-r") !== v; });
  });
})();
/* Bandeja scorecard: your bandejas vs pro bandeja data (#bjs on /bandeja-vs-vibora) */
(function () {
  var box = document.getElementById("bjs"), out = document.getElementById("bjs-pr");
  if (!box || !out) return;
  var B = {}; try { B = JSON.parse(box.getAttribute("data-b") || "{}"); } catch (err) { B = {}; }
  var tour = "men";
  var num = function (id) { var el = document.getElementById(id); var v = el ? parseInt(el.value, 10) : 0; return isNaN(v) || v < 0 ? 0 : v; };
  var pc = function (x) { return Math.round(x * 10) / 10; };
  var run = function () {
    var b = B[tour]; if (!b) return;
    var w = num("bjs-w"), o = num("bjs-o"), er = num("bjs-e"), n = w + o + er;
    var h = document.getElementById("bjs-h"), x = document.getElementById("bjs-x");
    var who = tour === "men" ? "men" : "women";
    if (n < 5) { h.textContent = "Count a few more bandejas"; out.textContent = "You have " + n + " bandejas so far. Count at least 5, ideally 20 or more, for a fair comparison."; x.textContent = "Pro " + who + ": " + b.win + "% won the point, " + b.on + "% rally went on, " + b.err + "% lost the point (2019 WPT finals)."; return; }
    var wp = w / n * 100, op = o / n * 100, ep = er / n * 100, msg;
    if (ep > Math.max(12, b.err * 2.5)) { h.textContent = "Too many bandeja errors"; msg = "You lose the point on " + pc(ep) + "% of your bandejas, against " + b.err + "% for pro " + who + ". Slow the swing down, meet the ball at eye height in front of you and aim deep to the middle with more height over the net. A bandeja that comes back is fine."; }
    else if (wp > 20 && ep > b.err * 1.5) { h.textContent = "You are trying to win with it"; msg = pc(wp) + "% of your bandejas won the point (pros: " + b.win + "%), but " + pc(ep) + "% lost it. Pros win with the smash on easy balls and keep the bandeja safe. Smash the short lobs and keep the rest of your bandejas deep."; }
    else if (ep <= b.err + 2) { h.textContent = "Pro-like bandeja: safe and steady"; msg = "Only " + pc(ep) + "% of your bandejas lost the point (pro " + who + ": " + b.err + "%) and " + pc(op) + "% kept the rally going. That is exactly the job. Next step: aim more of them at the backhand corner or add the víbora on shorter lobs."; }
    else { h.textContent = "Close to the pros"; msg = pc(ep) + "% of your bandejas lost the point (pro " + who + ": " + b.err + "%). Normal for a good club player. Keep the pace down and the depth up, and the errors should drop."; }
    out.textContent = msg;
    x.textContent = "Your split: " + pc(wp) + "% won, " + pc(op) + "% rally went on, " + pc(ep) + "% lost, from " + n + " bandejas.";
  };
  ["bjs-w", "bjs-o", "bjs-e"].forEach(function (id) { var el = document.getElementById(id); if (el) el.addEventListener("input", run); });
  box.querySelectorAll("[data-bjs] button").forEach(function (bt) {
    bt.addEventListener("click", function () {
      tour = bt.getAttribute("data-v");
      box.querySelectorAll("[data-bjs] button").forEach(function (o) { o.setAttribute("aria-pressed", o === bt ? "true" : "false"); });
      run();
    });
  });
  run();
})();
/* Return session builder: players x minutes x focus -> ordered drill plan (#rsb on /padel-return-of-serve) */
(function () {
  var box = document.getElementById("rsb"), rows = document.getElementById("rsb-rows");
  if (!box || !rows) return;
  var D = {}, F = {};
  try { D = JSON.parse(box.getAttribute("data-d") || "{}"); F = JSON.parse(box.getAttribute("data-f") || "{}"); } catch (err) { D = {}; F = {}; }
  var st = { pl: "2", min: "40", foc: "steady" };
  box.querySelectorAll("[data-rsb] button").forEach(function (b) {
    if (b.getAttribute("aria-pressed") === "true") st[b.parentNode.getAttribute("data-rsb")] = b.getAttribute("data-v");
  });
  var esc = function (t) { return String(t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var run = function () {
    var pl = parseInt(st.pl, 10), min = parseInt(st.min, 10), list = F[st.foc] || [];
    if (!list.length) return;
    var nMain = min <= 20 ? 2 : (min <= 40 ? 3 : 4);
    var warm = 5, end = (pl === 4 && min >= 40) ? 10 : 5;
    var endKey = (pl === 4 && min >= 40) ? "game" : "test";
    var left = min - warm - end, each = Math.floor(left / nMain), extra = left - each * nMain;
    var share = pl === 3 ? 1 / 3 : 1 / 2;
    var plan = [["split", warm]];
    for (var i = 0; i < nMain; i++) plan.push([list[i], each + (i === 0 ? extra : 0)]);
    plan.push([endKey, end]);
    var html = "", serves = 0;
    plan.forEach(function (p) {
      var d = D[p[0]]; if (!d) return;
      var sv = (p[0] === "split" || p[0] === "game") ? 0 : Math.round(p[1] * 3 * share);
      serves += sv;
      html += "<tr><td>" + p[1] + "</td><td><b>" + esc(d.n) + "</b><br><span class=\"muted\">" + esc(d.do) + (sv ? " About " + sv + " serves each." : "") + "</span></td><td>" + esc(d.pass) + "</td></tr>";
    });
    rows.innerHTML = html;
    var focTxt = { steady: "fewer return errors", place: "better placement", moveup: "taking the net after the return", tough: "hard serves" }[st.foc];
    document.getElementById("rsb-h").textContent = min + "-minute return session";
    var who = pl === 2 ? "One serves, one returns; swap after every block." : (pl === 3 ? "Rotate server, receiver and net player after every block." : "Two receivers, two servers: serve to both boxes in turn, then swap pairs.");
    document.getElementById("rsb-p").textContent = "Focus: " + focTxt + ". " + who;
    document.getElementById("rsb-x").textContent = "About " + serves + " returns each, counting a serve every 20 seconds or so. Log the final test in the return tracker above and repeat the same session next week to see if the score goes up.";
  };
  box.addEventListener("click", function (ev) {
    var b = ev.target.closest("[data-rsb] button"); if (!b) return;
    var g = b.parentNode;
    g.querySelectorAll("button").forEach(function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); });
    st[g.getAttribute("data-rsb")] = b.getAttribute("data-v");
    run();
  });
  run();
})();
/* Back glass scorecard: your wall balls vs pro match data (#bgsc on /padel-back-glass) */
(function () {
  var box = document.getElementById("bgsc"), out = document.getElementById("bgsc-p");
  if (!box || !out) return;
  var B = {}; try { B = JSON.parse(box.getAttribute("data-b") || "{}"); } catch (err) { B = {}; }
  if (!B.err || !B.boast) return;
  var num = function (id) { var el = document.getElementById(id); var v = el ? parseInt(el.value, 10) : 0; return isNaN(v) || v < 0 ? 0 : v; };
  var pc = function (x) { return Math.round(x * 10) / 10; };
  var run = function () {
    var bi = num("bgsc-bi"), be = num("bgsc-be"), si = num("bgsc-si"), se = num("bgsc-se"), c = num("bgsc-c");
    var n = bi + be + si + se + c;
    var h = document.getElementById("bgsc-h"), x = document.getElementById("bgsc-x");
    if (n < 5) { h.textContent = "Count a few more balls"; out.textContent = "You have " + n + " wall balls so far. Count at least 10, ideally 30 or more, for a fair picture."; x.textContent = "Pros lose about " + B.err.win + " to " + B.err.lose + "% of all their shots as errors, and winning pairs play about " + B.boast.win + "% of their wall balls as a contrapared."; return; }
    var bn = bi + be, sn = si + se;
    var bErr = bn ? be / bn * 100 : 0, sErr = sn ? se / sn * 100 : 0, cSh = c / n * 100;
    var allErr = (be + se) / (n - c) * 100;
    var msg, tip;
    if (allErr <= 10) { h.textContent = "Pro-like safety off the glass"; msg = "You lost " + pc(allErr) + "% of your wall balls as errors. Pros lose about " + B.err.win + " to " + B.err.lose + "% of all their shots. Now work on where the ball goes: deep lobs and low balls at the net player's feet."; }
    else if (allErr <= 20) { h.textContent = "Solid club level"; msg = "You lost " + pc(allErr) + "% of your wall balls as errors (pros: about " + B.err.win + "-" + B.err.lose + "% of all shots). Cut the power: a smooth lob back is worth more than a hard drive into the net."; }
    else if (allErr <= 35) { h.textContent = "Getting there"; msg = pc(allErr) + "% of your wall balls were errors. Most come from standing too close to the glass. Leave 1 to 1.5 m, turn side-on early and let the ball come back to you."; }
    else { h.textContent = "Back to the basics"; msg = pc(allErr) + "% of your wall balls were errors. Start with the throw-and-catch and extra-bounce drills below before you play glass balls in games."; }
    if (sn >= 3 && bn >= 3 && sErr > bErr + 10) tip = "Side glass and two-wall balls are your weak spot (" + pc(sErr) + "% errors vs " + pc(bErr) + "% off the back glass only). Use the two-wall path viewer above.";
    else if (cSh > B.boast.lose) tip = pc(cSh) + "% of your wall balls needed a contrapared, more than losing pro pairs (" + B.boast.lose + "%; winners " + B.boast.win + "%). You are reaching the ball late: move back earlier.";
    else tip = "Contrapareds: " + pc(cSh) + "% of your wall balls (pro winning pairs " + B.boast.win + "%, losing pairs " + B.boast.lose + "%).";
    out.textContent = msg;
    x.textContent = tip + " Levels are our own guide.";
  };
  ["bgsc-bi", "bgsc-be", "bgsc-si", "bgsc-se", "bgsc-c"].forEach(function (id) { var el = document.getElementById(id); if (el) el.addEventListener("input", run); });
  run();
})();
/* Chiquita scorecard: your chiquitas vs match data (#cqsc on /padel-chiquita) */
(function () {
  var box = document.getElementById("cqsc"), out = document.getElementById("cqsc-p");
  if (!box || !out) return;
  var C = {}; try { C = JSON.parse(box.getAttribute("data-c") || "{}"); } catch (err) { C = {}; }
  if (!C.won) return;
  var num = function (id) { var el = document.getElementById(id); var v = el ? parseInt(el.value, 10) : 0; return isNaN(v) || v < 0 ? 0 : v; };
  var pc = function (x) { return Math.round(x); };
  var run = function () {
    var er = num("cqsc-e"), l = num("cqsc-l"), w = num("cqsc-w"), s = num("cqsc-s");
    var n = er + l + w + s;
    var h = document.getElementById("cqsc-h"), x = document.getElementById("cqsc-x");
    if (n < 5) { h.textContent = "Count a few more"; out.textContent = "You have " + n + " chiquitas so far. Count at least 10 for a fair picture."; x.textContent = "In the study, about 1 net approach in 5 or 6 came behind a chiquita."; return; }
    var lost = er + l, lp = lost / n * 100, wp = w / n * 100;
    if (w > lost) { h.textContent = "Your chiquita is working"; out.textContent = "You won " + pc(wp) + "% of points on your next shot and lost " + pc(lp) + "% (errors plus volley winners against you). Regional players in the study won " + C.won + "% and lost " + C.lost + "%. Keep mixing it with the lob."; }
    else if (lost <= w + 1 && lp <= 35) { h.textContent = "About even"; out.textContent = "Won " + pc(wp) + "%, lost " + pc(lp) + "%: close to the study's regional finals (won " + C.won + "%, lost " + C.lost + "%). Play it only when the net pair is 2 to 3 m back or waiting for a lob."; }
    else { h.textContent = "It is costing you points"; out.textContent = "You lost " + pc(lp) + "% and won " + pc(wp) + "% (study, regional: lost " + C.lost + "%, won " + C.won + "%). Lob more for now and practise the middle target until it stays low."; }
    var tip = er > l ? "Most losses are your own errors: slow the swing and aim a little higher over the net." : (l > 0 ? "Most losses come from their volleys: the ball floats too high or they are too close to the net." : "No points lost to volleys: good height.");
    x.textContent = tip + " After a lob the point ended at once only about " + C.lob + "% of the time. Levels are our own guide.";
  };
  ["cqsc-e", "cqsc-l", "cqsc-w", "cqsc-s"].forEach(function (id) { var el = document.getElementById(id); if (el) el.addEventListener("input", run); });
  run();
})();
/* Defence scorecard: your defensive points vs match data (#dfsc on /padel-defence) */
(function () {
  var box = document.getElementById("dfsc"), out = document.getElementById("dfsc-p");
  if (!box || !out) return;
  var C = {}; try { C = JSON.parse(box.getAttribute("data-c") || "{}"); } catch (err) { C = {}; }
  if (!C.long) return;
  var num = function (id) { var el = document.getElementById(id); var v = el ? parseInt(el.value, 10) : 0; return isNaN(v) || v < 0 ? 0 : v; };
  var run = function () {
    var er = num("dfsc-e"), l = num("dfsc-l"), n = num("dfsc-n"), w = num("dfsc-w");
    var t = er + l + n + w;
    var h = document.getElementById("dfsc-h"), x = document.getElementById("dfsc-x");
    if (t < 5) { h.textContent = "Count a few more"; out.textContent = "You have " + t + " defensive points so far. Count at least 10 for a fair picture."; x.textContent = "In a men's pro final the pair starting at the back won " + C.short + "% of short rallies and " + C.long + "% of long ones."; return; }
    var turned = Math.round((n + w) / t * 100), early = er + l > 0 ? Math.round(er / (er + l) * 100) : 0;
    if (turned >= 50) { h.textContent = "Strong defence"; out.textContent = "You turned " + turned + "% of your defensive points around (won the net back or won the point). That is as good as the pros manage in long rallies (" + C.long + "%)."; }
    else if (turned >= 30) { h.textContent = "Solid, keep it going longer"; out.textContent = "You turned " + turned + "% of defensive points around. Pros starting at the back won " + C.med + "% of medium rallies and " + C.long + "% of long ones: one more deep lob often tips it."; }
    else { h.textContent = "Your defence is leaking points"; out.textContent = "You turned only " + turned + "% of defensive points around. Aim to keep the ball in play longer: the pros won just " + C.short + "% of short rallies from the back."; }
    var tip = er + l === 0 ? "No points lost in defence: great." : (early >= 50 ? early + "% of your lost points came early. Stop going for winners from the back and lob deep instead (in the study, losing pairs made " + C.ue_l + " quick unforced errors to winners' " + C.ue_w + ")." : "Most lost points came late, off their smash or volley: check your lobs land past the service line and that you move up together.");
    x.textContent = tip + " Levels are our own guide.";
  };
  ["dfsc-e", "dfsc-l", "dfsc-n", "dfsc-w"].forEach(function (id) { var el = document.getElementById(id); if (el) el.addEventListener("input", run); });
  run();
})();

/* ---------- padel grip: grip strength check (2 Jan 2027) ---------- */
(function () {
  var out = document.getElementById("gst-out"), d = document.getElementById("gst-d"), n = document.getElementById("gst-n"), seg = document.getElementById("gst-sex");
  if (!out || !d || !n || !seg) return;
  var btns = Array.prototype.slice.call(seg.querySelectorAll("button"));
  var st = { s: "m", d: 40, n: 36 };
  try { var sv = JSON.parse(localStorage.getItem("pp-gs") || "null"); if (sv && (sv.s === "m" || sv.s === "f")) st = sv; } catch (e) {}
  d.value = st.d; n.value = st.n;
  var REF = { m: { pro: [47, 52], peak: 51, low: 27, who: "men" }, f: { pro: [32, 35], peak: 31, low: 16, who: "women" } };
  var run = function () {
    btns.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.v === st.s ? "true" : "false"); });
    var dv = parseFloat(d.value), nv = parseFloat(n.value), r = REF[st.s];
    var h = document.getElementById("gst-h"), p = document.getElementById("gst-p"), a = document.getElementById("gst-a"), x = document.getElementById("gst-x");
    if (!(dv > 0) || !(nv > 0)) { h.textContent = "Enter both hands"; p.textContent = "Type the best squeeze for each hand in kg."; a.textContent = ""; x.textContent = ""; return; }
    st.d = dv; st.n = nv;
    try { localStorage.setItem("pp-gs", JSON.stringify(st)); } catch (e) {}
    var pct = Math.round(dv / r.peak * 100);
    if (dv < r.low) { h.textContent = "Below the weak-grip line"; p.textContent = dv + " kg is under about " + r.low + " kg, the level research uses to flag a weak grip in " + r.who + ". If your grip has got weaker or you also feel weak, talk to a doctor or physio. You can still play padel: a light racket and a relaxed grip help."; }
    else if (dv < r.pro[0]) { h.textContent = "Below pro level, and that is fine"; p.textContent = dv + " kg is " + pct + "% of the average peak for British " + r.who + " (" + r.peak + " kg) and below the pro padel range (about " + r.pro[0] + " to " + r.pro[1] + " kg). Technique and a relaxed grip matter far more than strength for club players."; }
    else if (dv <= r.pro[1]) { h.textContent = "In the pro padel range"; p.textContent = dv + " kg sits in the range measured in top pro " + r.who + " (about " + r.pro[0] + " to " + r.pro[1] + " kg). Strength is not holding you back, so spend your time on technique and staying loose."; }
    else { h.textContent = "Above the pro padel average"; p.textContent = dv + " kg is above the average measured in top pro " + r.who + " (about " + r.pro[0] + " to " + r.pro[1] + " kg). Strong hands are useful, but watch that you do not squeeze hard on every shot."; }
    var diff = Math.round((dv - nv) / dv * 100);
    if (diff < 0) a.textContent = "Your other hand is " + Math.abs(diff) + "% stronger than your playing hand. That is unusual for padel players. If your playing hand or arm hurts, get it checked before you train harder.";
    else if (diff <= 20) a.textContent = "Your other hand is " + diff + "% weaker. That is in line with the pros, whose other hand was about 10 to 20% weaker.";
    else a.textContent = "Your other hand is " + diff + "% weaker, a bigger gap than the pros (about 10 to 20%). Not a problem on its own, but some easy work with the other hand keeps you balanced.";
    x.textContent = "Pro ranges: Pradas et al. 2025 and Bustamante-Sánchez et al. 2024. UK peak and weak-grip line: Dodds et al. 2014. Our own bands, not a medical test.";
  };
  btns.forEach(function (b) { b.addEventListener("click", function () { st.s = b.dataset.v; run(); }); });
  d.addEventListener("input", run); n.addEventListener("input", run);
  run();
})();
