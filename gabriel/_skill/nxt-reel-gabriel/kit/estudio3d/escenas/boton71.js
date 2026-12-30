// El boton "Inscribirme" se apaga y le cae un candado (video 71, toma 12: 13,22-14,40)
import { T, estudio, tela, papel, foto, RoundedBoxGeometry, X, Y, lim, ease, suave, lerp, prog, entra, azar } from '/estudio.js';
import { placa, metal, temblor } from '/escenas/util71.js';
export function candado(env) {                                    // origen en el centro del cuerpo; .cerrar(p): 0 abierto .. 1 cerrado
  const G = new T.Group(), oro = metal('#b26d12', .42, .62, env, .75), ace = metal('#cfd3da', .22, .95, env, 1.5), c = placa(3.0, 2.5, .42, .95, oro, .12); c.position.z = .55; G.add(c);
  for (const y of [-.86, .86]) { const b = placa(2.72, .10, .05, .1, metal('#7d4a08', .45, .6, env, .7), .02); b.position.set(0, y, .58); G.add(b); }
  const ne = new T.MeshStandardMaterial({ color: '#17130a', roughness: .6 }), o = new T.Mesh(new T.CylinderGeometry(.29, .29, .06, 40), ne); o.rotation.x = Math.PI / 2; o.position.set(0, .14, .56); G.add(o); const r = new T.Mesh(new T.BoxGeometry(.24, .72, .06), ne); r.position.set(0, -.26, .56); G.add(r);
  const A = new T.Group(), arc = new T.Mesh(new T.TorusGeometry(.92, .22, 22, 56, Math.PI), ace), p1 = new T.Mesh(new T.CylinderGeometry(.22, .22, 1.5, 28), ace), p2 = p1.clone(); arc.position.y = .75; p1.position.set(-.92, 0, 0); p2.position.set(.92, .22, 0); p2.scale.y = .72; A.add(arc, p1, p2); A.traverse(m => { if (m.isMesh) m.castShadow = m.receiveShadow = true; }); A.position.y = 1.25; G.add(A); G.cerrar = p => { A.position.y = lerp(1.98, 1.30, p); }; G.cerrar(0); return G;
}
export default async ({ N }) => {
  const E = estudio({ N, desde: [-6, 11, 15], radio: 3, rapido: [[.36, .56], [.62, 1.02]] }), { s, c, D } = E, dur = 1.34, G = new T.Group(); s.add(G);
  const pg = await foto('/x/v71/web/pag.png'), w = 8.3, h = w * 2532 / 1170, yb = 457 / 844 * h;          // la pagina que se veia en el celular; el boton queda a la altura y = 430
  const cu = placa(w + .5, h + .5, 1.15, .62, metal('#22242a', .35, .6, s.environment, 1), .12); G.add(cu); const pa = new T.Mesh(new T.ShapeGeometry(cu.geometry.parameters.shapes, 24), new T.MeshBasicMaterial({ color: '#0b0b0d' })); pa.scale.set(w / (w + .5) * 1.018, h / (h + .5) * 1.008, 1); pa.position.z = .012; G.add(pa);
  { const sh = placa(w, h, .92, .01, new T.MeshBasicMaterial({ map: pg, toneMapped: false }), .001), g = sh.geometry, p = g.attributes.position, u = g.attributes.uv; for (let i = 0; i < p.count; i++) u.setXY(i, (p.getX(i) + w / 2) / w, (p.getY(i) + h / 2) / h); sh.castShadow = false; sh.receiveShadow = false; sh.position.z = .04; G.add(sh); G.add(Object.assign(new T.Mesh(new T.PlaneGeometry(w, h), new T.ShadowMaterial({ opacity: .42 })), { receiveShadow: true })); G.children.at(-1).position.z = .06; }
  G.children.forEach(m => m.position.y += yb - h / 2);
  // el boton, salido de la pantalla
  const B = new T.Group(), bw = 9.2, bh = 2.15, mb = new T.MeshStandardMaterial({ color: '#ffffff', roughness: .42 }), bo = placa(bw, bh, bh / 2, .62, mb, .13), tb = tela(1840, 430, (g, w, h) => { g.clearRect(0, 0, w, h); g.fillStyle = '#fff'; g.font = '700 196px "Inter Display"'; g.textBaseline = 'middle'; g.textAlign = 'left'; g.fillText('Inscribirme', 112, h / 2 + 8); });
  const mt = new T.MeshBasicMaterial({ map: tb, transparent: true, color: '#0d0e11', toneMapped: false }), te = new T.Mesh(new T.PlaneGeometry(bw, bh), mt); te.position.z = .012; B.add(bo, te); G.add(B);
  const C = candado(s.environment); C.scale.setScalar(1.05); s.add(C); const c1 = new T.Color('#ffffff'), c2 = new T.Color('#8f929b'), t1 = new T.Color('#0d0e11'), t2 = new T.Color('#c3c5cb'), G0 = .40, IM = .80;
  const act = t => {
    const z = suave(t / dur), a = entra(prog(t, -.2, .22)), k = suave(prog(t, G0, G0 + .13)), gol = t > IM ? Math.exp(-(t - IM) * 9) * Math.cos((t - IM) * 34) : 0;
    G.position.set(0, Y(420) + temblor(t, IM, .07), 0); G.rotation.set(-.10 + .02 * z, lerp(.30, .17, a) - .10 * z, .035); mb.color.copy(c1).lerp(c2, k); mt.color.copy(t1).lerp(t2, k);
    const hun = prog(t, G0 - .06, G0) * (1 - k * .55); B.position.set(0, 0, 1.15 - .62 * hun - .16 * Math.max(0, gol)); B.rotation.set(0, 0, 0); B.rotation.z = -.05 * gol; B.rotation.y = .06 * gol;
    const q = prog(t, IM - .22, IM), y = t < IM ? lerp(9.5, 0, q * q) : Math.abs(Math.sin(prog(t, IM, IM + .16) * Math.PI)) * .34 * (t < IM + .16); C.cerrar(ease(prog(t, IM + .15, IM + .22)));
    G.updateMatrixWorld(); const pos = B.localToWorld(new T.Vector3(2.78, -.05, .62)); C.position.copy(pos).add(new T.Vector3(0, y, .25)); C.rotation.set(-.06, lerp(.9, -.16, ease(q)) , lerp(-.7, .07, q) + .10 * gol);
    c.position.set(lerp(-.5, .5, z), .2, D / lerp(1.0, 1.05, z)); c.lookAt(0, 0, 0);
  };
  return { dur, cuadro: k => E.cuadro(k, act) };
};
