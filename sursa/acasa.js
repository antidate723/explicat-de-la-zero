// Pagina de start: zoom continuu prin scările de mărime + căutare în toate capitolele
(() => {
  const sc = document.getElementById('scena'); if (!sc) return;
  const { PI, sin, cos, sqrt, log10, abs, min, max, round, floor } = Math, rar = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const S = (f, n) => Array.from({ length: n }, (_, i) => f(i)).join('');
  let sm = 9; const rnd = () => (sm = sm * 16807 % 2147483647) / 2147483647;
  const c = (x, y, r, k) => `<circle class="${k}" cx="${x.toFixed(2)}" cy="${y.toFixed(2)}" r="${r}"/>`;
  // fiecare desen stă într-un pătrat −50…50; mărimea reală e lățimea lui în metri
  const arta = {
    orbita: () => { const P = [250, 285, 318, 352, 40, 100, 160, 205].map(u => [48 * cos(u * PI / 180), 48 * sin(u * PI / 180)]); return '<circle class="s1" r="48"/>' + P.slice(0, 4).map(([x, y]) => `<path class="s2 pct" d="M${x.toFixed(1)} ${y.toFixed(1)}L6.5 -9.5"/>`).join('') + c(0, 0, 11.9, 'a2') + '<path class="a4" d="M-7 -6q5 -3 8 0t-2 7t-6 -1zM3 3q5 -1 5 3t-4 2z"/>' + c(6.5, -9.5, 1.3, 'a3') + P.map(([x, y], i) => `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${i * 50})"><rect class="a4" x="-5" y="-1.2" width="10" height="2.4"/><rect class="a1" x="-1.7" y="-1.7" width="3.4" height="3.4"/></g>`).join(''); },
    teren: () => `<rect class="a5 s1" x="-50" y="-50" width="100" height="100" rx="1"/>` + S(i => `<path class="s3" d="M${-50 + (i + 1) * 16.667} -50v100M-50 ${-50 + (i + 1) * 16.667}h100"/>`, 5) + '<path class="a3" d="M-50 -50h17l-17 17z"/><path class="a2" d="M50 -50h-17l17 17z"/><g transform="translate(6 12) rotate(-24)"><rect class="a1" x="-5" y="-5" width="10" height="10" rx="1"/><path class="s2" d="M0 0V-11"/></g><path class="s2 pct" d="M10 1Q24 -26 43 -43"/>',
    robot: () => '<rect class="a5 s1" x="-42" y="-42" width="84" height="84" rx="5"/>' + [[-46, -36], [36, -36], [-46, 14], [36, 14]].map(([x, y]) => `<rect class="a4" x="${x}" y="${y}" width="10" height="22" rx="2"/>${S(i => `<path class="s4" d="M${x} ${y + 5 + i * 5}l10 -4"/>`, 4)}`).join('') + '<circle class="s1" r="24"/><circle class="a1" r="16"/><rect class="a1" x="-5" y="-36" width="10" height="26" rx="2"/><circle class="a5" r="6"/><rect class="a3" x="-31" y="28" width="18" height="8" rx="1"/><rect class="a2" x="12" y="28" width="22" height="8" rx="1"/>',
    baterie: () => c(0, 0, 49, 'a5 s1') + `<path class="s2" d="${S(i => { const u = i / 12, r = 6 + i * .0672; return `${i ? 'L' : 'M'}${(r * cos(u)).toFixed(2)} ${(r * sin(u)).toFixed(2)}`; }, 590)}"/><path class="s5" d="${S(i => { const u = i / 12 + PI, r = 6 + i * .0672; return `${i ? 'L' : 'M'}${(r * cos(u)).toFixed(2)} ${(r * sin(u)).toFixed(2)}`; }, 590)}"/>` + c(0, 0, 4, 'a1'),
    pixel: () => '<rect class="negru" x="-50" y="-50" width="100" height="100"/>' + [['r', -45], ['v', -14], ['b', 17]].map(([k, x]) => `<rect class="px-${k}" x="${x}" y="-44" width="28" height="88" rx="6"/>`).join('') + '<path class="a4" d="M-45 30h10v9a5 5 0 0 1 -5 5a5 5 0 0 1 -5 -5zM-14 30h10v14h-5a5 5 0 0 1 -5 -5zM17 30h10v14h-5a5 5 0 0 1 -5 -5z"/>',
    celula: () => '<path class="a5 s1" d="M-46 4C-52 -26 -24 -50 4 -48C34 -47 52 -24 48 4C45 34 18 52 -10 47C-32 43 -43 26 -46 4z"/><circle class="s2" cx="-6" cy="-2" r="19"/><circle class="a1" cx="-3" cy="-5" r="6"/>' + [[27, -20, 30], [24, 20, -40], [-22, 31, 10], [-24, -31, -30]].map(([x, y, u]) => `<g transform="translate(${x} ${y}) rotate(${u})"><ellipse class="a3" rx="10" ry="5"/><path class="s4" d="M-7 0l3 -3l3 6l3 -6l3 6l2 -3"/></g>`).join('') + S(() => { const u = rnd() * 6.3, r = 24 + rnd() * 16; return c(r * cos(u), r * sin(u), .9, 'a2'); }, 40),
    unda: () => `<path class="s6" d="${S(i => `${i ? 'L' : 'M'}${-150 + i} ${(-26 * sin(i / 100 * 2 * PI)).toFixed(2)}`, 301)}"/><path class="s3" d="M-150 0H150"/><path class="s1" d="M-50 34v8M50 34v8M-50 38H50"/>`,
    tranzistor: () => '<path class="a5 s1" d="M-50 8H50V44H-50z"/><path class="a2" d="M-44 8H-17V16Q-17 24 -25 24H-44zM44 8H17V16Q17 24 25 24H44z"/><rect class="a4" x="-17" y="3" width="34" height="5"/><rect class="a1" x="-17" y="-24" width="34" height="27"/><rect class="a3" x="-39" y="-34" width="14" height="42"/><rect class="a3" x="25" y="-34" width="14" height="42"/><rect class="a3" x="-7" y="-42" width="14" height="18"/><path class="s2 pct" d="M-17 11H17"/>',
    punct: () => { let s = ''; for (let j = -5; j <= 5; j++) for (let i = -5; i <= 5; i++) { const x = i * 9 + (j & 1 ? 4.5 : 0), y = j * 7.8, r = Math.hypot(x, y); if (r < 47) s += c(x, y, 3.1, r < 24 ? 'a1' : 'a2'); } return c(0, 0, 49, 's1') + s; },
    adn: () => { const y = i => -150 + i * 3, a = i => sin(i / 100 * PI * 6), P = k => S(i => `${i ? 'L' : 'M'}${(k * 48 * a(i)).toFixed(1)} ${y(i)}`, 101); return S(i => { const u = i * 3 + 1, q = 48 * a(u); return `<path class="s${[1, 5][i % 2]}" d="M${-q} ${y(u)}H0"/><path class="s${[5, 2][i % 2]}" d="M0 ${y(u)}H${q}"/>`; }, 33) + `<path class="s6" d="${P(1)}"/><path class="s7" d="${P(-1)}"/>`; },
    atom: () => S(() => { let r = 0; do r = 7 * rnd(); while (rnd() > r * r * Math.exp(-2 * r) / .1354); const u = rnd() * 2 * PI, z = 2 * rnd() - 1, q = r * 24 * sqrt(1 - z * z); return c(q * cos(u), r * 24 * z, .7, 'a1'); }, 900) + c(0, 0, .5, 'a3'),
    nucleu: () => { const P = []; for (let k = 0; k < 6000 && P.length < 56; k++) { const u = rnd() * 6.283, r = 41 * sqrt(rnd()), x = r * cos(u), y = r * sin(u); if (P.every(p => Math.hypot(p[0] - x, p[1] - y) > (k < 3000 ? 9.5 : 7))) P.push([x, y]); } return P.map((p, i) => c(p[0], p[1], 7, (i % 15 < 7 ? 'a3' : 'a2') + ' s4')).join(''); },
  };
  const ST = window.OPRIRI, svg = document.querySelector('#scena svg'), g = {}, H = 560;
  svg.innerHTML = `<g id="inele"></g>` + ST.map((s, i) => `<g data-i="${i}">${arta[s.arta]()}</g>`).join('');
  svg.querySelectorAll('[data-i]').forEach(e => g[e.dataset.i] = e);
  const inele = document.getElementById('inele'), rig = document.getElementById('rigla'), $ = i => document.getElementById(i);
  const LG = ST.map(s => log10(s.m)), SUP = n => [...String(n)].map(x => x === '-' ? '⁻' : '⁰¹²³⁴⁵⁶⁷⁸⁹'[x]).join('');
  const U = [[6, 'mii de km', 6], [3, 'km', 3], [0, 'm', 0], [-2, 'cm', -2], [-3, 'mm', -3], [-6, 'µm', -6], [-9, 'nm', -9], [-12, 'pm', -12], [-15, 'fm', -15]];
  const zece = n => { const u = U.find(u => n >= u[0]) ?? U.at(-1); return `${(10 ** (n - u[2])).toLocaleString('ro-RO')} ${u[1]}`; };
  let t = rar ? +rig.value : 0, tinta = +rig.value, cadru, acum = -1;
  function pune() {
    const k = min(ST.length - 2, floor(t)), f = t - k, lg = LG[k] + (LG[k + 1] - LG[k]) * f; // mărimea obiectului care ar umple cadrul
    const px = 400 / 10 ** lg; let r = '';
    for (let n = floor(lg) - 2; n <= floor(lg) + 2; n++) { const R = 10 ** n / 2 * px; if (R < 24 || R > 1100) continue; const o = min(1, (R - 24) / 60) * min(1, max(0, (1100 - R) / 500)); r += `<circle class="inel" r="${R.toFixed(1)}" style="opacity:${o.toFixed(2)}"/>`; if (R < 265 && R > 60) r += `<text class="in-t" y="${(-R - 7).toFixed(1)}" style="opacity:${o.toFixed(2)}">${zece(n)}</text>`; }
    inele.innerHTML = r;
    ST.forEach((s, i) => { const d = abs(t - i), o = max(0, 1 - d / .8), e = g[i]; if (o <= 0) { e.style.display = 'none'; return; } e.style.display = ''; e.style.opacity = min(1, o * 1.6); e.setAttribute('transform', `scale(${(s.m * px / 100).toPrecision(5)})`); });
    const a = round(t); if (a !== acum) { acum = a; const s = ST[a]; $('op-n').textContent = s.nume; $('op-m').textContent = s.marime; $('op-t').textContent = s.text; const l = $('op-l'); l.href = s.pagina + '.html'; l.textContent = `Citește „${s.titlu}”`; rig.setAttribute('aria-valuetext', `${s.nume}, ${s.marime}`); $('mic').disabled = a === ST.length - 1; $('mare').disabled = a === 0; }
  }
  function mergi() { cancelAnimationFrame(cadru); if (rar) { t = tinta; return pune(); } let u = performance.now(); const pas = n => { const dt = min(50, n - u); u = n; t += (tinta - t) * (1 - Math.exp(-dt / 260)); if (abs(tinta - t) < .002) t = tinta; pune(); if (t !== tinta) cadru = requestAnimationFrame(pas); }; cadru = requestAnimationFrame(pas); }
  rig.oninput = () => { tinta = +rig.value; mergi(); };
  rig.onchange = () => { tinta = round(+rig.value); rig.value = tinta; mergi(); };
  const du = d => { tinta = min(ST.length - 1, max(0, round(tinta) + d)); rig.value = tinta; mergi(); };
  $('mic').onclick = () => du(1); $('mare').onclick = () => du(-1);
  pune(); mergi();

  // ---------- căutarea ----------
  const q = $('cauta'), rez = $('gasite'), CAP = window.CAPITOLE, nor = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  const IDX = CAP.flatMap(([p, n, l]) => l.map(([id, h]) => ({ p, n, id, h, k: nor(n + ' ' + h), kh: nor(h) })));
  q.oninput = () => {
    const w = nor(q.value).split(/\s+/).filter(Boolean); if (!w.length || w.join('').length < 2) { rez.hidden = true; return; }
    const R = IDX.filter(x => w.every(y => x.k.includes(y))).sort((a, b) => w.filter(y => b.kh.includes(y)).length - w.filter(y => a.kh.includes(y)).length), esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
    rez.hidden = false; rez.innerHTML = R.length ? `<p>${R.length === 1 ? 'Un capitol găsit' : R.length + (R.length % 100 > 19 || (R.length > 100 && R.length % 100 === 0) ? ' de' : '') + ' capitole găsite'}</p><ul>${R.slice(0, 12).map(x => `<li><a href="${x.p}.html#${x.id}">${esc(x.h)}</a><span>${esc(x.n)}</span></li>`).join('')}</ul>${R.length > 12 ? '<p>Scrie încă un cuvânt ca să restrângi lista.</p>' : ''}` : '<p>Niciun titlu nu conține cuvintele astea. Încearcă un singur cuvânt, de exemplu „entropie”.</p>';
  };
})();
