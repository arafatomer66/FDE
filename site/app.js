(() => {
  const root = window.FDE_ROOT || "";
  const T = window.FDE_I18N || {};
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  // theme
  $("#themeBtn")?.addEventListener("click", () => {
    const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
    document.documentElement.dataset.theme = next;
    try { localStorage.setItem("fde-theme", next); } catch (e) {}
  });

  // mobile nav
  $("#menuBtn")?.addEventListener("click", () => document.body.classList.toggle("nav-open"));
  $$(".sidebar a").forEach(a => a.addEventListener("click", () => document.body.classList.remove("nav-open")));
  { const sb = $("#sidebar"), act = $(".sidebar .active");
    if (sb && act) sb.scrollTop = act.offsetTop - sb.clientHeight / 2; }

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

  // wrap "Real world" and "You're done" sections into cards
  const article = $("#article");
  if (article) {
    $$("h2", article).forEach(h2 => {
      const id = h2.id || "";
      let kind = null, badge = "";
      if (id === "real-world") { kind = "real"; badge = T.real || "Real cases"; }
      else if (id.startsWith("youre-done")) { kind = "done"; badge = T.done || "Checklist"; }
      if (!kind) return;
      const box = document.createElement("section");
      box.className = "card-section " + kind;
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
      b.textContent = badge;
      h2.append(b);
    });
  }

  // persistent checkboxes
  $$('input[type="checkbox"][data-key]').forEach(cb => {
    const k = "fde-cb:" + cb.dataset.key;
    try { if (localStorage.getItem(k) === "1") cb.checked = true; } catch (e) {}
    cb.addEventListener("change", () => { try { localStorage.setItem(k, cb.checked ? "1" : "0"); } catch (e) {} });
  });

  // copy buttons on code
  $$(".prose pre").forEach(pre => {
    const host = pre.closest(".codehilite") || pre;
    const btn = document.createElement("button");
    btn.className = "copy-btn";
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
    const io2 = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io2.unobserve(e.target); } }), { threshold: .12 });
    rv.forEach(el => io2.observe(el));
  }

  // search
  const modal = $("#searchModal"), input = $("#searchInput"), list = $("#searchResults");
  let index = null, sel = 0, results = [];
  const load = async () => {
    if (index) return index;
    try { index = await (await fetch(root + (window.FDE_SEARCH || "assets/search.en.json"))).json(); } catch (e) { index = []; }
    return index;
  };
  const open = async () => { if (!modal) return; modal.hidden = false; input.value = ""; await load(); render(""); input.focus(); };
  const close = () => { if (modal) modal.hidden = true; };
  const esc = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const render = q => {
    const terms = q.toLowerCase().split(/\s+/).filter(Boolean);
    results = (index || []).map(p => {
      const hay = (p.t + " " + p.s + " " + p.h.join(" ")).toLowerCase();
      let score = terms.every(t => hay.includes(t)) ? 1 : 0;
      if (score && terms.some(t => p.t.toLowerCase().includes(t))) score += 2;
      const hit = terms.length ? p.h.find(h => terms.some(t => h.toLowerCase().includes(t))) : "";
      return { ...p, score: terms.length ? score : 1, hit };
    }).filter(r => r.score > 0).sort((a, b) => b.score - a.score).slice(0, 12);
    sel = 0;
    list.innerHTML = results.map((r, i) =>
      `<li class="${i === 0 ? "sel" : ""}"><a href="${root + r.u}"><strong>${esc(r.t)}</strong><small>${esc(r.s)}${r.hit ? " · " + esc(r.hit) : ""}</small></a></li>`
    ).join("") || '<li><a><small>' + (T.none || 'No matches') + '</small></a></li>';
  };
  $("#searchBtn")?.addEventListener("click", open);
  input?.addEventListener("input", () => render(input.value));
  modal?.addEventListener("click", e => { if (e.target === modal) close(); });
  document.addEventListener("keydown", e => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") { e.preventDefault(); modal?.hidden ? open() : close(); }
    if (e.key === "/" && modal?.hidden && !/input|textarea/i.test(document.activeElement.tagName)) { e.preventDefault(); open(); }
    if (!modal || modal.hidden) return;
    const items = $$("li", list);
    if (e.key === "Escape") close();
    if (e.key === "ArrowDown") { sel = Math.min(sel + 1, items.length - 1); }
    if (e.key === "ArrowUp") { sel = Math.max(sel - 1, 0); }
    if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); items.forEach((li, i) => li.classList.toggle("sel", i === sel)); items[sel]?.scrollIntoView({ block: "nearest" }); }
    if (e.key === "Enter") { const a = items[sel]?.querySelector("a[href]"); if (a) location.href = a.href; }
  });
})();
