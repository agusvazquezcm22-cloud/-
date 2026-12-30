// La pared empapelada de carteles iguales "PROMO DE ENERO" y uno que dice que no. op: todos (toma 40: 48,36-49,74) · uno (toma 41: 49,74-51,96)
import { T, estudio, tela, papel, X, Y, lim, ease, suave, lerp, prog, entra, azar } from '/estudio.js';
import { temblor } from '/escenas/util71.js';
import { avisoNegro } from '/escenas/lluvia71.js';
const cartel = gris => tela(900, 860, (g, w, h) => {
  g.fillStyle = gris ? '#cfd0d3' : '#ffcf1c'; g.fillRect(0, 0, w, h); g.fillStyle = gris ? '#8f9197' : '#d4181f'; g.fillRect(0, h - 214, w, 214); g.fillStyle = gris ? '#55575d' : '#121214'; g.textAlign = 'center'; g.textBaseline = 'alphabetic';
  g.font = '700 284px Oswald'; g.fillText('PROMO', w / 2, 322); g.font = '700 196px Oswald'; g.fillText('DE ENERO', w / 2, 562);
  g.fillStyle = '#fff'; g.save(); g.translate(w / 2, h - 107); for (const s of [-1, 1]) { g.fillRect(s * 118 - 22, -66, 44, 132); g.fillRect(s * 172 - 19, -48, 38, 96); g.fillRect(s * 212 - 13, -17, 26, 34); } g.fillRect(-100, -14, 200, 28); g.restore();
  g.strokeStyle = gris ? '#8f9197' : '#121214'; g.lineWidth = 12; g.strokeRect(24, 24, w - 48, h - 48);
});
export default async ({ N, op }) => {
  const uno = op == 'uno', dur = uno ? 2.34 : 1.50, E = estudio({ N, desde: [-6, 11, 15], radio: 3, rapido: uno ? [[.10, .86]] : [[0, 1.1]] }), { s, c, D } = E, G = new T.Group(); s.add(G);
  const w = 3.28, h = 3.13, tx = cartel(false), tg = cartel(true), cin = new T.MeshLambertMaterial({ color: '#efe9d2', transparent: true, opacity: .85, side: T.DoubleSide }), R = azar(3), P = [];
  const FILAS = [236, 566, 1244, 1574, 1904];      // la franja 735-1060 queda libre para el subtitulo
  for (let i = 0; i < 15; i++) {
    const x = (i % 3 - 1) * 3.52, y = Y(FILAS[i / 3 | 0]), q = new T.Group(), ge = new T.PlaneGeometry(w, h, 10, 14), b = ge.attributes.position.array.slice(), m1 = new T.Mesh(ge, papel({ map: tx })), m2 = new T.Mesh(ge, papel({ map: tg, transparent: true, opacity: 0 })); m1.castShadow = m1.receiveShadow = m2.receiveShadow = true; m2.position.z = .006; q.add(m1, m2); for (const u of [-1, 1]) { const k = new T.Mesh(new T.PlaneGeometry(.66, .20), cin); k.position.set(u * w * .485, h * .485, .02); k.rotation.z = u * -.78; q.add(k); }
    const doblar = k => { const p = ge.attributes.position; for (let j = 0; j < p.count; j++) { const v = lim((h / 2 - b[j * 3 + 1]) / h); p.setZ(j, k * v * v * 1.5 + .05 * v * v); } p.needsUpdate = true; ge.computeVertexNormals(); }; doblar(0); G.add(q); P.push({ q, x, y, g: (R() - .5) * .035, doblar, m2, t0: i < 6 ? .06 + i * .15 : .12 + ((i - 6) * 4 % 9) * .098, fuerte: i < 6 });
  }
  let A = null; if (uno) { A = await avisoNegro(6.9); G.add(A); }
  const act = t => {
    const z = suave(t / dur); let gol = 0;
    P.forEach((o, i) => {
      if (!uno) { const k = prog(t, o.t0 - .16, o.t0), b = k * k; o.q.visible = k > 0; o.q.position.set(o.x + (1 - b) * (i % 3 - 1) * 1.4, o.y - (1 - b) * 1.2, (1 - b) * 9); o.q.rotation.set((1 - b) * -.5, (1 - b) * .4 * (i % 2 ? 1 : -1), o.g + (1 - b) * .3); o.doblar(t < o.t0 ? .8 * (1 - b) + .4 : .5 * Math.exp(-(t - o.t0) * 9) * Math.cos((t - o.t0) * 30)); gol += temblor(t, o.t0, o.fuerte ? 1 : .35, .2, 58); return; }
      o.q.position.set(o.x, o.y, 0); o.q.rotation.z = o.g; const im = .46, k = lim((t - im) / .3); o.doblar(.55 * Math.exp(-Math.max(0, t - im) * 6) * Math.abs(Math.sin((t - im) * 24)) * (t > im ? 1 : 0)); o.m2.material.opacity = suave(k * 1.2); o.m2.visible = k > 0;
    });
    if (uno) { const im = .46, k = prog(t, im - .26, im), b = k * k; A.visible = k > 0; A.position.set(lerp(.8, 0, b), lerp(4.5, Y(400), b), lerp(12, .55, b)); A.rotation.set(lerp(.7, 0, b), lerp(-.7, 0, b), lerp(-.5, -.03, b) + temblor(t, im, .02)); gol = temblor(t, im, 2.2, .3, 54); }
    G.position.set(0, -.03 * gol, 0); G.rotation.set(-.05, uno ? lerp(.15, -.10, z) : lerp(-.17, .13, z), 0); const zo = uno ? lerp(1.0, 1.10, z) : lerp(.98, 1.03, z); c.position.set(uno ? lerp(.4, -.3, z) : lerp(-.7, .6, z), lerp(.5, .5, z), D / zo); c.lookAt(0, uno ? lerp(0, .5, z) : 0, 0);
  };
  return { dur, cuadro: k => E.cuadro(k, act) };
};
