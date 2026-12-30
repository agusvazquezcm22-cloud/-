// Letras con volumen de verdad (contornos de la tipografia, py/letras.py): `await letras('TERCO', { alto, prof, bisel, mat, lado })` -> Group con .L = [una malla por letra], centrado en x, apoyado en y = 0.
import { T, tela } from '/estudio.js';
const C = {};
export async function letras(txt, { fuente = 'oswald', alto = 2.8, prof = .6, bisel = .07, mat, lado = null, sep = 0, seg = 7 } = {}) {
  const D = C[fuente] ||= await (await fetch(`/tex/letras_${fuente}.json`)).json(), k = alto / D.mayus, G = new T.Group(); G.L = []; let x = 0;
  for (const ch of txt) {
    const q = D.g[ch]; if (!q) { x += D.espacio * k; continue; }
    const P = []; let p = null; for (const [o, ...a] of q.c) { const v = a.map(z => z * k); if (o == 'M') { p = new T.Path(); P.push(p); p.moveTo(...v); } else if (o == 'L') p.lineTo(...v); else if (o == 'C') p.bezierCurveTo(...v); else p.quadraticCurveTo(...v); }
    const R = P.map(p => { const pts = p.getPoints(seg); if (pts.length > 2 && pts[0].distanceTo(pts[pts.length - 1]) < 1e-5) pts.pop(); return { pts, a: T.ShapeUtils.area(pts) }; }).filter(r => Math.abs(r.a) > 1e-6), mx = R.reduce((m, r) => Math.abs(r.a) > Math.abs(m.a) ? r : m), so = R.filter(r => r.a * mx.a > 0), ho = R.filter(r => r.a * mx.a < 0), dentro = (pt, L) => { let c = false; for (let i = 0, j = L.length - 1; i < L.length; j = i++) if ((L[i].y > pt.y) != (L[j].y > pt.y) && pt.x < (L[j].x - L[i].x) * (pt.y - L[i].y) / (L[j].y - L[i].y) + L[i].x) c = !c; return c; };
    const S = so.map(r => { const s = new T.Shape(r.pts); s.holes = ho.filter(h => dentro(h.pts[0], r.pts)).map(h => new T.Path(h.pts)); return s; }), an = q.a * k, g = new T.ExtrudeGeometry(S, { depth: prof, bevelEnabled: bisel > 0, bevelThickness: bisel, bevelSize: bisel, bevelOffset: -bisel, bevelSegments: 5, curveSegments: 6 }); g.translate(-an / 2, 0, -prof / 2); const m = new T.Mesh(g, lado ? [mat, lado] : mat); m.position.x = x + an / 2; m.x0 = m.position.x; m.an = an; m.castShadow = m.receiveShadow = true; G.add(m); G.L.push(m); x += an + sep;
  }
  x -= sep; for (const m of G.L) { m.position.x -= x / 2; m.x0 = m.position.x; } G.an = x; G.al = alto; return G;
}
// sombra blanda detras de las letras (lienzo con el mismo texto, desenfocado)
export function sombra(txt, an, al, { fuente = 'Oswald', op = .7, blur = 46, k = 1.32 } = {}) {
  const W = 1536, H = Math.round(W * (al * 2.2) / (an * k)), t = tela(W, H, g => { g.filter = `blur(${blur}px)`; g.fillStyle = '#000'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `700 ${Math.round(H * .62)}px ${fuente}`; g.fillText(txt, W / 2, H * .53, W * .82); g.fillText(txt, W / 2, H * .53, W * .82); });
  return new T.Mesh(new T.PlaneGeometry(an * k, al * 2.2), new T.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, opacity: op, toneMapped: false }));
}
