#!/usr/bin/env python3
"""Génère les pages HTML de la démo statique KENALI Services à la racine du dépôt.
Usage : python3 -I build.py [BASE]   (BASE = chemin de publication, ex. /kenali_demo/ ; utilisé par la page 404)
Toutes les valeurs entre crochets [ ] sont PROVISOIRES (à fournir par John / le client)."""
import json, os, sys, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent   # racine du dépôt = site publié
BASE = sys.argv[1] if len(sys.argv) > 1 else "/"
SITE = "https://www.kenali-services.com"          # domaine provisoire
WA = "33000000000"                                 # numéro WhatsApp provisoire (format international sans +)
EMAIL = "[email@kenali-services.com]"
PHONE = "[+33 X XX XX XX XX]"
ADDR_FR = "[adresse]"
XAF = 655.957                                      # parité fixe EUR / FCFA (BEAC)

def esc(s): return html.escape(str(s), quote=True)
def eur(n): return f"{round(n):,}".replace(",", " ") + " €"
def xaf(n): return f"{round(n):,}".replace(",", " ") + " FCFA"

# ---------------------------------------------------------------- Données (fictives, issues de la maquette)
V = [
 dict(slug="peugeot-3008-gt", brand="Peugeot", model="3008 GT", cat="SUV", year=2021, fuel="Diesel", box="Automatique", km=58000,
      eur=18900, loc="fr", city="France", status="ok", img="peugeot-3008", hp=130, color="Gris platinium", hist="Carnet d'entretien complet"),
 dict(slug="toyota-rav4-hybrid", brand="Toyota", model="RAV4 Hybrid", cat="SUV", year=2022, fuel="Hybride", box="Automatique", km=42000,
      eur=26500, loc="fr", city="France", status="ok", img="toyota-rav4", hp=218, color="Blanc nacré", hist="Carnet d'entretien complet"),
 dict(slug="mercedes-classe-c", brand="Mercedes", model="Classe C", cat="Berline", year=2020, fuel="Essence", box="Automatique", km=64000,
      xaf=15000000, loc="cm", city="Douala", status="ok", img="mercedes-classe-c", hp=204, color="Argent iridium", hist="Historique disponible"),
 dict(slug="volkswagen-tiguan", brand="Volkswagen", model="Tiguan", cat="SUV", year=2019, fuel="Diesel", box="Automatique", km=72000,
      eur=17500, loc="fr", city="France", status="ok", img=None, hp=150, color="Bleu nuit", hist="Historique disponible"),
 dict(slug="bmw-x3-xdrive", brand="BMW", model="X3 xDrive", cat="SUV", year=2021, fuel="Diesel", box="Automatique", km=61000,
      eur=29900, loc="transit", city="Douala", status="transit", img=None, hp=190, color="Noir saphir", hist="Carnet d'entretien complet"),
 dict(slug="renault-captur", brand="Renault", model="Captur", cat="SUV compact", year=2022, fuel="Essence", box="Manuelle", km=25000,
      xaf=10450000, loc="cm", city="Yaoundé", status="ok", img=None, hp=90, color="Orange atacama", hist="Historique disponible"),
]
for v in V:
    v["name"] = f'{v["brand"]} {v["model"]}'
    if "eur" in v: v["xaf"] = v["eur"] * XAF; v["cur"] = "EUR"
    else: v["eur"] = v["xaf"] / XAF; v["cur"] = "XAF"

CAR_SVG = '<svg viewBox="0 0 64 28" aria-hidden="true"><path fill="currentColor" d="M8 18c0-2 1-3 3-3l6-1 7-6c2-1 4-2 6-2h10c3 0 5 1 7 3l5 5 6 1c2 0 3 2 3 4v3c0 1-1 2-2 2h-3a6 6 0 0 0-12 0H23a6 6 0 0 0-12 0H9c-1 0-1-1-1-2zm19-9-5 5h11V8h-3c-1 0-2 0-3 1zm9-1v6h12l-4-4c-1-1-3-2-4-2zM17 27a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm30 0a4 4 0 1 1 0-8 4 4 0 0 1 0 8z"/></svg>'
WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.9 11.9 0 0 0 4.5 4c1.7.7 2.4.8 3.2.6.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.5-.2z"/></svg>'
HEART = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>'


ICO = {
 "buy": '<path d="M3 22v-4.5l2.6-5.6A2.5 2.5 0 0 1 7.9 10.5h9.2a2.5 2.5 0 0 1 2.3 1.4l2.6 5.6H25a2 2 0 0 1 2 2V22"/><path d="M3 17.5h19"/><circle cx="8.5" cy="22.5" r="2.5"/><circle cx="21.5" cy="22.5" r="2.5"/><path d="M11 22.5h8"/><circle cx="24.5" cy="7.5" r="5"/><path d="M26.4 5.7a2.6 2.6 0 1 0 0 3.6M21.8 6.9h3.2M21.8 8.3h3.2"/>',
 "import": '<path d="M3 19h26l-3.2 6H6.2z"/><path d="M8 19v-6h6v6M14 19V9h6v10M20 19v-4h5v4"/><path d="M3 28.5c1.6 0 1.6-1 3.2-1s1.6 1 3.2 1 1.6-1 3.2-1 1.6 1 3.2 1 1.6-1 3.2-1 1.6 1 3.2 1 1.6-1 3.2-1 1.6 1 3.2 1"/><path d="M24 9l4-4m0 0h-3.2M28 5v3.2"/>',
 "rent": '<path d="M3 24v-4.5l2.6-5.6A2.5 2.5 0 0 1 7.9 12.5h9.2a2.5 2.5 0 0 1 2.3 1.4l2.6 5.6H25a2 2 0 0 1 2 2V24"/><path d="M3 19.5h19"/><circle cx="8.5" cy="24.5" r="2.5"/><circle cx="21.5" cy="24.5" r="2.5"/><path d="M11 24.5h8"/><circle cx="20.5" cy="6.5" r="3"/><path d="M23.5 6.5H30M27.5 6.5v2.3M29.8 6.5v1.6"/>',
 "home": '<path d="M3.5 15 16 4.5 28.5 15"/><path d="M7 12.5V27h18V12.5"/><path d="M10.5 24v-3.2a1.8 1.8 0 0 1 1.8-1.8h7.4a1.8 1.8 0 0 1 1.8 1.8V24M9.5 24h13M12 19v-2.5h8V19"/>',
}
def ico(k, cls="ico"): return f'<svg class="{cls}" viewBox="0 0 32 32" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICO[k]}</svg>'
MOT = {"buy": "Acheter", "import": "Importer", "rent": "Louer", "home": "Logement"}  # mots courts sous les icônes, mobile seulement
SERVICES = [  # (icône, lien, titre explicite, libellé court hero, description)
 ("buy", "vehicules/", "Acheter une voiture en Europe", "Acheter en Europe", "Véhicules sélectionnés et documentés, disponibles en France."),
 ("import", "import/", "Importer une voiture vers l'Afrique", "Importer vers l'Afrique", "Votre modèle trouvé en Europe et livré au Cameroun ou dans d'autres pays d'Afrique."),
 ("rent", "location/", "Louer une voiture au Cameroun", "Louer au Cameroun", "Avec ou sans chauffeur, à Douala et Yaoundé."),
 ("home", "logements/", "Logements meublés au Cameroun", "Se loger au Cameroun", "Maisons et appartements meublés pour vos courts séjours."),
]

def wa_link(text):
    from urllib.parse import quote
    return f"https://wa.me/{WA}?text={quote(text)}"

def price_html(v, cls="price"):
    return (f'<span class="{cls}" data-eur="{round(v["eur"])}" data-xaf="{round(v["xaf"])}" data-orig="{v["cur"]}">'
            f'{eur(v["eur"]) if v["cur"]=="EUR" else xaf(v["xaf"])}</span>')

def badges(v):
    st = {"ok": '<span class="b b-ok">Disponible</span>', "transit": '<span class="b b-warn">En transit</span>'}[v["status"]]
    loc = {"fr": "Europe · France", "cm": f'Cameroun · {v["city"]}', "transit": f'Vers {v["city"]}'}[v["loc"]]
    return f'{st}<span class="b b-loc">{loc}</span>'

