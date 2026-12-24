(() => {
  const $ = id => document.getElementById(id);
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');

  // ---------- SHA-256, scris după standard ----------
  const prime = []; for (let n = 2; prime.length < 64; n++) if (prime.every(p => n % p)) prime.push(n);
  const radacina = (p, k) => { // primii 32 de biți din partea fracționară a rădăcinii, exact
    const t = BigInt(p) << BigInt(32 * k); let a = 0n, b = 1n << 40n;
    while (b - a > 1n) { const m = (a + b) >> 1n; if (m ** BigInt(k) <= t) a = m; else b = m; }
    return Number(a & 0xffffffffn);
  };
  const K = prime.map(p => radacina(p, 3)), H0 = prime.slice(0, 8).map(p => radacina(p, 2));
  const rot = (x, n) => (x >>> n) | (x << (32 - n));
  function sha(text) {
    const m = new TextEncoder().encode(text), L = ((m.length + 9 + 63) >> 6) << 6, b = new Uint8Array(L), v = new DataView(b.buffer);
    b.set(m); b[m.length] = 128; v.setUint32(L - 4, m.length * 8);
    const h = H0.slice(), w = new Int32Array(64);
    for (let o = 0; o < L; o += 64) {
      for (let i = 0; i < 16; i++) w[i] = v.getInt32(o + i * 4);
      for (let i = 16; i < 64; i++) {
        const x = w[i - 15], y = w[i - 2];
        w[i] = w[i - 16] + (rot(x, 7) ^ rot(x, 18) ^ (x >>> 3)) + w[i - 7] + (rot(y, 17) ^ rot(y, 19) ^ (y >>> 10));
      }
      let [a, c, d, e, f, g, i1, j] = h;
      for (let i = 0; i < 64; i++) {
        const t1 = (j + (rot(f, 6) ^ rot(f, 11) ^ rot(f, 25)) + ((f & g) ^ (~f & i1)) + K[i] + w[i]) | 0;
        const t2 = ((rot(a, 2) ^ rot(a, 13) ^ rot(a, 22)) + ((a & c) ^ (a & d) ^ (c & d))) | 0;
        j = i1; i1 = g; g = f; f = (e + t1) | 0; e = d; d = c; c = a; a = (t1 + t2) | 0;
      }
      [a, c, d, e, f, g, i1, j].forEach((x, i) => { h[i] = (h[i] + x) | 0; });
    }
    return h.map(x => (x >>> 0).toString(16).padStart(8, '0')).join('');
  }
  const biti = h => [...h].map(c => parseInt(c, 16).toString(2).padStart(4, '0')).join('');

  // ---------- Curba-jucărie y² = x³ + 7 (mod 67), G = (2, 22), n = 79 ----------
  const P = 67, N = 79, G = [2, 22], D = 13;
  const mod = (a, m) => ((a % m) + m) % m;
  const inv = (a, m) => { let [r, s, x, y] = [mod(a, m), m, 1, 0]; while (s) { const q = Math.floor(r / s); [r, s] = [s, r - q * s]; [x, y] = [y, x - q * y]; } return mod(x, m); };
  const add = (A, B) => {
    if (!A) return B; if (!B) return A;
    if (A[0] === B[0] && mod(A[1] + B[1], P) === 0) return null;
    const l = A[0] === B[0] ? mod(3 * A[0] ** 2 * inv(2 * A[1], P), P) : mod((B[1] - A[1]) * inv(B[0] - A[0], P), P);
    const x = mod(l * l - A[0] - B[0], P); return [x, mod(l * (A[0] - x) - A[1], P)];
  };
  const mul = (k, A) => { let R = null; for (; k; k >>= 1) { if (k & 1) R = add(R, A); A = add(A, A); } return R; };
  const Q = mul(D, G);
  const redus = t => Number(BigInt('0x' + sha(t)) % BigInt(N));
  const pt = A => A ? `(${A[0]}, ${A[1]})` : 'punctul de la infinit';
  function semneaza(t) {
    const z = redus(t);
    // k = 5 doar pentru mesajul din text; orice alt mesaj primește alt k
    for (let k = t === 'U0|B=200|A=299' ? 5 : 1 + redus('k|' + t) % (N - 1); ; k = k % (N - 1) + 1) {
      const R = mul(k, G), r = R[0] % N, s = mod(inv(k, N) * (z + r * D), N);
      if (r && s) return { z, k, R, r, s };
    }
  }
  function verifica(t, { r, s }) {
    const z = redus(t), w = inv(s, N), u1 = z * w % N, u2 = r * w % N, X = add(mul(u1, G), mul(u2, Q));
    return { z, w, u1, u2, X, ok: !!X && X[0] % N === r };
  }

  // ---------- Avalanșa ----------
  if ($('av-a')) {
    const arata = () => {
      const a = sha($('av-a').value), b = sha($('av-b').value), x = biti(a), y = biti(b);
      const dif = [...x].map((c, i) => c !== y[i]), n = dif.filter(Boolean).length;
      $('av-out').innerHTML = `<div class="hash">${a}</div><div class="hash">${[...b].map((c, i) => c === a[i] ? c : `<b>${c}</b>`).join('')}</div>` +
        `<div class="biti" role="img" aria-label="${n} din 256 de biți diferă">${dif.map(d => `<i${d ? ' class="x"' : ''}></i>`).join('')}</div>` +
        `<p class="rezultat">${n} din 256 de biți sunt diferiți (${(n / 2.56).toFixed(1).replace('.', ',')}%).</p>`;
    };
    $('av-a').oninput = $('av-b').oninput = arata; arata();
  }

  // ---------- Curba ----------
  if ($('cu-d')) {
    const toate = []; for (let i = 1; i < N; i++) toate.push(mul(i, G));
    const X = x => x + 5, Y = y => 70 - y;
    const arata = () => {
      const d = +$('cu-d').value, drum = toate.slice(0, d), F = drum[d - 1];
      $('cu-v').textContent = d;
      $('cu-out').innerHTML = `<svg class="plan" viewBox="0 0 76 77" role="img" aria-label="Punctele curbei; ${d}G este ${pt(F)}">` +
        `<path class="axa" fill="none" stroke-width=".3" d="M4 2V71H74"/><text x="2" y="76">0</text><text x="67" y="76">x = 66</text><text x="6" y="3.4">y = 66</text>` +
        toate.map(p => `<circle class="pct" cx="${X(p[0])}" cy="${Y(p[1])}" r=".6"/>`).join('') +
        `<polyline class="drum" points="${drum.map(p => X(p[0]) + ',' + Y(p[1])).join(' ')}"/>` +
        drum.map(p => `<circle class="vizitat" cx="${X(p[0])}" cy="${Y(p[1])}" r=".85"/>`).join('') +
        `<circle class="final" cx="${X(F[0])}" cy="${Y(F[1])}" r="1.5"/><text x="${X(F[0]) + (F[0] > 52 ? -2.2 : 2.2)}" y="${Y(F[1]) + (F[1] > 62 ? 3 : -1)}" text-anchor="${F[0] > 52 ? 'end' : 'start'}">${d}G</text></svg>`;
      $('cu-text').textContent = `${d} · G = ${pt(F)}`;
    };
    $('cu-d').oninput = arata; arata();
  }

  // ---------- Semnătura ----------
  if ($('se-m')) {
    const arata = () => {
      const m = $('se-m').value, p = $('se-p').value, S = semneaza(m), V = verifica(p, S);
      const noroc = V.ok && m !== p;
      $('se-out').innerHTML = `<ol class="pasi"><li>Ana reduce hash-ul mesajului: z = ${S.z}. Alege k = ${S.k}.</li><li>Calculează R = kG = ${pt(S.R)}, deci semnătura este (r, s) = (${S.r}, ${S.s}).</li>` +
        `<li>Bogdan reduce hash-ul mesajului primit: z = ${V.z}. Obține u₁ = ${V.u1}, u₂ = ${V.u2}.</li><li>Calculează u₁G + u₂Q = ${pt(V.X)} și compară x cu r = ${S.r}.</li></ol>` +
        `<p class="rezultat ${V.ok && !noroc ? 'ok' : 'rau'}">${noroc ? 'Mesaj diferit, dar semnătura trece din întâmplare: curba-jucărie are doar 79 de resturi. La secp256k1 sunt aproape 2²⁵⁶.' : V.ok ? 'Semnătura este validă.' : 'Semnătura este respinsă: mesajul nu e cel semnat.'}</p>`;
    };
    $('se-m').oninput = $('se-p').oninput = arata;
    $('se-strica').onclick = () => { const m = $('se-m').value; $('se-p').value = m.includes('B=200') ? m.replace('B=200', 'B=300') : m + '0'; arata(); };
    $('se-reset').onclick = () => { $('se-p').value = $('se-m').value; arata(); };
    arata();
  }

  // ---------- Lanțul ----------
  if ($('la-out')) {
    const TINTA = '000', date = ['Ana -> Bogdan: 2', 'Bogdan -> Carmen: 1', 'Carmen -> Dan: 0,5'];
    const bl = date.map(d => ({ d, nonce: 0, prev: '' }));
    const h = (b, i) => sha(`${i + 1}|${b.prev}|${b.d}|${b.nonce}`);
    const mineaza = i => { const b = bl[i]; b.prev = i ? h(bl[i - 1], i - 1) : '0'.repeat(64); b.nonce = 0; while (!h(b, i).startsWith(TINTA)) b.nonce++; };
    bl.forEach((_, i) => mineaza(i));
    $('la-out').innerHTML = `<div class="blocuri">${bl.map((b, i) => `<div class="bloc" id="la-b${i}"><div class="cap"><strong>Blocul ${i + 1}</strong><span id="la-s${i}"></span></div><label for="la-d${i}">Tranzacția<input id="la-d${i}" value="${esc(b.d)}" autocomplete="off"></label><div id="la-h${i}"></div></div>`).join('')}</div>`;
    const arata = () => {
      let bun = true, rupte = 0;
      bl.forEach((b, i) => {
        const x = h(b, i), leg = b.prev === (i ? h(bl[i - 1], i - 1) : '0'.repeat(64)), munca = x.startsWith(TINTA);
        bun = bun && leg && munca; if (!bun) rupte++;
        $('la-b' + i).classList.toggle('rupt', !bun);
        $('la-s' + i).className = bun ? 'ok' : 'rau';
        $('la-s' + i).textContent = bun ? 'valid' : !munca ? 'hash peste țintă' : !leg ? 'legătură ruptă' : 'urmează după un bloc invalid';
        $('la-h' + i).innerHTML = `<p class="hash">anterior: ${b.prev.slice(0, 20)}…</p><p class="hash">nonce: ${b.nonce}</p><p class="hash">hash: ${x.slice(0, 20)}…</p>`;
      });
      $('la-stare').className = 'rezultat ' + (rupte ? 'rau' : 'ok');
      $('la-stare').textContent = rupte ? `Lanțul e rupt: ${rupte} ${rupte === 1 ? 'bloc trebuie minat' : 'blocuri trebuie minate'} din nou.` : 'Lanțul e valid: fiecare hash începe cu 000 și fiecare legătură se potrivește.';
      return rupte;
    };
    bl.forEach((b, i) => { $('la-d' + i).oninput = e => { b.d = e.target.value; arata(); }; });
    $('la-strica').onclick = () => { $('la-d0').value = bl[0].d = 'Ana -> Bogdan: 200'; arata(); };
    $('la-tot').onclick = () => { const r = arata(); for (let i = bl.length - r; i < bl.length; i++) mineaza(i); arata(); };
    arata();
  }


  // ================= Demonstrațiile din celelalte părți =================
  const nr = (x, z = 2) => x.toLocaleString('ro-RO', { maximumFractionDigits: z, minimumFractionDigits: 0 });
  const legate = (ids, f) => { const g = () => { ids.forEach(i => { const o = $(i + '-v'); if (o) o.textContent = $(i).value; }); f(...ids.map(i => $(i).type === 'checkbox' ? $(i).checked : $(i).type === 'range' ? +$(i).value : $(i).value)); }; ids.forEach(i => { $(i).oninput = g; }); g(); };
  const date = o => `<dl class="date">${Object.entries(o).map(([a, b]) => `<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl>`;
  const linie = (v, max, cls, W = 600, H = 200) => `<polyline class="${cls}" points="${v.map((y, i) => `${(40 + i * (W - 50) / Math.max(1, v.length - 1)).toFixed(1)},${(H + 10 - y / max * H).toFixed(1)}`).join(' ')}"/>`;
  const cadru = (corp, et, max, jos) => `<svg class="grafic" viewBox="0 0 600 240" role="img" aria-label="${et}"><path class="ax" d="M40 10V210H590" fill="none"/>${corp}<text x="46" y="20">${max}</text><text x="590" y="232" text-anchor="end">${jos}</text></svg>`;

  if ($('ce-t')) legate(['ce-t', 'ce-k'], (t, k) => {
    const curat = t.normalize('NFD').replace(/[̀-ͯ]/g, '').toUpperCase(), c = curat.replace(/[A-Z]/g, l => String.fromCharCode((l.charCodeAt(0) - 65 + k) % 26 + 65));
    const f = Array(26).fill(0); for (const l of c) if (/[A-Z]/.test(l)) f[l.charCodeAt(0) - 65]++;
    const m = Math.max(1, ...f);
    $('ce-out').innerHTML = `<p class="hash"><b>${esc(c)}</b></p><svg class="grafic" viewBox="0 0 572 130" role="img" aria-label="Frecvența literelor în textul cifrat">${f.map((n, i) => `<rect class="${n ? 'b1' : 'b2'}" x="${i * 22 + 3}" y="${105 - (n ? n / m * 90 : 1)}" width="16" height="${n ? n / m * 90 : 1}"/><text x="${i * 22 + 11}" y="124" text-anchor="middle">${String.fromCharCode(65 + i)}</text>`).join('')}</svg><p>Barele arată de câte ori apare fiecare literă. Când schimbi deplasarea, se mută toate odată, dar forma rămâne aceeași. De aici se poate ghici cheia.</p>`;
  });

  if ($('sc-a')) legate(['sc-a', 'sc-b'], (a, b) => {
    const pw = (g, e) => { let r = 1; while (e--) r = r * g % 23; return r; }, A = pw(5, a), B = pw(5, b);
    $('sc-out').innerHTML = `<ol class="pasi"><li>Ana trimite A = 5<sup>${a}</sup> mod 23 = ${A}. Oricine îl vede.</li><li>Bogdan trimite B = 5<sup>${b}</sup> mod 23 = ${B}. Oricine îl vede.</li><li>Ana calculează B<sup>a</sup> = ${B}<sup>${a}</sup> mod 23 = ${pw(B, a)}.</li><li>Bogdan calculează A<sup>b</sup> = ${A}<sup>${b}</sup> mod 23 = ${pw(A, b)}.</li></ol><p class="rezultat ok">Cheia comună este ${pw(B, a)}. Pe fir au trecut doar ${A} și ${B}.</p>`;
  });

  if ($('re-out')) {
    const N0 = [[60, 130, 'A'], [190, 50, 'C'], [190, 210, 'D'], [350, 50, 'E'], [350, 210, 'F'], [520, 50, 'M'], [520, 210, 'G']], TINTA = 6;
    const M = [[0, 1], [0, 2], [1, 3], [2, 4], [3, 4], [3, 5], [4, 6], [5, 6]];
    let stie = new Set([0]), pas = 0; const oprit = new Set();
    const urmator = () => { const n = new Set(stie); M.forEach(([a, b]) => { if (stie.has(a) && !oprit.has(b)) n.add(b); if (stie.has(b) && !oprit.has(a)) n.add(a); }); return n; };
    const arata = () => {
      $('re-out').innerHTML = `<svg class="grafic" viewBox="0 0 600 265" role="group" aria-label="Rețea de noduri">${M.map(([a, b]) => `<path class="ax" stroke-width="2" d="M${N0[a][0]} ${N0[a][1]}L${N0[b][0]} ${N0[b][1]}"/>`).join('')}${N0.map(([x, y, t], i) => `<g class="nod${stie.has(i) ? ' stie' : ''}${oprit.has(i) ? ' oprit' : ''}" data-i="${i}"${i && i < TINTA ? ` tabindex="0" role="button" aria-pressed="${oprit.has(i)}" aria-label="Nodul ${t}"` : ''}><circle cx="${x}" cy="${y}" r="26"/><text x="${x}" y="${y + 5}">${t}</text></g>`).join('')}</svg>`;
      const gata = urmator().size === stie.size;
      $('re-pas').disabled = gata;
      $('re-stare').textContent = stie.has(TINTA) ? `Plata a ajuns la G, nodul urmărit de Bogdan, după ${pas} runde. O știu ${stie.size} noduri.` : gata ? 'Plata nu mai are pe unde trece: nodurile oprite au tăiat toate drumurile.' : `Runda ${pas}: ${stie.size} ${stie.size === 1 ? 'nod știe' : 'noduri știu'} de plată.`;
      document.querySelectorAll('#re-out [tabindex]').forEach(g => { const f = () => { const i = +g.dataset.i; if (oprit.has(i)) oprit.delete(i); else oprit.add(i); stie = new Set([0]); pas = 0; arata(); document.querySelector(`#re-out [data-i="${i}"]`).focus(); }; g.onclick = f; g.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); f(); } }; });
    };
    $('re-pas').onclick = () => { stie = urmator(); pas++; arata(); };
    $('re-nou').onclick = () => { stie = new Set([0]); pas = 0; oprit.clear(); arata(); };
    arata();
  }

  if ($('ga-p')) legate(['ga-p', 'ga-n'], (p, n) => { // ținta este 50% din limita blocului, pas maxim 1/8
    const v = [20]; for (let i = 0; i < n; i++) v.push(v[i] * (1 + (p / 50 - 1) / 8));
    const max = Math.max(...v);
    $('ga-out').innerHTML = cadru(linie(v, max, 'g1'), 'Taxa de bază pe blocuri', nr(max) + ' gwei', `după ${n} blocuri`);
    $('ga-t').textContent = `Taxa de bază pornește de la 20 gwei și ajunge la ${nr(v[n], 3)} gwei. La 50% plin rămâne pe loc.`;
  });

  if ($('am-x')) legate(['am-x'], S => {
    const X0 = 100, Y0 = 200000, k = X0 * Y0, q = X0 * S * 0.997 / (Y0 + S * 0.997), x1 = X0 - q, y1 = Y0 + S;
    const px = x => 40 + (x - 40) / 100 * 550, py = y => 210 - y / 500000 * 200;
    const c = []; for (let x = 40; x <= 140; x += 2) c.push(`${px(x).toFixed(1)},${py(k / x).toFixed(1)}`);
    $('am-out').innerHTML = cadru(`<polyline class="g1" points="${c.join(' ')}"/><circle class="b2" cx="${px(X0)}" cy="${py(Y0)}" r="7"/><circle cx="${px(x1)}" cy="${py(y1)}" r="7" fill="var(--serie)"/><text x="${px(X0) + 10}" y="${py(Y0) - 8}">înainte</text><text x="${px(x1) - 12}" y="${py(y1) + 20}" text-anchor="end">după</text>`, 'Curba x·y = k', 'USDC în rezervor', 'ETH în rezervor') +
      date({ 'Ana primește': nr(q, 6) + ' ETH', 'Preț mediu plătit': nr(S / q) + ' USDC/ETH', 'Preț la început': '2.000 USDC/ETH', 'Mai scump decât la început': nr((S / q / 2000 - 1) * 100) + '%', 'Preț în rezervor după': nr(y1 / x1) + ' USDC/ETH' });
  });

  if ($('le-l')) legate(['le-l', 'le-m'], (L, s) => {
    const mm = 0.005, liq = 2000 * (1 - 1 / L) / (1 - mm), pr = 2000 * (1 - s / 100), mort = pr <= liq, rez = -s * L;
    $('le-out').innerHTML = date({ 'Preț de intrare': '2.000', 'Preț după scădere': nr(pr), 'Preț de lichidare': nr(liq), 'Scădere care te lichidează': nr((1 - liq / 2000) * 100) + '%' }) + `<p class="rezultat ${mort ? 'rau' : 'ok'}">${mort ? 'Poziția este lichidată. Garanția e pierdută aproape în întregime.' : `Poziția rezistă, dar ai ${rez ? 'pierdut ' + nr(-rez) + '% din garanție' : 'aceeași garanție'}.`}</p>`;
  });

  if ($('po-r')) legate(['po-r', 'po-g'], (r, g) => { // fiecare depune 100; câștigul promis se plătește lunar din aceeași casă
    let casa = 0, oameni = 0, luna = 0; const C = [0], D = [0];
    while (luna < 60 && casa >= 0 && oameni < 8e9) { luna++; const noi = 100 * (1 + g / 100) ** (luna - 1); casa += noi * 100 - oameni * r; oameni += noi; C.push(Math.max(0, casa)); D.push(oameni * 100); if (casa < 0) break; }
    const max = Math.max(...D);
    $('po-out').innerHTML = cadru(linie(D, max, 'g2') + linie(C, max, 'g1'), 'Datoria față de investitori și banii din casă', nr(max, 0) + ' lei', `luna ${luna}`) + '<p><span class="rau">Roșu: cât le datorează oamenilor.</span> <span class="ok">Verde: câți bani mai sunt.</span></p>';
    $('po-t').className = 'rezultat rau';
    $('po-t').textContent = casa < 0 ? `Se prăbușește în luna ${luna}. ${nr(oameni, 0)} de oameni au depus ${nr(oameni * 100, 0)} lei, iar casa e goală.` : oameni >= 8e9 ? `În luna ${luna} s-ar fi înscris deja toți cei aproximativ 8 miliarde de oameni de pe Pământ. Nu mai are cine să intre, deci plățile se opresc.` : `După 5 ani ar trebui să fie deja ${nr(oameni, 0)} de oameni înscriși, iar luna următoare încă ${nr(100 * (1 + g / 100) ** 60, 0)}. Casa acoperă doar ${nr(casa / oameni)}% din depuneri.`;
  });

  if ($('ad-out')) {
    const hex = n => Array.from({ length: n }, () => '0123456789abcdef'[Math.random() * 16 | 0]).join('');
    let a, b; const nou = () => { a = hex(40); b = Math.random() < .3 ? a : a.slice(0, 4) + hex(32) + a.slice(-4); $('ad-out').innerHTML = `<p>Adresa lui Bogdan</p><p class="hash">0x${a}</p><p>Adresa din istoricul tău</p><p class="hash">0x${b}</p>`; $('ad-t').textContent = ''; };
    const zi = r => { const bine = r === (a === b); $('ad-t').className = 'rezultat ' + (bine ? 'ok' : 'rau'); $('ad-t').textContent = (bine ? 'Corect. ' : 'Greșit. ') + (a === b ? 'Toate caracterele coincid.' : `Capetele seamănă, dar ${[...a].filter((c, i) => c !== b[i]).length} din 40 de caractere diferă. Banii ar fi ajuns la altcineva.`); };
    $('ad-da').onclick = () => zi(true); $('ad-nu').onclick = () => zi(false); $('ad-alt').onclick = nou; nou();
  }

  // ---------- Tragerea din mers ----------
  const TRAGERI = [[40, 2300, 0.485, 0.55], [45, 2350, 0.48, 0.58], [50.3, 2400, 0.46, 0.62], [56.5, 2450, 0.454, 0.66]];
  const trage = d => { // interpolare liniară, blocată la capete
    const R = TRAGERI, c = Math.min(R[3][0], Math.max(R[0][0], d)); let i = 0; while (i < 2 && c > R[i + 1][0]) i++;
    const u = (c - R[i][0]) / (R[i + 1][0] - R[i][0]), v = k => R[i][k] + u * (R[i + 1][k] - R[i][k]);
    return { d: c, rpm: v(1), hood: v(2), T: v(3), rand: i, u };
  };
  const GR = 180 / Math.PI, intoarce = a => ((a + 180) % 360 + 360) % 360 - 180;

  if ($('sw-out')) {
    const G = [50, 50], X = x => (x + 12) * 6, Y = y => (88 - y) * 6;
    let cadruAnim = 0, sc;
    const calc = (vx, vy, om, ms, lat, zbor) => {
      const L = ms / 1000, w = om / GR, h0 = 30 / GR, R0 = [20, 10];
      const R1 = [R0[0] + vx * L, R0[1] + vy * L], h1 = h0 + w * L;       // unde e robotul când pleacă bila
      const [P, h] = lat ? [R1, h1] : [R0, h0];                          // de unde crede codul că trage
      const f = d => Math.hypot(G[0] - vx * trage(d).T - P[0], G[1] - vy * trage(d).T - P[1]) - d;
      let d = Math.hypot(G[0] - P[0], G[1] - P[1]);
      if (zbor) { let lo = 0, hi = 200; for (let i = 0; i < 60; i++) { const m = (lo + hi) / 2; if (f(m) > 0) lo = m; else hi = m; } d = lo; }
      const s = trage(d), V = zbor ? [G[0] - vx * s.T, G[1] - vy * s.T] : G;
      const tur = Math.atan2(V[1] - P[1], V[0] - P[0]) - h, dir = tur + h1;
      const B = [R1[0] + s.d * Math.cos(dir) + vx * s.T, R1[1] + s.d * Math.sin(dir) + vy * s.T];
      return { L, w, h0, R0, R1, vx, vy, s, V, d, B, dir, tur: intoarce(tur * GR), rat: Math.hypot(B[0] - G[0], B[1] - G[1]) };
    };
    const deseneaza = t => {
      const { L, w, h0, R0, R1, vx, vy, s, V, B, dir } = sc, zb = Math.min(1, Math.max(0, (t - L) / s.T));
      const r = [R0[0] + vx * t, R0[1] + vy * t], h = (h0 + w * t) * GR, b = [R1[0] + (B[0] - R1[0]) * zb, R1[1] + (B[1] - R1[1]) * zb];
      const tun = t < L ? h0 + sc.tur / GR + w * t : dir + w * (t - L);
      const altul = Math.hypot(V[0] - G[0], V[1] - G[1]) > 0.5;
      $('sw-out').innerHTML = `<svg class="grafic teren" viewBox="0 0 640 610" role="img" aria-label="Terenul de sus: robotul, goal-ul, ținta virtuală și drumul bilei">
<path class="ax" fill="none" d="M${X(0)} ${Y(-10)}V${Y(86)}M${X(-10)} ${Y(0)}H${X(92)}"/>
<path class="g1 urma" d="M${X(R0[0])} ${Y(R0[1])}L${X(r[0])} ${Y(r[1])}"/>
<path class="ax tinta" d="M${X(R1[0])} ${Y(R1[1])}L${X(V[0])} ${Y(V[1])}"/>
<circle class="cerc" cx="${X(G[0])}" cy="${Y(G[1])}" r="18"/><text x="${X(G[0])}" y="${Y(G[1]) - 26}" text-anchor="middle">goal</text>
${altul ? `<path class="virtuala" stroke-width="3" d="M${X(V[0]) - 8} ${Y(V[1]) - 8}l16 16m0-16l-16 16"/><text x="${X(V[0])}" y="${Y(V[1]) + 28}" text-anchor="middle">ținta virtuală</text>` : ''}
<g transform="translate(${X(r[0])} ${Y(r[1])}) rotate(${-h})"><rect class="sasiu" x="-34" y="-34" width="68" height="68" rx="6"/><path class="fata" d="M34 -20V20"/></g>
<path class="teava" d="M${X(r[0])} ${Y(r[1])}l${46 * Math.cos(tun)} ${-46 * Math.sin(tun)}"/><circle class="b1" cx="${X(r[0])}" cy="${Y(r[1])}" r="11"/>
${t >= L ? `<path class="g2" d="M${X(R1[0])} ${Y(R1[1])}L${X(b[0])} ${Y(b[1])}"/><circle fill="var(--serie)" cx="${X(b[0])}" cy="${Y(b[1])}" r="7"/>` : ''}</svg>`;
    };
    const ids = ['sw-vx', 'sw-vy', 'sw-om', 'sw-ms', 'sw-lat', 'sw-zb'];
    legate(ids, (...a) => {
      cancelAnimationFrame(cadruAnim); sc = calc(...a); deseneaza(sc.L + sc.s.T);
      const afara = sc.d < 40 || sc.d > 56.5;
      $('sw-date').innerHTML = date({ 'Unghi cerut turelei': nr(sc.tur) + '°', 'Distanță folosită în tabel': nr(sc.d) + ' in', 'Timp de zbor': nr(sc.s.T, 3) + ' s', 'RPM / hood': nr(sc.s.rpm, 0) + ' / ' + nr(sc.s.hood, 3) });
      $('sw-t').className = 'rezultat ' + (sc.rat <= 3 ? 'ok' : 'rau');
      $('sw-t').textContent = (sc.rat < 0.005 ? 'Bila ajunge exact în centrul goal-ului.' : `Bila cade la ${nr(sc.rat)} in de centrul goal-ului.${sc.rat <= 3 ? ' Încă intră, dacă deschiderea utilă are 3 in de la centru.' : ''}`) + (afara ? ' Distanța cerută iese din tabel, deci se folosește ultimul rând.' : '');
    });
    $('sw-go').onclick = () => {
      cancelAnimationFrame(cadruAnim); const tot = sc.L + sc.s.T;
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) return deseneaza(tot);
      let t0; const pas = t => { t0 ??= t; const x = Math.min(tot, (t - t0) / 2500); deseneaza(x); if (x < tot) cadruAnim = requestAnimationFrame(pas); }; // de 2,5 ori mai lent
      cadruAnim = requestAnimationFrame(pas);
    };
  }

  if ($('or-h')) legate(['or-h'], ms => { // frânare de la 45 in/s; frâna crește, apoi slăbește
    const w = Math.PI / 0.6, real = t => 45 * t - 15 * t * t - 70 * (t / w - Math.sin(w * t) / w / w);
    const o1 = t => 45 * t, o2 = t => o1(t) - 15 * t * t, o3 = t => o2(t) - 70 * w * t ** 3 / 6, h = ms / 1000;
    const px = t => 40 + t / 0.6 * 540, py = y => 210 - y / 28 * 195;
    const c = (f, cls) => `<polyline class="${cls}" points="${Array.from({ length: 61 }, (_, i) => i / 100).map(t => `${px(t).toFixed(1)},${py(f(t)).toFixed(1)}`).join(' ')}"/>`;
    $('or-out').innerHTML = cadru(c(o1, 'o1') + c(o2, 'o2') + c(o3, 'o3') + c(real, 'g1') + `<path class="ax" stroke-width="2" d="M${px(h)} 10V210"/>` + [[o1, 'o1'], [o2, 'o2'], [o3, 'o3'], [real, 'or']].map(([f, k]) => `<circle class="p-${k}" cx="${px(h)}" cy="${py(f(h))}" r="5"/>`).join(''), 'Poziția prezisă și cea reală în timp', '28 in', '0,6 s') +
      `<ul class="legenda"><li class="l-or">mișcarea reală</li><li class="l-o1">ordinul 1</li><li class="l-o2">ordinul 2</li><li class="l-o3">ordinul 3</li></ul>` +
      date({ 'Poziția reală': nr(real(h), 3) + ' in', 'Eroare, ordinul 1': nr(o1(h) - real(h), 3) + ' in', 'Eroare, ordinul 2': nr(o2(h) - real(h), 3) + ' in', 'Eroare, ordinul 3': nr(o3(h) - real(h), 3) + ' in' });
  });

  if ($('ta-d')) legate(['ta-d'], d => {
    const s = trage(d), px = x => 40 + (x - 30) / 40 * 550, py = r => 210 - (r - 2250) / 250 * 190, afara = d < 40 || d > 56.5, R = TRAGERI;
    $('ta-out').innerHTML = cadru(`<polyline class="g1" points="${[[30, 2300], ...R, [70, 2450]].map(r => `${px(r[0]).toFixed(1)},${py(r[1]).toFixed(1)}`).join(' ')}"/>${R.map(r => `<circle class="b1" cx="${px(r[0])}" cy="${py(r[1])}" r="5"/><text x="${px(r[0])}" y="${py(r[1]) - 12}" text-anchor="middle">${nr(r[0])}</text>`).join('')}<path class="ax" stroke-width="2" d="M${px(d)} 210V${py(s.rpm)}"/><circle cx="${px(d)}" cy="${py(s.rpm)}" r="7" fill="var(--serie)"/>`, 'RPM în funcție de distanță', '2.500 RPM', '30–70 in') +
      date({ 'RPM': nr(s.rpm, 1), 'Hood': nr(s.hood, 4), 'Timp de zbor': nr(s.T, 4) + ' s' });
    $('ta-t').className = 'rezultat ' + (afara ? 'rau' : 'ok');
    $('ta-t').textContent = afara ? `Ești în afara tabelului. Valorile rămân cele de la ${nr(s.d)} in, deci lovitura nu mai e potrivită distanței.` : `Ești între ${nr(R[s.rand][0])} și ${nr(R[s.rand + 1][0])} in, la ${nr(s.u * 100, 1)}% din drum.`;
  });

  if ($('mp-v')) legate(['mp-v'], v => { // 3 pași de 0,1 s, u din {-600, 0, 600}
    const U = [-600, 0, 600], tinta = [1, 2, 3].map(k => 10 + v * 0.1 * k), pl = [];
    for (const a of U) for (const b of U) for (const c of U) {
      let q = 0, w = 0, J = 0, bun = true; const Q = [0];
      [a, b, c].forEach((u, k) => { q += w * 0.1 + u * 0.005; w += u * 0.1; if (Math.abs(w) > 300) bun = false; Q.push(q); J += (q - tinta[k]) ** 2 + (u / 600) ** 2; });
      if (bun) pl.push({ u: [a, b, c], Q, J });
    }
    pl.sort((x, y) => x.J - y.J);
    const m = Math.max(30, ...tinta.map(Math.abs)) + 4, px = k => 60 + k * 170, py = q => 130 - Math.max(-m, Math.min(m, q)) / m * 115, dr = p => p.Q.map((q, k) => `${px(k)},${py(q).toFixed(1)}`).join(' ');
    $('mp-out').innerHTML = `<svg class="grafic" viewBox="0 0 620 280" role="img" aria-label="Cele 27 de planuri ale turelei și planul ales"><path class="ax" d="M60 15V245M60 130H590"/>${pl.slice(1).map(p => `<polyline class="plan-alt" points="${dr(p)}"/>`).join('')}<polyline class="g1 gros" points="${dr(pl[0])}"/>${tinta.map((q, i) => `<circle fill="var(--serie)" cx="${px(i + 1)}" cy="${py(q)}" r="6"/><text x="${px(i + 1)}" y="270" text-anchor="middle">pasul ${i + 1}</text>`).join('')}<text x="60" y="270" text-anchor="middle">acum</text></svg><ul class="legenda"><li class="l-or">planul ales</li><li class="l-alt">celelalte 26</li><li class="l-tinta">unde va fi ținta</li></ul>` +
      date({ 'Planul ales (°/s²)': pl[0].u.join(', '), 'Costul lui': nr(pl[0].J, 3), 'Al doilea cel mai bun': nr(pl[1].J, 3), 'Cel mai slab': nr(pl.at(-1).J, 1) });
    $('mp-t').textContent = `Robotul aplică doar primul pas: ${pl[0].u[0]} °/s². După 0,1 s măsoară din nou și alege iar.`;
  });

  // ---------- Cuprinsul urmărește secțiunea citită ----------
  const leg = [...document.querySelectorAll('.lateral .capitole a')], tit = leg.map(a => $(a.hash.slice(1)));
  let cerut = 0, vechi = -1;
  const urm = () => {
    cerut = 0; let c = -1; tit.forEach((t, i) => { if (t.getBoundingClientRect().top < 140) c = i; });
    if (c === vechi) return; vechi = c;
    leg.forEach((a, i) => i === c ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
    const a = leg[c], L = document.querySelector('.lateral');
    if (a && (a.offsetTop < L.scrollTop + 40 || a.offsetTop > L.scrollTop + L.clientHeight - 60)) L.scrollTop = a.offsetTop - L.clientHeight / 2;
  };
  addEventListener('scroll', () => { cerut ||= requestAnimationFrame(urm); }, { passive: true }); urm();
  document.querySelectorAll('.mobil a').forEach(a => a.addEventListener('click', () => { document.querySelector('.mobil').open = false; }));
  window.__test = { sha, mul, semneaza, verifica };
})();
