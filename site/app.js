(() => {
  const root = window.FDE_ROOT || "";
  const T = window.FDE_I18N || {};
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const store = {
    get: k => { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} },
  };

  // theme
  $("#themeBtn")?.addEventListener("click", () => {
    const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
    document.documentElement.dataset.theme = next;
    store.set("fde-theme", next);
  });

  // mobile nav
  const menuBtn = $("#menuBtn"), sidebar = $("#sidebar");
  const setNav = open => {
    document.body.classList.toggle("nav-open", open);
    menuBtn?.setAttribute("aria-expanded", String(open));
  };
  menuBtn?.addEventListener("click", () => setNav(!document.body.classList.contains("nav-open")));
  $("#backdrop")?.addEventListener("click", () => setNav(false));
  $$(".sidebar a").forEach(a => a.addEventListener("click", () => setNav(false)));
  { const act = $(".sidebar .active");
    if (sidebar && act) sidebar.scrollTop = act.offsetTop - sidebar.clientHeight / 2; }

  // reading progress
  const bar = $("#progress");
  if (bar) {
    const onScroll = () => {
      const h = document.documentElement;
      const max = h.scrollHeight - h.clientHeight;
      bar.style.width = (max > 0 ? (h.scrollTop / max) * 100 : 0) + "%";
    };
    document.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  // wrap the standard module sections into cards
  const KINDS = [
    [id => id === "practice", "practice", T.practice || "Hands on"],
    [id => id === "check-yourself", "quiz", T.quiz || "Self check"],
    [id => id === "real-world", "real", T.real || "Real cases"],
    [id => id.startsWith("youre-done"), "done", T.done || "Checklist"],
  ];
  const article = $("#article");
  if (article) {
    $$("h2", article).forEach(h2 => {
      const hit = KINDS.find(([test]) => test(h2.id || ""));
      if (!hit) return;
      const box = document.createElement("section");
      box.className = "card-section " + hit[1];
      h2.before(box);
      box.append(h2);
      let n = box.nextSibling;
      while (n && !(n.nodeType === 1 && (n.tagName === "H2" || n.classList?.contains("prev-next") || n.tagName === "FOOTER"))) {
        const next = n.nextSibling;
        box.append(n);
        n = next;
      }
      const b = document.createElement("span");
      b.className = "badge";
      b.textContent = hit[2];
      h2.append(b);
    });
  }

  // persistent checkboxes, with a count on the checklist card
  const boxes = $$('input[type="checkbox"][data-key]');
  const updateCount = () => {
    $$(".card-section.done").forEach(card => {
      const all = $$('input[type="checkbox"]', card);
      if (!all.length) return;
      const badge = $(".badge", card);
      if (badge) badge.textContent = `${T.done || "Checklist"} · ${all.filter(c => c.checked).length} ${T.of || "of"} ${all.length}`;
    });
  };
  boxes.forEach(cb => {
    const k = "fde-cb:" + cb.dataset.key;
    if (store.get(k) === "1") cb.checked = true;
    cb.addEventListener("change", () => { store.set(k, cb.checked ? "1" : "0"); updateCount(); });
  });
  updateCount();

  // copy buttons on code
  $$(".prose pre").forEach(pre => {
    const host = pre.closest(".codehilite") || pre;
    const btn = document.createElement("button");
    btn.className = "copy-btn";
    btn.type = "button";
    btn.textContent = T.copy || "Copy";
    btn.addEventListener("click", () => {
      navigator.clipboard?.writeText(pre.innerText).then(() => {
        btn.textContent = T.copied || "Copied";
        setTimeout(() => (btn.textContent = T.copy || "Copy"), 1400);
      });
    });
    host.append(btn);
  });

  // external links open in a new tab
  $$('.prose a[href^="http"]').forEach(a => { a.target = "_blank"; a.rel = "noopener"; });

  // TOC scroll spy
  const tocLinks = $$(".toc a");
  if (tocLinks.length) {
    const map = new Map(tocLinks.map(a => [decodeURIComponent(a.hash.slice(1)), a]));
    const io = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          tocLinks.forEach(a => a.classList.remove("on"));
          map.get(e.target.id)?.classList.add("on");
        }
      });
    }, { rootMargin: "-70px 0px -70% 0px" });
    $$(".prose h2[id], .prose h3[id]").forEach(h => io.observe(h));
  }

  // reveal on scroll (landing)
  const rv = $$(".reveal");
  if (rv.length) {
    const io2 = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io2.unobserve(e.target); } }), { threshold: .08 });
    rv.forEach(el => io2.observe(el));
  }

  // search: titles, headings and body text; Bangla pages also match their English title
  const modal = $("#searchModal"), input = $("#searchInput"), list = $("#searchResults"), status = $("#searchStatus");
  let index = null, sel = 0, lastFocus = null;
  const norm = s => (s || "").normalize("NFC").toLowerCase();
  const esc = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const load = async () => {
    if (index) return index;
    try {
      const raw = await (await fetch(root + (window.FDE_SEARCH || "assets/search.en.json"))).json();
      index = raw.map(p => ({ ...p, _t: norm(p.t + " " + (p.e || "")), _h: p.h.map(norm), _b: norm(p.b) }));
    } catch (e) { index = []; }
    return index;
  };
  const snippet = (p, terms) => {
    const at = Math.min(...terms.map(t => p._b.indexOf(t)).filter(i => i >= 0));
    if (!isFinite(at)) return "";
    const start = Math.max(0, at - 40);
    return (start ? "…" : "") + p.b.slice(start, start + 110).trim() + "…";
  };
  const render = q => {
    const terms = norm(q).split(/\s+/).filter(Boolean);
    const results = (index || []).map(p => {
      if (!terms.length) return { p, score: 1, sub: p.s };
      let score = 0;
      for (const t of terms) {
        const inT = p._t.includes(t), inH = p._h.some(h => h.includes(t)), inB = p._b.includes(t);
        if (!inT && !inH && !inB) return { p, score: 0 };
        score += inT ? 6 : inH ? 3 : 1;
      }
      const hi = p._h.findIndex(h => terms.some(t => h.includes(t)));
      return { p, score, sub: hi >= 0 ? p.s + " · " + p.h[hi] : snippet(p, terms) || p.s };
    }).filter(r => r.score > 0).sort((a, b) => b.score - a.score).slice(0, 12);
    sel = 0;
    list.innerHTML = results.map((r, i) =>
      `<li id="sr-${i}" role="option" aria-selected="${i === 0}" class="${i === 0 ? "sel" : ""}"><a tabindex="-1" href="${root + r.p.u}"><strong>${esc(r.p.t)}</strong><small>${esc(r.sub || "")}</small></a></li>`
    ).join("") || "<li role=\"presentation\"><span><small>" + esc(T.none || "No matches") + "</small></span></li>";
    mark(results.length ? 0 : -1);
    if (status) status.textContent = results.length ? results.length + " " + (T.count || "results") : (T.none || "No matches");
  };
  const mark = i => {
    $$("li", list).forEach((li, n) => { li.classList.toggle("sel", n === i); if (li.id) li.setAttribute("aria-selected", String(n === i)); });
    const has = i >= 0 && document.getElementById("sr-" + i);
    input.setAttribute("aria-expanded", String(!!list.querySelector('[role="option"]')));
    has ? input.setAttribute("aria-activedescendant", "sr-" + i) : input.removeAttribute("aria-activedescendant");
  };
  const open = async () => {
    if (!modal) return;
    lastFocus = document.activeElement && document.activeElement !== document.body ? document.activeElement : ($("#article") || $("#main"));
    modal.hidden = false;
    input.value = "";
    await load();
    render("");
    input.focus();
  };
  const close = () => { if (modal && !modal.hidden) { modal.hidden = true; lastFocus?.focus?.(); } };
  $("#searchBtn")?.addEventListener("click", open);
  input?.addEventListener("input", () => render(input.value));
  modal?.addEventListener("click", e => { if (e.target === modal) close(); });
  document.addEventListener("keydown", e => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") { e.preventDefault(); modal?.hidden ? open() : close(); return; }
    if (e.key === "Escape") { close(); setNav(false); return; }
    if (e.key === "/" && modal?.hidden && !/input|textarea|select/i.test(document.activeElement.tagName)) { e.preventDefault(); open(); return; }
    if (!modal || modal.hidden) return;
    const items = $$("li", list);
    if (e.key === "Tab") { e.preventDefault(); input.focus(); }  // combobox: focus stays on the input, arrows move the option
    if (e.key === "ArrowDown") sel = Math.min(sel + 1, Math.max(0, $$('[role="option"]', list).length - 1));
    if (e.key === "ArrowUp") sel = Math.max(sel - 1, 0);
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault();
      mark(sel);
      items[sel]?.scrollIntoView({ block: "nearest" });
    }
    if (e.key === "Enter") {
      const a = items[sel]?.querySelector("a[href]");
      if (a) { e.preventDefault(); (e.metaKey || e.ctrlKey) ? window.open(a.href, "_blank") : (location.href = a.href); }
    }
  });
})();
