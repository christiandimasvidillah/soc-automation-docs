(() => {
  "use strict";

  // 1. Scroll progress bar
  const progressEl = document.getElementById("scroll-progress");
  const updateProgress = () => {
 if (!progressEl) return;
 const doc = document.documentElement;
 const max = Math.max(1, doc.scrollHeight - doc.clientHeight);
 progressEl.style.width = `${Math.min(100, (window.scrollY / max) * 100)}%`;
  };
  window.addEventListener("scroll", updateProgress, { passive: true });
  updateProgress();

  // 2. Scroll reveal (Apple-like smooth entrance)
  const revealEls = document.querySelectorAll("[data-reveal]");
  if (revealEls.length && "IntersectionObserver" in window) {
 const io = new IntersectionObserver((entries) => {
   entries.forEach((entry) => {
     if (entry.isIntersecting) {
       entry.target.classList.add("revealed");
       io.unobserve(entry.target);
     }
   });
 }, { threshold: 0.12 });
 revealEls.forEach((el) => io.observe(el));
  } else {
 revealEls.forEach((el) => el.classList.add("revealed"));
  }

  // 3. Cursor spotlight on Bento Cards (Linear / Nothing cue)
  document.querySelectorAll(".bento-card").forEach((card) => {
 card.addEventListener("pointermove", (e) => {
   const r = card.getBoundingClientRect();
   card.style.setProperty("--mx", `${e.clientX - r.left}px`);
   card.style.setProperty("--my", `${e.clientY - r.top}px`);
 });
  });

  // 4. Interactive Operations Console Tabs (Stripe / Framework cue)
  const tabs = document.querySelectorAll(".showcase-tab");
  const panels = document.querySelectorAll(".terminal-panel");
  tabs.forEach((tab) => {
 tab.addEventListener("click", () => {
   const target = tab.dataset.panel;
   tabs.forEach((t) => t.classList.toggle("active", t === tab));
   panels.forEach((p) => p.classList.toggle("active", p.id === target));
 });
  });

  // 5. Procedural 3D Antigravity Cyber-Core (Interactive Canvas 3D)
  const canvas = document.getElementById("antigravity-canvas");
  if (canvas && canvas.getContext) {
 const ctx = canvas.getContext("2d");
 const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
 let width = 0, height = 0, dpr = Math.min(window.devicePixelRatio || 1, 2);
 let visible = true;
 let rotX = 0.35, rotY = 0.4, velX = 0.0022, velY = 0.0046;
 let targetMX = 0, targetMY = 0, curMX = 0, curMY = 0;
 let dragging = false, lastX = 0, lastY = 0;

 // Build Fibonacci 3D geodesic nodes + inner octahedron + orbital ring
 const nodes = [];
 const N = 42;
 const golden = Math.PI * (3 - Math.sqrt(5));
 for (let i = 0; i < N; i++) {
   const y = 1 - (i / (N - 1)) * 2;
   const radius = Math.sqrt(1 - y * y);
   const theta = golden * i;
   nodes.push({
     x: Math.cos(theta) * radius,
     y,
     z: Math.sin(theta) * radius,
     kind: i % 7 === 0 ? "accent" : (i % 11 === 0 ? "green" : "base"),
   });
 }
 const edges = [];
 for (let i = 0; i < nodes.length; i++) {
   for (let j = i + 1; j < nodes.length; j++) {
     const dx = nodes[i].x - nodes[j].x;
     const dy = nodes[i].y - nodes[j].y;
     const dz = nodes[i].z - nodes[j].z;
     const dist = Math.hypot(dx, dy, dz);
     if (dist < 0.72) edges.push([i, j, dist]);
   }
 }
 const coreVerts = [
   [0, 0.46, 0], [0, -0.46, 0],
   [0.46, 0, 0], [-0.46, 0, 0],
   [0, 0, 0.46], [0, 0, -0.46],
 ];
 const coreEdges = [
   [0,2],[0,3],[0,4],[0,5],
   [1,2],[1,3],[1,4],[1,5],
   [2,4],[4,3],[3,5],[5,2],
 ];
 const packets = Array.from({ length: 14 }, (_, idx) => ({
   edgeIdx: (idx * 7) % Math.max(1, edges.length),
   t: Math.random(),
   speed: 0.008 + Math.random() * 0.012,
 }));

 const resize = () => {
   const rect = canvas.getBoundingClientRect();
   width = Math.max(240, rect.width);
   height = Math.max(240, rect.height);
   canvas.width = Math.round(width * dpr);
   canvas.height = Math.round(height * dpr);
   ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
 };
 resize();
 window.addEventListener("resize", resize);

 canvas.addEventListener("pointermove", (e) => {
   const rect = canvas.getBoundingClientRect();
   targetMX = ((e.clientX - rect.left) / rect.width - 0.5) * 1.1;
   targetMY = ((e.clientY - rect.top) / rect.height - 0.5) * 1.1;
   if (dragging) {
     const dx = e.clientX - lastX;
     const dy = e.clientY - lastY;
     rotY += dx * 0.008;
     rotX += dy * 0.008;
     lastX = e.clientX;
     lastY = e.clientY;
   }
 });
 canvas.addEventListener("pointerdown", (e) => {
   dragging = true; lastX = e.clientX; lastY = e.clientY;
 });
 window.addEventListener("pointerup", () => { dragging = false; });

 if ("IntersectionObserver" in window) {
   new IntersectionObserver((entries) => {
     visible = entries[0]?.isIntersecting ?? true;
   }).observe(canvas);
 }

 const project = (x, y, z, rx, ry, scale) => {
   const cy = Math.cos(ry), sy = Math.sin(ry);
   const x1 = x * cy - z * sy;
   const z1 = x * sy + z * cy;
   const cx = Math.cos(rx), sx = Math.sin(rx);
   const y2 = y * cx - z1 * sx;
   const z2 = y * sx + z1 * cx;
   const fov = 3.2;
   const persp = fov / (fov + z2 + 1.45);
   return {
     sx: width * 0.5 + x1 * scale * persp,
     sy: height * 0.5 + y2 * scale * persp,
     z: z2,
     p: persp,
   };
 };

 let t = 0;
 const render = () => {
   if (visible) {
     t += 0.016;
     curMX += (targetMX - curMX) * 0.06;
     curMY += (targetMY - curMY) * 0.06;
     const scrollTilt = Math.min(1, window.scrollY / 900) * 0.55;
     if (!dragging && !reduced) {
       rotY += velY;
       rotX += velX * Math.cos(t * 0.35);
     }
     const rx = rotX + curMY * 0.55 + scrollTilt;
     const ry = rotY + curMX * 0.65;
     const radius = Math.min(width, height) * 0.43;

     ctx.clearRect(0, 0, width, height);

     // Ambient core glow
     const g = ctx.createRadialGradient(width * 0.5, height * 0.5, 6, width * 0.5, height * 0.5, radius * 1.15);
     g.addColorStop(0, "rgba(56, 189, 248, 0.22)");
     g.addColorStop(0.45, "rgba(99, 102, 241, 0.09)");
     g.addColorStop(1, "rgba(5, 7, 13, 0)");
     ctx.fillStyle = g;
     ctx.fillRect(0, 0, width, height);

     // Equatorial orbital ring
     ctx.beginPath();
     for (let s = 0; s <= 64; s++) {
       const ang = (s / 64) * Math.PI * 2;
       const pt = project(Math.cos(ang) * 1.24, Math.sin(ang) * 0.22, Math.sin(ang) * 1.24, rx + 0.35, ry * 0.7, radius);
       if (s === 0) ctx.moveTo(pt.sx, pt.sy); else ctx.lineTo(pt.sx, pt.sy);
     }
     ctx.strokeStyle = "rgba(56, 189, 248, 0.22)";
     ctx.lineWidth = 1;
     ctx.stroke();

     // Project outer geodesic nodes
     const proj = nodes.map((n) => project(n.x, n.y, n.z, rx, ry, radius));

     // Draw edges
     for (let e = 0; e < edges.length; e++) {
       const [i, j] = edges[e];
       const a = proj[i], b = proj[j];
       const depth = (a.z + b.z) * 0.5;
       const alpha = Math.max(0.05, Math.min(0.36, 0.24 - depth * 0.16));
       ctx.beginPath();
       ctx.moveTo(a.sx, a.sy);
       ctx.lineTo(b.sx, b.sy);
       ctx.strokeStyle = `rgba(129, 140, 248, ${alpha.toFixed(3)})`;
       ctx.lineWidth = 0.85;
       ctx.stroke();
     }

     // Animated telemetry packets traveling along edges
     if (!reduced && edges.length) {
       packets.forEach((pk) => {
         pk.t += pk.speed;
         if (pk.t >= 1) {
           pk.t = 0;
           pk.edgeIdx = Math.floor(Math.random() * edges.length);
         }
         const [i, j] = edges[pk.edgeIdx];
         const a = proj[i], b = proj[j];
         const px = a.sx + (b.sx - a.sx) * pk.t;
         const py = a.sy + (b.sy - a.sy) * pk.t;
         ctx.beginPath();
         ctx.arc(px, py, 2.2, 0, Math.PI * 2);
         ctx.fillStyle = "rgba(56, 189, 248, 0.95)";
         ctx.fill();
       });
     }

     // Inner counter-rotating Antigravity Core (Octahedron)
     const cProj = coreVerts.map(([x, y, z]) => project(x, y, z, -rx * 1.15, -ry * 1.35, radius));
     ctx.strokeStyle = "rgba(56, 189, 248, 0.72)";
     ctx.lineWidth = 1.4;
     coreEdges.forEach(([i, j]) => {
       ctx.beginPath();
       ctx.moveTo(cProj[i].sx, cProj[i].sy);
       ctx.lineTo(cProj[j].sx, cProj[j].sy);
       ctx.stroke();
     });
     // Glowing emerald center heart
     const center = project(0, 0, 0, rx, ry, radius);
     ctx.beginPath();
     ctx.arc(center.sx, center.sy, 5.5, 0, Math.PI * 2);
     ctx.fillStyle = "#10b981";
     ctx.fill();

     // Draw Z-sorted nodes
     proj
       .map((p, idx) => ({ ...p, kind: nodes[idx].kind }))
       .sort((a, b) => b.z - a.z)
       .forEach((pt) => {
         const r = (pt.kind === "base" ? 2.1 : 3.4) * pt.p * 1.35;
         ctx.beginPath();
         ctx.arc(pt.sx, pt.sy, r, 0, Math.PI * 2);
         if (pt.kind === "accent") ctx.fillStyle = "#38bdf8";
         else if (pt.kind === "green") ctx.fillStyle = "#10b981";
         else ctx.fillStyle = `rgba(226, 232, 240, ${Math.max(0.22, 0.78 - pt.z * 0.35).toFixed(2)})`;
         ctx.fill();
       });
   }
   if (!reduced) requestAnimationFrame(render);
 };
 render();
  }

  // 6. Code Copy Buttons in Docs
  document.querySelectorAll(".doc-article pre").forEach((pre) => {
 const wrap = document.createElement("div");
 wrap.className = "code-wrap";
 pre.parentNode.insertBefore(wrap, pre);
 wrap.appendChild(pre);
 const btn = document.createElement("button");
 btn.type = "button";
 btn.className = "copy-btn";
 btn.textContent = "Copy";
 btn.addEventListener("click", async () => {
   try {
     await navigator.clipboard.writeText(pre.innerText);
     btn.textContent = "Copied";
     setTimeout(() => { btn.textContent = "Copy"; }, 1600);
   } catch {
     btn.textContent = "Error";
   }
 });
 wrap.appendChild(btn);
  });

  // 7. Right-Rail Table of Contents Scroll-Spy
  const tocLinks = Array.from(document.querySelectorAll(".toc-link"));
  if (tocLinks.length) {
 const headings = tocLinks
   .map((a) => document.getElementById(a.getAttribute("href").slice(1)))
   .filter(Boolean);
 const onScrollToc = () => {
   let current = headings[0]?.id;
   for (const h of headings) {
     if (h.getBoundingClientRect().top <= 115) current = h.id;
   }
   tocLinks.forEach((a) => a.classList.toggle("active", a.getAttribute("href") === `#${current}`));
 };
 window.addEventListener("scroll", onScrollToc, { passive: true });
 onScrollToc();
  }

  // 8. Mobile Sidebar Toggle
  const sidebar = document.getElementById("docs-sidebar");
  const menuBtn = document.getElementById("mobile-menu-btn");
  if (sidebar && menuBtn) {
 menuBtn.addEventListener("click", () => sidebar.classList.toggle("open"));
 document.addEventListener("click", (e) => {
   if (sidebar.classList.contains("open") && !sidebar.contains(e.target) && !menuBtn.contains(e.target)) {
     sidebar.classList.remove("open");
   }
 });
  }

  // 9. Raycast-Style Command Palette (Ctrl+K / Cmd+K)
  const backdrop = document.getElementById("cmdk-backdrop");
  const input = document.getElementById("cmdk-input");
  const resultsBox = document.getElementById("cmdk-results");
  const basePrefix = document.body.dataset.base || "";
  let searchIndex = null;
  let activeIdx = 0;

  const loadIndex = async () => {
 if (searchIndex) return searchIndex;
 try {
   const res = await fetch(`${basePrefix}assets/search-index.json`);
   searchIndex = await res.json();
 } catch {
   searchIndex = [];
 }
 return searchIndex;
  };

  const renderResults = (query) => {
 if (!resultsBox || !searchIndex) return;
 const q = (query || "").trim().toLowerCase();
 const list = !q
   ? searchIndex.slice(0, 10)
   : searchIndex.filter((item) =>
       (item.title || "").toLowerCase().includes(q) ||
       (item.slug || "").toLowerCase().includes(q) ||
       (item.excerpt || "").toLowerCase().includes(q) ||
       (item.content || "").toLowerCase().includes(q)
     ).slice(0, 14);

 activeIdx = 0;
 if (!list.length) {
   resultsBox.innerHTML = `<div class="cmdk-item"><span class="cmdk-item-snip">No matching documentation pages.</span></div>`;
   return;
 }
 resultsBox.innerHTML = list.map((item, idx) => `
   <a class="cmdk-item${idx === 0 ? " active" : ""}" href="${basePrefix}${item.url}">
     <span>
       <span class="cmdk-item-title">${item.title}</span>
       <span class="cmdk-item-snip">${item.excerpt || item.slug}</span>
     </span>
     <span class="cmdk-lang">${(item.lang || "").toUpperCase()}</span>
   </a>
 `).join("");
  };

  const openCmdk = async () => {
 if (!backdrop || !input) return;
 backdrop.classList.add("open");
 input.value = "";
 await loadIndex();
 renderResults("");
 input.focus();
  };
  const closeCmdk = () => { if (backdrop) backdrop.classList.remove("open"); };

  document.querySelectorAll("[data-open-cmdk]").forEach((el) => el.addEventListener("click", openCmdk));
  if (backdrop) {
 backdrop.addEventListener("click", (e) => { if (e.target === backdrop) closeCmdk(); });
  }
  if (input) {
 input.addEventListener("input", () => renderResults(input.value));
 input.addEventListener("keydown", (e) => {
   const items = resultsBox ? Array.from(resultsBox.querySelectorAll("a.cmdk-item")) : [];
   if (e.key === "Escape") { closeCmdk(); return; }
   if (!items.length) return;
   if (e.key === "ArrowDown") {
     e.preventDefault();
     activeIdx = (activeIdx + 1) % items.length;
   } else if (e.key === "ArrowUp") {
     e.preventDefault();
     activeIdx = (activeIdx - 1 + items.length) % items.length;
   } else if (e.key === "Enter") {
     e.preventDefault();
     items[activeIdx]?.click();
     return;
   } else {
     return;
   }
   items.forEach((el, i) => el.classList.toggle("active", i === activeIdx));
   items[activeIdx]?.scrollIntoView({ block: "nearest" });
 });
  }
  document.addEventListener("keydown", (e) => {
 if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
   e.preventDefault();
   if (backdrop?.classList.contains("open")) closeCmdk(); else openCmdk();
 } else if (e.key === "Escape" && backdrop?.classList.contains("open")) {
   closeCmdk();
 }
  });
})();
