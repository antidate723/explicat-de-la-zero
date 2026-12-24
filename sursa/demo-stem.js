// Demonstrațiile pentru paginile de știință. Fiecare: dem(nume, reglaje, desen) → [svg/html, propoziția de rezultat]
(() => {
  const SUS = { '-': '⁻', 0: '⁰', 1: '¹', 2: '²', 3: '³', 4: '⁴', 5: '⁵', 6: '⁶', 7: '⁷', 8: '⁸', 9: '⁹' };
  const rar = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const { PI, sin, cos, exp, sqrt, log10, abs, max, min, round, floor } = Math;
  // număr cu virgulă; puteri ale lui 10 când e prea mare sau prea mic
  const nr = (x, c = 3) => {
    if (!isFinite(x)) return '∞'; if (x === 0) return '0';
    const e = floor(log10(abs(x)) + 1e-12);
    const f = (y, z) => y.toFixed(max(0, z)).replace('-', '−').replace('.', ',').replace(/(,\d*?)0+$/, '$1').replace(/,$/, '');
    if (e > 5 || e < -3) return f(x / 10 ** e, c - 1) + ' × 10' + [...String(e)].map(s => SUS[s]).join('');
    return f(x, c - 1 - e).replace(/^(−?\d+)/, m => abs(x) >= 1e4 ? m.replace(/\B(?=(\d{3})+$)/g, ' ') : m);
  };
  const SI = (x, u, c = 3) => { const P = [[1e9, 'G'], [1e6, 'M'], [1e3, 'k'], [1, ''], [1e-3, 'm'], [1e-6, 'µ'], [1e-9, 'n'], [1e-12, 'p'], [1e-15, 'f']]; const p = P.find(q => abs(x) >= q[0] * .99999) ?? P.at(-1); return x ? nr(x / p[0], c) + ' ' + p[1] + u : '0 ' + u; };
  const linsp = (a, b, n) => Array.from({ length: n + 1 }, (_, i) => a + (b - a) * i / n);
  const samanta = s => () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const gauss = r => sqrt(-2 * Math.log(1 - r())) * cos(2 * PI * r());

  // ---------- grafic ----------
  // o: {x:[a,b], y:[c,d], xl, yl, h, c:[[clasă, puncte|funcție]], extra:(X,Y)=>svg, log:true dacă y e deja log10}
  function grafic(W, o) {
    const h = o.h ?? min(330, max(240, W * .5)), ml = o.ml ?? 48, mr = 14, mt = 26, mb = 42;
    const [a, b] = o.x, [c, d] = o.y;
    const X = x => ml + (x - a) / (b - a) * (W - ml - mr), Y = y => h - mb - (y - c) / (d - c) * (h - mt - mb);
    const pas = (lo, hi, n) => { const p = (hi - lo) / n, m = 10 ** floor(log10(p)); return [1, 2, 5, 10].find(k => k * m >= p * .999) * m; };
    const cre = (lo, hi, n) => { const p = pas(lo, hi, n), r = []; for (let t = Math.ceil(lo / p - 1e-9) * p; t <= hi + p * 1e-6; t += p) r.push(abs(t) < p * 1e-6 ? 0 : t); return r; };
    const et = t => o.log ? '10' + [...String(round(t))].map(s => SUS[s]).join('') : nr(t, 3);
    const yt = o.log ? cre(c, d, 6).filter(t => abs(t - round(t)) < 1e-6) : cre(c, d, 5);
    const cl = (p) => { let s = '', sus = false; for (const [x, y] of p) { if (!isFinite(y)) { sus = false; continue; } s += (sus ? 'L' : 'M') + X(x).toFixed(1) + ' ' + min(1e4, max(-1e4, Y(y))).toFixed(1); sus = true; } return s; };
    const id = 'dec' + (grafic.n = (grafic.n ?? 0) + 1);
    return `<svg class="grafic" viewBox="0 0 ${W} ${h}" role="img" aria-label="${o.al ?? (o.yl + ' în funcție de ' + o.xl)}"><clipPath id="${id}"><rect x="${ml}" y="${mt - 3}" width="${W - ml - mr}" height="${h - mt - mb + 6}"/></clipPath>` +
      yt.map(t => `<path class="ax" d="M${ml} ${Y(t).toFixed(1)}H${W - mr}"/><text x="${ml - 8}" y="${(Y(t) + 4).toFixed(1)}" text-anchor="end">${et(t)}</text>`).join('') +
      cre(a, b, W < 480 ? 5 : 8).map(t => `<text x="${X(t).toFixed(1)}" y="${h - mb + 18}" text-anchor="middle">${nr(t, 3)}</text>`).join('') +
      `<path class="axg" d="M${ml} ${h - mb}H${W - mr}"/><text x="${ml}" y="14">${o.yl}</text><text x="${W - mr}" y="${h - 5}" text-anchor="end">${o.xl}</text><g clip-path="url(#${id})">` +
      (o.inainte?.(X, Y) ?? '') + (o.c ?? []).map(([k, p]) => `<path class="${k}" d="${cl(typeof p === 'function' ? linsp(a, b, 240).map(x => [x, p(x)]) : p)}"/>`).join('') + `</g>` + (o.extra?.(X, Y) ?? '') + '</svg>';
  }
  const pct = (x, y, c = 'p2') => `<circle class="${c}" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="6"/>`;
  const leg = l => `<ul class="legenda">${l.map(([c, t]) => `<li class="k-${c}">${t}</li>`).join('')}</ul>`;
  const date = l => `<dl class="date">${l.map(([a, b]) => `<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl>`;

  // ---------- ramă ----------
  // s: glisoare [cheie, text, min, max, pas, implicit, format]; b: butoane [text, funcție]; c: bife [cheie, text, implicit]; a: alegeri [cheie, text, {val:nume}, implicit]
  function dem(id, o, desen) {
    const g = document.querySelector(`[data-d="${id}"]`); if (!g) return;
    const v = {}, st = o.st?.() ?? {};
    const rand = document.createElement('div'); rand.className = 'campuri';
    for (const [k, t, a, b, p, d, f = x => nr(x, 4)] of o.s ?? []) {
      v[k] = d; const l = document.createElement('label'), i = `${id}-${k}`; l.htmlFor = i;
      l.innerHTML = `${t}: <output for="${i}">${f(d)}</output><input type="range" id="${i}" min="${a}" max="${b}" step="${p}" value="${d}">`;
      const inp = l.querySelector('input'); inp.setAttribute('aria-valuetext', f(d));
      inp.oninput = () => { v[k] = +inp.value; l.querySelector('output').textContent = f(v[k]); inp.setAttribute('aria-valuetext', f(v[k])); o.schimb?.(st, v); arata(); };
      rand.append(l);
    }
    for (const [k, t, opt, d] of o.a ?? []) {
      v[k] = d; const l = document.createElement('label'); l.innerHTML = `${t}<select id="${id}-${k}">${Object.entries(opt).map(([a, b]) => `<option value="${a}"${a === d ? ' selected' : ''}>${b}</option>`).join('')}</select>`;
      l.querySelector('select').onchange = e => { v[k] = e.target.value; o.schimb?.(st, v); arata(); }; rand.append(l);
    }
    for (const [k, t, d] of o.i ?? []) {
      v[k] = d; const l = document.createElement('label'); l.innerHTML = `${t}<input id="${id}-${k}" autocomplete="off" spellcheck="false" value="${d}">`;
      l.querySelector('input').oninput = e => { v[k] = e.target.value; arata(); }; rand.append(l);
    }
    if (rand.childNodes.length) g.append(rand);
    for (const [k, t, d] of o.c ?? []) {
      v[k] = d; const l = document.createElement('label'); l.className = 'bifa'; l.innerHTML = `<input type="checkbox" id="${id}-${k}"${d ? ' checked' : ''}>${t}`;
      l.querySelector('input').onchange = e => { v[k] = e.target.checked; o.schimb?.(st, v); arata(); }; g.append(l);
    }
    const out = document.createElement('div'), txt = document.createElement('p'); txt.className = 'rezultat'; txt.setAttribute('aria-live', 'polite');
    g.append(out, txt);
    let lat = 0;
    const arata = () => { const W = round(min(720, max(280, out.clientWidth || 600))); lat = W; const [h, t] = desen(v, W, st, out); if (h != null) out.innerHTML = h; if (txt.innerHTML !== t) txt.innerHTML = t; };
    const pune = (k, x) => { const e = document.getElementById(`${id}-${k}`); e.value = x; e.dispatchEvent(new Event('input')); };
    if (o.b) { const r = document.createElement('div'); r.className = 'butoane'; for (const [t, f] of o.b) { const b = document.createElement('button'); b.type = 'button'; b.textContent = t; b.onclick = () => { f(st, v, arata, pune); arata(); }; r.append(b); } g.append(r); }
    arata();
    new ResizeObserver(() => { if (abs(out.clientWidth - lat) > 8 && out.clientWidth >= 280 && lat < 720 || out.clientWidth < lat) arata(); }).observe(out);
  }
  // repetă f(progres 0–1) un timp dat; o nouă pornire o oprește pe cea veche
  const anima = (st, ms, f) => { cancelAnimationFrame(st.cadru); if (rar) return f(1); const t0 = performance.now(); const pas = t => { const p = min(1, max(0, (t - t0) / ms)); f(p); if (p < 1) st.cadru = requestAnimationFrame(pas); }; st.cadru = requestAnimationFrame(pas); };

  // ================= Matematică =================
  dem('panta', { s: [['a', 'Punctul a', -2, 2.5, .1, 1], ['h', 'Distanța h', .01, 2, .01, 1]] }, (v, W) => {
    const { a, h } = v, m = 2 * a + h, f = x => x * x;
    return [grafic(W, { x: [-2.5, 4.5], y: [-2, 12], xl: 'x', yl: 'f(x) = x²', c: [['g1', f], ['o2', x => a * a + 2 * a * (x - a)], ['g2', x => a * a + m * (x - a)]], extra: (X, Y) => pct(X(a), Y(a * a), 'p1') + (a + h <= 3.46 ? pct(X(a + h), Y(f(a + h))) : '') }) +
      leg([['g1', 'x²'], ['g2', 'secanta'], ['o2', 'tangenta în a']]), `Panta secantei: ((a + h)² − a²) / h = ${nr(m, 4)}. Panta tangentei: 2a = ${nr(2 * a, 4)}. Diferența este chiar h = ${nr(h)}.`];
  });
  dem('aria', { s: [['n', 'Numărul de dreptunghiuri', 1, 100, 1, 6]] }, ({ n }, W) => {
    const d = 3 / n, S = linsp(0, 3 - d, n - 1 || 1).slice(0, n).reduce((s, x) => s + x * x * d, 0);
    return [grafic(W, { x: [0, 3.2], y: [0, 10], xl: 'x', yl: 'f(x) = x²', inainte: (X, Y) => Array.from({ length: n }, (_, i) => `<rect class="drept" x="${X(i * d).toFixed(2)}" y="${Y((i * d) ** 2).toFixed(2)}" width="${(X(d) - X(0)).toFixed(2)}" height="${(Y(0) - Y((i * d) ** 2)).toFixed(2)}"/>`).join(''), c: [['g1', x => x * x]] }),
      `Suma dreptunghiurilor: ${nr(S, 4)}. Aria exactă: 9. Lipsesc ${nr(9 - S)}.`];
  });
  dem('euler', { s: [['p', 'Pasul', .5, 25, .5, 5, x => nr(x) + ' min']] }, ({ p }, W) => {
    const e = [[0, 90]]; while (e.at(-1)[0] < 60) { const [t, T] = e.at(-1); e.push([t + p, T - .1 * (T - 20) * p]); }
    const la = floor(20 / p + 1e-9), T = e[la][1], t = e[la][0], ex = 20 + 70 * exp(-.1 * t);
    return [grafic(W, { x: [0, 60], y: p > 10 ? [-100, 100] : [0, 100], xl: 'timp (min)', yl: 'temperatura (°C)', c: [['g1', x => 20 + 70 * exp(-.1 * x)], ['g2', e]], extra: (X, Y) => e.filter(q => q[0] <= 60 && (p > 1.5)).map(q => `<circle class="p2" cx="${X(q[0]).toFixed(1)}" cy="${Y(q[1]).toFixed(1)}" r="3.5"/>`).join('') }) + leg([['g1', 'soluția exactă'], ['g2', 'metoda lui Euler']]),
      `La minutul ${nr(t)}, Euler dă ${nr(T)} °C, iar soluția exactă ${nr(ex)} °C. ${p > 20 ? 'Pasul e peste 20 de minute: eroarea crește la fiecare pas.' : p > 10 ? 'Pasul e prea mare: curba calculată sare peste 20 °C și oscilează.' : p === 10 ? 'La pasul de 10 minute, Euler ajunge la 20 °C dintr-un singur salt.' : `Eroarea este de ${nr(abs(T - ex))} °C.`}`];
  });

  // ================= Electricitate =================
  dem('camp', { s: [['p', 'Sarcina din stânga', -3, 3, 1, 1, x => (x > 0 ? '+' : '') + nr(x)], ['q', 'Sarcina din dreapta', -3, 3, 1, -1, x => (x > 0 ? '+' : '') + nr(x)]] }, ({ p, q }, W) => {
    const h = round(W * .6), S = [[W * .33, h / 2, p], [W * .67, h / 2, q]].filter(s => s[2]);
    const E = (x, y) => { let a = 0, b = 0; for (const s of S) { const dx = x - s[0], dy = y - s[1], r = Math.hypot(dx, dy) ** 3; a += s[2] * dx / r; b += s[2] * dy / r; } const m = Math.hypot(a, b) || 1; return [a / m, b / m]; };
    let L = '', G = '';
    const plus = S.filter(s => s[2] > 0), sunt = plus.length ? plus : S, semn = plus.length ? 1 : -1;
    // liniile pornesc din sarcinile pozitive; dacă cele negative sunt mai tari, completează din ele
    const trage = (s, n, dir) => { for (let i = 0; i < n; i++) { const u = 2 * PI * (i + .5) / n; let x = s[0] + 12 * cos(u), y = s[1] + 12 * sin(u), d = `M${x.toFixed(1)} ${y.toFixed(1)}`, k = 0;
      for (; k < 900; k++) { const [a, b] = E(x, y), [c, e] = E(x + a * dir * 1.5, y + b * dir * 1.5); x += c * dir * 3; y += e * dir * 3; if (k % 3 === 0) d += `L${x.toFixed(1)} ${y.toFixed(1)}`; if (k === 22) { const t = Math.atan2(e, c) * 180 / PI; G += `<path d="M-5 -4.5L5 0L-5 4.5z" transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${t.toFixed(0)})"/>`; } if (x < -60 || y < -60 || x > W + 60 || y > h + 60 || S.some(z => z !== s && Math.hypot(x - z[0], y - z[1]) < 11)) break; }
      L += d; } };
    const tare = max(...S.map(s => abs(s[2])), 0), start = S.find(s => abs(s[2]) === tare);
    if (S.length === 2 && p * q > 0) S.forEach(s => trage(s, 8 * abs(s[2]), Math.sign(s[2]))); else if (start) trage(start, 8 * tare, Math.sign(start[2]));
    return [`<svg class="grafic" viewBox="0 0 ${W} ${h}" role="img" aria-label="Liniile câmpului electric"><path class="g1 subtire" d="${L}"/><g class="p1">${G}</g>${S.map(s => `<circle class="${s[2] > 0 ? 'p2' : 'p3'}" cx="${s[0]}" cy="${s[1]}" r="15"/><text class="alb" x="${s[0]}" y="${s[1] + 6}" text-anchor="middle">${s[2] > 0 ? '+' : '−'}${abs(s[2])}</text>`).join('')}</svg>`,
      !p && !q ? 'Fără sarcini nu există câmp.' : !p || !q ? 'O singură sarcină: liniile merg drept, ca spițele unei roți.' : p * q > 0 ? 'Sarcini de același semn: liniile se ocolesc, deci sarcinile se resping.' : 'Sarcini de semn opus: liniile pleacă din plus și intră în minus, deci sarcinile se atrag.'];
  });
  dem('rc', { s: [['r', 'Rezistența R', 1, 100, 1, 10, x => nr(x) + ' kΩ'], ['c', 'Capacitatea C', 10, 1000, 10, 100, x => nr(x, 4) + ' µF']] }, ({ r, c }, W) => {
    const tau = r * c / 1000, m = 5 * tau;
    return [grafic(W, { x: [0, m], y: [0, 5.2], xl: 'timp (s)', yl: 'tensiunea pe condensator (V)', c: [['g1', t => 5 * (1 - exp(-t / tau))], ['g2', t => 5 * exp(-t / tau)]], extra: (X, Y) => `<path class="o2" d="M${X(tau)} ${Y(0)}V${Y(3.1606)}H${X(0)}"/>` + pct(X(tau), Y(3.1606), 'p1') }) + leg([['g1', 'pe condensator'], ['g2', 'pe rezistor']]),
      `Constanta de timp: τ = R · C = ${nr(tau)} s. După τ condensatorul are 3,16 V (63%), iar după 5τ = ${nr(m)} s are 4,97 V.`];
  });
  const culoare = L => { // aproximare pentru afișare
    let r = 0, g = 0, b = 0; if (L < 380 || L > 750) return null;
    if (L < 440) { r = (440 - L) / 60; b = 1; } else if (L < 490) { g = (L - 440) / 50; b = 1; } else if (L < 510) { g = 1; b = (510 - L) / 20; } else if (L < 580) { r = (L - 510) / 70; g = 1; } else if (L < 645) { r = 1; g = (645 - L) / 65; } else r = 1;
    const f = L < 420 ? .3 + .7 * (L - 380) / 40 : L > 700 ? .3 + .7 * (750 - L) / 50 : 1; return `rgb(${[r, g, b].map(x => round(255 * (x * f) ** .8)).join(',')})`;
  };
  dem('spectru', { s: [['e', 'Frecvența', 3, 21, .02, 14.74, x => SI2(10 ** x)]] }, ({ e }, W) => {
    const B = [[3, 8.477, 'unde radio'], [8.477, 11.477, 'microunde'], [11.477, 14.602, 'infraroșu'], [14.602, 14.897, 'lumină vizibilă'], [14.897, 16.477, 'ultraviolet'], [16.477, 19.477, 'raze X'], [19.477, 21.01, 'raze gama']];
    const f = 10 ** e, L = 299792458 / f, c = culoare(L * 1e9), z = B.find(q => e < q[1]), X = x => (x - 3) / 18 * W;
    const mari = [[1e3, 'cât un traseu prin oraș'], [30, 'cât un bloc'], [1, 'cât un om'], [.01, 'cât o unghie'], [1e-4, 'cât un fir de păr'], [1e-6, 'cât o bacterie'], [2e-7, 'mai mică decât o bacterie'], [1e-8, 'cât un virus'], [5e-11, 'cât un atom'], [0, 'mai mică decât un atom']].find(q => L >= q[0])[1];
    const n = W / 60, val = linsp(0, W, 400).map((x, i) => `${i ? 'L' : 'M'}${x.toFixed(1)} ${(46 + 26 * sin(x / W * 2 * PI * (1 + (e - 3) * 1.6))).toFixed(1)}`).join('');
    return [`<svg class="grafic" viewBox="0 0 ${W} 150" role="img" aria-label="${z[2]}"><path class="g1 gros" ${c ? `style="stroke:${c}"` : ''} d="${val}"/>${B.map((q, i) => `<rect class="${q === z ? 'b1' : 'b2'}" x="${X(q[0]) + 1}" y="96" width="${max(3, X(q[1]) - X(q[0]) - 2)}" height="22"/>`).join('')}${linsp(14.602, 14.897, 12).slice(0, 12).map(q => `<rect x="${X(q)}" y="96" width="${W * .0016}" height="22" fill="${culoare(299792458 / 10 ** q * 1e9) ?? '#700'}"/>`).join('')}<path class="g2" d="M${X(e)} 88V126"/><text x="0" y="142">radio</text><text x="${W}" y="142" text-anchor="end">gama</text></svg>`,
      `${z[2][0].toUpperCase() + z[2].slice(1)}. Lungimea de undă: ${SI2m(L)}, ${mari}. Un foton are ${nr(4.135667696e-15 * f)} eV.`];
  });
  function SI2(f) { const P = [[1e21, 1e18, 'EHz'], [1e18, 1e18, 'EHz'], [1e15, 1e15, 'PHz'], [1e12, 1e12, 'THz'], [1e9, 1e9, 'GHz'], [1e6, 1e6, 'MHz'], [1e3, 1e3, 'kHz'], [0, 1, 'Hz']].find(p => f >= p[0] * .9999); return nr(f / P[1]) + ' ' + P[2]; }
  function SI2m(L) { return L >= 1000 ? nr(L / 1000) + ' km' : SI(L, 'm'); }

  // ================= Cuantică =================
  dem('fante', {
    s: [['l', 'Lungimea de undă λ', 400, 700, 10, 500, x => x + ' nm'], ['d', 'Distanța dintre fante d', 20, 150, 5, 50, x => x + ' µm']], c: [['det', 'Pune un detector care află prin ce fantă trece fiecare foton', false]],
    st: () => ({ p: [], r: samanta(7) }), schimb: s => { cancelAnimationFrame(s.cadru); s.p = []; },
    b: [['Trimite un foton', (s, v) => trimite(s, v, 1)], ['Trimite 1000', (s, v, a) => { const n0 = s.p.length; let f = 0; anima(s, 2500, p => { const t = round(1000 * p * p); trimite(s, v, t - f); f = t; a(); }); }], ['Golește ecranul', s => { cancelAnimationFrame(s.cadru); s.p = []; }]],
  }, (v, W, s) => {
    const n = 60, H = Array(n).fill(0); s.p.forEach(q => H[min(n - 1, floor((q[0] + 30) / 60 * n))]++);
    const I = y => inten(v, y), sum = linsp(-29.5, 29.5, 59).reduce((a, y) => a + I(y), 0), sc = s.p.length / sum, top = max(4, ...H, sc) * 1.1, X = y => (y + 30) / 60 * W, c = culoare(v.l);
    return [`<svg class="grafic" viewBox="0 0 ${W} 300" role="img" aria-label="Ecranul cu ${s.p.length} fotoni"><rect class="ecran" width="${W}" height="150" rx="4"/><path d="${s.p.map(q => `M${X(q[0]).toFixed(1)} ${(6 + 138 * q[1]).toFixed(1)}h.01`).join('')}" stroke="${c}" stroke-width="${W < 420 ? 2.5 : 3}" stroke-linecap="round"/>${H.map((k, i) => `<rect class="b2" x="${(W / n * i + .5).toFixed(1)}" width="${(W / n - 1).toFixed(1)}" y="${(270 - 110 * k / top).toFixed(1)}" height="${(110 * k / top).toFixed(1)}"/>`).join('')}${s.p.length ? `<path class="g2" d="${linsp(-30, 30, 300).map((y, i) => `${i ? 'L' : 'M'}${X(y).toFixed(1)} ${(270 - 110 * sc * I(y) / top).toFixed(1)}`).join('')}"/>` : ''}<path class="axg" d="M0 270H${W}"/>${[-30, -20, -10, 0, 10, 20, 30].map((y, i) => `<text x="${X(y)}" y="290" text-anchor="${i === 0 ? 'start' : i === 6 ? 'end' : 'middle'}">${nr(y)}${i === 6 ? ' mm' : ''}</text>`).join('')}</svg>`,
      `${s.p.length} fotoni ajunși. ${v.det ? 'Detectorul știe fanta, așa că franjele dispar.' : `Franjele sunt la λL/d = ${nr(v.l / v.d)} mm una de alta.`} Fiecare foton lasă un singur punct.`];
  });
  function inten({ l, d, det }, y) { const u = PI * 10 * y / l, s = abs(u) < 1e-9 ? 1 : sin(u) / u; return s * s * (det ? .5 : cos(PI * d * y / l) ** 2); } // fante de 10 µm, ecran la 1 m, y în mm
  function trimite(s, v, n) { while (n > 0 && s.p.length < 8000) { const y = -30 + 60 * s.r(); if (s.r() < inten(v, y)) { s.p.push([y, s.r()]); n--; } } }
  dem('groapa', { s: [['n', 'Nivelul n', 1, 5, 1, 1], ['L', 'Lățimea gropii L', .2, 3, .1, 1, x => nr(x) + ' nm']] }, ({ n, L }, W) => {
    const E1 = .3760301 / L ** 2, A = sqrt(2 / L), pa = x => (A * sin(n * PI * x / L)) ** 2, m = A * A * 1.15;
    return [grafic(W, { x: [0, L], y: [-m, m], xl: 'poziția x (nm)', yl: 'ψ și |ψ|²', inainte: (X, Y) => `<path class="arie" d="M${X(0)} ${Y(0)}${linsp(0, L, 200).map(x => `L${X(x).toFixed(1)} ${Y(pa(x)).toFixed(1)}`).join('')}z"/>`, c: [['g1', pa], ['g2', x => A * sin(n * PI * x / L)]] }) + leg([['g1', '|ψ|², unde poți găsi electronul'], ['g2', 'ψ']]) + date([1, 2, 3, 4, 5].map(k => [`E${'₁₂₃₄₅'[k - 1]}`, (k === n ? '● ' : '') + nr(E1 * k * k) + ' eV'])),
      `Energia: E = n² · E₁ = ${nr(E1 * n * n)} eV. ${n > 1 ? `Există ${n - 1} ${n === 2 ? 'loc' : 'locuri'} din interior unde electronul nu e găsit niciodată.` : 'Nici pe nivelul cel mai jos energia nu este zero.'}`];
  });
  dem('tunel', { s: [['E', 'Energia electronului E', .1, 4, .05, 1, x => nr(x) + ' eV'], ['V', 'Înălțimea barierei V₀', .5, 4, .1, 2, x => nr(x) + ' eV'], ['L', 'Lățimea barierei', .05, 1.5, .05, .3, x => nr(x) + ' nm']] }, ({ E, V, L }, W) => {
    const q = 26.24684, k2 = q * E, kap = q * (V - E), k = sqrt(k2); // 2m/ħ² în 1/(eV·nm²)
    const T = abs(kap) < 1e-9 ? 1 / (1 + q * V * L * L / 4) : kap > 0 ? 1 / (1 + V * V * Math.sinh(sqrt(kap) * L) ** 2 / (4 * E * (V - E))) : 1 / (1 + V * V * sin(sqrt(-kap) * L) ** 2 / (4 * E * (E - V)));
    // integrare exactă pe porțiuni, de la dreapta spre stânga, din unda care iese
    const x0 = -2, x1 = L + 1.2, N = 900, h = (x1 - x0) / N; let R = [cos(k * x1), -k * sin(k * x1)], I = [sin(k * x1), k * cos(k * x1)]; const P = [];
    const pas = ([y, d], c, h) => { const f = y => c * y, k1 = [d, f(y)], a = [d - h / 2 * k1[1], f(y - h / 2 * k1[0])], b = [d - h / 2 * a[1], f(y - h / 2 * a[0])], e = [d - h * b[1], f(y - h * b[0])]; return [y - h / 6 * (k1[0] + 2 * a[0] + 2 * b[0] + e[0]), d - h / 6 * (k1[1] + 2 * a[1] + 2 * b[1] + e[1])]; };
    for (let i = N; i >= 0; i--) { const x = x0 + i * h; P.push([x, R[0], R[0] ** 2 + I[0] ** 2]); const c = x - h / 2 > 0 && x - h / 2 < L ? kap : -k2; R = pas(R, c, h); I = pas(I, c, h); }
    const a2 = 1 / T, m = 4.2;
    return [grafic(W, { x: [x0, x1], y: [0, m], xl: 'poziția (nm)', yl: '|ψ|², față de unda care vine', inainte: (X, Y) => `<rect class="bariera" x="${X(0)}" y="${Y(m * V / 4.4)}" width="${X(L) - X(0)}" height="${Y(0) - Y(m * V / 4.4)}"/><path class="o2" d="M${X(x0)} ${Y(m * E / 4.4)}H${X(x1)}"/>`, c: [['g1', P.map(p => [p[0], p[2] / a2])]] }) + leg([['g1', '|ψ|²'], ['o2', 'energia E, pe scara barierei'], ['bar', 'bariera']]),
      `Probabilitatea de trecere: ${T > .001 ? nr(100 * T) + '%' : nr(T)}. ${E < V ? 'O bilă cu aceeași energie s-ar întoarce de fiecare dată.' : 'Energia trece de barieră, dar o parte din undă tot se poate reflecta.'}`];
  });

  // ================= Nucleară =================
  dem('dezintegrare', {
    s: [['T', 'Timpul de înjumătățire', 1, 30, .01, 8.02, x => nr(x) + ' zile']], st: () => ({ n: Array(400).fill(0), t: 0, i: [400], r: samanta(11) }), schimb: s => { cancelAnimationFrame(s.cadru); s.n.fill(0); s.t = 0; s.i = [400]; },
    b: [['Trece un sfert de înjumătățire', s => cade(s)], ['Rulează 5 înjumătățiri', (s, v, a) => { s.n.fill(0); s.t = 0; s.i = [400]; let f = 0; anima(s, 5000, p => { while (f < floor(20 * p)) { cade(s); f++; } a(); }); }], ['Ia-o de la capăt', s => { cancelAnimationFrame(s.cadru); s.n.fill(0); s.t = 0; s.i = [400]; }]],
  }, ({ T }, W, s) => {
    const cl = W < 480 ? 25 : 40, q = W / cl, r = s.i.at(-1), as = 400 * .5 ** (s.t / 4);
    return [`<svg class="grafic" viewBox="0 0 ${W} ${q * 400 / cl}" role="img" aria-label="${r} nuclee rămase">${s.n.map((d, i) => `<circle class="${d ? 'dus' : 'p1'}" cx="${((i % cl + .5) * q).toFixed(1)}" cy="${((floor(i / cl) + .5) * q).toFixed(1)}" r="${(q * .34).toFixed(1)}"/>`).join('')}</svg>` + grafic(W, { h: 230, x: [0, 5 * T], y: [0, 420], xl: 'zile', yl: 'nuclee rămase', c: [['g1', t => 400 * .5 ** (t / T)], ['g2', s.i.slice(0, 21).map((n, i) => [i * T / 4, n])]] }) + leg([['g1', 'legea exponențială'], ['g2', 'nucleele de mai sus']]),
      `După ${nr(s.t * T / 4)} zile au rămas ${r} din 400. Legea prezice ${nr(as)}. Nimeni nu poate spune care nucleu urmează.`];
  });
  function cade(s) { if (s.t >= 40) return; s.n = s.n.map(d => d || s.r() > .5 ** .25 ? 1 : 0); s.t++; s.i.push(s.n.filter(d => !d).length); }
  const leg5 = (Z, A) => { const N = A - Z; return [15.75 * A, -17.8 * A ** (2 / 3), -.711 * Z * (Z - 1) / A ** (1 / 3), -23.7 * (N - Z) ** 2 / A, (Z % 2 ? N % 2 ? -1 : 0 : N % 2 ? 0 : 1) * 11.18 / sqrt(A)]; };
  dem('legatura', { s: [['Z', 'Protoni Z', 2, 100, 1, 26], ['N', 'Neutroni N', 2, 160, 1, 30]], b: [['Fier-56', (s, v, a, p) => { p('Z', 26); p('N', 30); }], ['Uraniu-235', (s, v, a, p) => { p('Z', 92); p('N', 143); }], ['Kripton-92', (s, v, a, p) => { p('Z', 36); p('N', 56); }], ['Heliu-4', (s, v, a, p) => { p('Z', 2); p('N', 2); }]] }, ({ Z, N }, W) => {
    const A = Z + N, t = leg5(Z, A), B = t.reduce((a, b) => a + b), best = linsp(8, 260, 252).map(a => [a, max(...linsp(floor(a * .37), round(a * .52), max(1, round(a * .52) - floor(a * .37))).map(z => { const u = leg5(z, a); return (u[0] + u[1] + u[2] + u[3]) / a; }))]);
    return [grafic(W, { x: [0, 260], y: [0, 10], xl: 'număr de masă A', yl: 'energie de legătură pe nucleon (MeV)', c: [['g1', best]], extra: (X, Y) => B > 0 ? pct(X(A), Y(B / A)) : '' }) + date([['Volum', nr(t[0], 4) + ' MeV'], ['Suprafață', nr(t[1], 4) + ' MeV'], ['Respingere electrică', nr(t[2], 4) + ' MeV'], ['Asimetrie', nr(t[3], 4) + ' MeV'], ['Pereche', nr(t[4], 3) + ' MeV']]),
      B > 0 ? `A = ${A}: formula dă ${nr(B, 4)} MeV în total, adică ${nr(B / A)} MeV pe nucleon.${A < 12 ? ' La nuclee atât de ușoare formula greșește mult.' : ''}` : `A = ${A}: formula dă o energie negativă, deci un asemenea nucleu nu se ține legat.`];
  });
  dem('reactor', { s: [['k', 'Factorul de multiplicare k', .9, 1.1, .005, 1, x => nr(x, 4)]] }, ({ k }, W) => {
    const N = 1000 * k ** 50; return [grafic(W, { x: [0, 50], y: [0, 6], log: true, xl: 'generația', yl: 'neutroni, scară logaritmică', c: [['o2', () => 3], ['g1', g => 3 + g * log10(k)]] }),
      `După 50 de generații: ${nr(N)}${N < 20 ? '' : ' de'} neutroni. ${k < .9999 ? 'Subcritic: reacția se stinge.' : k > 1.0001 ? 'Supracritic: reacția crește.' : 'Critic: fiecare generație o înlocuiește exact pe cea dinainte, deci puterea stă pe loc.'}`];
  });

  // ================= Relativitate =================
  dem('ceas', { s: [['v', 'Viteza navei', 0, .99, .01, .6, x => nr(x) + ' c']], st: () => ({ t: 0 }), schimb: s => { cancelAnimationFrame(s.cadru); s.t = 0; }, b: [['Pornește ceasurile', (s, v, a) => anima(s, 9000, p => { s.t = 4 * p; a(); })]] }, ({ v }, W, s) => {
    const g = 1 / sqrt(1 - v * v), h = 220, jos = 180, sus = 60, L = jos - sus, tri = u => { u = ((u % 1) + 1) % 1; return u < .5 ? 2 * u : 2 - 2 * u; };
    const x0 = W * .13, dx = v * 2 * L * g, incape = W * .92 - W * .34, sc = min(1, incape / (4 * v * 2 * L || 1)); // s.t în bătăi ale ceasului de pe loc
    const x1 = W * .34, X = t => x1 + v * 2 * L * t * sc, t = s.t, y = jos - L * tri(t), y2 = jos - L * tri(t / g);
    const drum = linsp(0, max(t, 1e-6), 200).map((q, i) => `${i ? 'L' : 'M'}${X(q).toFixed(1)} ${(jos - L * tri(q / g)).toFixed(1)}`).join('');
    return [`<svg class="grafic" viewBox="0 0 ${W} ${h}" role="img" aria-label="Două ceasuri cu lumină"><path class="oglinda" d="M${x0 - 28} ${sus}h56M${x0 - 28} ${jos}h56M${X(t) - 28} ${sus}h56M${X(t) - 28} ${jos}h56"/><path class="o2" d="M${x0} ${sus}V${jos}"/><path class="g2" d="${drum}"/><circle class="p2" cx="${x0}" cy="${y}" r="7"/><circle class="p2" cx="${X(t)}" cy="${y2}" r="7"/><text x="${x0}" y="30" text-anchor="middle">pe loc</text><text x="${x1 - 28}" y="30">pe navă, văzut de tine</text><text x="${x0}" y="208" text-anchor="middle">${floor(t + 1e-9)} bătăi</text><text x="${x1 - 28}" y="208">${floor(t / g + 1e-9)} bătăi</text></svg>`,
      `γ = ${nr(g, 4)}. Cât trece o oră pe navă, la tine trec ${nr(g, 4)} ore. Lumina de pe navă merge pe diagonală, deci drumul ei e mai lung.${sc < .99 ? ' Distanțele pe orizontală sunt micșorate ca să încapă.' : ''}`];
  });
  dem('gps', { s: [['h', 'Altitudinea orbitei', 200, 36000, 100, 20200, x => nr(x, 5) + ' km']] }, ({ h }, W) => {
    const M = 3.986004418e14 / 299792458 ** 2 * 86400 * 1e6, R = 6.371e6, v = z => -M / (2 * (R + z * 1e3)), g = z => M * (1 / R - 1 / (R + z * 1e3)), n = v(h) + g(h);
    return [grafic(W, { x: [0, 36000], y: [-40, 60], xl: 'altitudine (km)', yl: 'µs pe zi față de un ceas de la sol', c: [['g2', v], ['o2', g], ['g1', z => v(z) + g(z)]], extra: (X, Y) => pct(X(h), Y(n), 'p1') }) + leg([['g2', 'din viteză'], ['o2', 'din gravitație'], ['g1', 'suma']]),
      `Viteza: ${nr(v(h))} µs/zi. Gravitația: +${nr(g(h))} µs/zi. Suma: ${n > 0 ? '+' : ''}${nr(n)} µs/zi, adică un drum al luminii de ${nr(abs(n) * .299792458)} km.${abs(n) < .6 ? ' Aici efectele aproape se anulează.' : ''}`];
  });

  // ================= Atomi =================
  dem('orbital', { a: [['o', 'Orbitalul', { '1s': '1s', '2s': '2s', '2p': '2p', '3s': '3s', '3p': '3p', '3d': '3d (z²)' }, '2p']] }, ({ o }, W, s, out) => {
    // r în raze Bohr; z e verticala
    const F = { '1s': [6, (r) => exp(-r)], '2s': [14, r => (2 - r) * exp(-r / 2)], '2p': [14, (r, z) => z * exp(-r / 2)], '3s': [28, r => (27 - 18 * r + 2 * r * r) * exp(-r / 3)], '3p': [28, (r, z) => (6 - r) * z * exp(-r / 3)], '3d': [28, (r, z) => (3 * z * z - r * r) * exp(-r / 3)] }[o];
    const n = 320, [R, f] = F, val = new Float32Array(n * n); let m = 0;
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = (i + .5 - n / 2) / (n / 2) * R, z = -(j + .5 - n / 2) / (n / 2) * R, p = f(Math.hypot(x, z), z); val[j * n + i] = p; m = max(m, abs(p)); }
    const c = document.createElement('canvas'); c.width = c.height = n; c.className = 'nor'; c.setAttribute('role', 'img'); c.setAttribute('aria-label', 'Norul orbitalului ' + o);
    const x = c.getContext('2d'), im = x.createImageData(n, n);
    val.forEach((p, i) => { const t = (abs(p) / m) ** .75, k = p > 0 ? [255, 201, 40] : [104, 205, 226], b = [4, 26, 33]; for (let q = 0; q < 3; q++) im.data[4 * i + q] = b[q] + (k[q] - b[q]) * t; im.data[4 * i + 3] = 255; });
    x.putImageData(im, 0, 0); out.replaceChildren(c);
    const nod = { '1s': 'Niciun nod: probabilitatea scade lin de la nucleu.', '2s': 'Un nod sferic, la 2 raze Bohr de nucleu.', '2p': 'Un plan nodal trece prin nucleu.', '3s': 'Două noduri sferice.', '3p': 'Un plan nodal și un nod sferic.', '3d': 'Două conuri nodale.' }[o];
    return [null, `${nod} Cadrul are ${nr(2 * R * .0529177)} nm. Cele două culori sunt cele două semne ale lui ψ; zonele slabe sunt luminate în plus ca să se vadă.`];
  });
  const EL = 'H Hidrogen,He Heliu,Li Litiu,Be Beriliu,B Bor,C Carbon,N Azot,O Oxigen,F Fluor,Ne Neon,Na Sodiu,Mg Magneziu,Al Aluminiu,Si Siliciu,P Fosfor,S Sulf,Cl Clor,Ar Argon,K Potasiu,Ca Calciu,Sc Scandiu,Ti Titan,V Vanadiu,Cr Crom,Mn Mangan,Fe Fier,Co Cobalt,Ni Nichel,Cu Cupru,Zn Zinc,Ga Galiu,Ge Germaniu,As Arsen,Se Seleniu,Br Brom,Kr Kripton'.split(',').map(s => s.split(' '));
  dem('electroni', { s: [['Z', 'Elementul Z', 1, 36, 1, 8, z => `${z}, ${EL[z - 1][1]}`]] }, ({ Z }, W) => {
    const o = [['1s', 2], ['2s', 2], ['2p', 6], ['3s', 2], ['3p', 6], ['4s', 2], ['3d', 10], ['4p', 6]], c = {}; let r = Z; for (const [k, m] of o) { const q = min(r, m); if (q) c[k] = q; r -= q; }
    if (Z === 24) { c['4s'] = 1; c['3d'] = 5; } if (Z === 29) { c['4s'] = 1; c['3d'] = 10; }
    const str = [1, 2, 3, 4].map(n => Object.entries(c).filter(([k]) => +k[0] === n).reduce((s, [, q]) => s + q, 0)).filter(Boolean), S = min(W, 340), m = S / 2;
    const ord = Object.entries(c).sort((a, b) => a[0][0] - b[0][0] || 'spd'.indexOf(a[0][1]) - 'spd'.indexOf(b[0][1])), ext = str.at(-1);
    return [`<svg class="grafic centrat" style="max-width:${S}px" viewBox="0 0 ${S} ${S}" role="img" aria-label="Straturi: ${str.join(', ')}">${str.map((n, i) => { const R = 34 + i * (m - 44) / 3.2; return `<circle class="ax" fill="none" cx="${m}" cy="${m}" r="${R}"/>` + Array.from({ length: n }, (_, j) => { const u = 2 * PI * j / n - PI / 2; return `<circle class="${i === str.length - 1 ? 'p2' : 'p1'}" cx="${(m + R * cos(u)).toFixed(1)}" cy="${(m + R * sin(u)).toFixed(1)}" r="5"/>`; }).join(''); }).join('')}<text class="simbol" x="${m}" y="${m + 8}" text-anchor="middle">${EL[Z - 1][0]}</text></svg>`,
      `${ord.map(([k, q]) => k + `<sup>${q}</sup>`).join(' ')}. Straturi: ${str.join(', ')}; pe ultimul ${ext === 1 ? 'e un electron' : `sunt ${ext} electroni`}.${Z === 24 || Z === 29 ? ' Excepție: un electron din 4s trece în 3d.' : ''} Cercurile numără electronii, nu arată orbite.`];
  });
  dem('legatura2', { s: [['r', 'Distanța dintre nuclee', .4, 4, .001, .741, x => nr(x) + ' Å']] }, ({ r }, W) => {
    const E = x => 4.75 * ((1 - exp(-1.94 * (x - .741))) ** 2 - 1), F = -2 * 4.75 * 1.94 * (1 - exp(-1.94 * (r - .741))) * exp(-1.94 * (r - .741)), m = W / 2, u = W / 9;
    return [`<svg class="grafic" viewBox="0 0 ${W} 110" role="img" aria-label="Doi atomi de hidrogen"><circle class="arie" cx="${m - r * u / 1}" cy="55" r="${min(52, u * .9)}"/><circle class="arie" cx="${m + r * u / 1}" cy="55" r="${min(52, u * .9)}"/><circle class="p2" cx="${m - r * u}" cy="55" r="5"/><circle class="p2" cx="${m + r * u}" cy="55" r="5"/></svg>` + grafic(W, { x: [.4, 4], y: [-5.5, 6], xl: 'distanța (Å)', yl: 'energia (eV)', c: [['g1', E]], extra: (X, Y) => E(r) < 6 ? pct(X(r), Y(E(r))) : '' }),
      `Energia: ${nr(E(r))} eV. ${abs(r - .741) < .006 ? 'Fundul gropii: aici stă molecula H₂. Ca să rupi legătura urci 4,75 eV.' : F > 0 ? 'Prea aproape: nucleele se resping.' : r > 3 ? 'Aproape fără legătură.' : 'Prea departe: atomii se atrag.'}`];
  });

  // ================= Reacții =================
  dem('arrhenius', { s: [['T', 'Temperatura T', 273, 500, 1, 298, x => `${x} K (${x - 273} °C)`], ['E', 'Energia de activare', 10, 100, 1, 50, x => x + ' kJ/mol']] }, ({ T, E }, W) => {
    const R = .008314462618, f = T => x => x <= 0 ? NaN : log10(2 / sqrt(PI) * (R * T) ** -1.5 * sqrt(x)) - x / (R * T) * Math.LOG10E, k = exp(-E / R * (1 / T - 1 / 298));
    return [grafic(W, { ml: 56, x: [0, 110], y: [-20, 0], log: true, xl: 'energia (kJ/mol)', yl: 'densitatea moleculelor, scară logaritmică', inainte: (X, Y) => `<rect class="bariera" x="${X(E)}" y="${Y(0)}" width="${X(110) - X(E)}" height="${Y(-20) - Y(0)}"/>`, c: [['o2', f(298)], ['g1', f(T)]] }) + leg([['g1', `la ${T} K`], ['o2', 'la 298 K'], ['bar', 'peste energia de activare']]),
      `Factorul Arrhenius e<sup>−Ea/RT</sup> = ${nr(exp(-E / R / T))}. ${T === 298 ? 'La 298 K suntem chiar la punctul de comparație.' : `Față de 298 K, viteza se înmulțește cu ${nr(k)}.`}`];
  });
  dem('echilibru', { s: [['a', 'Constanta directă, A → B', .02, 1, .02, .3, x => nr(x) + ' /s'], ['b', 'Constanta inversă, B → A', 0, 1, .02, .1, x => nr(x) + ' /s']] }, ({ a, b }, W) => {
    const A = t => 100 * (b + a * exp(-(a + b) * t)) / (a + b); return [grafic(W, { x: [0, 20], y: [0, 105], xl: 'timp (s)', yl: 'procente', c: [['g2', A], ['g1', t => 100 - A(t)]] }) + leg([['g2', 'A'], ['g1', 'B']]),
      `${b ? `K = kd/ki = ${nr(a / b)}.` : 'Fără reacție inversă, totul se transformă în B.'} La echilibru: ${nr(100 * b / (a + b))}% A și ${nr(100 * a / (a + b))}% B. ${b ? 'Reacțiile continuă, dar cu viteze egale.' : ''}`];
  });
  dem('titrare', { s: [['V', 'NaOH turnat', 0, 50, .1, 10, x => nr(x) + ' mL']] }, ({ V }, W) => {
    const pH = v => { const c = .1 * (25 - v) / (25 + v), h = c >= 0 ? (c + sqrt(c * c + 4e-14)) / 2 : 2e-14 / (-c + sqrt(c * c + 4e-14)); return -log10(h); }, p = pH(V);
    return [grafic(W, { x: [0, 50], y: [0, 14], xl: 'NaOH 0,1 M (mL)', yl: 'pH', c: [['g1', linsp(0, 50, 1000).map(v => [v, pH(v)])]], extra: (X, Y) => pct(X(V), Y(p)) }), `pH = ${p.toFixed(2).replace('.', ',')}. ${abs(V - 25) < .05 ? 'Punctul de echivalență: acidul și baza s-au consumat exact.' : V < 25 ? `Mai lipsesc ${nr(25 - V)} mL până la neutralizare.` : `Baza e în exces cu ${nr(V - 25)} mL.`}`];
  });

  // ================= Semiconductori =================
  dem('dioda', { s: [['V', 'Tensiunea pe diodă', -.2, .7, .005, .6, x => nr(x) + ' V']], c: [['l', 'Arată curentul pe scară logaritmică', false]] }, ({ V, l }, W) => {
    const VT = 8.617333262e-5 * 300, I = v => 1e-12 * (exp(v / VT) - 1), i = I(V); return [l ? grafic(W, { x: [0, .7], y: [-12, 0], log: true, ml: 56, xl: 'tensiune (V)', yl: 'curent (A)', c: [['g1', v => v > .005 ? log10(I(v)) : NaN]], extra: (X, Y) => V > .005 ? pct(X(V), Y(log10(i))) : '' }) : grafic(W, { x: [-.2, .7], y: [-5, 100], xl: 'tensiune (V)', yl: 'curent (mA)', c: [['g1', v => I(v) * 1e3]], extra: (X, Y) => i < .1 ? pct(X(V), Y(i * 1e3)) : '' }),
      `Curentul: ${SI(i, 'A')}. La fiecare 59,5 mV în plus curentul crește de 10 ori.${i > .5 ? ' O diodă mică reală s-ar arde aici.' : V < 0 ? ' În sens invers trece aproape nimic.' : ''}`];
  });
  dem('mosfet', { s: [['g', 'Tensiunea pe poartă Vgs', 0, 5, .1, 3, x => nr(x) + ' V'], ['d', 'Tensiunea drenă–sursă Vds', 0, 5, .1, 1, x => nr(x) + ' V']] }, ({ g, d }, W) => {
    const I = (g, d) => g <= 1 ? 0 : d < g - 1 ? 2 * ((g - 1) * d - d * d / 2) : (g - 1) ** 2, i = I(g, d);
    return [grafic(W, { x: [0, 5], y: [0, 17], xl: 'Vds (V)', yl: 'curentul (mA)', c: [...[2, 3, 4, 5].map(q => ['o3', x => I(q, x)]), ['o2', x => x * x], ['g1', x => I(g, x)]], extra: (X, Y) => pct(X(d), Y(i)) }) + leg([['g1', 'Vgs ales'], ['o3', 'Vgs = 2, 3, 4, 5 V'], ['o2', 'începutul saturației']]),
      `Curentul: ${nr(i)} mA. ${g <= 1 ? 'Blocat: poarta nu trece de pragul de 1 V, deci nu există canal.' : d < g - 1 ? 'Regim liniar: canalul merge de la sursă la drenă.' : 'Saturație: canalul s-a strangulat lângă drenă, curentul nu mai crește cu Vds.'}`];
  });
  dem('sumator', { s: [['a', 'Primul număr', 0, 15, 1, 5], ['b', 'Al doilea număr', 0, 15, 1, 3]] }, ({ a, b }) => {
    const r = [], C = [0]; for (let i = 0; i < 4; i++) { const x = a >> i & 1, y = b >> i & 1, c = C[i]; C.push(x & y | c & (x ^ y)); r.push([x, y, c, x ^ y ^ c, C[i + 1]]); }
    const bit = x => `<b class="bit${x ? ' unu' : ''}">${x}</b>`;
    return [`<div class="tabel"><table><thead><tr><th>Coloana</th>${[8, 4, 2, 1].map(x => `<th>${x}</th>`).join('')}</tr></thead><tbody>${[['Transport intrat', 2], ['Primul număr', 0], ['Al doilea număr', 1], ['Bitul sumei', 3], ['Transport ieșit', 4]].map(([t, k]) => `<tr><td>${t}</td>${[3, 2, 1, 0].map(i => `<td>${bit(r[i][k])}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`,
      `${a} + ${b} = ${a + b}, adică ${(a + b).toString(2).padStart(5, '0')} în binar. ${C[4] ? 'Transportul final e 1: suma nu încape în 4 biți.' : `Transportul a trecut prin ${C.slice(1).filter(Boolean).length} coloane.`}`];
  });

  // ================= Senzori =================
  dem('ecou', { s: [['d', 'Distanța până la perete', .05, 4, .05, 1, x => nr(x) + ' m'], ['e', 'Eroarea ceasului', 0, 4, 1, 1, x => ['0,1 ns', '1 ns', '10 ns', '100 ns', '1 µs'][x]]] }, ({ d, e }, W) => {
    const E = 1e-10 * 10 ** e, ts = 2 * d / 343, tl = 2 * d / 299792458, X = W - 70, x = 34 + (X - 34) * d / 4;
    return [`<svg class="grafic" viewBox="0 0 ${W} 120" role="img" aria-label="Senzorul și peretele la ${nr(d)} m"><rect class="b1" x="4" y="40" width="26" height="40" rx="4"/><path class="g2" d="M34 50H${x - 6}"/><path class="o2" d="M${x - 6} 70H34"/><rect class="b2" x="${x}" y="14" width="12" height="92"/><text x="${x + 18}" y="64">perete</text></svg>` + date([['Sunet, dus-întors', SI(ts, 's')], ['Lumină, dus-întors', SI(tl, 's')], ['Greșeala la sunet', SI(343 * E / 2, 'm')], ['Greșeala la lumină', SI(299792458 * E / 2, 'm')]]),
      `Lumina face drumul de ${nr(ts / tl)} ori mai repede, deci același ceas produce la lumină o eroare de tot atâtea ori mai mare.`];
  });
  dem('adc', { s: [['f', 'Frecvența de eșantionare', 4, 80, 1, 40, x => x + ' Hz'], ['n', 'Rezoluția', 1, 8, 1, 3, x => x + (x === 1 ? ' bit' : ' biți')]] }, ({ f, n }, W) => {
    const s = t => sin(2 * PI * 5 * t + .35), q = 2 / 2 ** n, cu = x => min(1 - q / 2, max(-1 + q / 2, (floor((x + 1) / q) + .5) * q - 1)), P = linsp(0, 1, f).map(t => [t, cu(s(t))]), tr = P.flatMap((p, i) => i ? [[p[0], P[i - 1][1]], p] : [p]), k = round(5 / f), fa = abs(5 - k * f), al = f < 10;
    return [grafic(W, { x: [0, 1], y: [-1.15, 1.15], xl: 'timp (s)', yl: 'semnalul', c: [['o2', s], ...(al ? [['o3', t => sin(2 * PI * (5 - k * f) * t + .35)]] : []), ['g1', tr]], extra: (X, Y) => P.map(p => `<circle class="p1" cx="${X(p[0]).toFixed(1)}" cy="${Y(p[1]).toFixed(1)}" r="3"/>`).join('') }) + leg([['o2', 'semnalul real, 5 Hz'], ['g1', 'ce păstrează convertorul'], ...(al ? [['o3', 'semnalul fals']] : [])]),
      `${2 ** n} trepte, fiecare de ${nr(q)}. ${al ? `Sub 10 Hz apare aliasing: citirile par să vină de la ${fa ? `un semnal de ${nr(fa)} Hz` : 'o valoare constantă'}.` : f === 10 ? 'Exact 10 Hz e limita: depinde de clipa în care cazi pe undă.' : 'Eșantionezi de peste două ori pe perioadă, deci frecvența se poate recupera.'}`];
  });
  dem('filtru', { s: [['a', 'Coeficientul α', .8, 1, .005, .98, x => nr(x, 3)], ['b', 'Deriva giroscopului', 0, 5, .5, 2, x => nr(x) + ' °/s']], }, ({ a, b }, W) => {
    const r = samanta(3), dt = .02, N = 750, u = t => 20 * sin(.8 * t) + 8 * sin(1.9 * t), R = [], G = [], A = [], F = []; let g = 0, f = 0, e = [0, 0, 0];
    for (let i = 0; i <= N; i++) { const t = i * dt, x = u(t), w = i ? (x - u(t - dt)) / dt + b + gauss(r) * .5 : 0, ac = x + gauss(r) * 5; g += w * dt; f = i ? a * (f + w * dt) + (1 - a) * ac : ac; R.push([t, x]); G.push([t, g]); A.push([t, ac]); F.push([t, f]); [g, ac, f].forEach((q, j) => e[j] += (q - x) ** 2 / N); }
    e = e.map(sqrt);
    return [grafic(W, { x: [0, 15], y: [-45, 70], xl: 'timp (s)', yl: 'unghi (°)', c: [['zgomot', A], ['g2', G], ['o3', R], ['g1', F]] }) + leg([['zgomot', 'accelerometrul'], ['g2', 'giroscopul adunat'], ['o3', 'unghiul real'], ['g1', 'filtrul']]),
      `Eroarea medie: giroscop ${nr(e[0])}°, accelerometru ${nr(e[1])}°, filtru ${nr(e[2])}°. ${a >= .9999 ? 'La α = 1 nu mai asculți accelerometrul, deci deriva se adună.' : ''}`];
  });

  // ================= Pixeli =================
  const lin = c => { c /= 255; return c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4; }, gam = l => { l = min(1, max(0, l)); return round(255 * (l <= .0031308 ? 12.92 * l : 1.055 * l ** (1 / 2.4) - .055)); };
  dem('subpixel', { s: [['r', 'Roșu', 0, 255, 1, 255], ['g', 'Verde', 0, 255, 1, 180], ['b', 'Albastru', 0, 255, 1, 40]] }, ({ r, g, b }, W) => {
    const h = 170, L = [lin(r), lin(g), lin(b)], S = W * .56, p = S / 3, w = p / 3, Y = .2126 * L[0] + .7152 * L[1] + .0722 * L[2];
    let s = ''; for (let j = 0; j < 2; j++) for (let i = 0; i < 3; i++) [`rgb(${r},0,0)`, `rgb(0,${g},0)`, `rgb(0,0,${b})`].forEach((c, k) => { s += `<rect x="${(i * p + k * w + w * .14).toFixed(1)}" y="${j * h / 2 + 6}" width="${(w * .72).toFixed(1)}" height="${h / 2 - 12}" rx="${w * .18}" fill="${c}"/>`; });
    return [`<svg class="grafic" viewBox="0 0 ${W} ${h}" role="img" aria-label="Subpixelii măriți și culoarea văzută de departe"><rect width="${S}" height="${h}" fill="#000"/>${s}<rect x="${S + 12}" width="${W - S - 12}" height="${h}" fill="rgb(${r},${g},${b})"/></svg>` + date([['Lumină roșie', nr(100 * L[0]) + '%'], ['Lumină verde', nr(100 * L[1]) + '%'], ['Lumină albastră', nr(100 * L[2]) + '%'], ['Luminanța Y', nr(100 * Y) + '% din alb']]),
      `Stânga: șase pixeli măriți. Dreapta: ce vede ochiul de departe. Valoarea 128 nu înseamnă jumătate de lumină, ci ${nr(100 * lin(128))}%.`];
  });
  dem('malus', { s: [['u', 'Unghiul dintre polarizoare', 0, 90, 1, 45, x => x + '°']] }, ({ u }, W) => {
    const I = cos(u * PI / 180) ** 2, R = min(58, W * .13), y = 80, x1 = W * .3, x2 = W * .66, gr = (x, a) => `<g transform="translate(${x} ${y}) rotate(${a})"><circle class="fond" r="${R}"/>${linsp(-.8, .8, 8).map(q => `<path class="axg" d="M${q * R} ${-R * sqrt(1 - q * q)}V${R * sqrt(1 - q * q)}"/>`).join('')}</g>`, raza = (a, b, o) => `<path class="raza" style="opacity:${o}" d="M${a} ${y}H${b}"/>`;
    return [`<svg class="grafic" viewBox="0 0 ${W} 170" role="img" aria-label="Lumina prin două polarizoare">${raza(0, x1, 1)}${raza(x1, x2, .5)}${raza(x2, W, I / 2)}${gr(x1, 0)}${gr(x2, u)}<text x="${x1}" y="162" text-anchor="middle">0°</text><text x="${x2}" y="162" text-anchor="middle">${u}°</text></svg>`,
      `Din lumina ajunsă la al doilea polarizor trece cos²(${u}°) = ${nr(100 * I)}%. Din lumina nepolarizată de la început rămâne ${nr(50 * I)}%.${u === 90 ? ' Un pixel LCD real mai scapă puțină lumină, deci negrul lui nu e perfect.' : ''}`];
  });
  dem('bayer', { s: [['n', 'Pixeli pe lățime', 12, 96, 4, 32]] }, ({ n }, W, s, out) => {
    const m = round(n * .75), T = (x, y) => { // scena, în coordonate 0–1; dungile fine păcălesc senzorul
      if (Math.hypot(x - .3, y - .36) < .17) return [255, 180, 40]; if (y > .72) return floor(x * 24) % 2 ? [245, 245, 245] : [20, 24, 28]; if (x > .62 && y > .3) return [190, 45, 40]; return [70 + 60 * y, 130 + 60 * y, 190]; };
    const sc = [], cul = (x, y) => y % 2 ? x % 2 ? 2 : 1 : x % 2 ? 1 : 0; // RGGB
    for (let y = 0; y < m; y++) for (let x = 0; x < n; x++) { const a = [0, 0, 0]; for (const [i, j] of [[.17, .17], [.5, .17], [.83, .17], [.17, .5], [.5, .5], [.83, .5], [.17, .83], [.5, .83], [.83, .83]]) T((x + i) / n, (y + j) / m).forEach((c, k) => a[k] += lin(c) / 9); sc.push(a); }
    const la = (x, y) => sc[y * n + x], ref = []; let er = 0;
    for (let y = 0; y < m; y++) for (let x = 0; x < n; x++) { const p = [0, 1, 2].map(k => { if (cul(x, y) === k) return la(x, y)[k]; let s = 0, c = 0; for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) { const X = x + i, Y = y + j; if (X >= 0 && Y >= 0 && X < n && Y < m && cul(X, Y) === k) { s += la(X, Y)[k]; c++; } } return s / c; }); p.forEach((q, k) => er += abs(gam(q) - gam(la(x, y)[k])) / (3 * n * m)); ref.push(p); }
    const pan = (t, f) => { const c = document.createElement('canvas'); c.width = n; c.height = m; c.setAttribute('role', 'img'); c.setAttribute('aria-label', t); const g = c.getContext('2d'), im = g.createImageData(n, m); for (let i = 0; i < n * m; i++) { const q = f(i); for (let k = 0; k < 3; k++) im.data[4 * i + k] = gam(q[k]); im.data[4 * i + 3] = 255; } g.putImageData(im, 0, 0); const F = document.createElement('figure'), l = document.createElement('figcaption'); l.textContent = t; F.append(c, l); return F; };
    const d = document.createElement('div'); d.className = 'trei'; d.append(pan('Scena', i => sc[i]), pan('Ce măsoară senzorul', i => [0, 1, 2].map(k => cul(i % n, floor(i / n)) === k ? sc[i][k] : 0)), pan('Imaginea refăcută', i => ref[i])); out.replaceChildren(d);
    return [null, `Fiecare pixel a măsurat o singură culoare din trei. După interpolare, un canal greșește în medie cu ${nr(er)} trepte din 255, mai ales la dungi și la margini.`];
  });

  // ================= AI =================
  dem('neuron', { s: [['a', 'Ponderea w₁', -3, 3, .1, 1], ['c', 'Ponderea w₂', -3, 3, .1, 1], ['b', 'Termenul liber b', -3, 3, .1, -1.5], ['m', 'Multiplică tot cu', 1, 10, 1, 1]] }, ({ a, c, b, m }, W) => {
    const z = (x, y) => m * (a * x + c * y + b), s = q => 1 / (1 + exp(-q)), S = min(W, 420), X = x => 44 + (x + .5) / 2 * (S - 60), Y = y => S - 44 - (y + .5) / 2 * (S - 60), n = 28, w = (S - 60) / n; let h = '';
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const p = s(z(-.5 + 2 * (i + .5) / n, -.5 + 2 * (j + .5) / n)); h += `<rect class="${p > .5 ? 'b1' : 'p2'}" style="opacity:${(abs(p - .5) * 1.3).toFixed(2)}" x="${(44 + i * w).toFixed(1)}" y="${(S - 44 - (j + 1) * w).toFixed(1)}" width="${(w + .3).toFixed(1)}" height="${(w + .3).toFixed(1)}"/>`; }
    const P = [[0, 0], [0, 1], [1, 0], [1, 1]], ok = P.filter(([x, y]) => (s(z(x, y)) > .5) === !!(x && y)).length;
    return [`<svg class="grafic centrat" style="max-width:${S}px" viewBox="0 0 ${S} ${S}" role="img" aria-label="Harta răspunsului neuronului">${h}${P.map(([x, y]) => `<circle class="${x && y ? 'plin' : 'gol'}" cx="${X(x)}" cy="${Y(y)}" r="9"/><text class="tare" x="${X(x)}" y="${Y(y) - 15}" text-anchor="middle">${s(z(x, y)).toFixed(2).replace('.', ',')}</text>`).join('')}<text x="${X(0)}" y="${S - 22}" text-anchor="middle">x₁ = 0</text><text x="${X(1)}" y="${S - 22}" text-anchor="middle">1</text><text x="36" y="${Y(0) + 5}" text-anchor="end">0</text><text x="36" y="${Y(1) + 5}" text-anchor="end">x₂ 1</text></svg>`,
      `Neuronul nimerește ${ok} din 4 cazuri ale porții ȘI. ${ok === 4 ? 'Linia separă punctul plin de celelalte; ponderile mai mari îl fac mai sigur pe el.' : 'Mută linia până când doar punctul plin e de partea lui 1.'}`];
  });
  dem('gradient', { s: [['e', 'Rata de învățare', .01, 1.1, .01, .1], ['n', 'Pași', 0, 40, 1, 10]] }, ({ e, n }, W) => {
    const w = [0]; for (let i = 0; i < n; i++) w.push(w[i] - e * 2 * (w[i] - 3)); const u = w.at(-1), L = q => (q - 3) ** 2;
    return [grafic(W, { x: [-3, 9], y: [0, 30], xl: 'ponderea w', yl: 'pierderea (w − 3)²', c: [['g1', L], ['g2 subtire', w.map(q => [q, L(q)])]], extra: (X, Y) => w.filter(q => q >= -3 && q <= 9 && L(q) <= 30).map((q, i, l) => `<circle class="p2" cx="${X(q).toFixed(1)}" cy="${Y(L(q)).toFixed(1)}" r="${i === l.length - 1 ? 6 : 3.5}"/>`).join('') }),
      `După ${n} pași: w = ${nr(u, 4)}, pierderea ${nr(L(u))}. ${e > 1 ? 'Rata e peste 1: fiecare pas sare mai departe decât precedentul.' : e === 1 ? 'La rata 1 sare la nesfârșit între 0 și 6.' : e > .5 ? 'Sare dintr-o parte în alta, dar se apropie.' : 'Coboară lin spre w = 3.'}`];
  });
  dem('softmax', { s: [['a', 'Scorul 1', -3, 5, .1, 2], ['b', 'Scorul 2', -3, 5, .1, 1], ['c', 'Scorul 3', -3, 5, .1, .1], ['T', 'Temperatura', .1, 5, .1, 1]] }, ({ a, b, c, T }, W) => {
    const m = max(a, b, c), e = [a, b, c].map(x => exp((x - m) / T)), s = e[0] + e[1] + e[2], p = e.map(x => x / s), H = -p.reduce((q, x) => q + (x > 0 ? x * Math.log2(x) : 0), 0);
    return [`<svg class="grafic" viewBox="0 0 ${W} 132" role="img" aria-label="Probabilitățile">${p.map((x, i) => `<text x="0" y="${28 + i * 44}">${i + 1}</text><rect class="b2" x="22" y="${8 + i * 44}" width="${W - 92}" height="30" rx="3"/><rect class="b1" x="22" y="${8 + i * 44}" width="${(W - 92) * x}" height="30" rx="3"/><text class="tare" x="${W}" y="${28 + i * 44}" text-anchor="end">${(100 * x).toFixed(1).replace('.', ',')}%</text>`).join('')}</svg>`,
      `Suma e mereu 100%. ${T < .5 ? 'Temperatura mică: câștigă aproape mereu scorul cel mai mare.' : T > 2 ? 'Temperatura mare: alegerile devin aproape egale.' : 'La temperatura 1 vezi softmax-ul obișnuit.'} Nesiguranța este de ${nr(H)} biți din cel mult 1,58.`];
  });

  // ================= ADN =================
  const COD = 'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG', AA = { F: 'Phe', L: 'Leu', S: 'Ser', Y: 'Tyr', '*': 'Stop', C: 'Cys', W: 'Trp', P: 'Pro', H: 'His', Q: 'Gln', R: 'Arg', I: 'Ile', M: 'Met', T: 'Thr', N: 'Asn', K: 'Lys', V: 'Val', A: 'Ala', D: 'Asp', E: 'Glu', G: 'Gly' };
  const aa = c => COD[16 * 'TCAG'.indexOf(c[0]) + 4 * 'TCAG'.indexOf(c[1]) + 'TCAG'.indexOf(c[2])];
  dem('codon', { i: [['s', 'Catena codantă a ADN-ului, 5′ → 3′', 'ATGGCTTGGTAA']], st: () => ({ r: samanta(5) }), b: [['Schimbă o bază la întâmplare', (s, v, a, p) => { const t = v.s.toUpperCase().replace(/[^ACGT]/g, ''); if (!t) return; const i = floor(s.r() * t.length), n = 'ACGT'.replace(t[i], '')[floor(s.r() * 3)]; p('s', t.slice(0, i) + n + t.slice(i + 1)); }], ['Șterge a patra bază', (s, v, a, p) => p('s', v.s.slice(0, 3) + v.s.slice(4))], ['Pune secvența la loc', (s, v, a, p) => p('s', 'ATGGCTTGGTAA')]] }, ({ s }) => {
    const t = s.toUpperCase().replace(/U/g, 'T').replace(/[^ACGT]/g, '').slice(0, 90), c = t.match(/.{3}/g) ?? [], V = ['ATG', 'GCT', 'TGG', 'TAA'], st = c.findIndex(x => aa(x) === '*'), pr = c.slice(0, st < 0 ? c.length : st + 1).map(aa);
    const baza = x => `<b class="baza z${x}">${x}</b>`, orig = 'MAW*', acum = pr.join('');
    return [`<div class="codoni">${c.map((x, i) => `<div class="codon${st >= 0 && i > st ? ' dupa' : ''}"><span>${[...x].map(baza).join('')}</span><span class="arn">${[...x.replace(/T/g, 'U')].map(q => `<i>${q}</i>`).join('')}</span><strong>${AA[aa(x)]}</strong></div>`).join('')}</div>`,
      !c.length ? 'Scrie cel puțin trei baze: A, C, G sau T.' : c[0] !== 'ATG' ? `Primul codon nu mai este ATG, deci ribozomul nu mai are de unde începe aici.` : acum === orig ? (t === 'ATGGCTTGGTAA' ? 'Proteina din exemplu: Met–Ala–Trp, apoi Stop.' : 'Mutație silențioasă: baza s-a schimbat, proteina nu.') : `Proteina: ${pr.map(x => AA[x]).join('–')}. ${st < 0 ? 'Lipsește codonul Stop, deci ribozomul ar citi mai departe.' : st < 3 ? 'Stop apare prea devreme, deci proteina e mai scurtă.' : 'Un aminoacid s-a schimbat.'}`];
  });
  dem('pcr', { s: [['n', 'Cicluri', 0, 40, 1, 30], ['e', 'Eficiența', 50, 100, 1, 100, x => x + '%']] }, ({ n, e }, W) => {
    const N = 10 * (1 + e / 100) ** n; return [grafic(W, { ml: 56, x: [0, 40], y: [0, 14], log: true, xl: 'ciclul', yl: 'copii, scară logaritmică', c: [['o2', x => 1 + x * log10(2)], ['g1', x => 1 + x * log10(1 + e / 100)]], extra: (X, Y) => pct(X(n), Y(log10(N))) }) + leg([['g1', 'eficiența aleasă'], ['o2', 'eficiență 100%']]),
      `10 × ${nr(1 + e / 100)}<sup>${n}</sup> = ${nr(N)} copii. ${n > 32 ? 'În eprubetă creșterea se oprește mai devreme, fiindcă se termină materialele.' : ''}`];
  });

  // ================= Calculatorul din interior =================
  const tabel = (cap, r) => `<div class="tabel" tabindex="0"><table><thead><tr>${cap.map(x => `<th>${x}</th>`).join('')}</tr></thead><tbody>${r.map(l => `<tr>${l.map(x => `<td>${x}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
  const bitB = x => `<b class="bit${+x ? ' unu' : ''}">${x}</b>`, sirBiti = s => `<span class="sirbiti">${[...s].map(bitB).join('')}</span>`;
  const hex = (x, n) => x.toString(16).toUpperCase().padStart(n, '0'), alt = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  const lista = (r) => `<ol class="pasi">${r.map(([t, c]) => `<li class="${c}">${t}</li>`).join('')}</ol>`;

  dem('banda', { c: [['f', 'Trecere directă a rezultatelor', true], ['g', 'Ramura a fost ghicită corect', true]] }, ({ f, g }) => {
    const I = [['lw x5, 0(x1)'], ['add x6, x5, x2', 0], ['sub x7, x6, x3', 1], ['beq x1, x2, …'], ['and x8, x1, x2']], R = [];
    I.forEach(([t, p], i) => { const q = R[i - 1]; let IF = q ? q.ID0 : 1; if (i === 4 && !g) IF = R[3].EX + 1;
      const ID0 = max(IF + 1, q ? q.EX : 0); let ID = ID0; if (p !== undefined) ID = max(ID, f ? (p === 0 ? R[p].EX + 1 : R[p].EX) : R[p].EX + 2);
      R.push({ IF, ID0, ID, EX: ID + 1 }); });
    const N = R[4].EX + 2, cel = (r, c) => c < r.IF ? '' : c < r.ID0 ? 'IF' : c < r.ID ? '<i class="asteapta">stă</i>' : c === r.ID ? 'ID' : ['EX', 'MEM', 'WB'][c - r.EX] ?? '';
    return [tabel(['Instrucțiunea', ...linsp(1, N, N - 1).map(round)], R.map((r, i) => [`<code>${I[i][0]}</code>`, ...linsp(1, N, N - 1).map(c => cel(r, round(c)))])),
      `${N} cicluri. Fără nicio așteptare ar fi 9. ${f ? 'Chiar și cu trecere directă, valoarea citită de lw ajunge cu un ciclu prea târziu pentru add.' : 'Fără trecere directă, fiecare instrucțiune așteaptă până când cea dinainte își scrie registrul.'}${g ? '' : ' Ghicirea greșită a aruncat 2 cicluri de muncă.'}`];
  });
  dem('cache', { a: [['o', 'Ordinea de parcurgere', { r: 'pe rânduri', c: 'pe coloane' }, 'c'], ['k', 'Latura matricei', Object.fromEntries([32, 64, 128, 256, 512, 1024, 1025, 2048].map(x => [x, x + ' numere'])), '1024']] }, ({ o, k }, W) => {
    const N = +k, S = Array.from({ length: 64 }, () => []); let rat = 0, tot = 0; const R = 8, C = 32, urma = {}, m = min(N, 32);
    for (let i = 0; i < m; i++) for (let j = 0; j < N; j++) { const y = o === 'r' ? i : j, x = o === 'r' ? j : i, l = floor((y * N + x) / 16), s = S[l % 64], p = s.indexOf(l); if (p >= 0) s.splice(p, 1); else { rat++; if (s.length > 7) s.shift(); } s.push(l); tot++; if (y < R && x < C) urma[y * C + x] = p < 0; }
    const q = rat / tot, w = W / C; let z = ''; for (let y = 0; y < R; y++) for (let x = 0; x < C; x++) z += `<rect class="${urma[y * C + x] ? 'ratat' : 'nimerit'}" x="${(x * w + 1).toFixed(1)}" y="${(y * w + 1).toFixed(1)}" width="${(w - 2).toFixed(1)}" height="${(w - 2).toFixed(1)}"/>`;
    return [`<svg class="grafic" viewBox="0 0 ${W} ${(R * w).toFixed(0)}" role="img" aria-label="Primele 8 rânduri și 32 de coloane: ce numere au venit din cache">${z}</svg><ul class="legenda"><li class="k-ratat">adus din memoria principală</li><li class="k-nimerit">găsit în cache</li></ul>` + date([['Matricea ocupă', N * N * 4 >= 2 ** 20 ? nr(N * N * 4 / 2 ** 20) + ' MiB' : N * N * 4 / 1024 + ' KiB'], ['Rata de ratare', nr(100 * q) + '%'], ['Timpul mediu', nr(1 + 80 * q) + ' ns'], ['Toată matricea', SI(N * N * (1 + 80 * q) * 1e-9, 's')]]),
      o === 'r' ? 'Pe rânduri, o linie de 64 de octeți aduce 16 numere vecine: o ratare, apoi 15 nimeriri.' : q > .9 ? 'Pe coloane, fiecare pas sare la altă linie, iar cache-ul o aruncă înainte să o refolosești. Aceeași adunare, același rezultat, mult mai lent.' : 'Matricea e destul de mică: liniile aduse pentru prima coloană sunt încă în cache la următoarele.'];
  });
  dem('predictor', { s: [['n', 'Repetări ale buclei', 1, 16, 1, 8], ['m', 'De câte ori rulează bucla', 1, 6, 1, 3]] }, ({ n, m }) => {
    const ST = ['sigur neluată', 'slab neluată', 'slab luată', 'sigur luată']; let s = 2, g = 0; const L = [];
    for (let a = 0; a < m; a++) { const r = []; for (let i = 0; i < n; i++) { const l = i < n - 1, ok = (s > 1) === l; if (!ok) g++; r.push(`<b class="bit${ok ? '' : ' gresit'}" title="${ST[s]}">${s}${l ? '↺' : '→'}</b>`); s = min(3, max(0, s + (l ? 1 : -1))); } L.push([a + 1, `<span class="sirbiti">${r.join('')}</span>`]); }
    return [tabel(['Rularea', 'Starea contorului înainte de fiecare salt'], L) + `<p class="fisa">0 ${ST[0]}, 1 ${ST[1]}, 2 ${ST[2]}, 3 ${ST[3]}. ↺ saltul se face, → bucla se termină. Cele colorate au fost ghicite greșit.</p>`,
      `${g} ghiciri greșite din ${n * m}, adică ${nr(100 * g / n / m)}%. ${n === 1 ? 'Cu o singură repetare saltul nu se face niciodată, iar contorul învață repede asta.' : 'Contorul de 2 biți greșește la ieșirea din buclă, dar nu și la intrarea următoare.'}`];
  });
  dem('litera', { i: [['s', 'Scrie ceva', 'Aă']] }, ({ s }) => {
    const E = new TextEncoder(), c = [...s].slice(0, 12), t = c.map(x => [alt(x), 'U+' + hex(x.codePointAt(0), 4), [...E.encode(x)].map(b => hex(b, 2)).join(' '), [...E.encode(x)].map(b => sirBiti(b.toString(2).padStart(8, '0'))).join(' ')]), n = E.encode(s).length;
    return [c.length ? tabel(['Semnul', 'Codul Unicode', 'Octeții (hexazecimal)', 'Biții'], t) : '', c.length ? `${[...s].length} ${[...s].length === 1 ? 'semn' : 'semne'}, ${n} ${n === 1 ? 'octet' : 'octeți'}, ${8 * n} biți.${[...s].length > 12 ? ' Tabelul arată primele 12.' : ''} Literele fără diacritice ocupă un octet, ă ocupă doi, un emoji de obicei patru.` : 'Scrie cel puțin un semn.'];
  });
  dem('dram', { st: () => ({ r: null, l: [], t: 0 }), b: [...[3, 7].map(r => [`Citește din rândul ${r}`, (s, v, a) => { const d = s.r === r ? 14 : s.r === null ? 28 : 42; s.l.push([r, s.r === r ? 'CL' : s.r === null ? 'tRCD + CL' : 'tRP + tRCD + CL', d]); s.r = r; s.t += d; a(); }]), ['Ia de la început', (s, v, a) => { s.r = null; s.l = []; s.t = 0; a(); }]] }, (v, W, s) => {
    const h = 22; let z = ''; for (let r = 0; r < 8; r++) z += `<rect class="${s.r === r ? 'ratat' : 'nimerit'}" x="70" y="${r * h + 1}" width="${W - 72}" height="${h - 3}"/><text x="60" y="${r * h + 16}" text-anchor="end">rândul ${r}</text>`;
    return [`<svg class="grafic" viewBox="0 0 ${W} ${8 * h + 40}" role="img" aria-label="Rândurile unui banc DRAM">${z}<rect class="${s.r === null ? 'nimerit' : 'ratat'}" x="70" y="${8 * h + 10}" width="${W - 72}" height="24"/><text x="60" y="${8 * h + 27}" text-anchor="end">amplif.</text></svg>` + (s.l.length ? tabel(['Citirea', 'Rândul', 'Ce plătești', 'Timp'], s.l.slice(-6).map(([r, c, d], i) => [max(0, s.l.length - 6) + i + 1, r, c, d + ' ns'])) : ''),
      s.l.length ? `Total ${s.t} ns, în medie ${nr(s.t / s.l.length)} ns pe citire. Rândul ${s.r} este acum deschis în amplificatoarele de citire.` : 'Niciun rând deschis. Citește de două ori din același rând, apoi schimbă-l.'];
  });
  const ssd = () => { const s = { B: Array.from({ length: 4 }, () => []), d: 0, g: 0, f: 0, st: 0, u: '', r: samanta(11) }; for (let i = 0; i < 10; i++) scrieSSD(s, i); s.g = s.f = s.st = 0; s.u = ''; return s; };
  const scrieSSD = (s, x) => {
    s.u = ''; if (s.B[s.d].length === 4) { const E = [0, 1, 2, 3].filter(i => !s.B[i].length); s.d = E[0];
      if (E.length === 1) { let vi = -1, m = 9; s.B.forEach((b, i) => { const k = b.filter(p => p.v && p.x !== x).length; if (b.length === 4 && k < m) { m = k; vi = i; } }); const mut = s.B[vi].filter(p => p.v && p.x !== x); s.B[vi] = []; mut.forEach(p => s.B[s.d].push({ x: p.x, v: 1 })); s.f += mut.length; s.st++; s.u = `Nu mai era loc: am mutat ${mut.length} ${mut.length === 1 ? 'pagină bună' : 'pagini bune'} și am șters blocul ${vi + 1}. `; } }
    s.B.forEach(b => b.forEach(p => { if (p.x === x) p.v = 0; })); s.B[s.d].push({ x, v: 1 }); s.g++; s.f++; };
  dem('ssd', { st: ssd, b: [['Rescrie fișierul A', (s, v, a) => { scrieSSD(s, 0); a(); }], ['Rescrie un fișier la întâmplare', (s, v, a) => { scrieSSD(s, floor(s.r() * 10)); a(); }], ['De 50 de ori la întâmplare', (s, v, a) => { for (let i = 0; i < 50; i++) scrieSSD(s, floor(s.r() * 10)); a(); }], ['Ia de la început', (s, v, a) => { Object.assign(s, ssd()); a(); }]] }, (v, W, s) => {
    return [`<div class="blocuri">${s.B.map((b, i) => `<div><small>Blocul ${i + 1}</small>${[0, 1, 2, 3].map(j => { const p = b[j]; return `<span class="${!p ? 'libera' : p.v ? 'buna' : 'veche'}">${p ? 'ABCDEFGHIJ'[p.x] : ''}</span>`; }).join('')}</div>`).join('')}</div><p class="fisa">Plin: versiunea bună. Tăiat: versiunea veche, încă pe cip. Gol: pagină ștearsă, gata de scris.</p>` + date([['Scrieri cerute de tine', s.g], ['Scrieri făcute pe cip', s.f], ['Blocuri șterse', s.st], ['Amplificarea scrierii', s.g ? nr(s.f / s.g) : '1']]),
      (s.u || (s.g ? 'Pagina nouă s-a scris în loc liber, iar cea veche a fost doar marcată. ' : 'Zece fișiere, A–J, câte o pagină fiecare. ')) + 'O pagină scrisă nu se poate rescrie pe loc; se șterge numai blocul întreg.'];
  });
  dem('buck', { s: [['V', 'Tensiunea de intrare', 5, 20, .5, 12, x => nr(x) + ' V'], ['D', 'Factorul de umplere', 5, 90, 1, 10, x => x + '%'], ['f', 'Frecvența', 200, 2000, 50, 500, x => x + ' kHz']] }, ({ V, D, f }, W) => {
    const d = D / 100, o = V * d, T = 1000 / f, r = (V - o) * d / (.47 * f / 1000), a = 10 - r / 2, b = 10 + r / 2, p = [[0, a]]; for (let i = 0; i < 3; i++) p.push([(i + d) * T, b], [(i + 1) * T, a]);
    return [grafic(W, { x: [0, 3 * T], y: [min(0, floor(a)), max(16, Math.ceil(b))], xl: 'timp (µs)', yl: 'curentul prin bobină (A)', c: [['o2', () => 10], ['g1', p]] }) + leg([['g1', 'curentul prin bobină'], ['o2', 'media de 10 A']]) + date([['Tensiunea de ieșire', nr(o) + ' V'], ['Întrerupătorul stă închis', SI(d * T * 1e-6, 's')], ['Ondulația', nr(r) + ' A'], ['Panta la urcare', nr((V - o) / .47) + ' A/µs']]),
      `Ieșirea ideală = ${nr(V)} V × ${D}% = ${nr(o)} V. ${a < 0 ? 'Ondulația e atât de mare încât curentul își schimbă sensul în fiecare ciclu.' : 'Dacă dublezi frecvența, ondulația se înjumătățește, dar întrerupătoarele pierd mai multă energie.'}`];
  });
  dem('reflexie', { a: [['R', 'Ce e la capătul liniei', { 1e9: 'nimic, circuit deschis', 25: '25 Ω', 50: '50 Ω, cât linia', 100: '100 Ω', 1000: '1 kΩ' }, '1000000000']] }, ({ R }, W) => {
    R = +R; const T = 10 / 15, V = 50 / 70, gS = -30 / 70, gL = (R - 50) / (R + 50), fin = R / (R + 20), p = [[0, 0]]; let u = 0; for (let n = 0; (2 * n + 1) * T < 12; n++) { const t = (2 * n + 1) * T; p.push([t, u]); u += V * (1 + gL) * (gL * gS) ** n; p.push([t, u]); } p.push([12, u]);
    const vf = max(...p.map(q => q[1]));
    return [grafic(W, { x: [0, 12], y: [0, 1.6], xl: 'timp (ns)', yl: 'tensiunea la capăt (V)', c: [['o2', () => fin], ['g1', p]] }) + leg([['g1', 'ce vede cipul de la capăt'], ['o2', 'valoarea finală']]) + date([['Unda plecată', nr(V) + ' V'], ['Se întoarce la capăt', nr(100 * gL) + '%'], ['Vârful', nr(vf) + ' V'], ['Valoarea finală', nr(fin) + ' V']]),
      R === 50 ? 'Terminarea e egală cu impedanța liniei: nimic nu se întoarce, iar tensiunea ajunge dintr-un singur pas la valoarea finală.' : `Semnalul are nevoie de 0,667 ns pe drum. La capăt, ${gL > 0 ? 'unda reflectată se adună, iar tensiunea trece peste valoarea finală' : 'unda reflectată se scade, iar tensiunea urcă în trepte'}, apoi se liniștește după câteva drumuri.`];
  });
  const PORN = [['Șina mereu pornită, 3,3 V', 'ține treaz controlerul integrat'], ['Butonul apăsat', 'controlerul integrat vede linia trasă la 0 V'], ['Șinele de 5 V și 3,3 V', 'se alimentează cipurile de pe placă'], ['Tensiunea memoriei', 'modulele RAM au curent'], ['Tensiunea procesorului', 'convertorul coboară 12 V la 1,2 V'], ['Ceasul stabil', 'cristalul oscilează, iar procesorul își poate face ritmul'], ['POWER GOOD', 'toate șinele anunță că sunt în limite'], ['Resetul eliberat', 'procesorul are voie să înceapă'], ['Prima citire', 'procesorul cere primii octeți din cipul UEFI']];
  dem('butonul', { a: [['x', 'Strică ceva', Object.fromEntries([['', 'nimic, placa e sănătoasă'], ...[0, 2, 3, 4, 5].map(i => [i, PORN[i][0]])]), '']], st: () => ({ k: 0 }), schimb: s => { s.k = 0; }, b: [['Pasul următor', (s, v, a) => { const st = v.x === '' ? 9 : v.x === '0' ? 0 : +v.x; if (s.k < 9 && s.k <= st) s.k++; a(); }], ['De la capăt', (s, v, a) => { s.k = 0; a(); }]] }, ({ x }, W, s) => {
    const st = x === '' ? 99 : +x, blocat = s.k > st;
    return [lista(PORN.map(([t, d], i) => [`<strong>${t}</strong><span>${i === st && i < s.k ? 'nu se ridică' : d}</span>`, i === st && i < s.k ? 'cazut' : i < s.k ? 'gata' : ''])),
      blocat ? `Secvența s-a oprit la „${PORN[st][0]}”. Tot ce urmează așteaptă, deci resetul rămâne ținut și ecranul rămâne negru. Un tehnician caută prima șină care lipsește.` : s.k === 9 ? 'Prima instrucțiune este în procesor. De aici începe programul.' : s.k ? `${s.k} din 9 pași făcuți.` : 'Laptopul este oprit. Apasă Pasul următor.'];
  });
  const PROG = [['li a1, 0', 1], ['li a2, 1', 2], ['bgt a2, a0, gata', 2], ['add a1, a1, a2', 3], ['addi a2, a2, 1', 2], ['j bucla', 2], ['mv a0, a1', 4]], CC = ['int suma(int n) {', '  int s = 0;', '  for (int i = 1; i <= n; i++)', '    s += i;', '  return s; }'];
  const zeroM = n => ({ pc: 0, a0: n, a1: null, a2: null, k: 0, u: '', gata: false });
  const pasM = s => { if (s.gata) return; const p = s.pc; s.k++; s.pc++; if (p === 0) { s.a1 = 0; s.u = 's devine 0'; } if (p === 1) { s.a2 = 1; s.u = 'i devine 1'; } if (p === 2) { if (s.a2 > s.a0) { s.pc = 6; s.u = `${s.a2} > ${s.a0}, deci sare la gata`; } else s.u = `${s.a2} nu e mai mare ca ${s.a0}, deci continuă`; } if (p === 3) { s.u = `${s.a1} + ${s.a2} = ${s.a1 + s.a2}`; s.a1 += s.a2; } if (p === 4) { s.a2++; s.u = `i devine ${s.a2}`; } if (p === 5) { s.pc = 2; s.u = 'înapoi la începutul buclei'; } if (p === 6) { s.a0 = s.a1; s.gata = true; s.u = `rezultatul ${s.a0} este în a0`; } };
  dem('masina', { s: [['n', 'n', 0, 10, 1, 5]], st: () => zeroM(5), schimb: (s, v) => Object.assign(s, zeroM(v.n)), b: [['Următoarea instrucțiune', (s, v, a) => { pasM(s); a(); }], ['Rulează până la capăt', (s, v, a) => { while (!s.gata) pasM(s); a(); }], ['De la capăt', (s, v, a) => { Object.assign(s, zeroM(v.n)); a(); }]] }, ({ n }, W, s) => {
    const r = PROG[s.pc]?.[1], et = { 2: 'bucla:', 6: 'gata:' };
    return [`<div class="doua"><pre class="cod">${CC.map((t, i) => `<span class="${!s.gata && i === r ? 'acum' : ''}">${alt(t)}</span>`).join('')}</pre><pre class="cod">${PROG.map(([t], i) => `<span class="${!s.gata && i === s.pc ? 'acum' : ''}">${(et[i] ?? '').padEnd(7)}${t}</span>`).join('')}</pre></div>` + date([['a0 (n, apoi rezultatul)', s.a0], ['a1 (s)', s.a1 ?? '?'], ['a2 (i)', s.a2 ?? '?'], ['Contorul de program', s.gata ? 'gata' : '+' + 4 * s.pc], ['Instrucțiuni executate', s.k]]) + (s.a1 !== null ? `<p class="fisa">a1 pe fire, ultimii 8 biți: ${sirBiti((s.a1 & 255).toString(2).padStart(8, '0'))}</p>` : ''),
      s.u ? `Tocmai s-a întâmplat: ${s.u}.${s.gata ? ` În total ${s.k} instrucțiuni.` : ''}` : 'Rândul colorat este instrucțiunea care urmează. În stânga vezi din ce rând de C provine.'];
  });
  dem('stiva', { s: [['n', 'n', 1, 7, 1, 4]], st: () => ({ k: 0 }), schimb: s => { s.k = 0; }, b: [['Pasul următor', (s, v, a) => { s.k = min(2 * v.n, s.k + 1); a(); }], ['Pasul dinainte', (s, v, a) => { s.k = max(0, s.k - 1); a(); }], ['De la capăt', (s, v, a) => { s.k = 0; a(); }]] }, ({ n }, W, s) => {
    const f = x => x < 2 ? 1 : x * f(x - 1), sus = s.k <= n, ad = sus ? s.k : 2 * n - s.k, u = n - ad; // ultimul cadru: factorial(u+1)
    return [`<div class="stiva"><div><strong>programul principal</strong><span>așteaptă factorial(${n})</span></div>${Array.from({ length: ad }, (_, i) => { const x = n - i; return `<div class="${i === ad - 1 ? 'acum' : ''}"><strong>factorial(${x})</strong><span>n = ${x}, adresa …${hex(0xF00 - 32 * (i + 1), 3)}</span></div>`; }).join('')}</div>`,
      s.k === 0 ? 'Stiva conține doar programul principal. Ea crește spre adrese mai mici.' : s.k === 2 * n ? `Toate cadrele au dispărut. Rezultatul: ${n}! = ${f(n)}.` : sus ? `factorial(${u + 1}) primește cadrul lui, cu propriul n. ${u + 1 === 1 ? 'n este 1, deci răspunde fără alt apel.' : `Nu poate termina până nu află factorial(${u}).`}` : `factorial(${u}) a întors ${f(u)} și cadrul lui a dispărut. Acum factorial(${u + 1}) calculează ${u + 1} × ${f(u)} = ${f(u + 1)}.`];
  });
  dem('float32', { i: [['s', 'Scrie un număr', '0,1']] }, ({ s }) => {
    const x = Number(s.trim().replace(/−/g, '-').replace(',', '.')); if (!s.trim() || Number.isNaN(x)) return ['', 'Scrie un număr, de exemplu 0,1 sau −6,25.'];
    const d = new DataView(new ArrayBuffer(4)); d.setFloat32(0, x); const b = d.getUint32(0).toString(2).padStart(32, '0'), y = d.getFloat32(0), e = parseInt(b.slice(1, 9), 2), z = b.slice(9), ex = t => { let r = abs(t) >= 1e21 || (t && abs(t) < 1e-6) ? t.toExponential(12) : t.toPrecision(min(100, 40)).replace(/(\.\d*?)0+$/, '$1').replace(/\.$/, ''); return r.replace('-', '−').replace('.', ','); };
    return [tabel(['Semnul', 'Exponentul, 8 biți', 'Fracția, 23 de biți'], [[sirBiti(b[0]), sirBiti(b.slice(1, 9)), z.match(/.{1,8}/g).map(sirBiti).join(' ')]]) + date([['Semnul', b[0] === '1' ? 'minus' : 'plus'], ['Exponentul', e === 255 ? 'special' : e ? `${e} − 127 = ${String(e - 127).replace('-', '−')}` : 'subnormal sau zero'], ['În hexazecimal', '0x' + hex(d.getUint32(0), 8)]]),
      !isFinite(y) ? 'Numărul e prea mare pentru 32 de biți: se memorează infinit.' : y === x ? `Se memorează exact: ${ex(y)}. Numărul e o sumă finită de puteri ale lui 2.` : `În memorie ajunge de fapt ${ex(y)}. Este cel mai apropiat număr care încape în 24 de cifre binare.`];
  });
  dem('pagini', { i: [['s', 'Adresa virtuală, în hexazecimal', '2A7C']] }, ({ s }) => {
    const t = s.trim().replace(/^0x/i, ''); if (!/^[0-9a-f]{1,4}$/i.test(t)) return ['', 'Scrie între una și patru cifre hexazecimale: 0–9 și A–F.'];
    const a = parseInt(t, 16), p = a >> 12, o = a & 4095, T = { 0: 5, 1: 2, 2: 7, 4: 1 }, c = T[p], b = a.toString(2).padStart(16, '0');
    return [`<p>${sirBiti(b.slice(0, 4))} ${sirBiti(b.slice(4))}</p><p class="fisa">Primii 4 biți aleg pagina, ceilalți 12 locul din pagină.</p>` + tabel(['Pagina', 'Cadrul fizic'], [0, 1, 2, 3, 4, 5].map(i => [i === p ? `<mark>${i}</mark>` : i, T[i] ?? 'absentă'])) + date([['Pagina', p], ['Locul din pagină', '0x' + hex(o, 3)], ['Adresa fizică', c === undefined ? 'nu există' : '0x' + hex(c * 4096 + o, 4)]]),
      c === undefined ? `Page fault: pagina ${p} nu este în memorie. Procesorul oprește instrucțiunea și cheamă nucleul, care aduce pagina sau închide programul.` : `Pagina ${p} stă în cadrul ${c}. Cei 12 biți din dreapta rămân neschimbați.`];
  });
  dem('planificator', { s: [['q', 'Cuanta de timp', .5, 8, .5, 2, x => nr(x) + ' ms'], ['c', 'Costul unei comutări', 0, 1, .1, .1, x => nr(x) + ' ms']] }, ({ q, c }, W) => {
    const r = [6, 3, 4], C = [['A', 0], ['B', 1], ['C', 2]], S = [], g = [0, 0, 0]; let t = 0, Q = [0, 1, 2], u = -1, com = 0;
    while (Q.length) { const i = Q.shift(); if (u >= 0 && u !== i) { t += c; com++; } const d = min(q, r[i]); S.push([i, t, t + d]); t += d; r[i] = max(0, r[i] - d); if (r[i] > 1e-9) Q.push(i); else g[i] = t; u = i; }
    const X = x => 30 + x / t * (W - 40);
    return [`<svg class="grafic" viewBox="0 0 ${W} 150" role="img" aria-label="Ce proces rulează în fiecare clipă">${C.map(([n, i]) => `<text x="8" y="${34 + i * 36}">${n}</text><path class="ax" d="M30 ${46 + i * 36}H${W - 10}"/>`).join('')}${S.map(([i, a, b]) => `<rect class="proc${i}" x="${X(a).toFixed(1)}" y="${18 + i * 36}" width="${max(1, X(b) - X(a) - 1).toFixed(1)}" height="25"/>`).join('')}<text x="30" y="142">0</text><text x="${W - 10}" y="142" text-anchor="end">${nr(t)} ms</text></svg>` + date([['A termină la', nr(g[0]) + ' ms'], ['B termină la', nr(g[1]) + ' ms'], ['C termină la', nr(g[2]) + ' ms'], ['Media', nr((g[0] + g[1] + g[2]) / 3) + ' ms'], ['Comutări', com]]),
      `${nr(com * c)} ms s-au dus pe comutări, adică ${nr(100 * com * c / t)}% din timp. ${q >= 6 ? 'Cuanta e mai lungă decât orice proces, deci fiecare rulează până la capăt.' : 'O cuantă mică face toate programele să răspundă repede, dar comutările costă.'}`];
  });
  dem('raster', { s: [['u', 'Rotația', 0, 120, 1, 15, x => x + '°'], ['n', 'Pixeli pe lățime', 8, 96, 2, 24]] }, ({ u, n }, W) => {
    const L = min(W, 460), k = L / n, P = [90, 210, 330].map(a => [L / 2 + L * .43 * cos((a + u) * PI / 180), L / 2 + L * .05 - L * .43 * sin((a + u) * PI / 180)]), E = ([a, b], [c, d], x, y) => (c - a) * (y - b) - (d - b) * (x - a); let z = '', m = 0;
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = (i + .5) * k, y = (j + .5) * k, e = [E(P[0], P[1], x, y), E(P[1], P[2], x, y), E(P[2], P[0], x, y)], ok = e.every(q => q >= 0) || e.every(q => q <= 0); if (ok) { m++; z += `<rect class="drept" x="${(i * k).toFixed(1)}" y="${(j * k).toFixed(1)}" width="${k.toFixed(1)}" height="${k.toFixed(1)}"/>`; } if (n <= 32) z += `<circle class="${ok ? 'p3' : 'punct'}" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="1.5"/>`; }
    const A = .5 * abs(E(P[0], P[1], ...P[2])) / k / k;
    return [`<svg class="grafic patrat" viewBox="0 0 ${L} ${L}" role="img" aria-label="Triunghi transformat în pixeli">${z}<path class="g1" d="M${P.map(p => p.map(q => q.toFixed(1)).join(' ')).join('L')}Z"/></svg>`,
      `${m} pixeli aprinși, față de o arie exactă de ${nr(A, 4)} pixeli. Un pixel se aprinde când centrul lui trece toate cele trei teste de muchie. Mai mulți pixeli fac treptele mai mici, dar nu le elimină.`];
  });
  dem('amdahl', { s: [['p', 'Partea care se poate împărți', 50, 100, .5, 95, x => nr(x) + '%'], ['k', 'Numărul de nuclee', 0, 14, 1, 10, k => String(2 ** k)]] }, ({ p, k }, W) => {
    const q = p / 100, f = x => 1 / (1 - q + q / 2 ** x), N = 2 ** k, a = f(k), top = max(4, f(14) * 1.15);
    return [grafic(W, { x: [0, 14], y: [0, top], xl: 'dublări ale numărului de nuclee', yl: 'de câte ori mai repede', c: [...(q < 1 ? [['o2', () => 1 / (1 - q)]] : []), ['g1', f]], extra: (X, Y) => pct(X(k), Y(a)) }) + leg([['g1', 'accelerarea'], ...(q < 1 ? [['o2', 'limita']] : [])]),
      `Cu ${N} nuclee mergi de ${nr(a)} ori mai repede. ${q < 1 ? `Nici cu nuclee infinite nu treci de ${nr(1 / (1 - q))} ori, fiindcă restul de ${nr(100 - p)}% se face pe rând.` : 'Dacă totul se împarte perfect, accelerarea este chiar numărul de nuclee.'}`];
  });
  dem('cccv', { s: [['I', 'Curentul de încărcare', .5, 6, .5, 2, x => nr(x) + ' A'], ['r', 'Rezistența internă', 20, 200, 10, 60, x => x + ' mΩ']] }, ({ I, r }, W) => {
    const R = r / 1000, oc = s => 3.35 + .85 * s - .35 * exp(-20 * s), dt = 10; let s = 0, t = 0, tc = null, sc = 0; const V = [], A = [];
    while (t < 12 * 3600) { let i = min(I, (4.2 - oc(s)) / R); if (tc === null && i < I - 1e-9) { tc = t; sc = s; } if (t % 60 === 0) { V.push([t / 3600, oc(s) + i * R]); A.push([t / 3600, i]); } if (i <= .2) break; s += i * dt / 3600 / 4; t += dt; }
    const h = t / 3600, ore = x => { const m = round(x * 60); return m < 60 ? m + ' min' : floor(m / 60) + ' h ' + m % 60 + ' min'; };
    return [grafic(W, { h: 210, x: [0, h], y: [2.8, 4.4], xl: 'timp (h)', yl: 'tensiunea la borne (V)', c: [['g1', V]] }) + grafic(W, { h: 210, x: [0, h], y: [0, 6.5], xl: 'timp (h)', yl: 'curentul (A)', c: [['g2', A]] }) + date([['Curent constant până la', ore((tc ?? t) / 3600)], ['Procent atunci', nr(100 * (tc === null ? s : sc)) + '%'], ['Încărcarea completă', ore(h)], ['Căldură în celulă, la maxim', nr(I * I * R) + ' W']]),
      `Curba celulei este un model simplificat. ${I > 4 ? 'Peste 1 C, adică 4 A aici, multe celule nu acceptă în siguranță un asemenea curent.' : 'La 4,2 V încărcătorul ține tensiunea și lasă curentul să scadă.'} Cu cât curentul e mai mare, cu atât limita de 4,2 V apare mai devreme.`];
  });
  dem('termic', { s: [['P', 'Puterea cerută', 5, 60, 1, 28, x => x + ' W']], a: [['v', 'Ventilatorul', { 3: 'încet, 3,0 K/W', 2.2: 'normal, 2,2 K/W', 1.6: 'tare, 1,6 K/W' }, '2.2']] }, ({ P, v }, W) => {
    const R = +v, C = 40, L = []; let T = 25, lim = null; for (let t = 0; t <= 600; t++) { L.push([t / 60, T]); let p = P; if (T >= 94.99 && P * R > 70) { p = 70 / R; lim ??= t; } T = min(95, T + (p - (T - 25) / R) / C); }
    const fin = min(P, 70 / R);
    return [grafic(W, { x: [0, 10], y: [20, 105], xl: 'timp (min)', yl: 'temperatura procesorului (°C)', c: [['o1', () => 95], ['g1', L]] }) + leg([['g1', 'temperatura'], ['o1', 'pragul de 95 °C']]) + date([['Temperatura finală', nr(L.at(-1)[1]) + ' °C'], ['Constanta de timp', nr(R * C) + ' s'], ['Puterea care rămâne', nr(fin) + ' W']]),
      lim === null ? `25 °C + ${P} W × ${nr(R)} K/W = ${nr(25 + P * R)} °C, sub prag. Procesorul își păstrează viteza.` : `După ${lim} s atinge 95 °C și coboară singur puterea la ${nr(fin)} W, ca să nu se încălzească mai mult.`];
  });
  dem('qam', { a: [['m', 'Modulația', { 4: '4-QAM, 2 biți', 16: '16-QAM, 4 biți', 64: '64-QAM, 6 biți', 256: '256-QAM, 8 biți' }, '16']], s: [['z', 'Raportul semnal–zgomot', 0, 40, 1, 20, x => x + ' dB']] }, ({ m, z }, W) => {
    const M = +m, k = sqrt(M), s = 10 ** (z / 10), a = sqrt(1.5 / (M - 1)), sg = sqrt(1 / s / 2), r = samanta(9), N = 1200, L = min(W, 380), X = x => L / 2 + x * L * .34, D = floor, dec = x => min(k - 1, max(0, round((x / a + k - 1) / 2))); let g = 0, p = '', q = '';
    for (let i = 0; i < N; i++) { const u = D(r() * k), v = D(r() * k), x = (2 * u - k + 1) * a + gauss(r) * sg, y = (2 * v - k + 1) * a + gauss(r) * sg, ok = dec(x) === u && dec(y) === v; if (!ok) g++; if (abs(x) < 1.45 && abs(y) < 1.45) p += `<circle class="${ok ? 'p1' : 'p2'}" cx="${X(x).toFixed(1)}" cy="${X(y).toFixed(1)}" r="1.8"/>`; }
    for (let i = 0; i < k; i++) for (let j = 0; j < k; j++) q += `<circle class="p3" cx="${X((2 * i - k + 1) * a).toFixed(1)}" cy="${X((2 * j - k + 1) * a).toFixed(1)}" r="${M > 64 ? 1.4 : 3}"/>`;
    return [`<svg class="grafic patrat" viewBox="0 0 ${L} ${L}" role="img" aria-label="Constelația recepționată"><path class="ax" d="M${L / 2} 0V${L}M0 ${L / 2}H${L}"/>${p}${q}</svg>` + date([['Simboluri greșite', `${g} din ${N}`], ['Biți pe simbol', Math.log2(M)], ['Limita Shannon', nr(Math.log2(1 + s)) + ' biți/s pe Hz']]),
      Math.log2(M) > Math.log2(1 + s) ? 'Ceri mai mulți biți decât permite limita Shannon la acest zgomot. Nicio corecție de erori nu îi poate salva pe toți.' : g === 0 ? 'Norii de puncte nu se ating. Ai putea încerca o constelație mai deasă.' : 'Unii nori se ating. Codul corector trebuie să repare simbolurile greșite.'];
  });
  dem('fereastra', { s: [['w', 'Fereastra', 4, 11, 1, 6, k => 2 ** k + ' KB'], ['r', 'Latența dus-întors', 1, 300, 1, 20, x => x + ' ms'], ['b', 'Viteza legăturii', 10, 1000, 10, 100, x => x + ' Mb/s']] }, ({ w, r, b }, W) => {
    const f = k => min(b, 2 ** k * 8 / r), d = f(w), T = 40 / d + r / 1000, nec = b * r / 8;
    return [grafic(W, { x: [4, 11], y: [0, b * 1.15], xl: 'dublări: 4 = 16 KB, 11 = 2048 KB', yl: 'debitul real (Mb/s)', c: [['o2', () => b], ['g1', f]], extra: (X, Y) => pct(X(w), Y(d)) }) + leg([['g1', 'debitul'], ['o2', 'viteza legăturii']]) + date([['Debitul real', nr(d) + ' Mb/s'], ['Fișierul de 5 MB', SI(T, 's')], ['Fereastra necesară', nr(nec) + ' KB']]),
      d < b - 1e-9 ? `Trimiți ${2 ** w} KB, apoi stai până vine confirmarea. Cablul e folosit doar ${nr(100 * d / b)}% din timp; un abonament mai rapid nu te-ar ajuta.` : 'Fereastra acoperă tot drumul dus-întors, deci legătura e plină și abia acum contează viteza ei.'];
  });
})();
