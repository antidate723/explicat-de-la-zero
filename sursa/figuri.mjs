// Figuri desenate la scară, din ecuația y² = x³ + 7. În text: [[FIG:nume]]
const S = 34, X = x => +(140 + x * S).toFixed(1), Y = y => +(250 - y * S).toFixed(1);
const f = x => Math.sqrt(Math.max(0, x ** 3 + 7)), x0 = -Math.cbrt(7);
const ram = s => Array.from({ length: 121 }, (_, i) => { const x = x0 + (3.28 - x0) * (i / 120) ** 2; return `${X(x)} ${Y(s * f(x))}`; });
const curba = `<path class="l gros" d="M${[...ram(-1).reverse(), ...ram(1)].join('L')}"/>`;
const axe = `<path class="l axe" d="M20 250H275M140 480V20"/><path class="u" d="M275 245.500v9l8 -4.500zM135.500 20h9l-4.500 -8z"/><text x="272" y="272">x</text><text x="118" y="24">y</text>`;
const p = (x, y, t, dx = 10, dy = 5) => `<circle class="u" cx="${X(x)}" cy="${Y(y)}" r="5"/><text x="${X(x) + dx}" y="${Y(y) + dy}">${t}</text>`;
const fig = (titlu, corp) => `<figure class="desen"><svg viewBox="0 0 380 490" width="380" height="490" role="img" aria-label="${titlu}">${axe}${curba}${corp}</svg></figure>`;

const P = [-1.9, -f(-1.9)], Q = [0.5, f(0.5)], m = (Q[1] - P[1]) / (Q[0] - P[0]);
const x3 = m * m - P[0] - Q[0], y3 = P[1] + m * (x3 - P[0]), dr = x => P[1] + m * (x - P[0]);
export const FIG = {
  curba: fig('Curba y² = x³ + 7, simetrică față de axa x', p(0, f(0), '(0, √7)', -78, -6) + p(0, -f(0), '(0, −√7)', -86, 18) + p(x0, 0, '', 0)),
  adunare: fig('Dreapta prin P și Q taie curba în S; oglinditul lui S este P + Q',
    `<path class="l" d="M${X(-2.7)} ${Y(dr(-2.7))}L${X(3.5)} ${Y(dr(3.5))}"/><path class="l punct" d="M${X(x3)} ${Y(y3)}V${Y(-y3)}"/>` +
    p(...P, 'P', -8, 24) + p(...Q, 'Q', -18, -8) + p(x3, y3, 'S', 12, 8) + p(x3, -y3, 'P + Q', 12, 5)),
};
if (Math.abs(y3 ** 2 - x3 ** 3 - 7) > 1e-9) throw new Error('S nu e pe curbă');