def img_or_placeholder(v, r, size="480", eager=False, sizes="(max-width:620px) 92vw, (max-width:960px) 45vw, 380px"):
    if v["img"]:
        load = 'fetchpriority="high"' if eager else 'loading="lazy"'
        return (f'<img src="{r}assets/img/{v["img"]}-480.webp" srcset="{r}assets/img/{v["img"]}-480.webp 480w, {r}assets/img/{v["img"]}-1000.webp 1000w" '
                f'sizes="{sizes}" width="480" height="300" {load} decoding="async" alt="{esc(v["name"])} {v["year"]}, {esc(v["color"].lower())}">')
    return f'<div class="noimg" role="img" aria-label="Photos de la {esc(v["name"])} à venir">{CAR_SVG}<span>Photos à venir</span></div>'

def meta_line(v, short=False):
    km = f'{v["km"]:,}'.replace(",", " ") + " km"
    return f'{v["year"]} · {v["fuel"]} · {km}'

def card(v, r):
    return f'''<a class="card" href="{r}vehicules/{v["slug"]}/" data-loc="{v["loc"]}" data-brand="{esc(v["brand"])}" data-fuel="{esc(v["fuel"])}" data-eur="{round(v["eur"])}" data-year="{v["year"]}" data-name="{esc(v["name"].lower())}" data-slug="{v["slug"]}">
  <div class="ph">{img_or_placeholder(v, r)}<div class="badges">{badges(v)}</div></div>
  <div class="bd"><h3>{esc(v["name"])}</h3><p class="meta">{meta_line(v)}</p>
  <div class="price-row">{price_html(v)}<span class="ar" aria-hidden="true">↗</span></div></div>
</a>'''

# ---------------------------------------------------------------- Gabarit
NAV = [("Acheter", "vehicules/"), ("Importer", "import/"), ("Louer", "location/"), ("Immobilier", "logements/"), ("Notre expertise", "expertise/")]

def header(r, active, logo):
    long = {sv[1]: (sv[0], sv[2]) for sv in SERVICES}
    def lk(t, h):
        cur = " aria-current=page" if h == active else ""
        if h in long:
            k, lt = long[h]
            return f'<a href="{r}{h}"{cur}>{ico(k, "ico nav-ico")}<span class="nav-s">{t}</span><span class="nav-l">{lt}</span></a>'
        return f'<a href="{r}{h}"{cur}><span>{t}</span></a>'
    links = "".join(lk(t, h) for t, h in NAV)
    return f'''<a class="skip" href="#main">Aller au contenu</a>
<header class="hd" id="hd"><div class="wrap">
  <a class="hd-logo" href="{r}"><img src="{r}assets/img/{logo}.webp" alt="KENALI Services, accueil" height="52" width="{ {"logo":128,"logo-auto":98,"logo-immo":83,"logo-export":71}[logo] }"></a>
  <button class="burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="Ouvrir le menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18" stroke="currentColor" stroke-width="2" fill="none"/></svg></button>
  <div class="menu" id="menu">
    <nav class="nav" aria-label="Navigation principale">{links}</nav>
    <div class="hd-tools">
      <button class="cur" type="button" data-cur-toggle>FR / <span data-cur-label>EUR</span><span class="sr-only"> : changer la devise</span></button>
      <a class="fav-link" href="{r}vehicules/?favoris=1" aria-label="Mes favoris">{HEART}<span class="fav-count" data-fav-count></span></a>
      <a class="acc" href="{r}espace/">Mon espace</a>
    </div>
  </div>
</div></header>'''

def footer(r, wa_text="Bonjour KENALI, j'ai une question."):
    return f'''<footer class="ft"><div class="wrap">
  <div class="ft-top">
    <div class="ft-brand"><div class="wm"><span>K</span>ENALI</div>
      <p>Achat de voitures en Europe, import vers l'Afrique, location de voitures et de logements meublés au Cameroun.</p>
      <a class="btn btn-wa" href="{wa_link(wa_text)}" rel="noopener" target="_blank">Nous écrire sur WhatsApp</a></div>
    <div><h2>Auto</h2><ul><li><a href="{r}vehicules/">Acheter un véhicule</a></li><li><a href="{r}location/">Louer un véhicule</a></li><li><a href="{r}rendez-vous/">Demander un essai</a></li></ul></div>
    <div><h2>Export</h2><ul><li><a href="{r}import/">Import sur commande</a></li><li><a href="{r}espace/#suivi">Suivre ma commande</a></li><li><a href="{r}import/#etapes">Comment ça marche</a></li></ul></div>
    <div><h2>Immo</h2><ul><li><a href="{r}logements/?duree=court#demande">Logements courte durée</a></li><li><a href="{r}logements/?duree=long#demande">Logements longue durée</a></li><li><a href="{r}logements/#villes">Nos villes</a></li></ul></div>
    <div><h2>Kenali</h2><ul><li><a href="{r}expertise/">À propos</a></li><li><a href="{r}expertise/#faq">FAQ</a></li><li><a href="{r}expertise/#contact">Contact</a></li><li><a href="{r}espace/">Mon espace</a></li></ul></div>
    <div><h2>Contact</h2><ul><li>France · {ADDR_FR}</li><li>Cameroun · Douala / Yaoundé</li><li>{EMAIL}</li><li>{PHONE}</li></ul></div>
  </div>
  <div class="ft-bot"><span>© 2026 KENALI Services · Tous droits réservés</span>
    <nav aria-label="Informations légales"><a href="{r}mentions-legales/">Mentions légales</a><span>·</span><a href="{r}cgv/">CGV</a><span>·</span><a href="{r}confidentialite/">Confidentialité</a><span>·</span><a href="{r}cookies/">Cookies</a><span>·</span><button class="cur" type="button" data-cookie-open>Gérer les cookies</button></nav>
    <button class="cur" type="button" data-cur-toggle>FR / <span data-cur-label>EUR</span><span class="sr-only"> : changer la devise</span></button></div>
</div></footer>
<div class="demo-flag">Démo privée : contenus, prix et coordonnées provisoires. Aucune donnée saisie n'est envoyée.</div>
<a class="wa-float" href="{wa_link(wa_text)}" rel="noopener" target="_blank">{WA_SVG}<span>WhatsApp</span></a>
<div class="cookie" id="cookie" role="dialog" aria-labelledby="ck-t" aria-describedby="ck-d" hidden>
  <h2 id="ck-t">Vos préférences de cookies</h2>
  <p id="ck-d">Nous utilisons uniquement des cookies nécessaires. Avec votre accord, nous mesurons aussi l'audience pour améliorer le site. <a href="{r}cookies/">En savoir plus</a></p>
  <div class="prefs" hidden><label><input type="checkbox" checked disabled> Nécessaires (toujours actifs)</label><label><input type="checkbox" data-ck="analytics"> Mesure d'audience</label></div>
  <div class="row"><button class="btn btn-l" type="button" data-ck-act="refuse">Tout refuser</button><button class="btn btn-l" type="button" data-ck-act="custom">Personnaliser</button><button class="btn btn-n" type="button" data-ck-act="accept">Tout accepter</button></div>
</div>'''

BUY = ("Acheter une voiture en Europe", "vehicules/")
TRAILS = {
 "vehicules/index.html": [("Acheter une voiture en Europe", None)],
 "reserver/index.html": [BUY, ("Réserver", None)],
 "rendez-vous/index.html": [BUY, ("Demander un essai", None)],
 "import/index.html": [("Importer une voiture vers l'Afrique", None)],
 "location/index.html": [("Louer une voiture au Cameroun", None)],
 "logements/index.html": [("Logements meublés au Cameroun", None)],
 "expertise/index.html": [("Notre expertise", None)],
 "espace/index.html": [("Mon espace", None)],
 "mentions-legales/index.html": [("Mentions légales", None)],
 "confidentialite/index.html": [("Confidentialité", None)],
 "cookies/index.html": [("Cookies", None)],
 "cgv/index.html": [("CGV", None)],
}
def backbar(path, r):
    t = TRAILS.get(path)
    if not t: return ""
    parents = [("Accueil", "")] + [x for x in t if x[1] is not None]
    parent = parents[-1]
    dyn = ' data-back-veh' if path in ("reserver/index.html", "rendez-vous/index.html") else ""
    items = "".join(f'<li><a href="{r}{h}">{esc(n)}</a></li>' for n, h in parents) + f'<li aria-current="page">{esc(t[-1][0])}</li>'
    return (f'<div class="backbar"><div class="wrap"><a class="back" href="{r}{parent[1]}" data-back{dyn}><span aria-hidden="true">‹</span> Retour</a>'
            f'<nav aria-label="Fil d\'Ariane"><ol class="trail">{items}</ol></nav></div></div>')

