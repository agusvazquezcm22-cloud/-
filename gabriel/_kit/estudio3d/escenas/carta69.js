// Carta de disculpa con la palabra "Perdón" que un marcador rojo tacha. op: a = sola (toma 2) · b = rueda de prensa con microfonos (tomas 10-11)
import { T, estudio, tela, trazo, papel, RoundedBoxGeometry, X, Y, lim, ease, suave, lerp, prog, entra, azar, caja } from '/estudio.js';
export function hojaPerdon(alto = 11.4) {
  const w = 1660, h = 2280, tx = tela(w, h, g => {
    g.fillStyle = '#fffefb'; g.fillRect(0, 0, w, h); const im = g.createRadialGradient(w / 2, h * .3, 200, w / 2, h * .4, 1700); im.addColorStop(0, 'rgba(255,255,255,0)'); im.addColorStop(1, 'rgba(190,184,170,.22)'); g.fillStyle = im; g.fillRect(0, 0, w, h);
    g.fillStyle = '#23242a'; g.fillRect(120, 118, 210, 26); g.fillStyle = '#b9bac0'; g.fillRect(120, 166, 330, 16); g.fillRect(120, 198, 270, 16); g.fillRect(w - 420, 126, 300, 16); g.fillRect(w - 420, 158, 220, 16);
    g.fillStyle = '#15161a'; g.font = '800 430px Playfair'; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.fillText('Perdón', w / 2, 760);
    const R = azar(11); g.fillStyle = '#c9cad0'; for (let i = 0; i < 9; i++) { const y = 960 + i * 78; g.fillRect(170, y, (i % 4 == 3 ? .55 : .92 + R() * .07) * (w - 340), 20); }
    g.strokeStyle = '#23318a'; g.lineWidth = 9; g.lineCap = 'round'; g.beginPath(); g.moveTo(210, 1860); g.bezierCurveTo(300, 1690, 350, 1990, 430, 1800); g.bezierCurveTo(470, 1730, 520, 1960, 610, 1810); g.bezierCurveTo(660, 1760, 700, 1890, 820, 1800); g.stroke(); g.fillStyle = '#b9bac0'; g.fillRect(200, 1950, 620, 8); g.fillRect(200, 1985, 300, 18);
  });
  const G = new T.Group(), an = alto * w / h, m = new T.Mesh(new T.BoxGeometry(an, alto, .05), [1, 2, 3].map(() => papel({ color: '#f4f2ec' })).concat([papel({ color: '#f4f2ec' }), papel({ map: tx, roughness: .82 }), papel({ color: '#efece4' })])); m.castShadow = m.receiveShadow = true; G.add(m);
  const e = alto / h, P = (x, y) => [(x - w / 2) * e, (h / 2 - y) * e]; G.P = P; G.e = e;   // px de la hoja -> unidades
  const s1 = trazo([P(120, 720), P(560, 655), P(1050, 610), P(1560, 520)], 92 * e, .045, '#e0222b', 3), s2 = trazo([P(1560, 520), P(1240, 640), P(700, 690), P(205, 800)], 84 * e, .05, '#e0222b', 8); G.add(s1, s2); s2.receiveShadow = s1.receiveShadow = true;
  G.tachar = p => { s1.avance(lim(p / .56)); s2.avance(lim((p - .56) / .44)); return p < .56 ? s1.punta(ease(p / .56) * 0 + lim(p / .56)) : s2.punta(lim((p - .56) / .44)); };
  return G;
}
export function marcador() {                                   // marcador rojo: la punta queda en el origen, el cuerpo sube hacia +y
  const G = new T.Group(), M = (c, r = .5, m = 0) => new T.MeshStandardMaterial({ color: c, roughness: r, metalness: m }), L = (pts, mat) => { const o = new T.Mesh(new T.LatheGeometry(pts.map(p => new T.Vector2(p[0], p[1])), 48), mat); o.castShadow = o.receiveShadow = true; G.add(o); return o; };
  L([[0, 0], [.09, .02], [.13, .28], [.13, .42]], M('#a3121a', .9)); L([[.13, .38], [.24, .46], [.3, .86], [.3, 1.0], [0, 1.0]], M('#f2f2f0', .4)); L([[.3, .98], [.46, 1.12], [.46, 5.2], [.42, 5.3], [0, 5.3]], M('#d81e28', .3)); L([[.465, 2.0], [.468, 2.0], [.468, 4.4], [.465, 4.4]], M('#ffffff', .5)); L([[.462, 5.0], [.5, 5.02], [.5, 5.36], [0, 5.4]], M('#1b1b1f', .4)); return G;
}
export function microfono(color, forma = 0) {                    // microfono de prensa: capsula en el origen apuntando a +y
  const G = new T.Group(), me = new T.MeshStandardMaterial({ color: '#17181c', roughness: .38, metalness: .5 }), add = (g, m, y, x = 0, z = 0) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; G.add(o); return o; };
  if (forma == 0) { const es = add(new T.SphereGeometry(.78, 40, 28), new T.MeshStandardMaterial({ color: '#1d1e23', roughness: 1 }), 0); es.scale.y = 1.12; }
  else { const re = tela(256, 256, g => { g.fillStyle = '#8d9096'; g.fillRect(0, 0, 256, 256); g.strokeStyle = '#3e4046'; g.lineWidth = 5; for (let i = -256; i < 512; i += 20) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i + 256, 256); g.moveTo(i + 256, 0); g.lineTo(i, 256); g.stroke(); } }, { rep: [6, 3] }); add(new T.SphereGeometry(.66, 40, 28), new T.MeshStandardMaterial({ map: re, metalness: .75, roughness: .35 }), 0); add(new T.CylinderGeometry(.68, .68, .16, 40), me, -.12); }
  const cubo = add(new RoundedBoxGeometry(1.42, 1.0, 1.42, 4, .08), new T.MeshStandardMaterial({ color, roughness: .45 }), -1.42); cubo.name = 'cubo'; add(new T.CylinderGeometry(.42, .3, 5.4, 32), me, -3.9); add(new T.CylinderGeometry(.5, .46, .5, 32), me, -.92);
  const cu = new T.CatmullRomCurve3([[0, -6.4, 0], [.1, -7.6, 0], [.9, -9.5, .4], [.4, -13, .8]].map(p => new T.Vector3(...p))); add(new T.TubeGeometry(cu, 40, .13, 10), me, 0); return G;
}
export default async ({ N, op }) => {
  if (op == 'b') return prensa(N);
  const E = estudio({ N, desde: [-7, 10, 15], radio: 3, rapido: [[0, .16], [.2, 1.1]] }), { s, c, D } = E, dur = 1.24, H = hojaPerdon(11.6), M = marcador(); s.add(H, M);
  const act = t => {                                             // la hoja ya esta en cuadro y termina de asentarse; el marcador entra desde la derecha y tacha entre 0,46 y 0,74
    const a = entra(prog(t, -.2, .24)); H.position.set(0, lerp(-1.6, 1.55, a), lerp(1.2, .1, a)); H.rotation.set(lerp(-.5, -.1, a), lerp(.35, -.13, a) + t * .05, lerp(-.16, .035, a) - t * .008);
    const p = prog(t, .44, .78), pu = H.tachar(p), k = suave(prog(t, .16, .44)), z = suave(prog(t, .8, 1.12)); H.updateMatrixWorld(); const w = H.localToWorld(new T.Vector3(pu.x, pu.y, .09));
    M.position.copy(w).add(new T.Vector3(lerp(5.5, 0, k) + z * 5.5, lerp(-2.2, 0, k) - z * 2.5, lerp(3.4, 0, k) + z * 3)); M.rotation.set(.62, 0, -.95 + Math.sin(p * Math.PI * 2) * .12); const q = 1 + .03 * suave(t / dur); c.position.set(lerp(.5, -.35, t / dur), .15, D / q); c.lookAt(0, 0, 0);
  };
  return { dur, cuadro: k => E.cuadro(k, act) };
};
async function prensa(N) {
  const E = estudio({ N, desde: [-7, 10, 15], radio: 3, rapido: [[0, .62], [1.9, 2.2]] }), { s, c, D } = E, dur = 2.62, H = hojaPerdon(9.6); s.add(H);
  const col = ['#c9202b', '#1f56c4', '#f0a51c', '#f4f4f2', '#17a062', '#7a2fb5'], P = [[150, 905, -.42, 3.4, 0, .04], [955, 880, .44, 3.2, 1, .10], [330, 1090, -.2, 4.6, 1, .16], [760, 1075, .2, 4.8, 0, .22], [40, 1210, -.5, 5.6, 0, .28], [1055, 1200, .5, 5.4, 1, .32]];
  const mics = P.map((p, i) => { const m = microfono(col[i], p[4]); m.scale.setScalar(1.16); s.add(m); return m; });
  const act = t => {
    const a = entra(prog(t, -.1, .28)); H.position.set(0, lerp(1.4, 2.95, a), -.2); H.rotation.set(-.07, .1 - .045 * t, .012); H.tachar(prog(t, 1.9, 2.16));
    mics.forEach((m, i) => { const p = P[i], b = entra(prog(t, p[5], p[5] + .3)), v = Math.sin(t * 3.1 + i * 1.9) * .035; const k = (D - p[3]) / D; m.position.set(X(p[0]) * k + Math.sin(t * 2.3 + i) * .05, (Y(p[1]) - (1 - b) * 7) * k + Math.cos(t * 2.7 + i * 2) * .06, p[3]); m.rotation.set(-.42 + v, 0, -p[2] + v); });
    c.position.set(lerp(-.7, .6, suave(t / dur)), .1, D / (1 + .035 * t / dur)); c.lookAt(0, 0, 0);
  };
  const FL = [[.36, .16], [.72, .8], [1.02, .1], [1.44, .9], [1.66, .22]];  // flashes de las camaras de prensa
  return { dur, cuadro: k => E.cuadro(k, act, (g, t) => { for (const [t0, x] of FL) { const q = t - t0; if (q >= 0 && q < .14) { const a = (1 - q / .14), r = g.createRadialGradient(x * 1080, 130, 10, x * 1080, 130, 900); r.addColorStop(0, `rgba(255,255,255,${.95 * a})`); r.addColorStop(.25, `rgba(255,255,255,${.5 * a})`); r.addColorStop(1, `rgba(255,255,255,${.1 * a})`); g.fillStyle = r; g.fillRect(0, 0, 1080, 1920); } } }) };
}
