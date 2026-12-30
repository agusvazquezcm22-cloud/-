// Estudio 3D para los graficos propios de Gabriel (three.js, cuadro a cuadro en Chromium sin pantalla).
// Unidades: 1 = 100 px de pantalla en z = 0 (camara de frente). X(px), Y(px) convierten coordenadas de pantalla.
// Cada cuadro se promedia con N submuestras: desenfoque de movimiento + sombras suaves de luz de area + oclusion (luz de domo) + bordes limpios.
import * as T from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
export { T, RoundedBoxGeometry };
export const W = 1080, H = 1920, TINTA = '#111114', ROJO = '#e3262e', VERDE = '#4dcb84';
export const lim = x => Math.min(1, Math.max(0, x)), ease = x => 1 - (1 - lim(x)) ** 3, suave = x => { x = lim(x); return x * x * (3 - 2 * x); };
export const lerp = (a, b, x) => a + (b - a) * x, prog = (t, a, b) => lim((t - a) / (b - a)), entra = x => { x = lim(x); const c = 1.70158; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; };
export const X = px => (px - 540) / 100, Y = py => (960 - py) / 100;
export function azar(s) { return () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const halton = (i, b) => { let f = 1, r = 0; while (i > 0) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; };
export function tela(w, h, fn, op = {}) { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); fn(g, w, h); const t = new T.CanvasTexture(c); t.colorSpace = op.dato ? T.NoColorSpace : T.SRGBColorSpace; t.anisotropy = 8; if (op.rep) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(...op.rep); } t.lienzo = c; t.g = g; return t; }
export const foto = u => new Promise((ok, no) => new T.TextureLoader().load(u, t => { t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; ok(t); }, null, () => no(new Error('no carga ' + u))));
export function caja(g, x, y, w, h, r) { g.beginPath(); g.roundRect(x, y, w, h, r); }
export function papel(op = {}) { const { roughness, metalness, ...o } = op; return new T.MeshLambertMaterial({ side: T.DoubleSide, ...o }); }   // mate: colores fieles (sin brillo blanco)
// cinta plana que se dibuja con el avance (trazo de marcador): puntos [[x, y], ...] en unidades, ancho en unidades
export function trazo(pts, ancho, z, color = ROJO, semilla = 3, n = 90) {
  const cu = new T.CatmullRomCurve3(pts.map(p => new T.Vector3(p[0], p[1], 0))), P = cu.getSpacedPoints(n), R = azar(semilla), v = [], idx = [], no = [];
  let ruido = P.map((_, i) => (Math.sin(i * .55 + semilla) * .5 + Math.sin(i * 1.7 + 2 * semilla) * .3 + (R() - .5) * .5) * ancho * .07);
  for (let i = 0; i <= n; i++) { const a = P[Math.max(0, i - 1)], b = P[Math.min(n, i + 1)], d = new T.Vector2(b.x - a.x, b.y - a.y).normalize(), q = Math.min(1, Math.sqrt(Math.min(i, n - i) / 2.2) + .25), w = ancho / 2 * q; v.push(P[i].x - d.y * (w + ruido[i]), P[i].y + d.x * (w + ruido[i]), z, P[i].x + d.y * (w - ruido[(i * 7) % n]), P[i].y - d.x * (w - ruido[(i * 7) % n]), z); no.push(0, 0, 1, 0, 0, 1); if (i < n) { const k = i * 2; idx.push(k, k + 1, k + 2, k + 2, k + 1, k + 3); } }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(no, 3)); g.setIndex(idx);
  const m = new T.Mesh(g, new T.MeshLambertMaterial({ color, side: T.DoubleSide }));
  m.avance = p => { m.visible = p > 0; g.setDrawRange(0, Math.max(0, Math.round(lim(p) * n)) * 6); }; m.punta = p => cu.getPointAt(lim(p)); m.avance(0); return m;
}
export function estudio(op = {}) {
  const N = op.N || 6, msaa = op.msaa ?? new URLSearchParams(location.search).get('m') == '1', r = new T.WebGLRenderer({ antialias: msaa, preserveDrawingBuffer: true }); r.setPixelRatio(1); r.setSize(W, H); r.shadowMap.enabled = true; r.shadowMap.type = T.PCFShadowMap; r.toneMapping = op.tono ?? T.NoToneMapping; r.toneMappingExposure = op.expo ?? 1;
  const s = new T.Scene(), pm = new T.PMREMGenerator(r); s.environment = pm.fromScene(new RoomEnvironment(), .04).texture; s.environmentIntensity = op.ambiente ?? .27; s.background = new T.Color(op.color || '#fafaf8');
  const fov = op.fov || 28, c = new T.PerspectiveCamera(fov, W / H, .5, 400), D = H / 200 / Math.tan(fov * Math.PI / 360); c.position.set(0, 0, D); c.lookAt(0, 0, 0);
  const luz = new T.DirectionalLight('#ffffff', op.luz ?? 1.6), domo = new T.DirectionalLight('#ffffff', op.domo ?? .6), A = op.area || 13;
  for (const [l, m] of [[luz, op.mapa || 1024], [domo, 1024]]) { l.castShadow = l === luz || !!op.domoSombra; l.shadow.mapSize.set(m, m); Object.assign(l.shadow.camera, { left: -A, right: A, top: A * 1.1, bottom: -A * 1.1, near: 1, far: 90 }); l.shadow.bias = -.0006; l.shadow.normalBias = .02; l.shadow.radius = op.blando ?? 6; s.add(l, l.target); }
  const E = { r, s, c, D, luz, domo, N, T, dirLuz: new T.Vector3(...(op.desde || [-5, 9, 14])), radio: op.radio ?? 2.6, centro: new T.Vector3(...(op.centro || [0, 0, 0])), obturador: op.obturador ?? .55 };
  if (op.puntos !== false && !op.sinFondo) {                 // pared blanca con puntos (la misma trama del motor: cada 44 px, radio 2) que solo recibe sombra
    const zf = op.zFondo ?? -3.2, k = (D - zf) / D, an = 40, al = 60, tx = tela(176, 176, g => { g.fillStyle = '#fafaf8'; g.fillRect(0, 0, 176, 176); g.fillStyle = '#d6d6d2'; g.beginPath(); g.arc(88, 88, 8.5, 0, 7); g.fill(); }, { rep: [an / (.44 * k), al / (.44 * k)] });
    const f = new T.Mesh(new T.PlaneGeometry(an, al), new T.MeshBasicMaterial({ map: tx, toneMapped: false })); f.position.z = zf; s.add(f); const so = new T.Mesh(new T.PlaneGeometry(an, al), new T.ShadowMaterial({ opacity: op.sombra ?? .3 })); so.position.z = zf + .01; so.receiveShadow = true; s.add(so); E.fondo = f; E.sombra = so;
  }
  const acc = document.createElement('canvas'); acc.width = W; acc.height = H; const g = acc.getContext('2d', { willReadFrequently: true }); E.g = g;
  E.rapido = op.rapido || [];                                // tramos [t0, t1] con movimiento rapido: mas submuestras
  E.cuadro = (k, act, encima) => {
    const N = (E.N > 1 || msaa) && E.rapido.some(([a, b]) => k / 30 >= a - .034 && k / 30 < b) ? Math.max(3, E.N * 2) : E.N;
    for (let i = 0; i < N; i++) {
      const t = (k + (N > 1 ? (i + .5) / N * E.obturador : 0)) / 30; act(t);
      const a = halton(i + 1, 2) * 2 * Math.PI, q = Math.sqrt(halton(i + 1, 3)) * E.radio; luz.position.copy(E.centro).add(E.dirLuz).add(new T.Vector3(Math.cos(a) * q, Math.sin(a) * q, 0)); luz.target.position.copy(E.centro);
      const b = halton(i + 1, 5) * 2 * Math.PI, z = .35 + .6 * halton(i + 1, 2), h = Math.sqrt(1 - z * z); domo.position.copy(E.centro).add(new T.Vector3(Math.cos(b) * h * 20, Math.sin(b) * h * 20 + 4, z * 20)); domo.target.position.copy(E.centro);
      c.setViewOffset(W, H, N > 1 ? halton(i + 1, 2) - .5 : 0, N > 1 ? halton(i + 1, 3) - .5 : 0, W, H); r.render(s, c); g.globalAlpha = 1 / (i + 1); g.drawImage(r.domElement, 0, 0);
    }
    g.globalAlpha = 1; if (encima) encima(g, k / 30); return acc.toDataURL('image/jpeg', .95);
  };
  E.sombras = o => { o.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return o; };
  E.pantalla = v => { const p = v.clone().project(c); return [(p.x + 1) * W / 2, (1 - p.y) * H / 2]; };
  return E;
}