def page(path, title, desc, body, active="", logo="logo", ld=None, wa_text=None, depth=None, og_img=None):
    depth = path.count("/") if depth is None else depth
    r = "../" * depth
    url = SITE + "/" + path.replace("index.html", "")
    ldj = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    doc = f'''<!DOCTYPE html>
<html lang="fr"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="theme-color" content="#0B2454">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="KENALI Services">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/{og_img or 'og-image.jpg'}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="{r}assets/img/fav-32.png"><link rel="apple-touch-icon" href="{r}apple-touch-icon.png"><link rel="manifest" href="{r}site.webmanifest">
<link rel="preload" href="{r}assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/style.css">
{ldj}
</head><body>
{header(r, active, logo)}
{backbar(path, r)}
<main id="main">
{body(r)}
</main>
{footer(r, wa_text or "Bonjour KENALI, j'ai une question.")}
<script src="{r}assets/js/app.js" defer></script>
</body></html>'''
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")
    PAGES.append(path)

PAGES = []
ORG = {"@context": "https://schema.org", "@type": "AutoDealer", "name": "KENALI Services", "url": SITE + "/",
       "logo": SITE + "/assets/img/logo.png", "description": "Achat de voitures en Europe, import vers l'Afrique, location de voitures et de logements meublés au Cameroun.",
       "areaServed": ["FR", "CM"], "knowsLanguage": "fr"}
def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement":
            [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + u} for i, (n, u) in enumerate(items)]}

# ---------------------------------------------------------------- Formulaires : petits blocs réutilisables
def fld(name, label, typ="text", req=True, full=False, extra="", err="Ce champ est obligatoire.", ac=""):
    a = f' autocomplete="{ac}"' if ac else ""
    return (f'<div class="fld{" full" if full else ""}"><label for="f-{name}">{label}{"" if req else " <span class=small>(facultatif)</span>"}</label>'
            f'<input class="inp" id="f-{name}" name="{name}" type="{typ}"{" required" if req else ""}{a} {extra}>'
            f'<p class="err" id="e-{name}">{err}</p></div>')

def sel(name, label, opts, req=True, full=False):
    o = "".join(f'<option value="{esc(v)}">{esc(t)}</option>' for v, t in opts)
    return (f'<div class="fld{" full" if full else ""}"><label for="f-{name}">{label}</label><select class="sel" id="f-{name}" name="{name}"{" required" if req else ""}>{o}</select>'
            f'<p class="err">Merci de choisir une option.</p></div>')

def contact_fields(prefix=""):
    return (fld("nom", "Nom et prénom", ac="name") +
            fld("tel", "Téléphone WhatsApp", "tel", ac="tel", extra='inputmode="tel" pattern="\\+?[0-9 ]{8,20}" placeholder="+237 6 XX XX XX XX"', err="Indiquez un numéro valide, avec l'indicatif (ex. +33 ou +237).") +
            fld("email", "Adresse e-mail", "email", full=True, ac="email", err="Indiquez une adresse e-mail valide."))

HONEYPOT = '<div class="hp" aria-hidden="true"><label for="f-site">Ne pas remplir</label><input id="f-site" name="site" type="text" tabindex="-1" autocomplete="off"></div>'
def consent(r, cgv=False):
    t = (f'J\'accepte les <a href="{r}cgv/">conditions générales de vente</a> et la <a href="{r}confidentialite/">politique de confidentialité</a>.' if cgv
         else f'J\'accepte que KENALI utilise mes coordonnées pour répondre à ma demande (<a href="{r}confidentialite/">politique de confidentialité</a>).')
    return f'<div class="fld"><label class="check"><input type="checkbox" name="rgpd" required> <span>{t}</span></label><p class="err">Merci de cocher cette case pour continuer.</p></div>'

def done(title, text, r, back="", back_label="Retour à l'accueil"):
    return (f'<div class="done" data-done hidden tabindex="-1"><div class="ic" aria-hidden="true">✓</div><h2 class="h2">{title}</h2><p>{text}</p>'
            f'<a class="btn btn-n" href="{r}{back}">{back_label}</a></div>')

# ================================================================= PAGES
def home(r):
    sel3 = "".join(card(v, r) for v in V[:3])
    return f'''<section class="hero">
  <picture><source media="(max-width:800px)" srcset="{r}assets/img/hero-800.webp"><img src="{r}assets/img/hero-1600.webp" alt="" width="1600" height="1195" fetchpriority="high"></picture>
  <div class="wrap"><div class="hero-bar"></div>
    <h1>Votre projet,<br>sans frontières.</h1>
    <p>Achetez une voiture en Europe, importez-la vers l'Afrique, louez une voiture ou un logement meublé au Cameroun.</p>
    <nav class="hero-ico" aria-label="Nos services">{"".join(f'<a href="{r}{h}" aria-label="{esc(t)}" title="{esc(t)}">{ico(k)}<span class="m-lbl" aria-hidden="true">{MOT[k]}</span></a>' for k, h, t, _s, _d in SERVICES)}</nav>
  </div>
</section>
<section class="sec"><div class="wrap">
  <span class="over">Des services pensés pour vous</span><h2 class="h2">Un projet. Plusieurs possibilités.</h2>
  <div class="svc" style-hook>
    {"".join(f'<a href="{r}{h}">{ico(k)}<h3>{t}</h3><p>{d}</p><span class="link-arrow">Découvrir <span class="ar" aria-hidden="true">↗</span></span></a>' for k, h, t, _s, d in SERVICES)}
  </div>
</div></section>
<section class="sec" style-hook2><div class="wrap">
  <div class="row-between"><div><span class="over">Notre sélection</span><h2 class="h2">Des véhicules à découvrir</h2></div><a class="link-arrow" href="{r}vehicules/">Voir tout le catalogue <span class="ar" aria-hidden="true">↗</span></a></div>
  <div class="grid3">{sel3}</div>
  <p class="reassure"><span>Accompagnement personnalisé</span><span>Suivi transparent</span><span>Équipe joignable sur WhatsApp</span></p>
</div></section>'''

def catalogue(r):
    brands = sorted({v["brand"] for v in V}); fuels = sorted({v["fuel"] for v in V})
    cards = "".join(card(v, r) for v in V)
    bo = "".join(f'<option value="{b}">{b}</option>' for b in brands)
    fo = "".join(f'<option value="{f}">{f}</option>' for f in fuels)
    return f'''<div class="wrap">
<div class="page-hd"><span class="over">Véhicules disponibles</span><h1 class="h1">Trouvez votre prochain véhicule.</h1>
<p class="lead">Une sélection pour vos trajets d'aujourd'hui et vos projets de demain.</p></div>
<form class="cat-form" role="search" data-catalogue>
  <div class="cat-search"><label class="sr-only" for="q">Rechercher</label><input class="inp" id="q" name="q" type="search" placeholder="Marque, modèle, mot-clé…"></div>
  <div class="ftoggle"><button class="btn btn-n" type="button" data-ftoggle aria-expanded="false" aria-controls="filters">Filtres</button></div>
  <div class="filters" id="filters">
    <label class="sr-only" for="f-loc">Localisation</label><select class="sel" id="f-loc" name="loc"><option value="">Localisation</option><option value="fr">Europe · France</option><option value="cm">Cameroun</option><option value="transit">En transit</option></select>
    <label class="sr-only" for="f-brand">Marque</label><select class="sel" id="f-brand" name="brand"><option value="">Marque</option>{bo}</select>
    <label class="sr-only" for="f-budget">Budget</label><select class="sel" id="f-budget" name="budget"><option value="">Budget</option><option value="15000">Jusqu'à 15 000 €</option><option value="20000">Jusqu'à 20 000 €</option><option value="30000">Jusqu'à 30 000 €</option></select>
    <label class="sr-only" for="f-fuel">Carburant</label><select class="sel" id="f-fuel" name="fuel"><option value="">Carburant</option>{fo}</select>
    <button class="btn btn-n" type="submit">Rechercher</button>
  </div>
  <div class="cat-tools"><strong aria-live="polite" data-count>{len(V)} véhicules trouvés</strong>
    <div class="sort"><label for="f-sort">Trier :</label><select id="f-sort" name="sort"><option value="new">Nouveautés</option><option value="asc">Prix croissant</option><option value="desc">Prix décroissant</option><option value="year">Année récente</option></select></div></div>
</form>
<div class="grid3" data-grid>{cards}</div>
<p class="empty" data-empty hidden>Aucun véhicule ne correspond à votre recherche. <a href="../import/">Faites-le importer sur commande</a> ou écrivez-nous sur WhatsApp.</p>
</div>'''

