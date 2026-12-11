# KENALI Services · site d'achat, d'import et de location de voitures entre l'Europe et l'Afrique (prototype)

> **Démo non officielle.** Ce dépôt est un prototype réalisé de ma propre initiative comme proposition de site pour KENALI Services. Il n'a pas été commandé et ne représente pas l'entreprise. Véhicules, prix et coordonnées sont fictifs ou provisoires (les valeurs à fournir sont entre crochets). **Aucune donnée saisie dans les formulaires n'est envoyée.** La démo est exclue des moteurs de recherche (`noindex` + `robots.txt`).

**Démo en ligne :** https://john-dav9.github.io/kenali_demo/

![Accueil, version bureau](docs/captures/accueil-desktop.webp)

<p align="center">
  <img src="docs/captures/accueil-mobile.webp" width="230" alt="Accueil sur mobile avec les quatre services en icônes">
  <img src="docs/captures/fiche-mobile.webp" width="230" alt="Fiche véhicule sur mobile">
  <img src="docs/captures/cookies-mobile.webp" width="230" alt="Bandeau de consentement aux cookies sur mobile">
</p>

## Le projet en bref

KENALI Services travaille entre la France et le Cameroun sur quatre activités :

1. **acheter** une voiture d'occasion sélectionnée en Europe ;
2. **importer** une voiture sur commande vers le Cameroun et d'autres pays d'Afrique ;
3. **louer** une voiture à Douala ou Yaoundé, avec ou sans chauffeur ;
4. **se loger** dans un appartement ou une maison meublés pour un court séjour au Cameroun.

Le défi : présenter quatre métiers à deux publics (diaspora en Europe, clients sur place) dans deux devises, avec un parcours clair qui mène chaque visiteur à une demande concrète (réservation, devis, essai ou contact WhatsApp).

Cette démo couvre **la partie publique** du site, soit 20 pages cliquables. L'espace client et le back-office (suivi des demandes et des imports, gestion du catalogue) sont prévus pour une deuxième phase, avec une vraie application côté serveur.

## Fonctionnalités

- **Catalogue filtrable** : localisation (Europe, Cameroun, en transit), marque, budget, carburant, recherche libre et tri ; filtres pré-remplis depuis l'URL (liens de l'accueil, favoris).
- **Fiches véhicules** : galerie, caractéristiques, options avec total recalculé, badges de disponibilité, véhicules sans photo gérés proprement (« Photos à venir »).
- **Double devise EUR / FCFA** : prix affichés dans leur devise d'origine, bascule globale vers l'autre devise (parité fixe 1 € = 655,957 FCFA), choix mémorisé.
- **Favoris** enregistrés dans le navigateur.
- **Parcours de demande** : réservation avec acompte (récapitulatif du véhicule choisi), rendez-vous d'essai, **devis d'import en 4 étapes**, demandes de location de voiture et de logement avec dates d'arrivée et de départ (contrôle fin > début, pas de date passée).
- **Formulaires** : validation côté client avec messages d'erreur accessibles, anti-spam (champ piège + délai minimal d'envoi). Sur le site réel : validation serveur et Cloudflare Turnstile.
- **Navigation** : barre « Retour » + fil d'Ariane sur toutes les pages intérieures (fixe sur mobile), menu mobile, bouton WhatsApp flottant avec message prérempli selon la page.
- Pages légales (mentions, confidentialité, CGV, cookies) et page 404 personnalisée.

| Catalogue | Import sur commande |
|---|---|
| ![Catalogue de véhicules](docs/captures/catalogue-desktop.webp) | ![Page import sur commande](docs/captures/import-desktop.webp) |

## Stack et choix techniques

| Sujet | Choix | Pourquoi |
|---|---|---|
| Génération | **Générateur Python** sans dépendance (`source/build.py`) : données des véhicules, gabarits, SEO et JSON-LD → 20 pages HTML | Une seule source pour les contenus, pages statiques ultra-rapides, aucun serveur pour la démo |
| Front | HTML sémantique, **CSS et JavaScript sans framework** (~450 lignes de CSS, ~250 de JS) | Léger, lisible, rien à mettre à jour |
| Typographie | Inter auto-hébergée (WOFF2, licence OFL) | Pas d'appel à Google Fonts (RGPD et performance) |
| Images | WebP en deux tailles (`srcset`), dimensions déclarées, lazy loading | Pas de décalage de mise en page (CLS = 0) |
| Stockage local | `localStorage` pour la devise, les favoris et le consentement | Aucun cookie de suivi nécessaire |
| Hébergement de la démo | GitHub Pages | Partage simple d'un prototype statique |

Pour la version réelle, l'idée est de garder ce front et d'y brancher un back-office (catalogue, demandes, suivi des imports) avec envoi des formulaires côté serveur.

## Qualité : ce qui a été mesuré

Mesures faites le 11/12/2026 sur la démo servie en local (Lighthouse 12, profil mobile simulé et profil bureau), puis audit axe-core (règles WCAG 2.0/2.1/2.2 A et AA) sur les 20 pages, en 390 px et 1366 px.

| Page | Performance mobile | Performance bureau | Accessibilité | Bonnes pratiques |
|---|---|---|---|---|
| Accueil | 99 | 100 | 100 | 100 |
| Catalogue | 99 | 100 | 98–99 | 100 |

