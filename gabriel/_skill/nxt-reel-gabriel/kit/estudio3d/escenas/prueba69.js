// Las pruebas reales (recortes de prensa, la peticion y el correo) pegadas en el muro, con los recuadros rojos medidos sobre la captura.
// op: firma = la peticion pegada sobre el cartel · time = TIME en el muro de Londres · mail = el correo del jefe de marketing en la pared amarilla · yahoo = la frase del director
import { T, estudio, tela, foto, papel, trazo, X, Y, lim, ease, suave, lerp, prog, entra, azar } from '/estudio.js';
const TX = '/x/v69/tex/', ROJO = '#e3262e';
function baldosas(E, z = 0) {
  const cw = 128, ch = 64, nx = 8, ny = 16, W = cw * nx, H = ch * ny, col = [232, 224, 204], an = 80, al = 34, tw = .98, th = .49;
  const f = bump => g => { g.fillStyle = bump ? '#3a3a3a' : '#a79f8c'; g.fillRect(0, 0, W, H); for (let j = 0; j < ny; j++) for (let i = -1; i <= nx; i++) { const o = j % 2 ? cw / 2 : 0, v = (((i + nx) % nx) * 7 + j * 13) % 11 / 11, x = i * cw + o + 2.5, y = j * ch + 2.5; if (bump) { g.fillStyle = '#e8e8e8'; g.beginPath(); g.roundRect(x, y, cw - 5, ch - 5, 7); g.fill(); } else { const q = .93 + v * .09; g.fillStyle = `rgb(${col.map(c => Math.min(255, c * q) | 0).join(',')})`; g.beginPath(); g.roundRect(x, y, cw - 5, ch - 5, 5); g.fill(); g.fillStyle = 'rgba(255,255,255,.22)'; g.fillRect(x + 4, y + 3, cw - 13, 3); g.fillStyle = 'rgba(60,45,20,.13)'; g.fillRect(x + 4, y + ch - 11, cw - 13, 4); } } };
  const rep = [an / (tw * nx), al / (th * ny)], map = tela(W, H, f(0), { rep }), bm = tela(W, H, f(1), { rep, dato: 1 });
  const m = new T.Mesh(new T.PlaneGeometry(an, al), new T.MeshStandardMaterial({ map, bumpMap: bm, bumpScale: 1.6, roughness: .34 })); m.position.z = z; m.receiveShadow = true; E.s.add(m);
  const fr = new T.Mesh(new T.PlaneGeometry(90, .98), new T.MeshStandardMaterial({ color: '#1d3f7a', roughness: .3 })); fr.position.set(0, Y(1235), z + .012); fr.receiveShadow = true; E.s.add(fr);
}
const sombraBorde = (g, t) => { let r = g.createLinearGradient(0, 0, 0, 1920); r.addColorStop(0, 'rgba(12,10,20,.10)'); r.addColorStop(.12, 'rgba(12,10,20,0)'); r.addColorStop(.5, 'rgba(12,10,20,0)'); r.addColorStop(1, 'rgba(12,10,20,.5)'); g.fillStyle = r; g.fillRect(0, 0, 1080, 1920); };
// hoja con el borde rasgado, apenas combada; grupo con origen en el centro. p(x, y) = px de la captura -> unidades de la hoja
function hoja(E, tex, an, al, w, comba = .16) {
  const h = w * al / an, G = new T.Group(), z = (x, y) => comba * (Math.abs(2 * x / w) ** 3.2 * .8 + (y < 0 ? (-2 * y / h) ** 2.6 : 0) * .7), g = new T.PlaneGeometry(w, h, 40, 24), a = g.attributes.position; for (let i = 0; i < a.count; i++) a.setZ(i, z(a.getX(i), a.getY(i))); g.computeVertexNormals();
  const m = new T.Mesh(g, papel({ map: tex, alphaTest: .5, emissive: '#ffffff', emissiveMap: tex, emissiveIntensity: .1 })); m.castShadow = m.receiveShadow = true; G.add(m); E.s.add(G); const e = w / an; return Object.assign(G, { w, h, e, z, p: (x, y) => [(x - an / 2) * e, (al / 2 - y) * e] });
}
function cinta(G, x, y, r, a = 1.7) { const m = new T.Mesh(new T.PlaneGeometry(a, .5), new T.MeshLambertMaterial({ color: '#f3e6b0', transparent: true, opacity: .78, side: T.DoubleSide })); m.position.set(x, y, G.z(x, y) + .05); m.rotation.z = r; m.receiveShadow = true; G.add(m); }
const RM = new T.MeshBasicMaterial({ color: ROJO, toneMapped: false, side: T.DoubleSide });
function caja(G, r, t0, t1, mx = 16, my = 12, gr = .13) {     // recuadro que se dibuja lado por lado, siguiendo la comba del papel
  const [a, u] = G.p(r[0] - mx, r[1] - my), [b, d] = G.p(r[2] + mx, r[3] + my), L = [[a - gr / 2, u, b + gr / 2, u], [b, u, b, d], [b + gr / 2, d, a - gr / 2, d], [a, d, a, u]].map(([x0, y0, x1, y1]) => { const m = new T.Mesh(new T.PlaneGeometry(1, 1), RM); G.add(m); return { m, x0, y0, x1, y1 }; }), tot = L.reduce((q, l) => q + Math.abs(l.x1 - l.x0) + Math.abs(l.y1 - l.y0), 0);
  return t => { let q = suave(prog(t, t0, t1)) * tot; for (const s of L) { const l = Math.abs(s.x1 - s.x0) + Math.abs(s.y1 - s.y0), k = lim(q / l); q -= l; s.m.visible = k > .002; const x = lerp(s.x0, s.x1, k), y = lerp(s.y0, s.y1, k), ho = s.y0 === s.y1; s.m.scale.set(ho ? Math.abs(x - s.x0) || .001 : gr, ho ? gr : Math.abs(y - s.y0) || .001, 1); s.m.position.set((x + s.x0) / 2, (y + s.y0) / 2, Math.max(G.z(s.x0, s.y0), G.z(s.x1, s.y1)) + .035); } };
}
function raya(G, r, t0, t1, sem) { const [a, y] = G.p(r[0] - 4, r[3] + 13), [b] = G.p(r[2] + 6, 0), m = trazo([[a, y], [lerp(a, b, .33), y + .03], [lerp(a, b, .7), y - .02], [b, y + .03]], .125, 0, ROJO, sem, 70), v = m.geometry.attributes.position; for (let i = 0; i < v.count; i++) v.setZ(i, G.z(v.getX(i), v.getY(i)) + .045); m.material.emissive = new T.Color('#6b0f12'); G.add(m); return t => m.avance(suave(prog(t, t0, t1))); }
const pegar = (G, t, t0, x, y, z, g, desde = [2, -3]) => { const p = prog(t, t0 - .17, t0), e = 1 - (1 - p) ** 2, r = t > t0 ? Math.exp(-(t - t0) * 13) * Math.sin((t - t0) * 44) * .03 : 0; G.visible = p > 0; G.position.set(x + (1 - e) * desde[0], y + (1 - e) * desde[1], z + (1 - e) * 10); G.rotation.set((1 - e) * .55 + r, (1 - e) * -.4, g + (1 - e) * .4); };
const golpe = (t, L) => { let s = 0; for (const a of L) if (t > a) s += Math.exp(-(t - a) * 16) * .055; return s; };
export default async ({ N, op }) => {
  const rc = await (await fetch(TX + 'rc.json')).json(), D0 = rc[op], tx = await foto(TX + `rc_${op}.png`), amar = op == 'mail', dur = { firma: 1.52, time: 2.2, mail: 2.86, yahoo: 1.6 }[op];
  const E = estudio({ N, sinFondo: true, color: amar ? '#f7e600' : '#d9d2c0', desde: [-5, 11, 13], radio: 2.4, luz: amar ? 1.8 : 2.0, ambiente: .23, domo: .48, area: 16, mapa: 2048, obturador: .5, rapido: op == 'mail' ? [[1.2, 1.75]] : [[0, .3]] }), { s, c, D } = E;
  if (amar) { const p = new T.Mesh(new T.PlaneGeometry(90, 90), new T.MeshLambertMaterial({ color: '#f2dc00' })); p.receiveShadow = true; s.add(p); } else baldosas(E);
  let act;
  if (op == 'firma') {
    const li = await foto(TX + 'r_limpio.jpg'), w = 15.2, h = w * 1104 / 2184, P = new T.Group(), m = new T.Mesh(new T.PlaneGeometry(w, h), papel({ map: li })); m.position.z = .07; m.receiveShadow = true; P.add(m); const me = new T.MeshStandardMaterial({ color: '#777a80', roughness: .32, metalness: .85 }), b = .3; for (const [a, k, px, py] of [[w + 2 * b, b, 0, h / 2 + b / 2], [w + 2 * b, b, 0, -h / 2 - b / 2], [b, h, -w / 2 - b / 2, 0], [b, h, w / 2 + b / 2, 0]]) { const q = new T.Mesh(new T.BoxGeometry(a, k, .3), me); q.position.set(px, py, .1); q.castShadow = q.receiveShadow = true; P.add(q); } P.position.set(.2, Y(40) - h / 2, 0); s.add(P);
    const G = hoja(E, tx, D0.an, D0.al, 10.3), k1 = caja(G, D0.r[0], .34, .78, 26, 20, .15); cinta(G, -4.3, G.h / 2 - .08, .5); cinta(G, 4.3, G.h / 2 - .1, -.42);
    act = t => { pegar(G, t, .17, X(540), Y(560), .32, -.025); k1(t); const a = golpe(t, [.17]), k = lerp(1.0, 1.06, suave(prog(t, .2, dur))); c.position.set(.25 + Math.sin(t * 60) * a - .5 * (t / dur), .3 + Math.cos(t * 70) * a, D / k); c.lookAt(0, .25, 0); };
  } else if (op == 'time') {
    const G = hoja(E, tx, D0.an, D0.al, 10.5), r1 = raya(G, D0.r[0], 1.22, 1.36, 4), r2 = raya(G, D0.r[1], 1.38, 1.92, 9); cinta(G, -3.9, G.h / 2 - .05, -.12, 2.0); cinta(G, 3.7, G.h / 2 - .05, .1, 2.0);
    act = t => { pegar(G, t, .14, X(540), Y(425), .1, .018, [-2, -3]); r1(t); r2(t); const a = golpe(t, [.14]), k = lerp(1.0, 1.05, suave(prog(t, .1, dur))); c.position.set(-.9 + 1.3 * (t / dur) + Math.sin(t * 60) * a, .6 + Math.cos(t * 70) * a, D / k); c.lookAt(0, .35, 0); };
  } else if (op == 'mail') {
    const G = hoja(E, tx, D0.an, D0.al, 15.6, .1), k1 = caja(G, D0.r[0], .36, .72, 16, 12, .15), k2 = caja(G, D0.r[1], 1.72, 2.02, 16, 12, .15);
    const nt = tela(900, 200, g => { g.clearRect(0, 0, 900, 200); g.fillStyle = '#26262b'; g.font = '700 118px "Mano"'; g.textBaseline = 'middle'; g.textAlign = 'center'; g.fillText('según la marca', 450, 100); }), mk = () => { const m = new T.Mesh(new T.PlaneGeometry(4.5, 1), papel({ map: nt, transparent: true })); m.position.z = .03; m.renderOrder = 3; G.add(m); return m; }, n1 = mk(); n1.rotation.z = .035;
    G.position.set(15.6 / 2 + X(26), Y(372), .1); G.rotation.z = -.012; const dx = G.position.x, [nx, ny] = G.p(1500, 330); n1.position.set(nx, ny + .15, .06);
    act = t => { k1(t); k2(t); n1.visible = t > 1.24; const p = suave(prog(t, 1.26, 1.74)), x = lerp(lerp(0, .22, prog(t, 0, 1.3)), lerp(4.62, 4.86, prog(t, 1.6, dur)), p), k = lerp(1.0, 1.04, suave(t / dur)); c.position.set(x - .5 * (1 - p), .25, D / k * (1 - .03 * Math.sin(p * Math.PI))); c.lookAt(x, .2, 0); E.centro.set(x, 0, 0); };
  } else {
    const G = hoja(E, tx, D0.an, D0.al, 10.6), u = [Math.min(D0.r[1][0], D0.r[2][0]), D0.r[1][1], D0.r[1][2], D0.r[2][3]], k1 = caja(G, u, .26, .84, 14, 10, .14); cinta(G, -4.2, G.h / 2 - .1, .4); cinta(G, 4.2, G.h / 2 - .1, -.36);
    act = t => { pegar(G, t, .14, X(540), Y(450), .1, -.02); k1(t); const a = golpe(t, [.14]), k = lerp(1.0, 1.06, suave(prog(t, .1, dur))); c.position.set(.8 - 1.1 * (t / dur) + Math.sin(t * 60) * a, .5 + Math.cos(t * 70) * a, D / k); c.lookAt(0, .3, 0); };
  }
  return { dur, cuadro: k => E.cuadro(k, act, amar ? (g => { const r = g.createLinearGradient(0, 700, 0, 1920); r.addColorStop(0, 'rgba(120,70,0,0)'); r.addColorStop(1, 'rgba(120,70,0,.42)'); g.fillStyle = r; g.fillRect(0, 700, 1080, 1220); }) : sombraBorde) };
};