def fiche_body(v):
    def b(r):
        if v["img"]:
            g = f'''<div class="gallery">
  <div class="main"><img src="{r}assets/img/{v["img"]}-1000.webp" srcset="{r}assets/img/{v["img"]}-480.webp 480w, {r}assets/img/{v["img"]}-1000.webp 1000w" sizes="(max-width:860px) 92vw, 780px" width="1000" height="625" fetchpriority="high" alt="{esc(v["name"])} {v["year"]}, vue avant trois quarts"><span class="gcount">1 / 3 photos</span></div>
  <div class="side"><img src="{r}assets/img/{v["img"]}-g2.webp" width="700" height="437" loading="lazy" alt="{esc(v["name"])}, détail de la face avant"><img src="{r}assets/img/{v["img"]}-g3.webp" width="700" height="437" loading="lazy" alt="{esc(v["name"])}, détail du profil"></div>
</div>'''
        else:
            g = f'<div class="gallery"><div class="main">{img_or_placeholder(v, r)}</div><div class="side"><div class="noimg">{CAR_SVG}</div><div class="noimg">{CAR_SVG}</div></div></div>'
        sub = ("Prix au départ de l'Europe · Rendu Douala / Yaoundé sur devis" if v["loc"] in ("fr", "transit")
               else f'Prix sur place à {v["city"]} · Véhicule visible sur rendez-vous')
        km = f'{v["km"]:,}'.replace(",", " ") + " km"
        locs = {"fr": "Europe · France", "cm": f'Cameroun · {v["city"]}', "transit": f'En transit vers {v["city"]}'}[v["loc"]]
        wa = wa_link(f'Bonjour KENALI, je suis intéressé(e) par la {v["name"]} {v["year"]} ({SITE}/vehicules/{v["slug"]}/).')
        share = wa_link(f'Regarde cette {v["name"]} {v["year"]} chez KENALI : {SITE}/vehicules/{v["slug"]}/')
        export = '<label class="opt"><span><input type="checkbox" data-opt="0"> Export vers le Cameroun</span><b>Sur devis</b></label>' if v["loc"] == "fr" else ""
        return f'''<div class="wrap">
<div class="v-head"><h1 class="h1">{esc(v["name"])}</h1><div class="badges">{badges(v)}</div></div>
{g}
<section class="v-box" data-fiche data-eur="{round(v["eur"])}">
  <div>
    <p class="v-price">{price_html(v, "pv")}</p>
    <p class="v-sub">{sub}</p>
    <p class="v-specs"><span>{v["year"]}</span><span>{v["fuel"]}</span><span>{v["box"]}</span><span>{km}</span></p>
    <div class="v-ctas">
      <a class="btn btn-n" href="{r}reserver/?v={v["slug"]}">Réserver ce véhicule</a>
      <a class="btn btn-wa" href="{wa}" rel="noopener" target="_blank">Échanger sur WhatsApp</a>
      <a class="btn btn-l" href="{r}rendez-vous/?v={v["slug"]}">Demander un essai</a>
    </div>
    <div class="v-actions"><a class="link-gold" href="{share}" rel="noopener" target="_blank">Partager l'annonce sur WhatsApp ↗</a>
      <button class="link-gold" type="button" data-fav="{v["slug"]}" aria-pressed="false">♡ Ajouter aux favoris</button></div>
  </div>
  <div>
    <span class="over">Options &amp; services</span>
    <label class="opt"><span><input type="checkbox" data-opt="350"> Livraison à domicile</span><b data-eur="350" data-xaf="{round(350*XAF)}" data-orig="EUR">+ 350 €</b></label>
    <label class="opt"><span><input type="checkbox" data-opt="190"> Préparation premium</span><b data-eur="190" data-xaf="{round(190*XAF)}" data-orig="EUR">+ 190 €</b></label>
    {export}
    <p class="v-total">Total avec options : <span data-total data-eur="{round(v["eur"])}" data-xaf="{round(v["xaf"])}" data-orig="{v["cur"]}">{eur(v["eur"]) if v["cur"]=="EUR" else xaf(v["xaf"])}</span></p>
  </div>
</section>
<h2 class="h3">Caractéristiques</h2>
<dl class="specs-grid">
  <div><dt>Année</dt><dd>{v["year"]}</dd></div><div><dt>Kilométrage</dt><dd>{km}</dd></div><div><dt>Carburant</dt><dd>{v["fuel"]}</dd></div><div><dt>Boîte</dt><dd>{v["box"]}</dd></div>
  <div><dt>Puissance</dt><dd>{v["hp"]} ch</dd></div><div><dt>Couleur</dt><dd>{v["color"]}</dd></div><div><dt>Localisation</dt><dd>{locs}</dd></div><div><dt>Historique</dt><dd>{v["hist"]}</dd></div>
</dl>
</div>'''
    return b

def vjson():
    return json.dumps({v["slug"]: {"name": v["name"], "year": v["year"], "fuel": v["fuel"], "km": v["km"], "loc": v["loc"], "city": v["city"],
                       "eur": round(v["eur"]), "xaf": round(v["xaf"]), "orig": v["cur"], "img": v["img"]} for v in V}, ensure_ascii=False)

def summary_block(r):
    v = V[1]
    return f'''<aside class="summary" aria-label="Véhicule sélectionné" data-summary>
  <div class="ph" data-s-img>{img_or_placeholder(v, r, sizes="(max-width:900px) 92vw, 400px")}</div>
  <h3 data-s-name>{v["name"]}</h3><p class="meta" data-s-meta>{meta_line(v)}</p>
  <p class="v-price" data-s-price>{price_html(v, "pv")}</p><span class="b b-ok" data-s-status>Disponible</span>
  <div class="lines" data-s-lines>
    <div><span>Véhicule</span><span data-l-veh></span></div>
    <div><span>Livraison</span><span data-l-liv></span></div>
    <div class="tot"><span>Total</span><span data-l-tot></span></div>
    <div class="dep"><span>Acompte à régler</span><span data-l-dep></span></div>
  </div>
</aside>'''

def reserver(r):
    return f'''<div class="wrap">
<div class="page-hd"><span class="over">Votre réservation</span><h1 class="h1">Réservez votre véhicule en toute confiance</h1>
<p class="lead">Une demande simple, avec validation humaine de l'acompte.</p></div>
<script type="application/json" id="vdata">{vjson()}</script>
<div class="form-grid">
<form class="kform" novalidate data-form="reservation" data-reserve>
  {HONEYPOT}<input type="hidden" name="vehicule" data-v-input>
  <div class="fstep"><h2><span class="num">01</span> Vos coordonnées</h2><div class="fields">{contact_fields()}</div></div>
  <div class="fstep"><h2><span class="num">02</span> Livraison ou retrait</h2><div class="radios" role="radiogroup" aria-label="Livraison ou retrait">
    <label class="radio"><input type="radio" name="livraison" value="retrait" checked> <span data-retrait-label>Retrait sur place (France)</span></label>
    <label class="radio"><input type="radio" name="livraison" value="domicile"> Livraison à domicile · + <span data-eur="350" data-xaf="{round(350*XAF)}" data-orig="EUR">350 €</span></label></div></div>
  <div class="fstep"><h2><span class="num">03</span> Acompte</h2>
    <div class="notice"><strong>Acompte demandé : <span data-eur="2000" data-xaf="{round(2000*XAF)}" data-orig="EUR">2 000 €</span></strong>Montant fixé par KENALI. Le véhicule vous est réservé 7 jours à réception de l'acompte.</div>
    <p class="small" style-hook>Comment souhaitez-vous régler l'acompte ?</p>
    <div class="radios" role="radiogroup" aria-label="Moyen de paiement de l'acompte">
      <label class="radio"><input type="radio" name="paiement" value="mobile-money" checked> Mobile Money</label>
      <label class="radio"><input type="radio" name="paiement" value="virement"> Virement bancaire</label>
      <label class="radio"><input type="radio" name="paiement" value="especes"> Espèces (sur place)</label></div>
  </div>
  {consent(r, cgv=True)}
  <p class="small">Aucun paiement en ligne. Après votre demande, notre équipe vous communique les instructions et valide la réception de l'acompte.</p>
  <div class="wnav"><button class="btn btn-n" type="submit">Envoyer ma demande <span aria-hidden="true">→</span></button></div>
</form>
{summary_block(r)}
</div>
{done("Demande envoyée", "Merci. Un conseiller KENALI vous contacte sur WhatsApp sous 24 h ouvrées pour confirmer la disponibilité et vous transmettre les instructions de paiement de l'acompte.", r, "vehicules/", "Retour au catalogue")}
</div>'''

