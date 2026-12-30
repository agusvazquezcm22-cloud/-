// Calendario de taco (video 71). op: uno = se arranca el 31 de diciembre y queda el 1 de enero · once = vuelan las hojas del 1 al 11
import { T, estudio, tela, papel, RoundedBoxGeometry, X, Y, lim, ease, suave, lerp, prog, entra, azar } from '/estudio.js';
const PW = 1000, PH = 1130;                                       // px de la hoja
function hoja(dia, mes, rojo = '#d3202a') {
  return tela(PW, PH, (g, w, h) => {
    g.fillStyle = '#fffefa'; g.fillRect(0, 0, w, h);
    const im = g.createLinearGradient(0, 0, 0, h); im.addColorStop(0, 'rgba(0,0,0,.05)'); im.addColorStop(.12, 'rgba(0,0,0,0)'); im.addColorStop(1, 'rgba(120,110,90,.07)'); g.fillStyle = im; g.fillRect(0, 0, w, h);
    g.fillStyle = rojo; g.fillRect(0, 0, w, 250);
    g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '800 ' + (mes.length > 6 ? 138 : 168) + 'px "Inter Display"'; g.fillText(mes, w / 2, 134);
    g.fillStyle = '#17181c'; g.font = '800 ' + (String(dia).length > 1 ? 720 : 780) + 'px "Inter Display"'; g.fillText(String(dia), w / 2 - (String(dia).length > 1 ? 14 : 0), 700);
  });
}
// hoja que se arranca: malla con dobleces (se curva desde abajo y se va)
function lamina(tx, w, h) {
  const g = new T.PlaneGeometry(w, h, 24, 30); g.translate(0, -h / 2, 0); const base = g.attributes.position.array.slice();
  const m = new T.Mesh(g, new T.MeshLambertMaterial({ map: tx, side: T.DoubleSide })); m.castShadow = m.receiveShadow = true;
  m.curvar = (k, giro = 0) => {                                     // k: 0 plana .. 1 muy enrollada hacia la camara
    const p = g.attributes.position; for (let i = 0; i < p.count; i++) {
      const x = base[i * 3], y = base[i * 3 + 1], d = -y + x * giro * .35, r = lerp(60, 3.0, k), a = Math.max(0, d) / r; p.setXYZ(i, x, -(Math.sin(a) * r) + (d + y) * 1, (1 - Math.cos(a)) * r); }
    p.needsUpdate = true; g.computeVertexNormals(); };
  m.curvar(0); return m;
}
export default async ({ N, op }) => {
  const once = op == 'once', w = 7.0, h = w * PH / PW, dur = once ? 1.12 : .94;
  const E = estudio({ N, desde: [-7, 10, 15], radio: 3, rapido: once ? [[0, 1.0]] : [[.02, .5]] }), { s, c, D } = E, G = new T.Group(); s.add(G);
  // el bloque: taco de papel con base de madera y cabezal metalico
  const lado = tela(64, 512, g => { g.fillStyle = '#efece3'; g.fillRect(0, 0, 64, 512); const R = azar(4); for (let i = 0; i < 64; i++) { g.fillStyle = `rgba(90,84,70,${.05 + R() * .16})`; g.fillRect(i, 0, .7, 512); } });
  const abajo = tela(512, 64, g => { g.fillStyle = '#e9e5da'; g.fillRect(0, 0, 512, 64); const R = azar(5); for (let i = 0; i < 64; i++) { g.fillStyle = `rgba(90,84,70,${.05 + R() * .16})`; g.fillRect(0, i, 512, .7); } });
  const pro = 1.1, taco = new T.Mesh(new T.BoxGeometry(w, h, pro), [papel({ map: lado }), papel({ map: lado }), papel({ map: abajo }), papel({ map: abajo }), papel({ color: '#fffefa' }), papel({ color: '#ddd' })]); taco.position.set(0, -h / 2, -pro / 2 - .02); taco.castShadow = taco.receiveShadow = true; G.add(taco);
  const base = new T.Mesh(new RoundedBoxGeometry(w + .9, h + 1.35, .5, 4, .16), new T.MeshStandardMaterial({ color: '#23252b', roughness: .55 })); base.position.set(0, -h / 2 + .22, -pro - .28); base.castShadow = base.receiveShadow = true; G.add(base);
  const met = new T.MeshStandardMaterial({ color: '#c9ccd2', metalness: .55, roughness: .38 }), cab = new T.Mesh(new RoundedBoxGeometry(w + .5, .62, 1.5, 4, .14), met); cab.position.set(0, .16, -.5); cab.castShadow = cab.receiveShadow = true; G.add(cab);
  for (const x of [-w * .3, w * .3]) { const t = new T.Mesh(new T.CylinderGeometry(.16, .16, .1, 28), new T.MeshStandardMaterial({ color: '#8b8f98', metalness: .6, roughness: .35 })); t.rotation.x = Math.PI / 2; t.position.set(x, .16, .28); G.add(t); }
  const dias = once ? Array.from({ length: 11 }, (_, i) => hoja(i + 1, 'ENERO')) : [hoja(31, 'DICIEMBRE'), hoja(1, 'ENERO')];
  const L = dias.map((tx, i) => { const m = lamina(tx, w, h); m.position.set(0, 0, .012 * (dias.length - i)); G.add(m); return m; });
  // tiempos en que se arranca cada hoja (la ultima queda)
  const R = azar(9), T0 = once ? Array.from({ length: 10 }, (_, i) => i * .034) : [.10], V = T0.map((_, i) => ({ x: (once ? lerp(-1, 1, R()) : -.75), g: lerp(-1, 1, R()), s: R() }));
  const act = t => {
    L.forEach((m, i) => {
      if (i >= T0.length) { m.visible = true; m.curvar(0); return; }
      const q = (t - T0[i]) / (once ? .27 : .40); if (q >= 1.35) { m.visible = false; return; } m.visible = true; const a = lim(q), v = V[i];
      if (q <= 0) { m.curvar(0); m.position.set(0, 0, .012 * (dias.length - i)); m.rotation.set(0, 0, 0); return; }
      m.curvar(suave(a * 1.7) * .92, v.g); const e = Math.pow(q, 1.75);
      m.position.set(v.x * e * 8.5, e * (once ? 7.5 : 6.2) + a * .3, .1 + e * 9.5); m.rotation.set(-e * .9, v.x * e * .9, -v.x * e * (.9 + v.s * .5));
    });
    const p = suave(t / dur), golpe = once ? 0 : Math.max(0, 1 - Math.abs(t - .16) / .1) * .05;
    G.position.set(0, Y(250), 0); G.rotation.set(-.05 + golpe, lerp(.26, .10, p), lerp(-.035, -.012, p));
    c.position.set(lerp(.55, .1, p), lerp(.5, .2, p), D / lerp(1.0, 1.05, p)); c.lookAt(0, 0, 0);
  };
  return { dur, cuadro: k => E.cuadro(k, act) };
};
