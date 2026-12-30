// Video 78 (Liquid Death), sobre video real (cuadros en fr/<carpeta>):
//   claqueta,<dur>,<fr>,<n>,<t>[,<cliente>[,<abajo 1>[,<abajo 2>[,<abajo 3>]]]]     claqueta de acrilico blanco: arranca abierta y se cierra de golpe en <t>. El nombre va escrito a mano con marcador (texto normal: nunca un logo)
import { T, estudio, tela, ease, suave, lerp, prog, azar } from '/estudio.js';
import { orbita } from '/escenas/piezas70.js'; import { placa } from '/escenas/util71.js'; import { entornoFoto } from '/escenas/envases.js'; import { fondoVideo } from '/escenas/fondo.js';
const D = 35.83, golpe = (t, a, f = 46, d = 10) => { const w = t - a; return w > 0 ? Math.exp(-w * d) * Math.sin(w * f) : 0; };
async function claqueta({ N, op }) {
  const [, d1, car, nf, a1, cli0, b1, b2, b3] = op.split(','), z_ = (x, y) => (x || y).replace(/_/g, ' '), dur = +d1, tg = +a1, cli = z_(cli0, 'Netflix'), PIE = [z_(b1, 'COMERCIAL'), z_(b2, 'ESCENA 4'), z_(b3, 'TOMA 2')];
  const E = estudio({ N, sinFondo: true, color: '#1b1d22', desde: [-6, 9, 14], radio: 3, luz: 1.55, domo: .60, ambiente: .36, area: 14, mapa: 2048, centro: [0, 1, 0], rapido: [[tg - .16, tg + .22]] }), { s } = E, cam = orbita(E, 30), env = entornoFoto(E, { fondo: '#9aa2ac', atras: 1, piso: .6, arriba: 3.2, izq: 6, der: 2.8 }), FV = fondoVideo(E, car, +nf), W = 9.3, H = 4.55, e = 190;
  const so = new T.Mesh(new T.PlaneGeometry(60, 60), new T.ShadowMaterial({ opacity: .30 })); so.position.z = -1.3; so.receiveShadow = true; s.add(so);
  const G = new T.Group(); s.add(G); const M = (c, o = {}) => new T.MeshPhysicalMaterial({ color: c, roughness: .26, clearcoat: .9, clearcoatRoughness: .12, envMap: env, envMapIntensity: .5, ...o }), TIN = '#191b20';
  const cara = (w, h, z, map) => { const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshPhysicalMaterial({ map, transparent: true, roughness: .24, clearcoat: .9, clearcoatRoughness: .10, envMap: env, envMapIntensity: .38, emissive: '#ffffff', emissiveMap: map, emissiveIntensity: .26 })); m.position.z = z; m.receiveShadow = true; return m; };
  // la tabla
  const B = placa(W, H, .22, .20, M('#f3f4f6'), .05); B.position.y = -.02; const tx = tela(W * e, H * e, (g, w, h) => {
    g.fillStyle = '#f7f8fa'; g.beginPath(); g.roundRect(0, 0, w, h, 34); g.fill(); const R = azar(4); for (let i = 0; i < 260; i++) { g.strokeStyle = `rgba(60,66,78,${.02 + R() * .04})`; g.lineWidth = 1 + R() * 2; const x = R() * w, y = R() * h, l = 30 + R() * 190, a = R() * 6; g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); }
    g.strokeStyle = TIN; g.lineWidth = 9; g.beginPath(); g.roundRect(26, 26, w - 52, h - 52, 22); g.stroke(); const yb = h - 232; g.beginPath(); g.moveTo(26, yb); g.lineTo(w - 26, yb); g.moveTo(w * .42, yb); g.lineTo(w * .42, h - 26); g.moveTo(w * .72, yb); g.lineTo(w * .72, h - 26); g.stroke();
    g.fillStyle = '#5a606c'; g.textBaseline = 'middle'; g.textAlign = 'left'; g.font = '700 54px "Inter Display"'; g.fillText('CLIENTE', 66, 84);
    g.fillStyle = '#14161a'; g.textAlign = 'center'; let p = 470; do { p -= 4; g.font = `400 ${p}px Rotulador`; } while (g.measureText(cli).width > w - 210); g.save(); g.translate(w / 2, 118 + (yb - 118) / 2 + p * .02); g.rotate(-.022); g.fillText(cli, 0, 0); g.restore();
    [[.42 * w / 2 + 13, .42 * w - 60], [.57 * w, .30 * w - 40], [.86 * w - 10, .28 * w - 60]].forEach(([x, an], i) => { let q = 104; do { q -= 2; g.font = `800 ${q}px "Inter Display"`; } while (g.measureText(PIE[i]).width > an); g.fillText(PIE[i], x, yb + (h - 26 - yb) / 2 + 4); }); });
  const f = cara(W - .06, H - .06, .058, tx); f.position.y = -.02; G.add(B, f);
  // las dos reglas con sus franjas
  const franjas = inv => tela(W * e, .84 * e, (g, w, h) => { g.fillStyle = '#f7f8fa'; g.fillRect(0, 0, w, h); g.fillStyle = TIN; const p = w / 8.2; for (let i = -2; i < 11; i++) { const x = i * p, k = inv ? h * .78 : -h * .78; g.beginPath(); g.moveTo(x, 0); g.lineTo(x + p / 2, 0); g.lineTo(x + p / 2 + k, h); g.lineTo(x + k, h); g.fill(); } });
  const regla = inv => { const q = new T.Group(), c = placa(W, .84, .10, .24, M('#e9ebee'), .04), k = cara(W - .05, .79, .05, franjas(inv)); q.add(c, k); return q; }, fija = regla(false); fija.position.y = H / 2 + .47; G.add(fija);
  const P = new T.Group(), mov = regla(true); P.position.set(-W / 2 + .15, H / 2 + .93, 0); mov.position.set(W / 2 - .15, .46, 0); P.add(mov); G.add(P);
  const per = M('#c4c9d1', { metalness: .85, roughness: .25, envMapIntensity: 1.1 }), bis = new T.Mesh(new T.CylinderGeometry(.24, .24, .16, 40).rotateX(Math.PI / 2), per); bis.position.set(-W / 2 + .42, H / 2 + .72, .14); bis.castShadow = true; G.add(bis);
  return { dur, cuadro: async k => { await FV.poner(k); return E.cuadro(k, t => {
    const u = prog(t, tg - .13, tg), a = lerp(.235, 0, u * u * u) + (t > tg ? .045 * Math.exp(-(t - tg) * 16) * Math.abs(Math.sin((t - tg) * 34)) : 0) + .012 * Math.sin(t * 9) * (1 - u); P.rotation.z = a;
    G.rotation.set(.02 + .03 * golpe(t, tg), lerp(.13, -.06, suave(t / dur)), -.018 + .012 * golpe(t, tg)); G.position.set(0, .05 - .10 * golpe(t, tg), 0); G.scale.setScalar(.98);
    cam({ x: 0, y: 0, z: 0, d: lerp(D * 1.03, D * .985, suave(t / dur)) + .30 * golpe(t, tg), gp: 0, gy: 0, sx: 0, sy: 440, A: 11 }); FV.ajustar(0, 440);
  }); } };
}
export default async a => ({ claqueta })[a.op.split(',')[0]](a);
