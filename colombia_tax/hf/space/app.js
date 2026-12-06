/* Interactive figures for the write-up. Data: window.CT, built by build_data.py from colombia_tax/resultados
   and checked against competition/submission.yaml. Model output is inserted as text, never as HTML. */
(function () {
  const D = window.CT;
  if (!D) return;
  const $ = (id) => document.getElementById(id);
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const h = (tag, cls, text) => {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined) e.textContent = text;
    return e;
  };
  const NS = "http://www.w3.org/2000/svg";
  const s = (tag, a, text) => {
    const e = document.createElementNS(NS, tag);
    Object.entries(a || {}).forEach(([k, v]) => e.setAttribute(k, v));
    if (text !== undefined) e.textContent = text;
    return e;
  };
  // percent with one decimal, halves rounded up (as build_data.py does)
  const pc = (v) => (Math.round(Number((v * 100).toFixed(6)) * 10) / 10).toFixed(1) + "%";
  const OK = "✅", NO = "❌";
  const topicName = Object.fromEntries(D.topics);
  const typeName = Object.fromEntries(D.types);
  const runCls = (k) => (k === "base" ? "c-orig" : k === "experts" ? "c-edit" : "c-placebo");

  function tabs(root, label, options, onPick, cls) {
    const g = h("div", "seg" + (cls ? " " + cls : ""));
    g.setAttribute("role", "group");
    g.setAttribute("aria-label", label);
    const set = (value) => {
      g.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.v === value)));
      onPick(value);
    };
    options.forEach(([value, text]) => {
      const b = h("button", "", text);
      b.type = "button";
      b.dataset.v = value;
      b.addEventListener("click", () => set(value));
      g.append(b);
    });
    root.append(g);
    return { el: g, set, mark: (value) => g.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.v === value))) };
  }

  function table(root, title, head, rows) {
    const d = h("details", "data");
    d.append(h("summary", "", title));
    const w = h("div", "table-wrap");
    const t = h("table");
    const tr = (cells, tag) => {
      const r = h("tr");
      cells.forEach((c) => r.append(h(tag, "", String(c))));
      return r;
    };
    const th = h("thead");
    th.append(tr(head, "th"));
    const tb = h("tbody");
    rows.forEach((r) => tb.append(tr(r, "td")));
    t.append(th, tb);
    w.append(t);
    d.append(w);
    root.append(d);
  }

  /* ---------- 1. Question explorer ---------- */
  (function () {
    const ui = $("explorer-ui");
    if (!ui) return;
    const Q = D.questions;
    const byId = Object.fromEntries(Q.map((q) => [q.id, q]));
    let topic = "all", type = "all", cur = D.featured.better[0] || Q[0].id, seed = 0;

    ui.append(h("p", "ex-lab", "Topic"));
    const tTopic = tabs(ui, "Filter by topic", [["all", "All"], ...D.topics], (v) => { topic = v; refill(); }, "small");
    ui.append(h("p", "ex-lab", "Type"));
    const tType = tabs(ui, "Filter by type", [["all", "All"], ...D.types], (v) => { type = v; refill(); }, "small");

    // featured questions, grouped by how the number of correct seeds changed
    const seen = new Set();
    const groups = [
      ["Right more often after fine-tuning", (q) => q.delta > 0],
      ["Right less often", (q) => q.delta < 0],
      ["Unchanged", (q) => q.delta === 0],
    ];
    const ids = [...D.featured.better, ...D.featured.worse, ...D.featured.asked].filter((i) => !seen.has(i) && seen.add(i));
    groups.forEach(([title, test]) => {
      const mine = ids.filter((i) => test(byId[i]));
      if (!mine.length) return;
      ui.append(h("p", "ex-lab", title));
      const f = h("div", "feat");
      f.setAttribute("role", "group");
      f.setAttribute("aria-label", title);
      mine.forEach((i) => {
        const q = byId[i];
        const b = h("button", "", i);
        b.type = "button";
        const d = h("span", "d", q.delta > 0 ? `+${q.delta}` : q.delta < 0 ? `−${-q.delta}` : "±0");
        b.append(d);
        b.setAttribute("aria-label", `${i}: correct seeds changed by ${d.textContent}`);
        b.addEventListener("click", () => { topic = "all"; type = "all"; tTopic.mark("all"); tType.mark("all"); cur = i; refill(); });
        f.append(b);
      });
      ui.append(f);
    });
    ui.append(h("p", "note", `The number is how many of the ${D.seeds.length} seeds the fine-tuned model got right, minus the base.`));

    const pick = h("div", "ex-pick");
    const prev = h("button", "", "‹"), next = h("button", "", "›");
    prev.type = next.type = "button";
    prev.setAttribute("aria-label", "Previous question");
    next.setAttribute("aria-label", "Next question");
    const sel = h("select");
    sel.setAttribute("aria-label", "Question");
    pick.append(prev, sel, next);
    ui.append(pick);

    const qbox = h("div", "ex-q");
    ui.append(qbox);
    ui.append(h("p", "ex-lab", "Seed"));
    const tSeed = tabs(ui, "Eval seed", D.seeds.map((x) => [String(x), `Seed ${x}`]), (v) => { seed = +v; show(); }, "small");

    const cols = h("div", "ex-cols");
    const col = {};
    [["base", "Base"], ["experts", "Fine-tuned"]].forEach(([k, name]) => {
      const c = h("div", "ex-col");
      c.dataset.m = k;
      const head = h("div", "ex-head");
      const tally = h("span", "ex-tally");
      head.append(h("span", "ex-name", name), tally);
      const verdict = h("p", "ex-verdict");
      verdict.setAttribute("aria-live", "polite");
      const screen = h("div", "screen");
      screen.tabIndex = 0;
      screen.setAttribute("aria-label", `${name} model's answer`);
      c.append(head, verdict, screen);
      cols.append(c);
      col[k] = { tally, verdict, screen };
    });
    ui.append(cols);

    const ctr = h("div", "controls ex-controls");
    const play = h("button", "", "Pause"), restart = h("button", "", "Restart");
    play.type = restart.type = "button";
    const clock = h("span", "clock");
    ctr.append(play, restart, clock);
    ui.append(ctr);
    if (reduce) play.hidden = true;

    const list = () => Q.filter((q) => (topic === "all" || q.topic === topic) && (type === "all" || q.type === type));
    function refill() {
      const L = list();
      sel.textContent = "";
      L.forEach((q) => {
        const o = h("option", "", `${q.id}: ${q.q}`);
        o.value = q.id;
        sel.append(o);
      });
      if (!L.some((q) => q.id === cur)) cur = L.length ? L[0].id : null;
      if (cur) sel.value = cur;
      show();
    }
    const step = (k) => {
      const L = list();
      const i = L.findIndex((q) => q.id === cur);
      if (!L.length) return;
      cur = L[(i + k + L.length) % L.length].id;
      sel.value = cur;
      show();
    };
    prev.addEventListener("click", () => step(-1));
    next.addEventListener("click", () => step(1));
    sel.addEventListener("change", () => { cur = sel.value; show(); });

    // answer text with the graded line marked
    function render(el, text, n) {
      el.textContent = "";
      const at = text.lastIndexOf("Respuesta final");
      let a = -1, b = -1;
      if (at >= 0) {
        a = text.lastIndexOf("\n", at) + 1;
        b = text.indexOf("\n", at);
        if (b < 0) b = text.length;
      }
      const upto = Math.min(n, text.length);
      if (a < 0 || upto <= a) el.append(document.createTextNode(text.slice(0, upto)));
      else {
        el.append(document.createTextNode(text.slice(0, a)));
        el.append(h("span", "fin", text.slice(a, Math.min(upto, b))));
        if (upto > b) el.append(document.createTextNode(text.slice(b, upto)));
      }
      if (upto < text.length) el.append(h("span", "caret"));
    }

    let raf = 0, t0 = 0, done = 0, running = !reduce;
    const CPS = 170; // characters per second, the same for both models
    function frame(now) {
      if (!t0) t0 = now - done * 1000;
      const q = byId[cur];
      const n = Math.floor(((now - t0) / 1000) * CPS);
      let left = false;
      ["base", "experts"].forEach((k) => {
        const txt = q[k][seed].txt;
        render(col[k].screen, txt, n);
        col[k].screen.scrollTop = col[k].screen.scrollHeight;
        if (n < txt.length) left = true;
      });
      done = (now - t0) / 1000;
      clock.textContent = `${done.toFixed(1)} s`;
      if (left && running) raf = requestAnimationFrame(frame);
      else if (!left) { play.textContent = "Pause"; play.disabled = true; clock.textContent = "Done"; }
    }
    function start() {
      cancelAnimationFrame(raf);
      t0 = 0; done = 0;
      play.disabled = false;
      if (reduce) {
        ["base", "experts"].forEach((k) => render(col[k].screen, byId[cur][k][seed].txt, Infinity));
        clock.textContent = "";
        return;
      }
      running = true;
      play.textContent = "Pause";
      raf = requestAnimationFrame(frame);
    }
    play.addEventListener("click", () => {
      running = !running;
      play.textContent = running ? "Pause" : "Play";
      if (running) { t0 = 0; raf = requestAnimationFrame(frame); } else cancelAnimationFrame(raf);
    });
    restart.addEventListener("click", start);

    function show() {
      if (!cur) {
        qbox.textContent = "No question matches both filters.";
        return;
      }
      const q = byId[cur];
      qbox.textContent = "";
      qbox.append(h("p", "ex-meta", `${q.id}. ${topicName[q.topic]}, ${typeName[q.type].toLowerCase()}.`));
      qbox.append(h("p", "ex-text", q.q));
      if (q.opts) {
        const ul = h("ul", "ex-opts");
        Object.entries(q.opts).forEach(([k, v]) => {
          const li = h("li");
          li.append(h("b", "", k), document.createTextNode(v));
          ul.append(li);
        });
        qbox.append(ul);
      }
      const ans = h("p", "ex-ans");
      ans.append(document.createTextNode("Correct answer: "), h("strong", "", q.ans));
      if (q.art) {
        ans.append(document.createTextNode(". Source: "));
        const a = h("a", "", `art. ${q.art}, ${q.src || "Estatuto Tributario"}`);
        if (q.url && /^https?:\/\//.test(q.url)) { a.href = q.url; a.rel = "noopener"; } else a.removeAttribute("href");
        ans.append(a, document.createTextNode("."));
      }
      qbox.append(ans);
      ["base", "experts"].forEach((k) => {
        const r = q[k];
        const c = col[k];
        c.tally.textContent = "";
        r.forEach((x, i) => c.tally.append(h("span", i === seed ? "on" : "", x.ok ? OK : NO)));
        c.tally.setAttribute("aria-label", `Correct on ${r.filter((x) => x.ok).length} of ${r.length} seeds`);
        c.tally.title = c.tally.getAttribute("aria-label");
        c.verdict.textContent = `Seed ${seed}: ${r[seed].ok ? OK + " correct" : NO + " wrong"}`
          + (r[seed].contra ? ". ⚠ Two different final answers, so it counts as wrong." : "");
      });
      start();
    }

    // a link can open one question and seed: #q=EVAL-171&s=2
    const link = new URLSearchParams(location.hash.slice(1));
    if (byId[link.get("q")]) cur = link.get("q");
    if (D.seeds.includes(Number(link.get("s")))) seed = Number(link.get("s"));
    tTopic.mark("all");
    tType.mark("all");
    tSeed.mark(String(seed));
    refill();
    if (link.get("q")) $("explorer").scrollIntoView();
  })();

  /* ---------- 2. Accuracy of the four runs ---------- */
  (function () {
    const root = $("runs");
    if (!root) return;
    const box = h("div", "plot"), hint = "Tap or hover over a mark to see its numbers.", read = h("p", "read", hint);
    root.append(box, read);
    const all = D.runs.flatMap((r) => r.seeds);
    const lo = Math.floor(Math.min(...all) * 20) / 20, hi = Math.ceil(Math.max(...all) * 20) / 20;
    const base = D.runs.find((r) => r.key === "base").mean;
    let selected = null, focused = false;
    function draw() {
      const W = Math.max(280, box.clientWidth), rowH = 66, T = 10, B = 34, L = 8, R = 14;
      const H = T + rowH * D.runs.length + B;
      const X = (v) => L + ((v - lo) / (hi - lo)) * (W - L - R);
      const g = s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": "Accuracy of each model: mean and the three seeds" });
      for (let v = lo; v <= hi + 1e-9; v += 0.05) {
        g.append(s("line", { x1: X(v), x2: X(v), y1: T, y2: H - B, class: "grid" }));
        const anchor = v - lo < 1e-9 ? "start" : hi - v < 1e-9 ? "end" : "middle";
        g.append(s("text", { x: X(v), y: H - B + 15, "text-anchor": anchor, class: "tick" }, pc(v).replace(".0%", "%")));
      }
      g.append(s("text", { x: (L + W - R) / 2, y: H - 4, "text-anchor": "middle", class: "tick" }, `Accuracy on the ${D.questions.length} questions`));
      g.append(s("line", { x1: X(base), x2: X(base), y1: T, y2: H - B, class: "ref" }));
      const hits = [];
      D.runs.forEach((r, i) => {
        const y = T + rowH * i + 46, k = runCls(r.key);
        g.append(s("text", { x: L, y: y - 26, class: "lane-lab" }, r.label));
        const mn = Math.min(...r.seeds), mx = Math.max(...r.seeds);
        g.append(s("line", { x1: X(mn), x2: X(mx), y1: y, y2: y, class: `span ${k}` }));
        const count = {};
        r.seeds.forEach((v, si) => {
          const n = (count[v] = (count[v] || 0) + 1) - 1;
          const dy = n === 0 ? 0 : n % 2 ? -10 : 10;
          const id = `${r.key}-s${si}`;
          g.append(s("circle", { cx: X(v), cy: y + dy, r: 4.5, class: `seed ${k}${selected === id ? " on" : ""}` }));
          hits.push({ id, x: X(v), y: y + dy, r: 11, text: `${r.label}, seed ${si}: ${pc(v)} (${v}).` });
        });
        const id = `${r.key}-mean`;
        g.append(s("circle", { cx: X(r.mean), cy: y, r: 7.5, class: `mean ${k}${selected === id ? " on" : ""}` }));
        hits.push({ id, x: X(r.mean), y, r: 14, text: `${r.label}, mean of ${r.seeds.length} seeds: ${pc(r.mean)} (${r.mean}). Seeds: ${r.seeds.join(", ")}.` });
      });
      // means last so they win where marks overlap
      hits.sort((a, b) => (a.id.endsWith("mean") ? 1 : 0) - (b.id.endsWith("mean") ? 1 : 0)).forEach((p) => {
        const c = s("circle", { cx: p.x, cy: p.y, r: p.r, class: "hit", tabindex: 0, role: "button", "aria-label": p.text, "data-id": p.id });
        const pick = () => { if (selected !== p.id) { selected = p.id; read.textContent = p.text; draw(); } };
        c.addEventListener("click", pick);
        c.addEventListener("mouseenter", pick);
        c.addEventListener("focus", () => { focused = true; pick(); });
        c.addEventListener("blur", () => { focused = false; });
        c.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); pick(); } });
        g.append(c);
      });
      box.replaceChildren(g);
      if (selected && focused) {
        const el = box.querySelector(`.hit[data-id="${selected}"]`);
        if (el) el.focus({ preventScroll: true });
      }
    }
    new ResizeObserver(() => { if (box.clientWidth) draw(); }).observe(box);
    draw();
    const lg = h("div", "legend");
    lg.innerHTML = '<span class="lg"><svg width="18" height="18" viewBox="-9 -9 18 18" aria-hidden="true"><circle r="6" class="mean c-placebo" style="fill:var(--ink-2)"></circle></svg>mean of ' + D.seeds.length + ' seeds</span>'
      + '<span class="lg"><svg width="18" height="18" viewBox="-9 -9 18 18" aria-hidden="true"><circle r="4" style="fill:none;stroke:var(--ink-2);stroke-width:2"></circle></svg>one seed</span>'
      + '<span class="lg"><svg width="18" height="18" viewBox="-9 -9 18 18" aria-hidden="true"><line x1="0" x2="0" y1="-8" y2="8" style="stroke:var(--ink);stroke-dasharray:3 3"></line></svg>base mean</span>';
    root.append(lg);
    table(root, "Data table", ["Model", "Seed 0", "Seed 1", "Seed 2", "Mean"], D.runs.map((r) => [r.label, ...r.seeds, r.mean]));
  })();

  /* ---------- 3. Topic and type ---------- */
  (function () {
    const root = $("slices");
    if (!root) return;
    const box = h("div");
    function bar(label, m, cls) {
      const row = h("div", "bar-row");
      const top = h("div", "bar-top");
      top.append(h("span", "bar-name sub", label), h("span", "bar-val", pc(m.mean)));
      const tr = h("div", "bar-track thin");
      const fill = h("div", `bar-fill ${cls}`);
      fill.style.width = `${m.mean * 100}%`;
      const ci = h("div", "bar-ci");
      const lo = Math.min(...m.seeds), hi = Math.max(...m.seeds);
      ci.style.left = `${lo * 100}%`;
      ci.style.width = `${Math.max(0.4, (hi - lo) * 100)}%`;
      tr.append(fill, ci);
      tr.title = `Seeds: ${m.seeds.join(", ")}`;
      row.append(top, tr);
      return row;
    }
    function draw(kind) {
      box.textContent = "";
      D.slices[kind].forEach((r) => {
        const p = h("div", "pair");
        p.append(h("div", "pair-name", `${r.label} (${r.n} questions)`), bar("Base", r.base, "c-orig"), bar("Fine-tuned", r.experts, "c-edit"));
        box.append(p);
      });
      const ax = h("div", "bar-axis");
      [0, 25, 50, 75, 100].forEach((v) => {
        const t = h("span", "", `${v}%`);
        t.style.left = `${v}%`;
        ax.append(t);
      });
      box.append(ax);
    }
    const t = tabs(root, "Group by", [["topic", "By topic"], ["type", "By question type"]], draw);
    root.append(box);
    const lg = h("div", "legend");
    lg.innerHTML = '<span class="lg"><i class="sw sw-orig"></i>Base</span><span class="lg"><i class="sw sw-edit"></i>Fine-tuned</span>';
    root.append(lg);
    t.set("topic");
    const rows = ["topic", "type"].flatMap((k) => D.slices[k].map((r) => [r.label, r.n, r.base.seeds.join(" / "), r.base.mean, r.experts.seeds.join(" / "), r.experts.mean]));
    table(root, "Data table", ["Slice", "Questions", "Base seeds", "Base mean", "Fine-tuned seeds", "Fine-tuned mean"], rows);
  })();

  /* ---------- 4. UVT values cited ---------- */
  (function () {
    const root = $("uvt");
    if (!root) return;
    const out = h("p", "uvt-real"), box = h("div");
    function draw(i) {
      const y = D.uvt.years[+i];
      out.textContent = "";
      out.append(document.createTextNode(`Value the DIAN fixed for ${y.year}: `), h("strong", "", `$${y.real}`));
      box.textContent = "";
      D.uvt.models.forEach((m) => {
        const row = h("div", `uvt-row ${runCls(m.key)}`);
        row.append(h("div", "who", m.label));
        const cells = h("div", "uvt-cells");
        m.cells[+i].forEach((c, si) => {
          const e = h("span", "uvt-cell" + (c.val ? "" : " none"), `${c.val ? "$" + c.val : "no figure"} ${c.ok ? OK : NO}`);
          e.setAttribute("aria-label", `Seed ${si}: ${c.val ? "$" + c.val : "no figure"}, ${c.ok ? "correct" : "wrong"}`);
          e.title = `Seed ${si}`;
          cells.append(e);
        });
        row.append(cells);
        box.append(row);
      });
    }
    const t = tabs(root, "Year", D.uvt.years.map((y, i) => [String(i), String(y.year)]), draw);
    root.append(out, box, h("p", "note", "One mark per eval seed, seeds 0, 1 and 2 from the left. The value is read from the answer's final line."));
    t.set("0");
    const rows = [];
    D.uvt.years.forEach((y, i) => D.uvt.models.forEach((m) => rows.push([y.year, `$${y.real}`, m.label, ...m.cells[i].map((c) => `${c.val ? "$" + c.val : "none"} ${c.ok ? OK : NO}`)])));
    table(root, "Data table", ["Year", "DIAN", "Model", "Seed 0", "Seed 1", "Seed 2"], rows);
  })();

  /* ---------- Citation ---------- */
  const copy = $("copy");
  if (copy) copy.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText($("bibtex").textContent);
      copy.textContent = "Copied";
    } catch (e) {
      copy.textContent = "Select the text to copy";
    }
    setTimeout(() => { copy.textContent = "Copy citation"; }, 1800);
  });
})();
