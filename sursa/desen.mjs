// Transformă un desen din caractere într-un SVG cu linii adevărate.
// Fiecare caracter stă pe o grilă fixă, deci desenul rămâne aliniat cu orice font.
const W = 8.6, H = 19;
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

// brațe: sus, dreapta, jos, stânga
const BRATE = {
  '─': '0101', '│': '1010', '┌': '0110', '┐': '0011', '└': '1100', '┘': '1001',
  '├': '1110', '┤': '1011', '┬': '0111', '┴': '1101', '┼': '1111',
  '━': '0101', '┃': '1010', '┏': '0110', '┓': '0011', '┗': '1100', '┛': '1001',
  '┄': '0101', '┈': '0101', '╌': '0101', '┆': '1010', '┊': '1010', '╎': '1010',
  '═': '0101', '║': '1010', '╔': '0110', '╗': '0011', '╚': '1100', '╝': '1001',
  '╠': '1110', '╣': '1011', '╦': '0111', '╩': '1101', '╬': '1111',
};
const GROS = '━┃┏┓┗┛═║╔╗╚╝╠╣╦╩╬', PUNCTAT = '┄┈╌┆┊╎';
const COLT = { '╭': 'jd', '╮': 'js', '╰': 'ud', '╯': 'us' };
const r2 = n => +n.toFixed(1);

export function desen(text, eticheta) {
  const randuri = text.replace(/\t/g, '    ').replace(/\s+$/, '').split('\n').map(l => [...l.trimEnd()]);
  while (randuri.length && !randuri[0].length) randuri.shift();
  const min = Math.min(...randuri.filter(l => l.length).map(l => l.findIndex(c => c !== ' ')));
  const g = randuri.map(l => l.slice(min));
  const cols = Math.max(...g.map(l => l.length));
  let linii = '', groase = '', punctate = '', umplute = '', texte = '';
  g.forEach((l, j) => {
    const y = j * H, cy = y + H / 2;
    let buf = '', xs = [];
    const gata = () => { if (buf.trim()) texte += `<text y="${r2(cy + 4.6)}" x="${xs.join(' ')}">${esc(buf)}</text>`; buf = ''; xs = []; };
    l.forEach((c, i) => {
      const x = i * W, cx = x + W / 2;
      const P = (a, b) => `${r2(a)} ${r2(b)}`;
      if (BRATE[c]) {
        gata();
        const [u, d, jos, s] = BRATE[c];
        let p = '';
        if (s === '1' && d === '1') p += `M${P(x, cy)}H${r2(x + W)}`;
        else { if (s === '1') p += `M${P(x, cy)}H${r2(cx)}`; if (d === '1') p += `M${P(cx, cy)}H${r2(x + W)}`; }
        if (u === '1' && jos === '1') p += `M${P(cx, y)}V${r2(y + H)}`;
        else { if (u === '1') p += `M${P(cx, y)}V${r2(cy)}`; if (jos === '1') p += `M${P(cx, cy)}V${r2(y + H)}`; }
        if (GROS.includes(c)) groase += p; else if (PUNCTAT.includes(c)) punctate += p; else linii += p;
      } else if (COLT[c]) {
        gata();
        const [v, o] = COLT[c];
        linii += `M${P(cx, v === 'j' ? y + H : y)}Q${P(cx, cy)} ${P(o === 'd' ? x + W : x, cy)}`;
      } else if (c === '╱' || c === '╲') {
        gata();
        // panta se ia după vecinul de pe rândul alăturat, ca linia să iasă continuă
        const s = c === '╱' ? -1 : 1, pas = [1, 2, 3].find(k => g[j + 1]?.[i + s * k] === c || g[j - 1]?.[i - s * k] === c) ?? 1;
        linii += `M${P(cx - s * pas * W / 2, y)}L${P(cx + s * pas * W / 2, y + H)}`;
      }
      else if (c === '▼') { gata(); umplute += `M${P(cx - 4.5, cy - 4)}h9l-4.5 8z`; }
      else if (c === '▲') { gata(); umplute += `M${P(cx - 4.5, cy + 4)}h9l-4.5 -8z`; }
      else if (c === '►' || c === '▶') { gata(); umplute += `M${P(cx - 4, cy - 4.5)}v9l8 -4.5z`; }
      else if (c === '◄' || c === '◀') { gata(); umplute += `M${P(cx + 4, cy - 4.5)}v9l-8 -4.5z`; }
      else if (c === '●') { gata(); umplute += `M${P(cx - 4, cy)}a4 4 0 1 0 8 0a4 4 0 1 0 -8 0z`; }
      else if (c === '○') { gata(); linii += `M${P(cx - 4, cy)}a4 4 0 1 0 8 0a4 4 0 1 0 -8 0z`; }
      else if (c === ' ') { if (buf.endsWith(' ')) gata(); else if (buf) { buf += ' '; xs.push(r2(x)); } }
      else { buf += c; xs.push(r2(x)); }
    });
    gata();
  });
  const w = r2(cols * W), h = g.length * H;
  return `<figure class="desen"><svg viewBox="-4 -2 ${w + 8} ${h + 4}" width="${w + 8}" height="${h + 4}" role="img" aria-label="${esc(eticheta).replace(/"/g, '&quot;')}">` +
    `<path class="l" d="${linii}"/>${groase ? `<path class="l gros" d="${groase}"/>` : ''}${punctate ? `<path class="l punct" d="${punctate}"/>` : ''}` +
    `<path class="u" d="${umplute}"/>${texte}</svg></figure>`;
}
