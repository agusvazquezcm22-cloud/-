// Lista de propositos escrita a mano: la lapicera escribe "Ir al gimnasio" y un marcador rojo lo recuadra. (video 71, toma 8: 5,72-7,40)
import { T, estudio, tela, papel, X, Y, lim, ease, suave, lerp, prog, entra, azar } from '/estudio.js';
import { recuadro, torno, metal } from '/escenas/util71.js';
const TIN = '#20307f';
export default async ({ N }) => {
  const E = estudio({ N, desde: [-7, 10, 15], radio: 3, rapido: [[0, .3], [.4, 1.7]] }), { s, c, D } = E, dur = 1.82, G = new T.Group(); s.add(G);
  const w = 1000, h = 2000, K = 1.6, cas = (g, x, y) => { const R = azar(x * 7 + y | 0); g.strokeStyle = TIN; g.lineWidth = 6; g.lineJoin = 'round'; g.beginPath(); g.moveTo(x + R() * 4, y + R() * 4); g.lineTo(x + 58, y + 2 + R() * 4); g.lineTo(x + 56, y + 58); g.lineTo(x + 1, y + 56 + R() * 4); g.closePath(); g.stroke(); };
  const tx = tela(w * K, h * K, g => {
    g.scale(K, K); g.fillStyle = '#fffdf6'; g.fillRect(0, 0, w, h); const im = g.createRadialGradient(w / 2, 500, 200, w / 2, 700, 1300); im.addColorStop(0, 'rgba(255,255,255,0)'); im.addColorStop(1, 'rgba(180,170,145,.20)'); g.fillStyle = im; g.fillRect(0, 0, w, h);
    g.fillStyle = '#c5d6ec'; for (let y = 252; y < h; y += 105) g.fillRect(0, y, w, 3); g.fillStyle = '#efb1b1'; g.fillRect(96, 0, 3, h);
    g.fillStyle = TIN; g.textBaseline = 'alphabetic'; g.font = '700 128px Mano'; g.fillText('Propósitos del año', 120, 170); g.lineWidth = 6; g.strokeStyle = TIN; g.lineCap = 'round'; g.beginPath(); g.moveTo(124, 200); g.bezierCurveTo(300, 189, 560, 208, 800, 191); g.stroke();
    g.font = '700 116px Mano'; [['Leer más', 342], ['Ahorrar', 447], ['Dormir ocho horas', 552]].forEach(([s, y]) => { cas(g, 128, y - 62); g.fillText(s, 214, y); }); cas(g, 128, 657 - 62);
  });
  const e = .01, P = (x, y) => [(x - w / 2) * e, -y * e], hoja = new T.Mesh(new T.PlaneGeometry(w * e, h * e, 20, 40), papel({ map: tx })); hoja.position.y = -h * e / 2; hoja.castShadow = hoja.receiveShadow = true;
  { const p = hoja.geometry.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i) / 5, y = p.getY(i) / 10; p.setZ(i, .10 * x * x + .05 * Math.sin(y * 5)); } hoja.geometry.computeVertexNormals(); } G.add(hoja);
  for (let i = 1; i < 6; i++) { const q = new T.Mesh(new T.PlaneGeometry(w * e, h * e), papel({ color: i % 2 ? '#ece8dc' : '#fffdf6' })); q.position.set(.03 * i, -h * e / 2 - .03 * i, -.06 * i); q.receiveShadow = q.castShadow = true; G.add(q); }
  const ani = metal('#b9bdc6', .32, .8, s.environment, 1.1); for (let i = 0; i < 15; i++) { const o = new T.Mesh(new T.TorusGeometry(.26, .055, 12, 30, Math.PI * 1.75), ani); o.position.set(-4.55 + i * .65, .06, -.02); o.rotation.y = Math.PI / 2 - .25; o.castShadow = true; G.add(o); }
  // la linea que se escribe: una textura que se destapa de izquierda a derecha
  const lw = 760, lh = 190, txt = tela(lw * 2, lh * 2, g => { g.scale(2, 2); g.fillStyle = TIN; g.textBaseline = 'alphabetic'; g.font = '700 128px Mano'; g.fillText('Ir al gimnasio', 6, 130); E.lw = 24 + g.measureText('Ir al gimnasio').width; }), li = new T.Mesh(new T.PlaneGeometry(1, lh * e), new T.MeshBasicMaterial({ map: txt, transparent: true, depthWrite: false, toneMapped: false })); li.geometry.translate(.5, 0, 0); const L0 = P(208, 657 - 130 + lh / 2); li.position.set(L0[0], L0[1], .13); G.add(li);
  const r0 = P(196, 567), r1 = P(214 + E.lw + 26, 694), box = recuadro(r0[0], r0[1], r1[0], r1[1], .15, .15, 4); G.add(box);
  // lapicera negra con anillos dorados: la punta en el origen, el cuerpo hacia +y
  const L = new T.Group(), ne = new T.MeshStandardMaterial({ color: '#15161b', roughness: .28, metalness: .15, envMap: s.environment, envMapIntensity: .9 }), oro = metal('#d9a93c', .28, .9, s.environment, 1.3);
  L.add(torno([[0, 0], [.03, .02], [.07, .3], [.16, .62], [.17, .66]], metal('#c9ccd4', .25, .9, s.environment, 1.3)), torno([[.17, .62], [.30, .9], [.36, 1.7], [.38, 3.4], [.40, 3.42], [.40, 3.6], [.38, 3.62], [.38, 6.6], [.30, 6.9], [0, 6.95]], ne), torno([[.405, 3.44], [.42, 3.46], [.42, 3.58], [.405, 3.6]], oro), torno([[.385, 6.35], [.40, 6.37], [.40, 6.46], [.385, 6.48]], oro)); const clip = new T.Mesh(new T.BoxGeometry(.12, 2.3, .07), oro); clip.position.set(0, 5.3, .44); clip.castShadow = true; L.add(clip); L.scale.setScalar(1.12); s.add(L);
  const act = t => {
    const a = entra(prog(t, -.18, .26)), z = suave(t / dur); G.position.set(0, lerp(7.2, 9.32, a), lerp(1.4, 0, a)); G.rotation.set(lerp(-.4, -.06, a), lerp(.26, .10, a) - .07 * z, lerp(.10, -.022, a) + .012 * z);
    const p = prog(t, .54, 1.16), q = lim(p) * E.lw / lw; li.visible = q > .002; li.scale.x = Math.max(.001, q * lw * e); txt.repeat.set(q || .001, 1);
    const b = prog(t, 1.20, 1.44); box.avance(ease(b)); G.updateMatrixWorld();
    const yo = Math.sin(p * 2 * Math.PI * 8.5) * .30 + Math.sin(p * 2 * Math.PI * 3.3) * .10, tip = new T.Vector3(L0[0] + q * lw * e, P(0, 657 - 30)[1] + yo * (p > 0 && p < 1 ? 1 : 0), .16); G.localToWorld(tip); const k = suave(prog(t, .30, .54)), v = suave(prog(t, 1.15, 1.42));
    L.position.copy(tip).add(new T.Vector3(lerp(11, 0, k) + v * 6.5, lerp(5.5, 0, k) + v * 3.2, lerp(3.5, 0, k) + v * 3)); L.rotation.set(.50, 0, -.72 + Math.sin(p * 40) * .02);
    c.position.set(lerp(.8, -.3, z), lerp(.4, .1, z), D / lerp(1.0, 1.06, z)); c.lookAt(0, 0, 0);
  };
  return { dur, cuadro: k => E.cuadro(k, act) };
};
