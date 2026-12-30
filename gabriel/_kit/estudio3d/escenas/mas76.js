// Video 76 (Ribena), sobre video real · linea (32: "las ventas bajaron": la linea roja con volumen aguanta, se quiebra y cae sobre las monedas) · salta (26: todos entendian que era la bebida: la flecha salta de la grosella a la botella)
import { T, estudio, foto, ease, suave, lerp, prog, lim } from '/estudio.js';
import { orbita } from '/escenas/piezas70.js'; import { entornoFoto } from '/escenas/envases.js'; import { fondoVideo } from '/escenas/fondo.js'; import { flecha } from '/escenas/globo76.js';
const V = (x, y, z) => new T.Vector3(x, y, z);
// linea quebrada de grafico, con volumen, uniones redondas y punta de flecha · .avance(0..1)
export function quebrada(P, r, mat) {
  const G = new T.Group(), L = []; let tot = 0;
  for (let i = 1; i < P.length; i++) { const a = V(...P[i - 1]), d = V(...P[i]).sub(a), l = d.length(); d.normalize(); const c = new T.Mesh(new T.CylinderGeometry(r, r, 1, 30).translate(0, .5, 0), mat), e = new T.Mesh(new T.SphereGeometry(r, 30, 22), mat); c.position.copy(a); c.quaternion.setFromUnitVectors(V(0, 1, 0), d); e.position.copy(a); c.castShadow = e.castShadow = true; G.add(c, e); L.push({ c, e, l, a, d, t0: tot }); tot += l; }
  const pu = new T.Mesh(new T.ConeGeometry(r * 2.7, r * 5.2, 40), mat); pu.castShadow = true; G.add(pu);
  G.avance = u => { const s = u * tot; let q = L[0]; for (const k of L) { const v = lim((s - k.t0) / k.l, 0, 1); k.c.visible = k.e.visible = v > 0; k.c.scale.y = Math.max(.001, v * k.l); if (v > 0) q = k; } pu.visible = u > .01; pu.position.copy(q.a).addScaledVector(q.d, lim((s - q.t0) / q.l, 0, 1) * q.l + r * 1.7); pu.quaternion.setFromUnitVectors(V(0, 1, 0), q.d); };
  return G;
}
export default async ({ N, op }) => {
  if ((op || '').startsWith('salta')) {
    const dur = +(op.split(',')[1]) || 2.5, E = estudio({ N, sinFondo: true, color: '#e9ddf3', desde: [-6, 9, 14], radio: 3, luz: 1.5, domo: .6, ambiente: .4, area: 13, mapa: 2048, centro: [0, 0, 0], rapido: [[.35, .80]] }), { s } = E, cam = orbita(E, 30), tx = await foto('/tex/lam26.png'), X = x => (x - 540) / 100, Y = y => (520 - y) / 100, lam = new T.Mesh(new T.PlaneGeometry(10.8, 19.2), new T.MeshBasicMaterial({ map: tx, toneMapped: false })), so = new T.Mesh(new T.PlaneGeometry(30, 30), new T.ShadowMaterial({ opacity: .30 }));
    lam.position.set(0, 5.2 - 9.6, 0); so.position.z = .02; so.receiveShadow = true; const f = flecha([[X(345), Y(420), .9], [X(400), Y(215), 1.5], [X(520), Y(170), 1.6], [X(612), Y(330), .9]], .15); s.add(lam, so, f);
    return { dur, cuadro: k => E.cuadro(k, t => { const u = prog(t, .35, .80), w = t - .80, g = w > 0 ? Math.exp(-w * 12) * Math.sin(w * 62) : 0; f.avance(ease(u)); f.scale.setScalar(1 + .05 * g); cam({ x: .1 * suave(t / dur), y: 0, z: 0, d: lerp(35.6, 33.6, suave(t / dur)), gp: 0, gy: 0, sx: 0, sy: 440 + 7 * g, A: 11 }); }) };
  }
  const [modo, a1] = (op || 'linea').split(','), dur = +a1 || 2.2, E = estudio({ N, sinFondo: true, color: '#101114', desde: [-6, 10, 14], radio: 3, luz: 1.9, domo: .5, ambiente: .35, area: 13, mapa: 2048, centro: [0, 0, 0], rapido: [[dur * .34, dur * .74]] }), { s } = E, cam = orbita(E, 30), env = entornoFoto(E, { fondo: '#50545c', atras: 1.2, piso: .3, arriba: 3.2, izq: 6, der: 4 }), FV = fondoVideo(E, '76_32', 86, { brillo: .82 }), mat = new T.MeshPhysicalMaterial({ color: '#e3202b', roughness: .22, clearcoat: 1, clearcoatRoughness: .1, envMap: env, envMapIntensity: .7, emissive: '#c3131d', emissiveIntensity: .30 });
  const Q = quebrada([[-5.6, .95, 0], [-4.3, 1.75, 0], [-3.4, 1.25, 0], [-2.2, 2.15, 0], [-1.0, .35, .2], [-.25, .85, .2], [1.15, -1.05, .3], [1.8, -.65, .3], [3.75, -2.35, .5]], .17, mat); s.add(Q);
  return { dur, cuadro: async k => { await FV.poner(k); return E.cuadro(k, t => { const a = prog(t, 0, dur * .34), b = prog(t, dur * .36, dur * .74), w = t - dur * .74, g = w > 0 ? Math.exp(-w * 13) * Math.sin(w * 70) : 0; Q.avance(.33 * suave(a) + .67 * Math.pow(b, 1.55)); Q.rotation.y = lerp(.16, -.10, suave(t / dur)); cam({ x: .25, y: 0, z: 0, d: lerp(36.6, 34.8, suave(t / dur)), gp: 0, gy: 0, sx: 0, sy: 520 + 13 * g, A: 11 }); FV.ajustar(0, 520); }); } };
};