def rdv(r):
    return f'''<div class="wrap">
<div class="page-hd"><span class="over">Prendre rendez-vous</span><h1 class="h1">Découvrez votre véhicule en personne.</h1>
<p class="lead">Choisissez un créneau, notre équipe confirmera votre visite.</p></div>
<script type="application/json" id="vdata">{vjson()}</script>
<div class="form-grid">
<form class="kform" novalidate data-form="rendez-vous" data-rdv>
  {HONEYPOT}<input type="hidden" name="vehicule" data-v-input>
  <div class="fstep"><h2>Choisissez une date</h2><div class="fields">{fld("date", "Date souhaitée", "date", full=True, err="Choisissez une date à partir de demain.")}</div></div>
  <div class="fstep"><h2>Créneaux disponibles</h2><div class="slots" role="radiogroup" aria-label="Créneau horaire">
    <label class="slot"><input type="radio" name="creneau" value="10:00" required><span>10:00</span></label>
    <label class="slot"><input type="radio" name="creneau" value="14:00"><span>14:00</span></label>
    <label class="slot"><input type="radio" name="creneau" value="16:00"><span>16:00</span></label></div>
    <p class="err small" data-slot-err hidden>Choisissez un créneau.</p></div>
  <div class="fstep"><h2>Vos coordonnées</h2><div class="fields">{contact_fields()}</div></div>
  {consent(r)}
  <div class="wnav"><button class="btn btn-n" type="submit">Demander ce rendez-vous <span aria-hidden="true">→</span></button></div>
</form>
{summary_block(r)}
</div>
{done("Demande de rendez-vous envoyée", "Nous vérifions la disponibilité du véhicule et vous confirmons le créneau sur WhatsApp.", r, "vehicules/", "Retour au catalogue")}
</div>'''

def importer(r):
    brands = [("", "Choisir…")] + [(b, b) for b in ["Toyota", "Mercedes", "Peugeot", "Volkswagen", "BMW", "Renault", "Hyundai", "Kia", "Audi", "Autre"]]
    return f'''<div class="wrap">
<div class="page-hd"><span class="over">Import automobile</span><h1 class="h1">Votre voiture idéale, sans les frontières.</h1>
<p class="lead">Décrivez votre projet. Nous trouvons votre véhicule en Europe, le vérifions et organisons sa livraison au Cameroun et dans plusieurs pays d'Afrique.</p></div>
<div class="split" id="etapes">
  <div class="navy-box"><span class="over">Un accompagnement de A à Z</span><h2>Vous choisissez.<br>Nous nous occupons du reste.</h2>
    <ol><li><b>01</b> Décrivez votre véhicule</li><li><b>02</b> Recevez un devis détaillé</li><li><b>03</b> Suivez l'achat et l'expédition</li></ol></div>
  <div class="photo"><img src="{r}assets/img/import-800.webp" srcset="{r}assets/img/import-800.webp 800w, {r}assets/img/import-1600.webp 1600w" sizes="(max-width:860px) 92vw, 590px" width="800" height="537" loading="lazy" alt="SUV blanc sur un quai de port à conteneurs, prêt à l'expédition"></div>
</div>
<section class="sec" id="devis">
<form class="kform" novalidate data-form="import" data-wizard>
  {HONEYPOT}
  <span class="over" data-wstep-label>Votre demande · Étape 1/4</span>
  <div class="steps-ind" aria-hidden="true"><i class="on"></i><i></i><i></i><i></i></div>
  <fieldset class="wstep" data-step="1"><legend class="sr-only">Étape 1 : le véhicule</legend><div class="fields">
    {sel("marque", "Marque", brands)}{fld("modele", "Modèle", extra='placeholder="ex. RAV4, Classe C…"')}
    {fld("budget", "Budget maximum (€)", "number", extra='min="2000" max="500000" step="500" inputmode="numeric" placeholder="ex. 20000"', err="Indiquez un budget entre 2 000 et 500 000 €.")}
    {sel("destination", "Destination de livraison", [("", "Choisir…"), ("Douala", "Cameroun · Douala"), ("Yaoundé", "Cameroun · Yaoundé"), ("Autre ville du Cameroun", "Cameroun · autre ville"), ("Autre pays d'Afrique", "Autre pays d'Afrique (à préciser à l'étape 2)")])}
  </div></fieldset>
  <fieldset class="wstep" data-step="2" hidden><legend class="sr-only">Étape 2 : vos critères</legend><div class="fields">
    {sel("annee", "Année minimum", [("", "Indifférent")] + [(str(y), str(y)) for y in range(2024, 2013, -1)], req=False)}
    {sel("km", "Kilométrage maximum", [("", "Indifférent"), ("50000", "50 000 km"), ("100000", "100 000 km"), ("150000", "150 000 km")], req=False)}
    {sel("carburant", "Carburant", [("", "Indifférent"), ("Essence", "Essence"), ("Diesel", "Diesel"), ("Hybride", "Hybride"), ("Électrique", "Électrique")], req=False)}
    {sel("boite", "Boîte", [("", "Indifférent"), ("Automatique", "Automatique"), ("Manuelle", "Manuelle")], req=False)}
    <div class="fld full"><label for="f-precisions">Précisions <span class="small">(facultatif)</span></label><textarea id="f-precisions" name="precisions" maxlength="1000" placeholder="Pays et ville de livraison si hors Cameroun, couleur, options, usage prévu…"></textarea></div>
  </div></fieldset>
  <fieldset class="wstep" data-step="3" hidden><legend class="sr-only">Étape 3 : vos coordonnées</legend><div class="fields">{contact_fields()}</div></fieldset>
  <fieldset class="wstep" data-step="4" hidden><legend class="sr-only">Étape 4 : vérification</legend>
    <dl class="recap" data-recap></dl>{consent(r)}</fieldset>
  <div class="wnav"><button class="btn btn-l" type="button" data-prev hidden>← Retour</button><button class="btn btn-n" type="button" data-next>Continuer vers les critères <span aria-hidden="true">→</span></button><button class="btn btn-n" type="submit" hidden data-submit>Envoyer ma demande de devis <span aria-hidden="true">→</span></button></div>
</form>
{done("Demande de devis envoyée", "Merci. Nous recherchons des véhicules correspondant à vos critères et vous envoyons un devis détaillé (achat, transport, dédouanement) sur WhatsApp.", r)}
</section>
</div>'''

RENT = [("SUV confort", "toyota-rav4", 49, "Toyota RAV4 ou équivalent, 5 places"),
        ("SUV compact", "peugeot-3008", 45, "Peugeot 3008 ou équivalent, 5 places"),
        ("Berline premium", "mercedes-classe-c", 69, "Mercedes Classe C ou équivalent")]
