// DevOps Lab Manual — small enhancements (the page works without JavaScript)
(function () {
  const root = document.documentElement;

  // Theme toggle, remembered across visits
  const saved = localStorage.getItem("theme");
  if (saved) root.setAttribute("data-theme", saved);
  const themeBtn = document.getElementById("themeBtn");
  if (themeBtn) {
    themeBtn.addEventListener("click", () => {
      const dark = root.getAttribute("data-theme") === "dark" ||
        (!root.getAttribute("data-theme") && matchMedia("(prefers-color-scheme: dark)").matches);
      const next = dark ? "light" : "dark";
      root.setAttribute("data-theme", next);
      localStorage.setItem("theme", next);
    });
  }

  // Mobile menu
  const menuBtn = document.getElementById("menuBtn");
  if (menuBtn) menuBtn.addEventListener("click", () => document.body.classList.toggle("nav-open"));
  document.querySelectorAll(".sidebar a").forEach(a =>
    a.addEventListener("click", () => document.body.classList.remove("nav-open")));

  // Copy buttons on every code block (not on output blocks)
  document.querySelectorAll(".code").forEach(box => {
    const pre = box.querySelector("pre");
    if (!pre || pre.classList.contains("out")) return;
    const btn = document.createElement("button");
    btn.className = "copy"; btn.type = "button"; btn.textContent = "Copy";
    btn.addEventListener("click", async () => {
      // Drop shell prompts ("$ ") so copied commands run as-is
      const text = pre.innerText.split("\n").map(l => l.replace(/^\$ /, "")).join("\n");
      try { await navigator.clipboard.writeText(text); btn.textContent = "Copied"; }
      catch { btn.textContent = "Select & copy"; }
      setTimeout(() => (btn.textContent = "Copy"), 1500);
    });
    box.appendChild(btn);
  });

  // Sidebar filter
  const filter = document.getElementById("navFilter");
  if (filter) filter.addEventListener("input", () => {
    const q = filter.value.trim().toLowerCase();
    document.querySelectorAll(".sidebar li").forEach(li => {
      li.style.display = li.textContent.toLowerCase().includes(q) ? "" : "none";
    });
  });

  // Highlight the section in view
  const links = new Map();
  document.querySelectorAll(".sidebar a[href^='#']").forEach(a => links.set(a.getAttribute("href").slice(1), a));
  const obs = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (e.isIntersecting && links.has(e.target.id)) {
        links.forEach(l => l.classList.remove("active"));
        links.get(e.target.id).classList.add("active");
      }
    });
  }, { rootMargin: "-40% 0px -55% 0px" });
  links.forEach((_, id) => { const el = document.getElementById(id); if (el) obs.observe(el); });

  // Back-to-top button
  const toTop = document.getElementById("toTop");
  if (toTop) {
    addEventListener("scroll", () => (toTop.style.display = scrollY > 800 ? "block" : "none"), { passive: true });
    toTop.addEventListener("click", () => scrollTo({ top: 0 }));
  }

  // Open all viva answers when printing
  addEventListener("beforeprint", () => document.querySelectorAll("details").forEach(d => (d.open = true)));
})();
