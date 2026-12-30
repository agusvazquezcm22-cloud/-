// Chat en un celular 3D. op: a = el mensaje de ella (la burbuja se escribe con la voz) · b = la respuesta de la marca (puntos -> mensaje -> recuadro rojo)
import { T, estudio, tela, papel, trazo, RoundedBoxGeometry, X, Y, lim, ease, suave, lerp, prog, entra } from '/estudio.js';
export function telefono(E, tex, an = 8.9, al = 18.2) {
  const G = new T.Group(), forma = (w, h, r) => { const s = new T.Shape(); s.moveTo(-w / 2 + r, -h / 2); s.lineTo(w / 2 - r, -h / 2); s.absarc(w / 2 - r, -h / 2 + r, r, -Math.PI / 2, 0); s.lineTo(w / 2, h / 2 - r); s.absarc(w / 2 - r, h / 2 - r, r, 0, Math.PI / 2); s.lineTo(-w / 2 + r, h / 2); s.absarc(-w / 2 + r, h / 2 - r, r, Math.PI / 2, Math.PI); s.lineTo(-w / 2, -h / 2 + r); s.absarc(-w / 2 + r, -h / 2 + r, r, Math.PI, 1.5 * Math.PI); const g = new T.ShapeGeometry(s, 24), p = g.attributes.position, u = g.attributes.uv; for (let i = 0; i < p.count; i++) u.setXY(i, p.getX(i) / w + .5, p.getY(i) / h + .5); return g; };
  const rr = (w, h, r) => { const s = new T.Shape(); s.moveTo(-w / 2 + r, -h / 2); s.lineTo(w / 2 - r, -h / 2); s.absarc(w / 2 - r, -h / 2 + r, r, -Math.PI / 2, 0); s.lineTo(w / 2, h / 2 - r); s.absarc(w / 2 - r, h / 2 - r, r, 0, Math.PI / 2); s.lineTo(-w / 2 + r, h / 2); s.absarc(-w / 2 + r, h / 2 - r, r, Math.PI / 2, Math.PI); s.lineTo(-w / 2, -h / 2 + r); s.absarc(-w / 2 + r, -h / 2 + r, r, Math.PI, 1.5 * Math.PI); return s; };
  const cu = new T.Mesh(new T.ExtrudeGeometry(rr(an - .16, al - .16, 1.04), { depth: .44, bevelEnabled: true, bevelThickness: .09, bevelSize: .08, bevelSegments: 5, curveSegments: 28 }), new T.MeshStandardMaterial({ color: '#4a4b50', roughness: .3, metalness: .85 })); cu.position.z = -.22; cu.castShadow = cu.receiveShadow = true; G.add(cu);
  const bi = new T.Mesh(forma(an - .1, al - .1, 1.06), new T.MeshBasicMaterial({ color: '#0a0a0c' })); bi.position.z = .315; G.add(bi);
  const p = new T.Mesh(forma(an - .5, al - .5, .84), new T.MeshBasicMaterial({ map: tex, toneMapped: false })); p.position.z = .325; G.add(p); G.pantalla = p; G.w = an - .5; G.h = al - .5;
  const isla = new T.Mesh(forma(2.3, .62, .31), new T.MeshBasicMaterial({ color: '#0a0a0c' })); isla.position.set(0, al / 2 - .78, .33); G.add(isla); E.s.add(G); return G;
}
const W = 1260, H = Math.round(1260 * 17.7 / 8.4), F = (t, p = 500) => `${p} ${t}px "Inter Display", Inter`;
const parte = (g, s, an) => { const L = []; let l = ''; for (const p of s.split(' ')) { const q = l ? l + ' ' + p : p; if (g.measureText(q).width > an && l) { L.push(l); l = p; } else l = q; } if (l) L.push(l); return L; };
function cabeza(g) {
  g.fillStyle = '#ffffff'; g.fillRect(0, 0, W, H); g.fillStyle = '#f7f7f8'; g.fillRect(0, 0, W, 330); g.fillStyle = '#dcdce0'; g.fillRect(0, 328, W, 3);
  g.strokeStyle = '#1f7cf2'; g.lineWidth = 11; g.lineCap = 'round'; g.lineJoin = 'round'; g.beginPath(); g.moveTo(92, 196); g.lineTo(58, 230); g.lineTo(92, 264); g.stroke();
  g.fillStyle = '#e9c81d'; g.beginPath(); g.arc(212, 230, 68, 0, 7); g.fill(); g.save(); g.beginPath(); g.arc(212, 230, 68, 0, 7); g.clip(); g.filter = 'blur(9px)'; g.fillStyle = '#3a3412'; g.fillRect(168, 205, 88, 20); g.fillRect(176, 236, 72, 20); g.restore();   // avatar de la marca, tapado
  g.save(); g.filter = 'blur(11px)'; g.fillStyle = '#26262a'; g.fillRect(318, 196, 330, 34); g.fillStyle = '#9c9ca2'; g.fillRect(318, 250, 210, 22); g.restore();
}
function burbuja(g, x, y, w, h, col, lado) { g.fillStyle = col; g.beginPath(); g.roundRect(x, y, w, h, 62); g.fill(); g.beginPath(); if (lado == 'd') { g.moveTo(x + w - 70, y + h - 60); g.quadraticCurveTo(x + w - 10, y + h - 10, x + w + 34, y + h); g.quadraticCurveTo(x + w - 40, y + h + 8, x + w - 90, y + h - 6); } else { g.moveTo(x + 70, y + h - 60); g.quadraticCurveTo(x + 10, y + h - 10, x - 34, y + h); g.quadraticCurveTo(x + 40, y + h + 8, x + 90, y + h - 6); } g.fill(); }
const TAM = 122, INT = 146;
export default async ({ N, op }) => {
  const E = estudio({ N, desde: [-7, 10, 15], radio: 2.6, rapido: [[0, .2]] }), { s, c, D } = E, B = op == 'b', dur = B ? 2.28 : 2.14, tex = tela(W, H, () => {}), g = tex.g, tel = telefono(E, tex);
  // palabras de ella con su tiempo (tl desde 21,14); la burbuja crece de a renglones
  const EL = [['Toda', .24], ['mi', .36], ['vida', .46], ['me', .74], ['he', .84], ['sentido', .98], ['insuficiente', 1.26]], RE = 'Tus inseguridades no son problema nuestro'; let ult = '';
  const dib = t => {
    const n = B ? 7 : EL.filter(q => t >= q[1] - .02).length, pts = B && t < .42 ? Math.floor(t * 9) % 3 + 1 : 0, re = B && t >= .42, cl = [n, pts, re, B ? 0 : Math.floor(t * 4)].join(); if (cl == ult) return; ult = cl; cabeza(g); g.textBaseline = 'alphabetic'; g.font = F(TAM, 500);
    g.fillStyle = '#a5a5ab'; g.textAlign = 'center'; g.font = F(46, 500); g.textAlign = 'left'; g.font = F(TAM, 500); let y = B ? 392 : 560;
    const s1 = EL.slice(0, n).map(q => q[0]).join(' ');
    if (n) { const L = parte(g, s1, 830), w = Math.max(...L.map(l => g.measureText(l).width)) + 130, h = L.length * INT + 74; burbuja(g, W - 70 - w, y, w, h, '#1f7cf2', 'd'); g.fillStyle = '#fff'; L.forEach((l, i) => g.fillText(l, W - 70 - w + 64, y + 134 + i * INT)); y += h + 66; }
    if (B) { if (pts) { burbuja(g, 70, y, 330, 178, '#e9e9ec', 'i'); for (let i = 0; i < 3; i++) { g.fillStyle = i < pts ? '#6d6d74' : '#b9b9c0'; g.beginPath(); g.arc(162 + i * 74, y + 90, 25, 0, 7); g.fill(); } } if (re) { const L = parte(g, RE, 1000), w = Math.max(...L.map(l => g.measureText(l).width)) + 122, h = L.length * INT + 74; burbuja(g, 62, y, w, h, '#e9e9ec', 'i'); g.fillStyle = '#111114'; L.forEach((l, i) => g.fillText(l, 122, y + 134 + i * INT)); E.caja = [62 - 38, y - 24, w + 66, h + 54]; } }
    tex.needsUpdate = true;
  };
  let marco; if (B) { ult = ''; dib(9); const [x, y, w, h] = E.caja, k = tel.w / W, gr = .13, x0 = (x - W / 2) * k, x1 = (x + w - W / 2) * k, y1 = (H / 2 - y) * k, y0 = (H / 2 - y - h) * k, M = new T.MeshBasicMaterial({ color: '#e3262e', toneMapped: false });
    marco = [[x0, y0 - gr / 2, 0, 1, y1 - y0 + gr], [x0 - gr / 2, y1, 1, 0, x1 - x0 + gr], [x1, y1 + gr / 2, 0, -1, y1 - y0 + gr], [x1 + gr / 2, y0, -1, 0, x1 - x0 + gr]].map(([ax, ay, dx, dy, L]) => { const m = new T.Mesh(new T.PlaneGeometry(1, 1), M); m.dato = { ax, ay, dx, dy, L, gr }; tel.add(m); return m; }); ult = ''; }
  const act = t => {
    dib(t); const a = entra(prog(t, -.16, .26)); tel.position.set(0, lerp(-5.2, -.98, a), 0); tel.rotation.set(lerp(-.35, -.05, a), lerp(B ? -.3 : .3, B ? -.09 : .09, a) + (B ? .05 : -.05) * t, lerp(.05, 0, a));
    if (marco) marco.forEach((m, i) => { const d = m.dato, l = Math.max(.001, d.L * lim(prog(t, 1.02, 1.32) * 4 - i)); m.visible = l > .002; m.scale.set(d.dx ? l : d.gr, d.dy ? l : d.gr, 1); m.position.set(d.ax + d.dx * l / 2, d.ay + d.dy * l / 2, .345); });
    const k = 1 + .045 * suave(t / dur); c.position.set(0, .1, D / k); c.lookAt(0, 0, 0);
  };
  return { dur, cuadro: k => E.cuadro(k, act) };
};