def location(r):
    cards = "".join(f'''<a class="card" href="#demande" data-rent="{n}"><div class="ph"><img src="{r}assets/img/{img}-480.webp" width="480" height="300" loading="lazy" alt="{esc(d)}"></div>
<div class="bd"><h3>{n}</h3><p class="meta">{d}</p><p class="price-y">À partir de <span data-eur="{p}" data-xaf="{round(p*XAF)}" data-orig="EUR">{p} €</span> / jour</p></div></a>''' for n, img, p, d in RENT)
    cities = [("", "Choisir…"), ("Douala", "Douala"), ("Yaoundé", "Yaoundé")]
    return f'''<div class="wrap">
<div class="page-hd"><span class="over">Location de véhicules</span><h1 class="h1">Prenez la route en toute liberté.</h1>
<p class="lead">Sélectionnez votre ville, vos dates et le véhicule adapté à votre séjour. Avec ou sans chauffeur.</p></div>
<div class="search-hero"><img src="{r}assets/img/location-1600.webp" srcset="{r}assets/img/location-800.webp 800w, {r}assets/img/location-1600.webp 1600w" sizes="(max-width:1240px) 94vw, 1150px" width="1600" height="893" fetchpriority="high" alt="SUV bleu sur une route côtière"></div>
<form class="search-bar" data-rent-search>
  {sel("ville", "Ville de départ", cities)}{fld("debut", "Date de début", "date")}{fld("fin", "Date de fin", "date", err="La date de fin doit suivre la date de début.")}
  <button class="btn btn-y" type="submit">Rechercher <span aria-hidden="true">→</span></button>
</form>
<section class="sec"><span class="over">Nos véhicules</span><h2 class="h2">Prêts pour votre prochain trajet</h2><div class="grid3" style-hook3>{cards}</div>
<p class="small" style-hook4>Tarifs indicatifs hors carburant, kilométrage et chauffeur. Prix exact confirmé à la réservation.</p></section>
<section id="demande" class="sec-sm reveal-sec">
<button class="btn btn-y btn-big" type="button" data-reveal="form-location" aria-expanded="false" aria-controls="form-location">Demander une location <span aria-hidden="true">→</span></button>
<form class="kform panel" novalidate data-form="location" id="form-location" hidden>
  <h2 class="h3 form-t">Demander une location</h2><p class="lead">Nous confirmons la disponibilité et le prix sous 24 h ouvrées.</p>
  {HONEYPOT}<div class="fields">
  {sel("categorie", "Catégorie", [("", "Choisir…")] + [(n, n) for n, *_ in RENT])}
  {sel("chauffeur", "Chauffeur", [("sans", "Sans chauffeur"), ("avec", "Avec chauffeur")])}
  {sel("ville2", "Ville de départ", cities)}<div></div>
  {fld("debut2", "Date de début de location", "date")}{fld("fin2", "Date de fin de location", "date", err="La date de fin doit suivre la date de début.")}
  {contact_fields()}</div>{consent(r)}
  <div class="wnav"><button class="btn btn-n" type="submit">Envoyer ma demande <span aria-hidden="true">→</span></button></div>
</form>
{done("Demande de location envoyée", "Merci. Nous vous confirmons la disponibilité, le prix et les modalités sur WhatsApp.", r)}
</section></div>'''

LOG = [("Appartement moderne", "Douala", "Dès <span data-eur=\"55\" data-xaf=\"36078\" data-orig=\"EUR\">55 €</span> / nuit", "2 chambres · climatisé · Wi-Fi"),
       ("Studio lumineux", "Yaoundé", "Prix sur demande", "1 pièce · idéal court séjour"),
       ("Appartement familial", "Douala", "Prix sur demande", "3 chambres · location longue durée")]
def logements(r):
    cards = "".join(f'''<a class="card" href="#demande" data-logement="{t} · {c}"><div class="ph"><img src="{r}assets/img/logement-800.webp" width="800" height="447" loading="lazy" alt="Salon lumineux avec vue, {t.lower()} à {c} (photo d'illustration)"></div>
<div class="bd"><h3>{t} · {c}</h3><p class="meta">{d}</p><p class="price-y">{p}</p></div></a>''' for t, c, p, d in LOG)
    return f'''<div class="wrap">
<div class="page-hd"><span class="over">Séjours et logements</span><h1 class="h1">Votre prochain chez-vous, où que vous soyez.</h1>
<p class="lead">Courts séjours et locations longue durée au Cameroun, sélectionnés pour votre confort.</p></div>
<div class="search-hero"><img src="{r}assets/img/logement-1600.webp" srcset="{r}assets/img/logement-800.webp 800w, {r}assets/img/logement-1600.webp 1600w" sizes="(max-width:1240px) 94vw, 1150px" width="1600" height="893" fetchpriority="high" alt="Grand salon lumineux avec baie vitrée et vue sur la ville"></div>
<form class="search-bar" data-logement-search>
  {sel("dest", "Destination", [("", "Choisir…"), ("Douala", "Douala"), ("Yaoundé", "Yaoundé")])}
  {sel("duree", "Durée", [("court", "Court séjour"), ("long", "Longue durée")])}
  {fld("voyageurs", "Voyageurs", "number", extra='min="1" max="12" value="2"')}
  <button class="btn btn-y" type="submit">Rechercher <span aria-hidden="true">→</span></button>
</form>
<section class="sec"><span class="over">Logements à découvrir</span><h2 class="h2">Notre sélection</h2><div class="grid3">{cards}</div></section>
<section class="sec-sm" id="villes"><span class="over">Nos villes</span><h2 class="h2">Douala et Yaoundé</h2>
<div class="cities" style-hook6><div class="city"><h3>Douala</h3><p>Capitale économique : logements proches des quartiers d'affaires et du port, pour les séjours pro comme pour les familles.</p></div>
<div class="city"><h3>Yaoundé</h3><p>Capitale politique : appartements et studios au calme, pour une visite en famille ou une mission de plusieurs mois.</p></div></div></section>
<section id="demande" class="sec-sm reveal-sec">
<button class="btn btn-y btn-big" type="button" data-reveal="form-logement" aria-expanded="false" aria-controls="form-logement">Demander un logement <span aria-hidden="true">→</span></button>
<form class="kform panel" novalidate data-form="logement" id="form-logement" hidden>
  <h2 class="h3 form-t">Demander un logement</h2><p class="lead">Dites-nous où, quand et pour combien de personnes : nous vous proposons des logements disponibles.</p>
  {HONEYPOT}<div class="fields">
  {sel("ville", "Ville", [("", "Choisir…"), ("Douala", "Douala"), ("Yaoundé", "Yaoundé")])}
  {sel("type", "Type de séjour", [("court", "Court séjour"), ("long", "Longue durée (plusieurs mois)")])}
  {fld("arrivee", "Date d'arrivée", "date")}{fld("depart", "Date de départ", "date", err="La date de départ doit suivre la date d'arrivée.")}
  {fld("voy", "Nombre de voyageurs", "number", extra='min="1" max="12" value="2"')}<div></div>
  <div class="fld full"><label for="f-msg">Votre recherche <span class="small">(facultatif)</span></label><textarea id="f-msg" name="message" maxlength="1000" placeholder="Quartier souhaité, nombre de chambres, budget…"></textarea></div>
  {contact_fields()}</div>{consent(r)}
  <div class="wnav"><button class="btn btn-n" type="submit">Envoyer ma demande <span aria-hidden="true">→</span></button></div>
</form>
{done("Demande envoyée", "Merci. Nous vous envoyons une sélection de logements disponibles sur WhatsApp.", r)}
</section></div>'''

FAQ = [("Comment fonctionne l'import d'un véhicule vers l'Afrique ?", "Vous décrivez le véhicule souhaité, nous vous envoyons un devis détaillé (prix, transport maritime, dédouanement, livraison). Après validation et versement d'un acompte, nous achetons le véhicule, l'expédions et vous tenons informé à chaque étape."),
       ("Combien de temps prend une importation ?", "Comptez généralement plusieurs semaines entre l'achat en Europe et l'arrivée au port de Douala, selon le départ des navires et les formalités. Le délai précis figure dans votre devis."),
       ("Comment se passe le paiement ?", "Aucun paiement n'est demandé en ligne. Un conseiller vous transmet les instructions : Mobile Money, virement bancaire ou espèces sur place. Chaque acompte est vérifié par notre équipe."),
       ("Puis-je voir le véhicule avant d'acheter ?", "Oui. Les véhicules disponibles en France ou au Cameroun se visitent sur rendez-vous. Vous pouvez aussi demander des photos et vidéos supplémentaires sur WhatsApp."),
       ("La location avec chauffeur est-elle possible ?", "Oui, à Douala et Yaoundé, pour une journée ou un séjour complet. Précisez-le dans votre demande de location.")]
