// Planificador del ano a toda la pantalla: enero ya paso y el resto se llena de fechas marcadas en rojo (video 71, toma 43: 53,10-54,10)
// 3 columnas x 4 filas, de y 60 a 1285. En la franja del subtitulo (735-1060) los numeros quedan casi invisibles.
import { T, estudio, tela, papel, X, Y, lim, ease, suave, lerp, prog, entra, azar } from '/estudio.js';
import { metal } from '/escenas/util71.js';
const MES = ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio', 'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre'], DIAS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
export default async ({ N }) => {
  const E = estudio({ N, desde: [-6, 11, 15], radio: 3, area: 14, rapido: [[0, .4]] }), { s, c, D } = E, dur = 1.16, G = new T.Group(); s.add(G);
  const W = 2000, H = 2396, e = .00511, mx = 58, my = 52, mw = (W - 2 * mx) / 3, mh = (H - 2 * my) / 4, dw = 83, dh = 73, y0 = 672;      // y0: centro del planificador en pantalla
  const cel = (m, d) => { const pr = (6 + DIAS.slice(0, m).reduce((a, b) => a + b, 0)) % 7, i = pr + d - 1; return [mx + (m % 3) * mw + 22 + (i % 7) * dw, my + (m / 3 | 0) * mh + 108 + (i / 7 | 0) * dh, dw, dh]; };
  const aTx = py => H / 2 + (py - y0) / 100 / e, fr = [aTx(716), aTx(748), aTx(1052), aTx(1086)], tapa = y => y < fr[0] || y > fr[3] ? 0 : y < fr[1] ? (y - fr[0]) / (fr[1] - fr[0]) : y > fr[2] ? (fr[3] - y) / (fr[3] - fr[2]) : 1;
  const tx = tela(W, H, g => {
    g.fillStyle = '#fffefb'; g.fillRect(0, 0, W, H); g.textBaseline = 'middle';
    for (let m = 0; m < 12; m++) { const x = mx + (m % 3) * mw, y = my + (m / 3 | 0) * mh; g.fillStyle = m ? '#17181c' : '#a9abb2'; g.textAlign = 'left'; g.font = '800 68px "Inter Display"'; g.fillText(MES[m], x + 34, y + 58); g.textAlign = 'center'; g.font = '600 43px "Inter Display"'; for (let d = 1; d <= DIAS[m]; d++) { const [a, b, w, h] = cel(m, d); g.fillStyle = m ? '#3b3d45' : '#b9bbc2'; g.fillText(d, a + w / 2, b + h / 2 + 3); } }
    const v = g.createLinearGradient(0, fr[0], 0, fr[3]), q = u => (u - fr[0]) / (fr[3] - fr[0]); v.addColorStop(0, 'rgba(255,254,251,0)'); v.addColorStop(q(fr[1]), 'rgba(255,254,251,.88)'); v.addColorStop(q(fr[2]), 'rgba(255,254,251,.88)'); v.addColorStop(1, 'rgba(255,254,251,0)'); g.fillStyle = v; g.fillRect(0, fr[0], W, fr[3] - fr[0]);
  });
  const w = W * e, h = H * e, pl = new T.Mesh(new T.BoxGeometry(w, h, .12), [0, 1, 2, 3].map(() => papel({ color: '#e9e6dd' })).concat([papel({ map: tx }), papel({ color: '#ddd' })])); pl.castShadow = pl.receiveShadow = true; G.add(pl);
  for (const u of [-1, 1]) { const b = new T.Mesh(new T.CylinderGeometry(.13, .13, w + .5, 32), metal('#c3c7cf', .3, .9, s.environment, 1.1)); b.rotation.z = Math.PI / 2; b.position.set(0, u * h / 2, .02); b.castShadow = b.receiveShadow = true; G.add(b); }
  const P = (x, y) => [(x - W / 2) * e, (H / 2 - y) * e], F = [[1, 14], [2, 8], [2, 20], [3, 9], [4, 10], [5, 21], [4, 23], [6, 4], [7, 15], [8, 15], [9, 31], [10, 27], [11, 25], [10, 20]].map(([m, d], i) => {
    const [a, b, bw, bh] = cel(m, d), [x, y] = P(a + bw / 2, b + bh / 2), k0 = tapa(b + bh / 2), op = 1 - .84 * k0, q = new T.Group(), lado = dw * .98 * e, alto = dh * 1.02 * e, k = new T.Mesh(new T.BoxGeometry(lado, alto, k0 > .5 ? .01 : .09), k0 > 0 ? new T.MeshBasicMaterial({ color: '#e0222b', transparent: true, opacity: op }) : new T.MeshLambertMaterial({ color: '#e0222b' }));
    const n = new T.Mesh(new T.PlaneGeometry(lado, alto), new T.MeshBasicMaterial({ transparent: true, toneMapped: false, opacity: op, map: tela(192, 172, (g, w, h) => { g.fillStyle = '#fff'; g.font = '800 104px "Inter Display"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(d, w / 2, h / 2 + 6); }) })); k.castShadow = k0 < .2; n.position.z = .05; q.add(k, n); q.position.set(x, y, .10); G.add(q); return { q, t0: .14 + i * .042 }; });
  const act = t => {
    const z = suave(t / dur), a = entra(prog(t, -.2, .2)); G.position.set(lerp(1.0, 0, a), Y(y0), lerp(1.4, 0, a)); G.rotation.set(-.03, lerp(.24, .07, a) - .13 * z, lerp(-.03, .0, a)); F.forEach(o => { const k = entra(prog(t, o.t0, o.t0 + .15)); o.q.visible = k > .01; o.q.scale.setScalar(Math.max(.001, k)); o.q.position.z = .10 + (1 - lim(k)) * 1.6; });
    c.position.set(lerp(-.4, .4, z), .15, D / lerp(1.0, 1.025, z)); c.lookAt(0, 0, 0);
  };
  return { dur, cuadro: k => E.cuadro(k, act) };
};
