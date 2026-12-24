// node sursa/build.mjs  →  fiecare continut/*.md devine o pagină în site/
import { readFileSync, writeFileSync, readdirSync, mkdirSync, existsSync, cpSync, rmSync } from 'node:fs';
import { marked } from 'marked';
import katex from 'katex';
import { desen } from './desen.mjs';
import { FIG } from './figuri.mjs';

const rad = new URL('..', import.meta.url);
const cit = p => readFileSync(new URL(p, rad), 'utf8');
// stilul și fonturile formulelor intră în pagină, ca să meargă și fără internet
const kcss = cit('node_modules/katex/dist/katex.min.css').replace(/src:url\(fonts\/([\w-]+)\.woff2\)[^;}]*/g, (_, f) =>
  `src:url(data:font/woff2;base64,${readFileSync(new URL(`node_modules/katex/dist/fonts/${f}.woff2`, rad)).toString('base64')}) format("woff2")`);
const stil = cit('sursa/stil.css'), cod = cit('sursa/demo.js') + '\n' + cit('sursa/demo-stem.js');
const DEMO = JSON.parse(cit('sursa/demo.json'));
const grupuri = JSON.parse(cit('sursa/subiecte.json'));
const meta = grupuri.flatMap((g, i) => g.parti.map(p => ({ ...p, g: i })));
const nume = meta.map(m => m.slug).filter(s => existsSync(new URL(`continut/${s}.md`, rad)));
for (const f of readdirSync(new URL('continut/', rad))) if (f.endsWith('.md') && !nume.includes(f.slice(0, -3))) console.error('lipsește din subiecte.json:', f);
const inLucru = existsSync(new URL('sursa/in-lucru.json', rad)) ? JSON.parse(cit('sursa/in-lucru.json')) : {};
const fisier = n => n + '.html';
const TITLU = 'Explicat de la zero';
const ADRESA = (process.env.ADRESA ?? 'https://antidate723.github.io/explicat-de-la-zero').replace(/\/$/, '') + '/';
const atr = s => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;');
const curat = s => s.replace(/<[^>]+>/g, '');
let probleme = 0;

// paginile neterminate primesc la final demonstrațiile la care textul n-a ajuns încă
const rest = slug => { const d = (inLucru[slug] ?? []).filter(x => !cit(`continut/${slug}.md`).includes(`[[DEMO:${x}]]`)); return d.length ? '\n\n## Până vine restul, încearcă\n\n' + d.map(x => `[[DEMO:${x}]]`).join('\n\n') + '\n' : ''; };

