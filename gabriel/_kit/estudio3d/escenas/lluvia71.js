// Titulares y tuits reales que le caen encima al aviso (video 71, toma 21: 24,00-25,56). Las marcas van tapadas porque todavia no se nombra.
import { T, estudio, tela, papel, foto, X, Y, lim, ease, suave, lerp, prog, entra, azar } from '/estudio.js';
import { recuadro, temblor } from '/escenas/util71.js';
export async function avisoNegro(w = 7.6, corte = 652) {           // tarjeta negra con el aviso real de la web (sin la parte que nombra a la marca)
  const tx = await foto('/x/v71/sr/x_aviso_n.png'); tx.repeat.set(1, corte / 1350); tx.offset.set(0, 1 - corte / 1350); const m = .55, h = w * corte / 996, G = new T.Group(), ba = new T.Mesh(new T.BoxGeometry(w + m, h + m, .10), new T.MeshLambertMaterial({ color: '#050506' })), im = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ map: tx, toneMapped: false }));
  im.position.z = .056; ba.castShadow = ba.receiveShadow = true; const so = new T.Mesh(new T.PlaneGeometry(w + m, h + m), new T.ShadowMaterial({ opacity: .55 })); so.position.z = .06; so.receiveShadow = true; G.add(ba, im, so); G.w = w + m; G.h = h + m; G.txw = w; G.txh = h; return G;
}
//        archivo   ancho  x    y    giro  cae en
const L = [['kym3', 4.5, 262, 1432, .09, .06], ['fox1c', 5.6, 742, 250, -.09, .20], ['kym2', 4.7, 812, 1465, -.08, .34], ['complex', 5.3, 700, 560, .07, .48], ['fox1', 5.5, 772, 1215, -.05, .62], ['fox1b', 5.7, 335, 1160, .045, .76], ['kym1', 6.5, 455, 245, .045, .92], ['fox2', 7.3, 545, 520, -.035, 1.08]];   // cuatro tapan el aviso y cuatro caen abajo, a los costados de Gabriel
export default async ({ N }) => {
  const E = estudio({ N, desde: [-6, 11, 15], radio: 3, rapido: [[0, 1.4]] }), { s, c, D } = E, dur = 1.72, G = new T.Group(), A = await avisoNegro(7.9); s.add(G); G.add(A); A.position.set(0, Y(405), -1.2); A.rotation.z = .02;
  const P = []; for (const [i, [n, w, x, y, g, t0]] of L.entries()) {
    const tx = await foto(`/x/v71/rec/${n}.png`), h = w * tx.image.height / tx.image.width, geo = new T.BoxGeometry(w, h, .035, 18, 1, 1), p = geo.attributes.position, k = (i % 2 ? .5 : -.4) * .10; for (let j = 0; j < p.count; j++) { const u = p.getX(j) / (w / 2); p.setZ(j, p.getZ(j) + k * u * u + .05 * u * (i % 3 - 1)); } geo.computeVertexNormals();
    const bl = papel({ color: '#f1efe9' }), m = new T.Mesh(geo, [bl, bl, bl, bl, papel({ map: tx }), bl]); m.castShadow = m.receiveShadow = true; const q = new T.Group(); q.add(m); G.add(q); P.push({ q, x: X(x), y: Y(y), z: -.95 + i * .20, g, t0, w, h, s: i % 2 ? 1 : -1 });
  }
  const u = P.at(-1), e = u.w / 414; u.box = recuadro((-414 / 2 + 11) * e, (176 / 2 - 89.5) * e, (-414 / 2 + 288) * e, (176 / 2 - 127) * e, .10, .115, 6); u.q.add(u.box);   // "social media uproar"
  const act = t => {
    const z = suave(t / dur); let gol = 0;
    for (const o of P) { const k = prog(t, o.t0 - .20, o.t0 + .04), b = k * k * (1.6 - .6 * k), r = temblor(t, o.t0 + .04, 1, .22, 50); o.q.visible = k > 0; o.q.position.set(lerp(o.x + o.s * 2.6, o.x, b), lerp(o.y + 8.5, o.y, b), lerp(8.5, o.z, b)); o.q.rotation.set(lerp(-1.0, 0, b) + r * .03, lerp(o.s * .8, 0, b), lerp(o.g + o.s * .9, o.g, b) + r * .012); gol += r; }
    u.box.avance(ease(prog(t, 1.24, 1.46))); G.position.set(0, gol * -.035, -gol * .05); G.rotation.set(-.07, lerp(-.13, .09, z), .0); A.position.y = Y(405) - .05 * gol; c.position.set(lerp(-.6, .5, z), lerp(.6, .1, z), D / lerp(1.0, 1.05, z)); c.lookAt(0, 0, 0);
  };
  return { dur, cuadro: k => E.cuadro(k, act) };
};
