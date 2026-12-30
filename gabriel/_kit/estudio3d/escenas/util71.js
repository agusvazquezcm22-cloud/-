// Piezas comunes de las escenas del video 71
import { T, trazo, tela, papel, RoundedBoxGeometry, lim, ease, suave, lerp, prog, entra, azar, caja } from '/estudio.js';
// recuadro rojo de marcador: un solo trazo que da la vuelta (esquinas en unidades, y hacia arriba)
export function recuadro(x0, y0, x1, y1, z, ancho = .15, semilla = 5, color = '#e0222b') {
  const r = Math.min(.32, (x1 - x0) / 5, (y0 - y1) / 5), P = [], esq = (cx, cy, a0) => { for (let i = 0; i <= 5; i++) { const a = a0 - i / 5 * Math.PI / 2; P.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]); } }, rec = (ax, ay, bx, by) => { for (let i = 1; i < 7; i++) P.push([lerp(ax, bx, i / 7), lerp(ay, by, i / 7)]); };
  P.push([x0 - .05, y0 - r * 1.6]); esq(x0 + r, y0 - r, Math.PI); rec(x0 + r, y0, x1 - r, y0); esq(x1 - r, y0 - r, Math.PI / 2); rec(x1, y0 - r, x1, y1 + r); esq(x1 - r, y1 + r, 0); rec(x1 - r, y1, x0 + r, y1); esq(x0 + r, y1 + r, -Math.PI / 2); rec(x0, y1 + r, x0, y0 - r); P.push([x0 + .02, y0 - r * .6], [x0 + r * .5, y0 + .05]);
  const m = trazo(P, ancho, z, color, semilla, 320); m.renderOrder = 5; return m;
}
// placa redondeada con canto (extrusion con bisel)
export function placa(w, h, r, fondo, mat, bisel = .06) {
  const s = new T.Shape(), x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.absarc(x + w - r, y + r, r, -Math.PI / 2, 0); s.lineTo(x + w, y + h - r); s.absarc(x + w - r, y + h - r, r, 0, Math.PI / 2); s.lineTo(x + r, y + h); s.absarc(x + r, y + h - r, r, Math.PI / 2, Math.PI); s.lineTo(x, y + r); s.absarc(x + r, y + r, r, Math.PI, Math.PI * 1.5);
  const g = new T.ExtrudeGeometry(s, { depth: fondo, bevelEnabled: true, bevelThickness: bisel, bevelSize: bisel, bevelOffset: -bisel, bevelSegments: 5, curveSegments: 28 }); g.translate(0, 0, -fondo - bisel); const m = new T.Mesh(g, mat); m.castShadow = m.receiveShadow = true; return m;       // la cara de adelante queda en z = 0
}
export const hojita = (w, h, mat, seg = 1) => { const m = new T.Mesh(new T.PlaneGeometry(w, h, seg * 6, seg * 6), mat); m.castShadow = m.receiveShadow = true; return m; };
export const metal = (color, r = .3, m = .9, env = null, k = 1) => { const q = new T.MeshStandardMaterial({ color, roughness: r, metalness: m }); if (env) { q.envMap = env; q.envMapIntensity = k; } return q; };
export const torno = (pts, mat, n = 56) => { const o = new T.Mesh(new T.LatheGeometry(pts.map(p => new T.Vector2(p[0], p[1])), n), mat); o.castShadow = o.receiveShadow = true; return o; };
export const temblor = (t, t0, amp, dur = .28, f = 62) => { const q = t - t0; return q < 0 || q > dur ? 0 : amp * Math.sin(q * f) * (1 - q / dur) ** 2; };
