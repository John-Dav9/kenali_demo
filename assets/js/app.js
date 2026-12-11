/* KENALI Services — démo statique. Aucune donnée n'est envoyée : les formulaires affichent une confirmation locale. */
(() => {
  "use strict";
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const store = {
    get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch { return d; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* stockage indisponible */ } }
  };
  const XAF = 655.957;
  const fmt = n => Math.round(n).toLocaleString("fr-FR").replace(/ | /g, " ");
  const money = (eur, cur) => cur === "XAF" ? fmt(Math.round(eur * XAF / 5000) * 5000) + " FCFA" : fmt(eur) + " €";

  /* ---------- Menu mobile ---------- */
  const hd = $("#hd"), burger = $(".burger");
  if (burger) burger.addEventListener("click", () => {
    const open = hd.classList.toggle("open");
    burger.setAttribute("aria-expanded", open);
    burger.setAttribute("aria-label", open ? "Fermer le menu" : "Ouvrir le menu");
  });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && hd && hd.classList.contains("open")) { hd.classList.remove("open"); burger.setAttribute("aria-expanded", false); burger.focus(); } });

  /* ---------- Bouton Retour : page précédente du site si elle existe, sinon page parente ---------- */
  $$("[data-back]").forEach(a => {
    if (a.hasAttribute("data-back-veh")) {
      const v = new URLSearchParams(location.search).get("v");
      if (v && /^[a-z0-9-]+$/.test(v)) a.href = a.getAttribute("href").replace(/index\.html$/, "") + v + "/" + (location.pathname.endsWith("index.html") ? "index.html" : "");
    }
    a.addEventListener("click", e => {
      let same = false; try { same = document.referrer && new URL(document.referrer).origin === location.origin; } catch { /* referrer illisible */ }
      if (same && history.length > 1) { e.preventDefault(); history.back(); }
    });
  });

  /* ---------- Devise EUR / FCFA ---------- */
  let cur = store.get("kenali_cur", "AUTO"); // AUTO = prix dans leur devise d'origine (comme la maquette)
  function renderPrices() {
    $$("[data-cur-label]").forEach(e => e.textContent = cur === "XAF" ? "FCFA" : "EUR");
    $$("[data-eur][data-orig]").forEach(e => {
      const eur = +e.dataset.eur, xaf = +e.dataset.xaf, orig = e.dataset.orig, want = cur === "AUTO" ? orig : cur;
      const prefix = e.tagName === "B" ? "+ " : "";
      if (want === orig) e.textContent = prefix + (want === "XAF" ? fmt(xaf) + " FCFA" : fmt(eur) + " €");
      else e.textContent = prefix + "≈ " + money(eur, want);
    });
    document.dispatchEvent(new Event("kenali:cur"));
  }
  $$("[data-cur-toggle]").forEach(b => b.addEventListener("click", () => { cur = cur === "XAF" ? "AUTO" : "XAF"; store.set("kenali_cur", cur); renderPrices(); }));

  /* ---------- Favoris ---------- */
  let favs = store.get("kenali_fav", []);
  function renderFavs() {
    $$("[data-fav-count]").forEach(e => e.textContent = favs.length || "");
    $$("[data-fav]").forEach(b => { const on = favs.includes(b.dataset.fav); b.setAttribute("aria-pressed", on); b.textContent = on ? "♥ Dans vos favoris" : "♡ Ajouter aux favoris"; });
  }
  $$("[data-fav]").forEach(b => b.addEventListener("click", () => {
    const s = b.dataset.fav; favs = favs.includes(s) ? favs.filter(x => x !== s) : [...favs, s]; store.set("kenali_fav", favs); renderFavs();
  }));

  /* ---------- Catalogue ---------- */
  const cat = $("[data-catalogue]");
  if (cat) {
    const grid = $("[data-grid]"), cards = $$(".card", grid), count = $("[data-count]"), empty = $("[data-empty]");
    const params = new URLSearchParams(location.search);
    const onlyFav = params.get("favoris") === "1";
    ["loc", "brand", "budget", "fuel", "q"].forEach(k => { if (params.get(k) && cat.elements[k]) cat.elements[k].value = params.get(k); });
    function apply() {
      const f = cat.elements, q = (f.q.value || "").trim().toLowerCase();
      let shown = cards.filter(c =>
        (!f.loc.value || c.dataset.loc === f.loc.value) && (!f.brand.value || c.dataset.brand === f.brand.value) &&
        (!f.fuel.value || c.dataset.fuel === f.fuel.value) && (!f.budget.value || +c.dataset.eur <= +f.budget.value) &&
        (!q || c.dataset.name.includes(q) || c.dataset.fuel.toLowerCase().includes(q)) && (!onlyFav || favs.includes(c.dataset.slug)));
      const s = f.sort.value;
      const sorted = [...cards].sort((a, b) => s === "asc" ? a.dataset.eur - b.dataset.eur : s === "desc" ? b.dataset.eur - a.dataset.eur : s === "year" ? b.dataset.year - a.dataset.year : cards.indexOf(a) - cards.indexOf(b));
      sorted.forEach(c => { c.hidden = !shown.includes(c); grid.appendChild(c); });
      const n = shown.length;
      count.textContent = (onlyFav ? "Vos favoris : " : "") + n + (n > 1 ? " véhicules trouvés" : " véhicule trouvé");
      empty.hidden = n > 0;
    }
    cat.addEventListener("submit", e => { e.preventDefault(); apply(); });
    cat.addEventListener("change", apply);
    cat.elements.q.addEventListener("input", apply);
    const ft = $("[data-ftoggle]");
    if (ft) ft.addEventListener("click", () => { const o = $("#filters").classList.toggle("open"); ft.setAttribute("aria-expanded", o); });
    apply();
  }

  /* ---------- Fiche : options et total ---------- */
  const fiche = $("[data-fiche]");
  if (fiche) {
    const total = $("[data-total]", fiche), base = +fiche.dataset.eur, baseXaf = +total.dataset.xaf;
    const upd = () => {
      const add = $$("[data-opt]:checked", fiche).reduce((a, i) => a + +i.dataset.opt, 0);
      total.dataset.eur = base + add; total.dataset.xaf = Math.round(baseXaf + add * XAF);
      const devis = $('[data-opt="0"]:checked', fiche);
      renderPrices(); if (devis) total.textContent += " + export sur devis";
    };
    $$("[data-opt]", fiche).forEach(i => i.addEventListener("change", upd));
    document.addEventListener("kenali:cur", () => { const d = $('[data-opt="0"]:checked', fiche); if (d && !total.textContent.includes("devis")) total.textContent += " + export sur devis"; });
  }

  /* ---------- Réservation / rendez-vous : véhicule choisi ---------- */
  const vdata = $("#vdata");
  if (vdata) {
    const all = JSON.parse(vdata.textContent);
    const slug = new URLSearchParams(location.search).get("v");
    const known = slug && Object.hasOwn(all, slug);
    const v = known ? all[slug] : all["toyota-rav4-hybrid"];
    const key = known ? slug : "toyota-rav4-hybrid";
    $$("[data-v-input]").forEach(i => i.value = key);
    $("[data-s-name]").textContent = v.name;
    $("[data-s-meta]").textContent = `${v.year} · ${v.fuel} · ${fmt(v.km)} km`;
    const p = $("[data-s-price] [data-eur]"); p.dataset.eur = v.eur; p.dataset.xaf = v.xaf; p.dataset.orig = v.orig;
    const ph = $("[data-s-img]");
    const base = $('link[rel="stylesheet"]').getAttribute("href").replace("assets/css/style.css", "");
    ph.textContent = "";
    if (v.img) { const im = new Image(800, 500); im.src = `${base}assets/img/${v.img}-480.webp`; im.alt = `${v.name} ${v.year}`; ph.appendChild(im); }
    else { const d = document.createElement("div"); d.className = "noimg"; d.textContent = "Photos à venir"; ph.appendChild(d); }
    const st = $("[data-s-status]"); if (v.loc === "transit") { st.className = "b b-warn"; st.textContent = "En transit"; }
    const rl = $("[data-retrait-label]"); if (rl && v.loc === "cm") rl.textContent = `Retrait sur place (${v.city})`;
    const lines = $("[data-s-lines]"), form = $("[data-reserve]");
    if (!form) lines.hidden = true;
    const calc = () => {
      if (!form) return;
      const liv = form.elements.livraison.value === "domicile" ? 350 : 0;
      const tot = v.eur + liv;
      const show = (sel, eur, orig, xafExact) => { const e = $(sel); e.dataset.eur = eur; e.dataset.xaf = xafExact ?? Math.round(eur * XAF); e.dataset.orig = orig; };
      show("[data-l-veh]", v.eur, v.orig, v.xaf); show("[data-l-liv]", liv, "EUR"); show("[data-l-tot]", tot, v.orig, Math.round(v.xaf + liv * XAF)); show("[data-l-dep]", 2000, "EUR");
      renderPrices();
      if (!liv) $("[data-l-liv]").textContent = "Offerte (retrait)";
    };
    if (form) { $$('[name="livraison"]', form).forEach(r => r.addEventListener("change", calc)); document.addEventListener("kenali:cur", () => { if (form.elements.livraison.value !== "domicile") $("[data-l-liv]").textContent = "Offerte (retrait)"; }); }
    calc();
  }

  /* ---------- Dates : minimum demain ---------- */
  const tmr = new Date(Date.now() + 864e5).toISOString().slice(0, 10);
  $$('input[type="date"]').forEach(i => i.min = tmr);

  /* ---------- Validation des formulaires ---------- */
  const t0 = Date.now();
  function check(el) {
    const box = el.closest(".fld"); if (!box) return el.checkValidity();
    let ok = el.checkValidity();
    if (ok && el.type === "email" && el.value && !/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(el.value)) ok = false;
    const startOf = { fin: "debut", fin2: "debut2", depart: "arrivee" }[el.name];
    if (ok && startOf) { const d = el.form.elements[startOf]; if (d && d.value && el.value && el.value <= d.value) ok = false; }
    box.classList.toggle("bad", !ok);
    el.setAttribute("aria-invalid", !ok);
    const err = $(".err", box); if (err) { err.id = err.id || "e-" + Math.random().toString(36).slice(2); el.setAttribute("aria-describedby", err.id); }
    return ok;
  }
  function validate(scope) {
    let first = null;
    $$("input:not([type=hidden]):not([name=site]), select, textarea", scope).forEach(el => {
      if (el.type === "radio") return;
      if (!check(el) && !first) first = el;
    });
    $$(".slots", scope).forEach(s => { const ok = !!$("input:checked", s); const e = $("[data-slot-err]"); if (e) e.hidden = ok; if (!ok && !first) first = $("input", s); });
    if (first) first.focus();
    return !first;
  }
  $$("form.kform").forEach(f => {
    f.addEventListener("blur", e => { if (e.target.matches(".inp, .sel, textarea") && e.target.value) check(e.target); }, true);
    f.addEventListener("change", e => { if (e.target.closest(".fld.bad")) check(e.target); });
    f.addEventListener("submit", e => {
      e.preventDefault();
      if (!validate(f)) return;
      // Anti-spam : champ piège rempli ou envoi en moins de 3 secondes → ignoré silencieusement
      const bot = (f.elements.site && f.elements.site.value) || Date.now() - t0 < 3000;
      // Démo : rien n'est envoyé. Site définitif : envoi serveur + Cloudflare Turnstile + validation côté serveur.
      const done = f.parentElement.querySelector("[data-done]") || f.closest(".wrap").querySelector("[data-done]");
      f.hidden = true; if (bot) console.info("Demande ignorée (anti-spam)");
      const sum = $("[data-summary]"); if (sum) sum.hidden = true;
      if (done) { done.hidden = false; done.focus(); done.scrollIntoView({ block: "center" }); }
    });
  });

  /* ---------- Import : assistant en 4 étapes ---------- */
  const wz = $("[data-wizard]");
  if (wz) {
    const steps = $$("[data-step]", wz), bars = $$(".steps-ind i", wz), lab = $("[data-wstep-label]", wz);
    const prev = $("[data-prev]", wz), next = $("[data-next]", wz), sub = $("[data-submit]", wz);
    const nextLabels = ["Continuer vers les critères", "Continuer vers mes coordonnées", "Vérifier ma demande"];
    let i = 0;
    const show = n => {
      i = n; steps.forEach((s, k) => s.hidden = k !== i); bars.forEach((b, k) => b.classList.toggle("on", k <= i));
      lab.textContent = `Votre demande · Étape ${i + 1}/4`; prev.hidden = i === 0; next.hidden = i === 3; sub.hidden = i !== 3;
      if (i < 3) next.innerHTML = nextLabels[i] + ' <span aria-hidden="true">→</span>';
      if (i === 3) {
        const rc = $("[data-recap]", wz); rc.textContent = "";
        const L = { marque: "Marque", modele: "Modèle", budget: "Budget maximum", destination: "Destination", annee: "Année minimum", km: "Kilométrage max.", carburant: "Carburant", boite: "Boîte", nom: "Nom", tel: "WhatsApp", email: "E-mail" };
        Object.entries(L).forEach(([k, t]) => { const val = wz.elements[k].value; if (!val) return; const d = document.createElement("div"); const dt = document.createElement("dt"); const dd = document.createElement("dd"); dt.textContent = t; dd.textContent = k === "budget" ? fmt(val) + " €" : k === "km" ? fmt(val) + " km" : val; d.append(dt, dd); rc.appendChild(d); });
      }
      const f = $("input, select, textarea", steps[i]); if (f && n > 0) f.focus();
    };
    next.addEventListener("click", () => { if (validate(steps[i])) show(i + 1); });
    prev.addEventListener("click", () => show(i - 1));
    show(0);
  }

  /* ---------- Bouton qui ouvre le formulaire (location, logement) ---------- */
  function reveal(id, focus = true) {
    const f = document.getElementById(id); if (!f || !f.hidden && f.dataset.opened) return f;
    const b = $(`[data-reveal="${id}"]`); if (b) b.hidden = true;
    f.hidden = false; f.dataset.opened = "1";
    if (focus) { const first = $("input:not([type=hidden]):not([name=site]), select", f); if (first) first.focus(); }
    return f;
  }
  $$("[data-reveal]").forEach(b => b.addEventListener("click", () => { reveal(b.dataset.reveal); b.setAttribute("aria-expanded", true); }));
  const autoOpen = () => { if (location.hash === "#demande" || new URLSearchParams(location.search).get("duree")) { const b = $("[data-reveal]"); if (b) reveal(b.dataset.reveal, false); } };
  autoOpen(); window.addEventListener("hashchange", autoOpen);

  /* ---------- Location / logements : recherche → formulaire ---------- */
  const rs = $("[data-rent-search]");
  if (rs) {
    rs.addEventListener("submit", e => {
      e.preventDefault(); const f = reveal("form-location", false);
      f.elements.ville2.value = rs.elements.ville.value; f.elements.debut2.value = rs.elements.debut.value; f.elements.fin2.value = rs.elements.fin.value;
      $("#demande").scrollIntoView(); f.elements.categorie.focus();
    });
    $$("[data-rent]").forEach(c => c.addEventListener("click", () => { reveal("form-location", false).elements.categorie.value = c.dataset.rent; }));
  }
  const ls = $("[data-logement-search]");
  if (ls) {
    const f = $('[data-form="logement"]');
    const d = new URLSearchParams(location.search).get("duree"); if (d) { f.elements.type.value = d; ls.elements.duree.value = d; }
    ls.addEventListener("submit", e => { e.preventDefault(); reveal("form-logement", false); f.elements.ville.value = ls.elements.dest.value; f.elements.type.value = ls.elements.duree.value; f.elements.voy.value = ls.elements.voyageurs.value; $("#demande").scrollIntoView(); f.elements.arrivee.focus(); });
    $$("[data-logement]").forEach(c => c.addEventListener("click", () => { reveal("form-logement", false); f.elements.message.value = "Intéressé(e) par : " + c.dataset.logement; f.elements.ville.value = c.dataset.logement.split(" · ")[1]; }));
  }

  /* ---------- Consentement cookies ---------- */
  const ck = $("#cookie"), KEY = "kenali_consent_v1", SIX_MONTHS = 182 * 864e5;
  function loadAnalytics() { /* Site définitif : charger ici l'outil de mesure choisi (ex. Plausible, Matomo), uniquement après accord. */ }
  function openBanner() { ck.hidden = false; document.body.classList.add("has-banner"); $(".btn", ck).focus(); }
  function save(analytics) { store.set(KEY, { analytics, t: Date.now() }); ck.hidden = true; document.body.classList.remove("has-banner"); if (analytics) loadAnalytics(); }
  if (ck) {
    const c = store.get(KEY, null);
    if (!c || Date.now() - c.t > SIX_MONTHS) openBanner(); else if (c.analytics) loadAnalytics();
    $$("[data-ck-act]", ck).forEach(b => b.addEventListener("click", () => {
      const a = b.dataset.ckAct, prefs = $(".prefs", ck);
      if (a === "accept") save(true);
      else if (a === "refuse") save(false);
      else if (prefs.hidden) { prefs.hidden = false; b.textContent = "Enregistrer mes choix"; }
      else save($('[data-ck="analytics"]', ck).checked);
    }));
    $$("[data-cookie-open]").forEach(b => b.addEventListener("click", openBanner));
  }

  renderFavs(); renderPrices();
})();
