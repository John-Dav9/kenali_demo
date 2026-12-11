// Captures + contrôles automatiques (QA). Usage : node shots.js http://localhost:8091 OUTDIR
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const B = process.argv[2] || 'http://localhost:8091', OUT = (process.argv[3] || '/tmp/kenali/shots') + '/';
require('fs').mkdirSync(OUT, { recursive: true });
(async () => {
  const br = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const rep = { external: [], errors: [], noAlt: [], links: new Set(), ovf: [] };
  const D = { viewport: { width: 1440, height: 900 } }, M = { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true };
  async function shot(name, url, ctxo, { consent = true, full = true, action } = {}) {
    const ctx = await br.newContext(ctxo); const p = await ctx.newPage();
    p.on('request', r => { const u = r.url(); if (!u.startsWith(B) && !u.startsWith('data:')) rep.external.push(name + ' ' + u); });
    p.on('console', m => { if (m.type() === 'error') rep.errors.push(name + ' ' + m.text()); });
    p.on('pageerror', e => rep.errors.push(name + ' ' + e.message));
    await p.goto(B + '/', { waitUntil: 'domcontentloaded' });
    await p.evaluate(c => { localStorage.clear(); if (c) localStorage.setItem('kenali_consent_v1', JSON.stringify({ analytics: false, t: Date.now() })); }, consent);
    await p.goto(B + url, { waitUntil: 'networkidle' });
    if (action) await action(p);
    await p.evaluate(async () => { document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager'); for (let y = 0; y < document.body.scrollHeight; y += 500) { scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); } scrollTo(0, 0); });
    await p.waitForTimeout(400);
    const info = await p.evaluate(() => ({ noAlt: [...document.images].filter(i => !i.hasAttribute('alt')).map(i => i.src), links: [...document.querySelectorAll('a[href]')].map(a => a.href), ovf: document.documentElement.scrollWidth > innerWidth }));
    info.noAlt.forEach(s => rep.noAlt.push(name + ' ' + s)); info.links.forEach(l => rep.links.add(l)); if (info.ovf) rep.ovf.push(name);
    await p.screenshot({ path: OUT + name + '.png', fullPage: full }); await ctx.close();
  }
  const pages = [['accueil', '/'], ['catalogue', '/vehicules/'], ['fiche', '/vehicules/toyota-rav4-hybrid/'], ['fiche-sansphoto', '/vehicules/bmw-x3-xdrive/'], ['reserver', '/reserver/?v=toyota-rav4-hybrid'], ['rdv', '/rendez-vous/?v=mercedes-classe-c'], ['import', '/import/'], ['location', '/location/'], ['logements', '/logements/'], ['expertise', '/expertise/'], ['espace', '/espace/'], ['mentions', '/mentions-legales/'], ['404', '/nimporte/quoi/']];
  for (const [n, u] of pages) { await shot('d-' + n, u, D); await shot('m-' + n, u, M); }
  await shot('d-cookies', '/', D, { consent: false, full: false });
  await shot('m-cookies', '/', M, { consent: false, full: false });
  await shot('m-menu', '/', M, { full: false, action: async p => p.click('.burger') });
  await shot('d-catalogue-fcfa', '/vehicules/?loc=cm', D, { action: async p => { await p.click('.hd [data-cur-toggle]'); } });
  await shot('d-import-etape4', '/import/', D, { action: async p => {
    await p.selectOption('#f-marque', 'Toyota'); await p.fill('#f-modele', 'RAV4'); await p.fill('#f-budget', '25000'); await p.selectOption('#f-destination', 'Douala');
    await p.click('[data-next]'); await p.click('[data-next]'); await p.fill('#f-nom', 'Test Panel'); await p.fill('#f-tel', '+237 6 99 00 00 00'); await p.fill('#f-email', 'test@example.com'); await p.click('[data-next]'); } });
  await shot('d-reserver-erreurs', '/reserver/?v=peugeot-3008-gt', D, { action: async p => { await p.click('[data-reserve] button[type=submit]'); } });
  await shot('d-reserver-ok', '/reserver/?v=renault-captur', D, { action: async p => { await p.waitForTimeout(3100); await p.fill('#f-nom', 'Test'); await p.fill('#f-tel', '+33 6 00 00 00 00'); await p.fill('#f-email', 'a@b.fr'); await p.check('[name=rgpd]'); await p.click('[data-reserve] button[type=submit]'); } });
  // Liens internes
  const broken = [];
  for (const l of rep.links) { if (!l.startsWith(B)) continue; const u = l.split('#')[0]; const r = await (await br.newContext()).request.get(u); if (r.status() >= 400) broken.push(u + ' ' + r.status()); }
  await br.close();
  console.log(JSON.stringify({ external: [...new Set(rep.external)], errors: rep.errors, noAlt: rep.noAlt, overflow: rep.ovf, broken, liensExternes: [...rep.links].filter(l => !l.startsWith(B)).map(l => l.split('?')[0]).filter((v, i, a) => a.indexOf(v) === i) }, null, 1));
})();
