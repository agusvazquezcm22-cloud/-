// La etiqueta de precio colgada de una mancuerna de acero, a todo el alto libre (video 71, toma 33: 38,98-41,16)
// El reverso de carton lleva el subtitulo "La mensualidad" (38,97-39,80); se da vuelta y muestra el precio en ese mismo lugar.
import { T, estudio, tela, papel, X, Y, lim, ease, suave, lerp, prog, entra, azar } from '/estudio.js';
import { recuadro, metal, torno } from '/escenas/util71.js';
export default async ({ N }) => {
  const E = estudio({ N, desde: [-6, 12, 14], radio: 3, area: 14, rapido: [[0, .4], [.80, 1.18]] }), { s, c, D } = E, dur = 2.32, G = new T.Group(); s.add(G);
  const cr = metal('#e3e6ec', .13, 1, s.environment, 1.75), os = metal('#8e939d', .34, .9, s.environment, 1.2), M = new T.Group(); G.add(M);
  // mancuerna redonda de acero: eje en x
  const cab = x => { const o = torno([[0, -1.0], [1.15, -1.0], [1.55, -.92], [1.86, -.66], [1.98, -.36], [1.98, .36], [1.86, .66], [1.55, .92], [1.15, 1.0], [0, 1.0]], cr, 96), a = torno([[1.985, -.10], [2.0, -.08], [2.0, .08], [1.985, .10]], os, 96), k = new T.Group(); k.add(o, a); for (const y of [-1.01, 1.01]) { const d = torno([[0, 0], [.74, 0], [.80, .03 * Math.sign(y)], [0, .05 * Math.sign(y)]], os, 60); d.position.y = y; k.add(d); } k.rotation.z = Math.PI / 2; k.position.x = x; M.add(k); };
  cab(-3.15); cab(3.15); const mo = tela(512, 256, g => { g.fillStyle = '#c9ccd3'; g.fillRect(0, 0, 512, 256); g.strokeStyle = '#6f747f'; g.lineWidth = 3; for (let i = -256; i < 512; i += 16) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i + 256, 256); g.moveTo(i + 256, 0); g.lineTo(i, 256); g.stroke(); } }, { rep: [3, 2] });
  const man = new T.Mesh(new T.CylinderGeometry(.50, .50, 4.3, 60), new T.MeshStandardMaterial({ map: mo, metalness: .85, roughness: .32, envMap: s.environment, envMapIntensity: 1.3 })); man.rotation.z = Math.PI / 2; man.castShadow = man.receiveShadow = true; M.add(man);
  // etiqueta de carton con ojal arriba: cuelga del ojal (0, 0)
  const P = new T.Group(); G.add(P); const w = 9.5, h = 6.15, sup = .58, e = 160, cy = sup - h / 2, ch = 1.35, fo = new T.Shape();
  [[-w / 2 + .25, sup - h], [w / 2 - .25, sup - h], [w / 2, sup - h + .25], [w / 2, sup - ch], [w / 2 - ch * 1.25, sup], [-w / 2 + ch * 1.25, sup], [-w / 2, sup - ch], [-w / 2, sup - h + .25]].forEach(([x, y], i) => i ? fo.lineTo(x, y) : fo.moveTo(x, y)); fo.closePath(); const oj = new T.Path(); oj.absarc(0, 0, .21, 0, 7, true); fo.holes.push(oj);
  const cara = (base, fn) => { const tx = tela(w * e, h * e, (g, W, H) => { g.fillStyle = base; g.fillRect(0, 0, W, H); const R = azar(5); for (let i = 0; i < 1500; i++) { g.fillStyle = R() > .5 ? 'rgba(70,45,15,.055)' : 'rgba(255,250,235,.05)'; g.fillRect(R() * W, R() * H, 4 + R() * 26, 1.4); } fn(g, W, H); }), ge = new T.ShapeGeometry(fo, 24), p = ge.attributes.position, u = ge.attributes.uv; for (let i = 0; i < p.count; i++) u.setXY(i, p.getX(i) / w + .5, (p.getY(i) - cy) / h + .5); const m = new T.Mesh(ge, new T.MeshLambertMaterial({ map: tx })); m.receiveShadow = true; return m; };
  const cu = new T.Mesh(new T.ExtrudeGeometry(fo, { depth: .07, bevelEnabled: false, curveSegments: 24 }), papel({ color: '#d9cdb2' })); cu.position.z = -.035; cu.castShadow = cu.receiveShadow = true; P.add(cu);
  const f = cara('#fffdf7', (g, W, H) => { g.fillStyle = '#111114'; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.font = '800 432px "Inter Display"'; g.fillText('≈ 200', W / 2 - 20, 610); g.font = '700 142px "Inter Display"'; g.fillStyle = '#4a4c54'; g.fillText('USD al mes, o más', W / 2, 842); }); f.position.z = .038; P.add(f);
  const d = cara('#a9814e', () => {}); d.rotation.y = Math.PI; d.position.z = -.038; P.add(d);
  for (const z of [.045, -.045]) { const an = new T.Mesh(new T.TorusGeometry(.27, .06, 14, 40), metal('#cfa13a', .3, .9, s.environment, 1.2)); an.position.z = z; P.add(an); }
  const box = recuadro(-4.12, sup - 1.42, 4.02, sup - 4.12, .06, .16, 5); P.add(box);
  const hilo = new T.MeshLambertMaterial({ color: '#8a2a2e' }); let hi = [];
  const act = t => {
    const z = suave(t / dur), a = entra(prog(t, -.16, .34)), q = t - .1, os2 = Math.exp(-Math.max(0, q) * 1.6) * Math.sin(q * 6.4) * .10;
    M.position.set(0, lerp(7, Y(282), a), lerp(2, -.3, a)); M.rotation.set(.10, lerp(.50, .16, a) - .20 * z, lerp(.2, .05, a)); const gi = suave(prog(t, .82, 1.13)), k = (1 - gi) * Math.PI;
    P.position.set(.05, lerp(5.4, Y(506), a) + .05 * Math.sin(q * 5), 1.25); P.rotation.set(-.03 + .03 * Math.sin(t * 3), k + .09 - .16 * z + (1 - gi) * .22 * Math.sin(t * 2.6), -.022 + os2);
    box.avance(ease(prog(t, 1.42, 1.74))); G.updateMatrixWorld(); hi.forEach(o => { G.remove(o); o.geometry.dispose(); }); hi = []; const o = P.localToWorld(new T.Vector3(0, .02, 0));
    for (const [x, u] of [[-.10, 1], [.12, -1]]) { const m2 = M.localToWorld(new T.Vector3(x, .53, u * .06)), m1 = M.localToWorld(new T.Vector3(x, .10, u * .56)), m0 = M.localToWorld(new T.Vector3(x * .9, -.46, u * .34 + .12)), cu2 = new T.CatmullRomCurve3([m2, m1, m0, m0.clone().lerp(o, .55).add(new T.Vector3(x * .5, 0, .1)), o]); const b = new T.Mesh(new T.TubeGeometry(cu2, 40, .048, 8), hilo); b.castShadow = true; G.add(b); hi.push(b); }
    c.position.set(lerp(-.6, .5, z), lerp(.4, .1, z), D / lerp(1.0, 1.035, z)); c.lookAt(0, 0, 0);
  };
  return { dur, cuadro: k => E.cuadro(k, act) };
};