- CLS mesuré à 0 sur les deux pages. LCP mobile ≈ 2 s en profil 4G simulé.
- Le score SEO de Lighthouse est bas **par choix** : la démo est en `noindex`.
- Points connus relevés par les audits : ordre des titres à revoir sur le catalogue, nom accessible de l'icône « Logement » sur mobile, contraste du grand « 404 » décoratif jaune.

## Accessibilité

- Contrastes WCAG AA : le jaune de la charte a été assombri pour les petits surtitres (`#846300`) afin d'atteindre le ratio requis.
- Navigation au clavier, focus visible, menu mobile avec `aria-expanded`, fermeture par Échap.
- Erreurs de formulaire liées aux champs (`aria-invalid`, `aria-describedby`), libellés explicites, textes alternatifs sur toutes les images.

## SEO (prévu pour le site réel)

- Titre et méta-description uniques par page, Open Graph et Twitter Card, `sitemap.xml`, favicons et manifeste.
- Données structurées **JSON-LD** : `AutoDealer` (organisation), `Car` + `Offer` sur chaque fiche véhicule, `FAQPage`, `Service`, `BreadcrumbList` sur les pages intérieures.
- Titres de pages orientés recherche : « Acheter une voiture en Europe », « Importer une voiture vers l'Afrique », « Louer une voiture au Cameroun », « Logements meublés au Cameroun ».

## RGPD et sécurité

- Bandeau de consentement : aucune mesure d'audience avant accord, choix modifiable depuis le pied de page.
- **Content Security Policy** stricte : tout est servi depuis le site lui-même, aucun script inline, aucun appel à un service tiers.
- Aucune clé secrète dans le front. Les formulaires de la démo n'envoient rien ; le site réel prévoit validation serveur, Turnstile et en-têtes HTTP de sécurité (HTTPS + HSTS).

## Structure du dépôt

```
.
├── index.html, vehicules/, import/, location/, logements/…  # pages générées (servies par GitHub Pages)
├── assets/
│   ├── css/style.css        # styles écrits à la main
│   ├── js/app.js            # interactions (catalogue, devise, formulaires, consentement…)
│   ├── img/                 # images WebP, logos, favicons
│   └── fonts/               # Inter (OFL)
├── source/
│   ├── build.py             # générateur : données, gabarits, SEO, JSON-LD
│   └── qa-captures.js       # script Playwright : captures + contrôles (liens, alt, erreurs console)
└── docs/captures/           # captures utilisées dans ce README
```

## Lancer en local

```bash
git clone https://github.com/John-Dav9/kenali_demo.git
cd kenali_demo
python3 -m http.server 8000
# puis ouvrir http://localhost:8000/
```

Régénérer les pages après une modification des données ou des gabarits :

```bash
python3 source/build.py /kenali_demo/   # chemin de publication (utilisé par la page 404)
```

## Mon rôle

J'ai porté ce projet comme chef de projet, designer et développeur, en travaillant avec une équipe d'agents IA (Claude Code) organisée comme une petite agence web : UX, rédaction, SEO, développement, sécurité, tests QA et panel d'utilisateurs tests.

- **Design :** j'ai conçu la maquette Figma (22 écrans bureau et mobile), qui a servi de référence pour l'intégration.
- **Produit :** choix du périmètre de la première démo (partie publique), arbitrages de parcours (icônes de services dans l'en-tête, barre Retour fixe sur mobile, formulaires qui s'ouvrent à la demande, dates de début et de fin).
- **Développement et revue :** générateur statique, intégration responsive, publication sur GitHub Pages, relecture et tests sur mobile.

## Prochaines étapes

- Récupérer les vraies informations de l'entreprise (coordonnées, mentions légales, conditions de l'acompte).
- Corriger les trois points relevés par les audits.
- Phase 2 : espace client (suivi des demandes et des imports), back-office, envoi des formulaires côté serveur, notifications WhatsApp.

---

## English summary

**KENALI Services** is an unofficial website prototype for a company that sells used cars from Europe, imports cars to Africa, and rents cars and furnished apartments in Cameroon. Built on my own initiative as a proposal; vehicles, prices and contact details are placeholders, and no form data is sent.

- **Live demo:** https://john-dav9.github.io/kenali_demo/
- **Stack:** dependency-free Python static site generator, vanilla HTML/CSS/JS (no framework), self-hosted Inter font, responsive WebP images, GitHub Pages.
- **Features:** filterable car catalogue, vehicle pages with options and live total, EUR/FCFA currency switch, favourites, deposit booking, test-drive booking, 4-step import quote wizard, car and apartment rental requests with date validation, accessible client-side validation with anti-spam, back bar and breadcrumbs, GDPR consent banner.
- **Quality (Lighthouse 12, measured locally on 11 Dec 2026):** performance 99 mobile / 100 desktop, accessibility 98–100, best practices 100, CLS 0.
- **SEO:** JSON-LD `AutoDealer`, `Car` + `Offer`, `FAQPage`, `BreadcrumbList`; strict CSP with no third-party calls.
- **My role:** I designed the Figma mockup (22 screens) and led the project as product owner and developer, working with a team of AI agents (Claude Code) organised as a small web agency.