function pagina(slug) {
  const mate = [], parti = (cit(`continut/${slug}.md`) + rest(slug)).split(/(^```[\s\S]*?^```[ \t]*$|`[^`\n]+`)/m);
  const pune = (tex, displayMode) => {
    const t = tex;
    let h;
    try { h = katex.renderToString(t, { displayMode, throwOnError: true, strict: false }); }
    catch (e) { probleme++; console.error('formulă:', tex.trim().slice(0, 90), '→', e.message.slice(0, 120)); h = `<code>${tex}</code>`; }
    mate.push(displayMode ? `<div class="formula">${h}</div>` : h);
    return displayMode ? `\n\nZZM${mate.length - 1}ZZ\n\n` : `ZZM${mate.length - 1}ZZ`;
  };
  const md = parti.map((p, i) => i % 2 ? p : p
    .replace(/\\\[([\s\S]+?)\\\]/g, (_, t) => pune(t, true))
    .replace(/\\\(([\s\S]+?)\\\)/g, (_, t) => pune(t, false))).join('');

  const cuprins = [], toate = []; let titlu = slug, ultim = '', figuri = 0;
  const renderer = {
    heading({ tokens, depth }) {
      const h = this.parser.parseInline(tokens), t = curat(h);
      ultim = t;
      if (depth === 1) { titlu = t; return `<h1>${h.replace(/[\p{L}]+-[\p{L}]+/gu, '<span class="lipit">$&</span>')}</h1>ZZFISAZZ`; }
      const nr = t.match(/^([\d.]+)\s/)?.[1].replace(/\.$/, '');
      const id = 'sectiunea-' + (nr ? nr.replace(/\./g, '-') : cuprins.length + 1 + 'x');
      if (depth === 2) cuprins.push({ id, h, nr }); if (depth < 4) toate.push([id, h]);
      return `<h${depth} id="${id}">${h}</h${depth}>`;
    },
    code({ text, lang }) {
      if (lang === 'svg') {
        const rele = text.match(/<script|<style|<foreignObject|<image|\s(?:on\w+|style|fill|stroke|href)\s*=/i);
        if (rele || !/^\s*<svg[\s\S]*<\/svg>\s*$/.test(text)) { probleme++; console.error('figură respinsă în', slug, 'la', ultim, rele?.[0]); return ''; }
        figuri++;
        return `<figure class="figura" tabindex="0">${text.trim().replace(/\n\s*\n/g, '\n')}</figure>`;
      }
      if ((!lang || lang === 'text') && /[─-▟■-◿←-↓╭-╲]/.test(text)) return desen(text, 'Desen: ' + ultim);
      return `<pre class="cod"><code>${text.replace(/&/g, '&amp;').replace(/</g, '&lt;')}</code></pre>`;
    },
  };
  marked.use({ renderer });
  let html = marked.parse(md)
    .replace(/<table>/g, '<div class="tabel" tabindex="0"><table>').replace(/<\/table>/g, '</table></div>')
    .replace(/<p>\s*\[\[DEMO:(\w+)\]\]\s*<\/p>/g, (_, d) => {
      if (!DEMO[d]) { probleme++; console.error('demo necunoscut', d); return ''; }
      return `<section class="demo" id="demo-${d}" aria-label="${DEMO[d].titlu}"><h3>${DEMO[d].titlu}</h3>${DEMO[d].html}</section>`;
    });
  html = html.replace(/<p>\s*\[\[FIG:(\w+)\]\]\s*<\/p>/g, (_, f) => {
    if (!FIG[f]) { probleme++; console.error('figură necunoscută', f); }
    return FIG[f] ?? '';
  });
  if (/\[\[(DEMO|FIG)/.test(html)) { probleme++; console.error('marcaj rămas în ' + slug + ''); }
  html = html.replace(/<p>\s*\[\[SCRIPT:([\w.]+)\]\]\s*<\/p>/g, (_, f) => {
    // partea care compară cu fișierul .md rămâne doar în proiect
    const s = cit('continut/' + f).split('# Verifică și transcrierea')[0].trim();
    return `<details class="script"><summary>Arată codul ${f}</summary><pre class="cod" tabindex="0"><code>${s.replace(/&/g, '&amp;').replace(/</g, '&lt;')}</code></pre></details>`;
  });
  const inapoi = s => s.replace(/<p>\s*(ZZM\d+ZZ)\s*<\/p>/g, (m, x) => mate[+x.slice(3, -2)].startsWith('<div') ? x : m).replace(/ZZM(\d+)ZZ/g, (_, i) => mate[+i]);
  html = inapoi(html);
  // legăturile spre pagini nescrise încă rămân text simplu
  html = html.replace(/<a href="([a-z]+)\.html[^"]*"[^>]*>([\s\S]*?)<\/a>/g, (l, s, x) => s === 'index' || nume.includes(s) ? l : x);
  const m = meta.find(x => x.slug === slug), frati = nume.filter(n => meta.find(x => x.slug === n).g === m.g), k = frati.indexOf(slug);
  const minute = Math.round(md.replace(/```[\s\S]*?```/g, '').split(/\s+/).length / 180);
  html = html.replace('ZZFISAZZ', `<p class="sub-titlu">${m.descriere}</p><p class="fisa">${cuprins.length} capitole, cam ${minute} de minute de citit${inLucru[slug] ? '. Pagina se scrie încă, finalul lipsește.' : ''}</p>`);
  const toc = `<ol class="capitole">${cuprins.map(c => `<li><a href="#${c.id}">${inapoi(c.h)}</a></li>`).join('')}</ol>`;
  const vecin = (n, t) => n ? `<a href="${fisier(n)}"><small>${t}</small>${numeOf(n)}</a>` : '<span></span>';
  if (frati.length > 1) html += `<nav class="vecini" aria-label="Părți vecine">${vecin(frati[k - 1], 'Partea anterioară')}${vecin(frati[k + 1], 'Partea următoare')}</nav>`;
  scrie(fisier(slug), m.nume, m.descriere, parti2(slug, toc), html);
  rezumat.push({ ...m, titlu, minute, capitole: cuprins.length, toate: toate.map(([id, h]) => [id, h.replace(/ZZM(\d+)ZZ/g, (_, i) => mate[+i].match(/<annotation[^>]*>([\s\S]*?)<\/annotation>/)?.[1] ?? '').replace(/<[^>]+>/g, '').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&')]) });
  console.log(fisier(slug), cuprins.length, 'secțiuni,', mate.length, 'formule,', (html.match(/class="desen"/g) ?? []).length, 'scheme,', figuri, 'figuri,', (html.match(/class="demo"/g) ?? []).length, 'demonstrații');
}
const rezumat = [];
const numeOf = n => meta.find(x => x.slug === n).nume;
const parti2 = (slug, toc = '') => grupuri.map((g, i) => {
  const l = nume.filter(n => meta.find(x => x.slug === n).g === i);
  return l.length ? `<details class="domeniu"${l.includes(slug) ? ' open' : ''}><summary>${g.titlu}</summary><ol class="parti">${l.map(n => `<li><a href="${fisier(n)}"${n === slug ? ' aria-current="page"' : ''}>${numeOf(n)}</a>${n === slug ? toc : ''}</li>`).join('')}</ol></details>` : '';
}).join('');
function scrie(f, titlu, descriere, nav, corp, script = 'demo.js') {
  writeFileSync(new URL('site/' + f, rad), `<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="utf-8">
<title>${titlu === TITLU ? TITLU : `${titlu} | ${TITLU}`}</title>
<meta name="description" content="${atr(descriere)}">
${f === '404.html' ? `<meta name="robots" content="noindex">
<base href="${ADRESA}">` : `<link rel="canonical" href="${ADRESA}${f === 'index.html' ? '' : f}">
<meta property="og:type" content="${f === 'index.html' ? 'website' : 'article'}">
<meta property="og:site_name" content="${TITLU}">
<meta property="og:locale" content="ro_RO">
<meta property="og:title" content="${atr(titlu)}">
<meta property="og:description" content="${atr(descriere)}">
<meta property="og:url" content="${ADRESA}${f === 'index.html' ? '' : f}">`}
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sofia+Sans+Extra+Condensed:wght@800&family=Sofia+Sans:wght@400;600;700&display=swap">
<link rel="stylesheet" href="stil.css">
</head>
<body${nav ? '' : ' class="acasa"'}>
${nav ? `<aside class="lateral"><p class="marca"><a href="index.html">${TITLU}</a></p><nav aria-label="Cuprins">${nav}</nav></aside>
<details class="mobil"><summary>Cuprins</summary><nav aria-label="Cuprins, telefon"><p class="marca"><a href="index.html">${TITLU}</a></p>${nav}</nav></details>` : ''}
<main>${corp}</main>
<script src="${script}"></script>
</body>
</html>
`);
}
rmSync(new URL('site/', rad), { recursive: true, force: true });
mkdirSync(new URL('site/', rad), { recursive: true });
cpSync(new URL('public/', rad), new URL('site/', rad), { recursive: true });
writeFileSync(new URL('site/stil.css', rad), kcss + '\n' + stil);
writeFileSync(new URL('site/demo.js', rad), cod);
nume.forEach(pagina);
const opriri = JSON.parse(cit('sursa/opriri.json')).filter(o => nume.includes(o.pagina)).map(o => ({ ...o, titlu: numeOf(o.pagina) }));
writeFileSync(new URL('site/acasa.js', rad), `window.OPRIRI = ${JSON.stringify(opriri)};\nwindow.CAPITOLE = ${JSON.stringify(rezumat.map(r => [r.slug, r.nume, r.toate]))};\n` + cit('sursa/acasa.js'));
const start = Math.max(0, opriri.findIndex(o => o.arta === 'robot'));
scrie('index.html', TITLU, 'Fizică, chimie, electronică, robotică și altele, explicate de la zero, cu toată matematica din spate.', '', `
<section class="erou" aria-label="Călătorie prin scările de mărime">
<div class="erou-text"><h1>${TITLU}</h1><p>Alege cât de mic vrei să mergi. Fiecare lucru de pe drum are o pagină care pornește de la prima idee și ajunge la formule.</p>
<div class="oprire" aria-live="polite"><h2 id="op-n"></h2><p id="op-m"></p><p id="op-t"></p><a class="buton" id="op-l" href="${fisier(opriri[start]?.pagina ?? nume[0])}">Citește</a></div></div>
<div id="scena"><svg viewBox="-280 -280 560 560" role="img" aria-label="Desen la scară al opririi alese"></svg></div>
<div class="calea"><button type="button" id="mare">Mai mare</button><input id="rigla" type="range" min="0" max="${opriri.length - 1}" step="0.01" value="${start}" autocomplete="off" aria-label="Scara de mărime, de la orbita GPS la nucleu"><button type="button" id="mic">Mai mic</button></div>
</section>
<div class="raft">
<div class="cautare" role="search"><label for="cauta">Ce vrei să înțelegi?</label><input id="cauta" type="search" autocomplete="off" placeholder="tranzistor, entropie, Kalman"><div id="gasite" aria-live="polite" hidden></div></div>
${grupuri.map((g, i) => { const l = rezumat.filter(m => m.g === i); return l.length ? `<section class="zona"><div><h2>${g.titlu}</h2><p>${g.descriere}</p>${g.nota ? `<p>${g.nota}</p>` : ''}</div><ul>${l.map(m => `<li><a href="${fisier(m.slug)}"><strong>${m.nume}</strong><small>${m.minute} min</small><span>${m.descriere}</span></a></li>`).join('')}</ul></section>` : ''; }).join('\n')}
</div>`, 'acasa.js');
scrie('404.html', 'Pagina nu există', 'Adresa nu duce nicăieri.', parti2(''), '<h1>Pagina nu există</h1><p>Adresa e greșită sau pagina s-a mutat. Alege un subiect din cuprins ori <a href="index.html">mergi la început</a>.</p>');
writeFileSync(new URL('site/sitemap.xml', rad), `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${['', ...nume.map(fisier)].map(f => `<url><loc>${ADRESA}${f}</loc></url>`).join('\n')}
</urlset>
`);
if (probleme) { console.error(probleme, 'probleme'); process.exitCode = 1; }