def expertise(r):
    faq = "".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
    ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    EXPERTISE_LD.append(ld_faq)
    return f'''<div class="wrap">
<div class="page-hd"><span class="over">Notre expertise</span><h1 class="h1">Un pont fiable entre l'Europe et l'Afrique.</h1>
<p class="lead">KENALI Services accompagne particuliers et professionnels pour acheter, importer ou louer une voiture, et pour trouver un logement au Cameroun.</p></div>
<div class="vals">
  <div class="panel"><h3>Des véhicules documentés</h3><p>Historique, kilométrage et photos détaillées pour chaque annonce. Ce que vous voyez est ce que vous recevez.</p></div>
  <div class="panel"><h3>Un suivi transparent</h3><p>Devis détaillé, étapes annoncées, documents partagés : vous savez toujours où en est votre projet.</p></div>
  <div class="panel"><h3>Une équipe joignable</h3><p>Une équipe en France et au Cameroun, joignable sur WhatsApp, qui parle votre langue.</p></div>
</div>
<section class="sec" id="faq"><span class="over">Questions fréquentes</span><h2 class="h2">FAQ</h2><div style-hook7>{faq}</div></section>
<section class="sec-sm" id="contact"><div class="contact-grid">
  <div><span class="over">Contact</span><h2 class="h2">Parlons de votre projet.</h2>
    <ul class="clist"><li><b>WhatsApp</b><a href="{wa_link("Bonjour KENALI, j'aimerais parler de mon projet.")}" rel="noopener" target="_blank">Nous écrire</a></li><li><b>E-mail</b>{EMAIL}</li><li><b>Téléphone</b>{PHONE}</li><li><b>France</b>{ADDR_FR}</li><li><b>Cameroun</b>Douala / Yaoundé</li></ul></div>
  <div><form class="kform panel" novalidate data-form="contact">{HONEYPOT}<div class="fields">{contact_fields()}
    {sel("sujet", "Sujet", [("", "Choisir…"), ("achat", "Acheter un véhicule"), ("import", "Importer un véhicule"), ("location", "Louer un véhicule"), ("logement", "Logement"), ("autre", "Autre")], full=True)}
    <div class="fld full"><label for="f-message">Message</label><textarea id="f-message" name="message" required minlength="10" maxlength="2000"></textarea><p class="err">Votre message doit contenir au moins 10 caractères.</p></div></div>
    {consent(r)}<div class="wnav"><button class="btn btn-n" type="submit">Envoyer <span aria-hidden="true">→</span></button></div></form>
    {done("Message envoyé", "Merci, nous vous répondons sous 24 h ouvrées.", r)}</div>
</div></section></div>'''
EXPERTISE_LD = []

def espace(r):
    return f'''<div class="wrap center-box"><span class="over">Espace personnel</span><h1 class="h1">Mon espace arrive bientôt.</h1>
<p>Vous pourrez y retrouver vos demandes, vos réservations et le suivi de vos imports étape par étape.</p>
<p id="suivi">En attendant, pour suivre une commande, envoyez votre numéro de dossier sur WhatsApp : nous vous répondons avec l'état actuel.</p>
<div class="ctas"><a class="btn btn-wa" href="{wa_link("Bonjour KENALI, je souhaite suivre mon dossier n° ")}" rel="noopener" target="_blank">Suivre ma commande sur WhatsApp</a><a class="btn btn-l" href="{r}">Retour à l'accueil</a></div></div>'''

def legal(title, html_body):
    def b(r): return f'<div class="wrap"><div class="page-hd"><h1 class="h1">{title}</h1></div><div class="prose panel">{html_body}</div></div>'
    return b

T = '<span class="todo">'  # marque une info à fournir
MENTIONS = f'''<p>Le présent site est édité conformément à l'article 6 de la loi n° 2004-575 du 21 juin 2004 pour la confiance dans l'économie numérique (LCEN).</p>
<h2>Éditeur</h2><ul><li>Raison sociale : KENALI Services</li><li>Forme juridique et capital : {T}[à compléter]</span></li><li>Siège social : {T}[adresse en France]</span></li>
<li>Immatriculation : {T}[RCS ville + n° SIREN]</span></li><li>N° de TVA intracommunautaire : {T}[à compléter]</span></li><li>Directeur de la publication : {T}[nom du dirigeant]</span></li>
<li>Contact : {EMAIL} · {PHONE}</li></ul>
<h2>Hébergement</h2><p>{T}[Hébergeur du site définitif : nom, adresse, téléphone]</span>. La présente démonstration est hébergée par GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p>
<h2>Propriété intellectuelle</h2><p>Les textes, logos et visuels de ce site sont la propriété de KENALI Services ou de leurs auteurs. Toute reproduction sans autorisation est interdite.</p>
<h2>Médiation de la consommation</h2><p>Conformément à l'article L. 612-1 du Code de la consommation, le client consommateur peut recourir gratuitement au médiateur : {T}[nom et coordonnées du médiateur]</span>.</p>'''
CONFID = f'''<p>Dernière mise à jour : 11 décembre 2026. {T}[Texte provisoire à faire valider]</span></p>
<h2>Responsable du traitement</h2><p>KENALI Services, {T}[adresse]</span>, {EMAIL}.</p>
<h2>Données collectées</h2><p>Via les formulaires (réservation, essai, import, location, logement, contact) : nom, téléphone WhatsApp, e-mail, détails de votre demande. Aucune donnée bancaire n'est collectée sur le site.</p>
<h2>Finalités et bases légales</h2><ul><li>Répondre à votre demande et préparer un devis ou une réservation : mesures précontractuelles (art. 6.1.b RGPD).</li><li>Mesure d'audience : votre consentement (art. 6.1.a), uniquement si vous l'acceptez.</li><li>Obligations comptables et légales : obligation légale (art. 6.1.c).</li></ul>
<h2>Destinataires et transferts</h2><p>Vos données sont traitées par l'équipe KENALI en France et au Cameroun. Le Cameroun ne bénéficie pas d'une décision d'adéquation : ces transferts sont encadrés par des clauses contractuelles types de la Commission européenne. Les échanges sur WhatsApp sont soumis aux conditions de WhatsApp (Meta).</p>
<h2>Durées de conservation</h2><p>Demandes sans suite : 3 ans après le dernier contact. Clients : durée de la relation, puis archivage 10 ans pour les pièces comptables.</p>
<h2>Vos droits</h2><p>Accès, rectification, effacement, opposition, limitation, portabilité et retrait du consentement : écrivez à {EMAIL}. Vous pouvez saisir la CNIL (cnil.fr).</p>'''
COOKIES = '''<p>Le site utilise le stockage local de votre navigateur uniquement pour retenir vos choix (devise affichée, favoris, consentement aux cookies). Ces éléments sont nécessaires et ne vous suivent pas.</p>
<h2>Mesure d'audience</h2><p>Un outil de mesure d'audience n'est chargé que si vous l'acceptez dans le bandeau. Vous pouvez changer d'avis à tout moment avec le lien « Gérer les cookies » en bas de chaque page. Votre choix est conservé 6 mois.</p>
<h2>Liens WhatsApp</h2><p>Les boutons WhatsApp sont de simples liens : rien n'est chargé depuis WhatsApp tant que vous ne cliquez pas.</p>'''
CGV = f'''<p>{T}[Modèle provisoire : à faire relire par un juriste avant toute mise en ligne.]</span></p>
<h2>1. Objet</h2><p>Les présentes conditions encadrent les ventes de véhicules, les prestations d'import sur commande, la location de véhicules et la mise en relation pour des logements proposés par KENALI Services.</p>
<h2>2. Réservation et acompte</h2><p>La réservation d'un véhicule devient effective à réception d'un acompte dont le montant est indiqué sur la demande. Le véhicule est réservé 7 jours à compter de cette réception. Les modalités de remboursement de l'acompte sont : {T}[à définir]</span>.</p>
<h2>3. Import sur commande</h2><p>Chaque import fait l'objet d'un devis détaillé (prix du véhicule, transport, frais portuaires, dédouanement, livraison). Les délais indiqués sont estimatifs.</p>
<h2>4. Droit de rétractation</h2><p>Pour les contrats conclus à distance avec un consommateur, un délai de rétractation de 14 jours s'applique dans les conditions des articles L. 221-18 et suivants du Code de la consommation, sauf exceptions légales (biens fabriqués ou commandés selon les spécifications du client).</p>
<h2>5. Location</h2><p>Conditions de location (âge minimum, permis, caution, assurance, kilométrage) : {T}[à compléter]</span>.</p>
<h2>6. Litiges</h2><p>Droit français. Avant toute action, le client peut recourir au médiateur de la consommation indiqué dans les mentions légales.</p>'''

def notfound(r):
    return f'''<div class="wrap center-box"><p class="big">404</p><h1 class="h1">Cette page a pris une autre route.</h1>
<p>La page demandée n'existe pas ou a été déplacée. Le véhicule a peut-être déjà trouvé preneur.</p>
<div class="ctas"><a class="btn btn-y" href="{r}vehicules/">Voir les véhicules</a><a class="btn btn-l" href="{r}">Retour à l'accueil</a></div></div>'''

# ================================================================= Génération
def build():
    page("index.html", "KENALI Services · Voitures et logements, Europe ↔ Cameroun",
         "Achetez une voiture en Europe, importez-la vers l'Afrique, louez une voiture ou un logement meublé au Cameroun. Accompagnement personnalisé et équipe joignable sur WhatsApp.",
         home, logo="logo", ld=[ORG])
    page("vehicules/index.html", "Voitures d'occasion en France et au Cameroun · KENALI",
         "Catalogue de véhicules d'occasion disponibles en France, à Douala et à Yaoundé : SUV, berlines, citadines. Prix en euros ou en FCFA.",
         catalogue, active="vehicules/", logo="logo-auto", ld=[crumbs_ld([("Catalogue", "vehicules/")])])
    for v in V:
        TRAILS[f'vehicules/{v["slug"]}/index.html'] = [BUY, (v["name"], None)]
        km = f'{v["km"]:,}'.replace(",", " ")
        prc = eur(v["eur"]) if v["cur"] == "EUR" else xaf(v["xaf"])
        ld = [{"@context": "https://schema.org", "@type": "Car", "name": f'{v["name"]} {v["year"]}', "brand": {"@type": "Brand", "name": v["brand"]},
               "model": v["model"], "vehicleModelDate": str(v["year"]), "fuelType": v["fuel"], "vehicleTransmission": v["box"], "color": v["color"],
               "mileageFromOdometer": {"@type": "QuantitativeValue", "value": v["km"], "unitCode": "KMT"},
               **({"image": f'{SITE}/assets/img/{v["img"]}-1000.webp'} if v["img"] else {}),
               "offers": {"@type": "Offer", "price": round(v["eur"]) if v["cur"] == "EUR" else round(v["xaf"]), "priceCurrency": v["cur"],
                          "availability": "https://schema.org/InStock" if v["status"] == "ok" else "https://schema.org/PreOrder", "seller": {"@type": "Organization", "name": "KENALI Services"}}},
              crumbs_ld([("Catalogue", "vehicules/"), (v["name"], f'vehicules/{v["slug"]}/')])]
        page(f'vehicules/{v["slug"]}/index.html', f'{v["name"]} {v["year"]}, {km} km · KENALI'[:65],
             f'{v["name"]} {v["year"]}, {v["fuel"].lower()}, {v["box"].lower()}, {km} km, {prc}. Réservation avec acompte, essai sur rendez-vous, export vers le Cameroun sur devis.',
             fiche_body(v), active="vehicules/", logo="logo-auto", ld=ld,
             wa_text=f'Bonjour KENALI, je suis intéressé(e) par la {v["name"]} {v["year"]}.')
    page("reserver/index.html", "Réserver un véhicule · KENALI Services", "Réservez votre véhicule en ligne : vos coordonnées, livraison ou retrait, acompte réglé par Mobile Money, virement ou espèces après validation par notre équipe.", reserver, active="vehicules/", logo="logo-auto")
    page("rendez-vous/index.html", "Demander un essai · KENALI Services", "Prenez rendez-vous pour voir et essayer un véhicule KENALI en France ou au Cameroun. Choisissez une date et un créneau, nous confirmons sur WhatsApp.", rdv, active="vehicules/", logo="logo-auto")
    page("import/index.html", "Importer une voiture d'Europe en Afrique · KENALI",
         "Import de voiture d'Europe sur commande vers le Cameroun et plusieurs pays d'Afrique : décrivez votre modèle, recevez un devis détaillé, suivez l'achat et l'expédition.", importer, active="import/", logo="logo-export",
         ld=[{"@context": "https://schema.org", "@type": "Service", "name": "Import de véhicules sur commande", "provider": {"@type": "Organization", "name": "KENALI Services"}, "areaServed": ["CM", "Afrique"]}])
    page("location/index.html", "Location de voiture à Douala et Yaoundé · KENALI",
         "Louez une voiture avec ou sans chauffeur à Douala et Yaoundé : SUV, berlines, dès 45 € par jour. Demande simple, confirmation sous 24 h.", location, active="location/", logo="logo-auto")
    page("logements/index.html", "Appartements et studios à Douala, Yaoundé · KENALI",
         "Logements meublés en courte et longue durée à Douala et Yaoundé : appartements et studios sélectionnés pour votre confort.", logements, active="logements/", logo="logo-immo")
    EXPERTISE_LD.clear(); body = expertise("../")
    page("expertise/index.html", "Qui sommes-nous · KENALI Services",
         "KENALI Services, un pont fiable entre l'Europe et l'Afrique pour vos voitures et logements : notre façon de travailler, FAQ et contact.", lambda r: body, active="expertise/", ld=[ORG] + EXPERTISE_LD)
    page("espace/index.html", "Mon espace · KENALI Services", "Votre espace personnel KENALI : demandes, réservations et suivi d'import. Bientôt disponible.", espace)
    page("mentions-legales/index.html", "Mentions légales · KENALI Services", "Mentions légales du site KENALI Services : éditeur, hébergeur, propriété intellectuelle et médiation.", legal("Mentions légales", MENTIONS))
    page("confidentialite/index.html", "Politique de confidentialité · KENALI Services", "Comment KENALI Services collecte et protège vos données personnelles, et comment exercer vos droits RGPD.", legal("Politique de confidentialité", CONFID))
    page("cookies/index.html", "Cookies · KENALI Services", "Les cookies et traceurs utilisés sur le site KENALI Services et comment gérer vos choix.", legal("Cookies", COOKIES))
    page("cgv/index.html", "Conditions générales de vente · KENALI Services", "Conditions générales de vente de KENALI Services : réservation, acompte, import, location, rétractation.", legal("Conditions générales de vente", CGV))
    # 404 : servie à n'importe quelle profondeur → chemins absolus via BASE
    global header_r
    page("404.html", "Page introuvable · KENALI Services", "Cette page n'existe pas ou a été déplacée.", lambda r: notfound(BASE), depth=0)
    p404 = ROOT / "404.html"; s = p404.read_text(encoding="utf-8")
    for a in ('href="', 'src="'):
        s = s.replace(a + "assets/", a + BASE + "assets/").replace(a + "favicon", a + BASE + "favicon").replace(a + "apple-touch", a + BASE + "apple-touch").replace(a + "site.webmanifest", a + BASE + "site.webmanifest")
        for _, h in NAV + [("", "espace/"), ("", "mentions-legales/"), ("", "cgv/"), ("", "confidentialite/"), ("", "cookies/"), ("", "rendez-vous/")]:
            s = s.replace(a + h, a + BASE + h)
    s = s.replace('href="" ', f'href="{BASE}" ').replace('href="">', f'href="{BASE}">').replace('href="vehicules/?favoris', f'href="{BASE}vehicules/?favoris')
    s = s.replace('href="import/#', f'href="{BASE}import/#').replace('href="logements/?', f'href="{BASE}logements/?').replace('href="logements/#', f'href="{BASE}logements/#').replace('href="espace/#', f'href="{BASE}espace/#').replace('href="expertise/#', f'href="{BASE}expertise/#')
    p404.write_text(s, encoding="utf-8")
    PAGES.remove("404.html")

    # robots, sitemap, manifest
    (ROOT / "robots.txt").write_text("# Démo privée : aucune indexation.\nUser-agent: *\nDisallow: /\n\n# Site définitif : remplacer par\n# User-agent: *\n# Allow: /\n# Sitemap: " + SITE + "/sitemap.xml\n", encoding="utf-8")
    urls = "".join(f"<url><loc>{SITE}/{p.replace('index.html','')}</loc><lastmod>2026-12-11</lastmod></url>" for p in PAGES)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    (ROOT / "site.webmanifest").write_text(json.dumps({"name": "KENALI Services", "short_name": "KENALI", "icons": [{"src": "assets/img/fav-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "assets/img/fav-512.png", "sizes": "512x512", "type": "image/png"}], "theme_color": "#0B2454", "background_color": "#ffffff", "display": "standalone"}), encoding="utf-8")
    (ROOT / ".nojekyll").write_text("")
    # Nettoyage des marqueurs de développement
    for p in ROOT.rglob("*.html"):
        s = p.read_text(encoding="utf-8")
        for k in [" style-hook7", " style-hook6", " style-hook5", " style-hook4", " style-hook3", " style-hook2", " style-hook"]:
            s = s.replace(k, "")
        p.write_text(s, encoding="utf-8")
    print(f"{len(PAGES)+1} pages générées dans {ROOT}")

build()
