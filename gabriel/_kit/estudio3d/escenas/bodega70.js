// Video 70 · EL PEDIDO. La bodega REAL vacia (foto de Exame, sin marca) proyectada sobre su propia geometria (piso, paredes, techo),
// con cajas de carton en 3D. Unidades: metros. La camara de la foto queda en (0, HC, 0) mirando casi a -z.
// op: caos = el arranque (la pared de cajas hasta el techo y la avalancha) · doce = 12 meses que se juntan en UN pedido · parte = no le compraron ni la quinta parte · vuelve = lo que casi lo quiebra era lo que pedia · plata = los billetes levantan la pila
import { T, estudio, tela, foto, papel, RoundedBoxGeometry, lim, ease, suave, lerp, prog, entra, azar } from '/estudio.js';
const F0 = 1042, CX0 = 690, CY0 = 462, HC = 4.9, YAW = .0863, TX = '/x/v70/tex/';
const RY = new T.Matrix4().makeRotationY(YAW), RI = new T.Matrix3().setFromMatrix4(RY.clone().invert());
const piso = (u, v) => { const d = new T.Vector3((u - CX0) / F0, -(v - CY0) / F0, -1).applyMatrix4(RY); return new T.Vector3(0, HC, 0).addScaledVector(d, HC / -d.y); };
// ------------------------------------------------------------ la bodega
export async function bodega(E, op = {}) {
  const tex = await foto(TX + 'bodega_x2b.png'); tex.minFilter = T.LinearMipmapLinearFilter; tex.generateMipmaps = true;
  const u = { tex: { value: tex }, R: { value: RI }, C: { value: new T.Vector3(0, HC, 0) }, sat: { value: op.sat ?? .42 }, luz: { value: op.luz ?? 1 }, tinte: { value: new T.Color(...(op.tinte || [.93, 1.0, 1.1])) }, nit: { value: op.nit ?? 0 }, gam: { value: op.gam ?? 1.12 } };
  const mat = ({ piso = 0, ...o } = {}) => new T.ShaderMaterial({ uniforms: { ...u, esPiso: { value: piso } }, side: T.DoubleSide, toneMapped: false, ...o, vertexShader: 'varying vec3 vP; void main(){ vP=(modelMatrix*vec4(position,1.)).xyz; gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.); }',
    fragmentShader: `uniform sampler2D tex; uniform mat3 R; uniform vec3 C; uniform float sat,luz,nit,gam,esPiso; const float Z0=-12.4; uniform vec3 tinte; varying vec3 vP;
      void main(){ vec3 w=vP; if(esPiso>.5&&w.z>Z0) w.z=2.*Z0-w.z; if(esPiso<-.5&&w.z>-10.75) w.z=-21.5-w.z; vec3 q=R*(w-C); float z=max(.5,-q.z); vec2 uv=vec2((${CX0}.+${F0}.*q.x/z)/1380.,1.-(${CY0}.-${F0}.*q.y/z)/920.); uv=clamp(uv,vec2(.002),vec2(.998)); vec3 c=texture2D(tex,uv,nit).rgb; float l=dot(c,vec3(.2126,.7152,.0722)); c=mix(vec3(l),c,sat); c=pow(c,vec3(gam))*tinte*luz; gl_FragColor=vec4(c,1.);
      #include <colorspace_fragment>
      }` });
  const G = new T.Group(), A = piso(330, 565), B = piso(980, 565), I = piso(0, 640), D = piso(1380, 640), HT = 9.5;
  const lejos = (a, b, k) => a.clone().add(b.clone().sub(a).multiplyScalar(k)), I2 = lejos(A, I, 3.2), D2 = lejos(B, D, 3.2);
  const pared = (a, b) => { const g = new T.PlaneGeometry(1, 1, 40, 12), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const s = p.getX(i) + .5, y = p.getY(i) + .5; p.setXYZ(i, lerp(a.x, b.x, s), y * HT, lerp(a.z, b.z, s)); } g.computeBoundingSphere(); return new T.Mesh(g, mat()); };
  G.add(pared(A, B), pared(I2, A), pared(B, D2));
  const pl = new T.Mesh(new T.PlaneGeometry(120, 75, 60, 40).rotateX(-Math.PI / 2), mat({ depthWrite: false, piso: 1 })); pl.position.set(0, 0, -26); pl.renderOrder = -10; G.add(pl);
  const te = new T.Mesh(new T.PlaneGeometry(120, 75, 60, 40).rotateX(Math.PI / 2), mat({ side: T.FrontSide, piso: -1 })); te.position.set(0, HT, -26); G.add(te);
  const so = new T.Mesh(new T.PlaneGeometry(120, 75).rotateX(-Math.PI / 2), new T.ShadowMaterial({ opacity: op.sombra ?? .62, depthWrite: false })); so.position.set(0, .004, -26); so.receiveShadow = true; so.renderOrder = -5; G.add(so);
  E.s.add(G); E.bod = { u, G, so }; return E.bod;
}
// ------------------------------------------------------------ camara con el desplazamiento de lente de la foto (recorte vertical de la foto)
export function camara(E) {
  const c = E.c, so = c.setViewOffset.bind(c), v = { sx: 0, sy: 0 }; c.setViewOffset = (a, b, x, y, w, h) => so(a, b, x + v.sx, y + v.sy, w, h); c.near = .2; c.far = 200;
  // k: aumento de la foto (px de pantalla por px de foto) · cx, cy: pixel de la foto que cae en el centro · dx, dy, dz: la camara se mueve (m) · gy, gx: giros
  E.mira = ({ k = 2.45, cx = 780, cy = 545, dx = 0, dy = 0, dz = 0, gy = 0, gx = 0, gz = 0, tx = 0, ty = 0 }) => { c.fov = 2 * Math.atan(960 / (F0 * k)) * 180 / Math.PI; v.sx = (cx - CX0) * k + tx; v.sy = (cy - CY0) * k + ty; c.rotation.order = 'YXZ'; c.position.set(dx, HC + dy, dz); c.rotation.set(gx, YAW + gy, gz); c.updateProjectionMatrix(); };
  E.mira({}); return E.mira;
}
// ------------------------------------------------------------ cajas de carton
const CARTON = ['#b58f66', '#aa835a', '#bf9b74'];
function carton(g, w, h, R, base) {
  g.fillStyle = base; g.fillRect(0, 0, w, h); const im = g.getImageData(0, 0, w, h), d = im.data; let fila = 0;
  for (let y = 0; y < h; y++) { fila = fila * .7 + (R() - .5) * 5; for (let x = 0; x < w; x++) { const i = (y * w + x) * 4, n = (R() - .5) * 15 + fila + Math.sin(x * .785) * 1.6; d[i] += n; d[i + 1] += n * .95; d[i + 2] += n * .85; } } g.putImageData(im, 0, 0);
  for (let i = 0; i < 7; i++) { const x = R() * w, y = R() * h, r = 60 + R() * 170, q = g.createRadialGradient(x, y, 0, x, y, r), o = R() < .5 ? '60,36,14' : '255,228,186'; q.addColorStop(0, `rgba(${o},${.05 + R() * .07})`); q.addColorStop(1, `rgba(${o},0)`); g.fillStyle = q; g.fillRect(0, 0, w, h); }
  g.strokeStyle = 'rgba(70,42,16,.16)'; for (let i = 0; i < 5; i++) { g.lineWidth = 1 + R() * 1.5; g.beginPath(); const x = R() * w, y = R() * h; g.moveTo(x, y); g.lineTo(x + (R() - .5) * 190, y + (R() - .5) * 90); g.stroke(); }
}
function canto(g, w, h) {                                      // cantos gastados y sombra del borde
  for (const [a, b, e] of [[16, 'rgba(64,38,14,.30)', 0], [6, 'rgba(255,226,180,.42)', 5]]) { g.lineWidth = a; g.strokeStyle = b; g.strokeRect(e, e, w - 2 * e, h - 2 * e); }
}
const cinta = (g, x, y, w, h, vert) => { const q = vert ? g.createLinearGradient(x, 0, x + w, 0) : g.createLinearGradient(0, y, 0, y + h); q.addColorStop(0, 'rgba(236,208,158,.88)'); q.addColorStop(.35, 'rgba(250,232,196,.92)'); q.addColorStop(1, 'rgba(214,180,126,.88)'); g.fillStyle = q; g.fillRect(x, y, w, h); g.fillStyle = 'rgba(90,60,24,.35)'; if (vert) { g.fillRect(x - 2, y, 2, h); g.fillRect(x + w, y, 2, h); } else { g.fillRect(x, y - 2, w, 2); g.fillRect(x, y + h, w, 2); } };
function flechas(g, x, y, s) { g.fillStyle = 'rgba(58,32,14,.86)'; for (const o of [0, .62]) { g.beginPath(); g.moveTo(x + (o + .24) * s, y); g.lineTo(x + (o + .48) * s, y + .34 * s); g.lineTo(x + (o + .32) * s, y + .34 * s); g.lineTo(x + (o + .32) * s, y + s); g.lineTo(x + (o + .16) * s, y + s); g.lineTo(x + (o + .16) * s, y + .34 * s); g.lineTo(x + o * s, y + .34 * s); g.fill(); } g.fillRect(x - .04 * s, y + 1.1 * s, 1.18 * s, .1 * s); }
function copa(g, x, y, s) { g.fillStyle = 'rgba(58,32,14,.86)'; g.beginPath(); g.moveTo(x, y); g.lineTo(x + .72 * s, y); g.quadraticCurveTo(x + .72 * s, y + .62 * s, x + .42 * s, y + .66 * s); g.lineTo(x + .42 * s, y + 1.02 * s); g.lineTo(x + .64 * s, y + 1.1 * s); g.lineTo(x + .64 * s, y + 1.18 * s); g.lineTo(x + .08 * s, y + 1.18 * s); g.lineTo(x + .08 * s, y + 1.1 * s); g.lineTo(x + .3 * s, y + 1.02 * s); g.lineTo(x + .3 * s, y + .66 * s); g.quadraticCurveTo(x, y + .62 * s, x, y); g.fill(); }
function rotulo(g, x, y, w, h, R) { g.save(); g.shadowColor = 'rgba(50,28,8,.45)'; g.shadowBlur = 9; g.shadowOffsetY = 4; g.fillStyle = '#f4f2ec'; g.fillRect(x, y, w, h); g.restore(); g.fillStyle = '#1d1d1f'; let p = x + w * .08; while (p < x + w * .9) { const a = 2 + R() * 7; g.fillRect(p, y + h * .52, a, h * .36); p += a + 2 + R() * 6; } g.fillStyle = '#55565a'; for (let i = 0; i < 3; i++) g.fillRect(x + w * .08, y + h * (.11 + i * .12), w * (.42 + R() * .4), h * .055); }
// reflejo en el piso pulido: la misma caja al reves, que se apaga al alejarse de la base
const reflejo = (map, op) => { const m = new T.MeshBasicMaterial({ map, transparent: true, opacity: op, side: T.BackSide, depthWrite: true }); m.onBeforeCompile = sh => { sh.vertexShader = 'varying float vAl;\n' + sh.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\n { vec4 w=vec4(transformed,1.);\n #ifdef USE_INSTANCING\n w=instanceMatrix*w;\n #endif\n vAl=(modelMatrix*w).y; }'); sh.fragmentShader = 'varying float vAl;\n' + sh.fragmentShader.replace('#include <opaque_fragment>', '#include <opaque_fragment>\n gl_FragColor.a*=exp(vAl*.42);'); }; return m; };
export function cajas(E, n, tam = [.84, .88, .84], op = {}) {
  const [a, h, p] = tam, LADO = 640, V = 3, g0 = new RoundedBoxGeometry(a, h, p, 1, op.canto ?? .018), G = new T.Group(), ms = [], esp = [];
  // el uv de cada cara por su normal (la caja redondeada no trae grupos)
  const caras = v => { const R = azar(70 + v * 7), base = CARTON[v]; const L = (f) => tela(LADO, LADO, (g, w, hh) => { carton(g, w, hh, R, base); f(g, w, hh); canto(g, w, hh); });
    return [L((g, w, hh) => { cinta(g, w / 2 - 44, 0, 88, hh * .17, 1); if (v === 1) flechas(g, 60, hh * .62, 130); if (v === 2) copa(g, w - 190, hh * .6, 130); }), L((g, w, hh) => { cinta(g, 0, hh / 2 - 44, w, 88, 0); g.fillStyle = 'rgba(60,34,12,.35)'; g.fillRect(0, hh / 2 - 1, w, 2); }), L((g, w, hh) => { cinta(g, w / 2 - 44, 0, 88, hh * .17, 1); if (v !== 2) rotulo(g, w * .56, hh * .28, w * .34, hh * .28, R); flechas(g, v === 0 ? 70 : 90, hh * .60, 138); if (v === 0) copa(g, 250, hh * .60, 130); })]; };
  const partes = [0, 1, 2].map(ej => { const ix = g0.index ? g0.toNonIndexed() : g0, P = ix.attributes.position, Nn = ix.attributes.normal, ps = [], ns = [], uv = [];
    for (let i = 0; i < P.count; i += 3) { const c = new T.Vector3(); for (let k = 0; k < 3; k++) c.add(new T.Vector3(Nn.getX(i + k), Nn.getY(i + k), Nn.getZ(i + k))); const m = [Math.abs(c.x), Math.abs(c.y), Math.abs(c.z)], e = m.indexOf(Math.max(...m)); if (e !== ej) continue;
      for (let k = 0; k < 3; k++) { const x = P.getX(i + k), y = P.getY(i + k), z = P.getZ(i + k); ps.push(x, y, z); ns.push(Nn.getX(i + k), Nn.getY(i + k), Nn.getZ(i + k)); uv.push(...(e === 0 ? [(c.x > 0 ? -z : z) / p + .5, y / h + .5] : e === 1 ? [x / a + .5, z / p + .5] : [(c.z > 0 ? x : -x) / a + .5, y / h + .5])); } }
    const q = new T.BufferGeometry(); q.setAttribute('position', new T.Float32BufferAttribute(ps, 3)); q.setAttribute('normal', new T.Float32BufferAttribute(ns, 3)); q.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); return q; });
  const planas = [0, 1, 2].map(ej => { const b = new T.BoxGeometry(a, h, p).toNonIndexed(), P = b.attributes.position, U = b.attributes.uv, i0 = ej * 12, q = new T.BufferGeometry(), ps = [], uv = []; for (let i = i0; i < i0 + 12; i++) { ps.push(P.getX(i), P.getY(i), P.getZ(i)); uv.push(U.getX(i), U.getY(i)); } q.setAttribute('position', new T.Float32BufferAttribute(ps, 3)); q.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); return q; });
  const R = azar(op.semilla || 11), cual = Array.from({ length: n }, () => Math.floor(R() * V)), idx = [], cu = [0, 0, 0]; for (let i = 0; i < n; i++) idx.push(cu[cual[i]]++);
  const tonos = Array.from({ length: n }, () => { const q = .86 + R() * .2; return new T.Color(q, q * (.97 + R() * .05), q * (.93 + R() * .09)); }), gris = new Float32Array(n);
  const u = { gris: { value: 0 } };
  for (let v = 0; v < V; v++) { const tx = caras(v); for (let e = 0; e < 3; e++) {
    const m = new T.InstancedMesh(partes[e], new T.MeshLambertMaterial({ map: tx[e] }), Math.max(1, cu[v])); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.v = v; ms.push(m); G.add(m);
    if (op.reflejo !== 0) { const r = new T.InstancedMesh(planas[e], reflejo(tx[e], op.reflejo ?? .3), Math.max(1, cu[v])); r.frustumCulled = false; r.v = v; r.renderOrder = -3; esp.push(r); G.add(r); } } }
  const M = new T.Matrix4(), S = new T.Vector3(1, 1, 1), ESP = new T.Matrix4().makeScale(1, -1, 1), M2 = new T.Matrix4(), cc = new T.Color(), O = { G, n, ms, esp, gris, tonos, cual };
  O.pon = (i, pos, q, s = 1) => { S.set(s, s, s); M.compose(pos, q, S); const v = cual[i], j = idx[i]; for (let e = 0; e < 3; e++) ms[v * 3 + e].setMatrixAt(j, M); if (esp.length) { M2.multiplyMatrices(ESP, M); for (let e = 0; e < 3; e++) esp[v * 3 + e].setMatrixAt(j, M2); } };
  O.color = (i, f, claro = 1) => { const t = tonos[i], l = (t.r + t.g + t.b) / 3; cc.setRGB(t.r * claro, t.g * claro, t.b * claro); const v = cual[i], j = idx[i]; for (let e = 0; e < 3; e++) { ms[v * 3 + e].setColorAt(j, cc); if (esp.length) esp[v * 3 + e].setColorAt(j, cc); } O.f[i] = f; };
  // desaturar por caja (gris): atributo por instancia leido en el shader
  O.f = new Float32Array(n); const at = [...ms, ...esp].map(m => { const b = new T.InstancedBufferAttribute(new Float32Array(m.count), 1); m.geometry = m.geometry.clone(); m.geometry.setAttribute('aGris', b); const antes = m.material.onBeforeCompile; m.material.onBeforeCompile = sh => { antes.call(m.material, sh); sh.vertexShader = 'attribute float aGris; varying float vGris;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vGris=aGris;'); sh.fragmentShader = 'varying float vGris;\n' + sh.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\n float lg=dot(diffuseColor.rgb,vec3(.3,.59,.11)); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(lg*.86,lg*.9,lg*.96),vGris);'); }; return b; });
  O.listo = () => { for (let i = 0; i < n; i++) { const v = cual[i], j = idx[i]; for (let e = 0; e < 3; e++) { at[v * 3 + e].array[j] = O.f[i]; if (esp.length) at[9 + v * 3 + e].array[j] = O.f[i]; } } at.forEach(b => b.needsUpdate = true); for (const m of [...ms, ...esp]) { m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; } };
  for (let i = 0; i < n; i++) O.color(i, 0); E.s.add(G); return O;
}
// ------------------------------------------------------------ LA PILA (siempre la misma): 5 columnas x 12 de alto x 6 de fondo = 360 cajas = 12 meses de 30 = 5 partes de 72
export const NX = 5, NY = 12, NZ = 6, TAM = [.95, .68, .76], PX = .972, PY = .684, PZ = .782, TARIMA = .15;
export function pila(sem = 5) {
  const R = azar(sem), L = []; for (let y = 0; y < NY; y++) for (let z = 0; z < NZ; z++) for (let x = 0; x < NX; x++) { const f = y > 9 ? .06 : .028; L.push({ x: (x - (NX - 1) / 2) * PX + (R() - .5) * f, y: y * PY + PY / 2 + TARIMA, z: (z - (NZ - 1) / 2) * PZ + (R() - .5) * f * 1.6, g: (R() < .3 ? Math.PI : 0) + (R() - .5) * (y > 9 ? .10 : .035), parte: x, ix: x, iy: y, iz: z }); } return L;
}
// luz que cae del techo: arriba mas claro, abajo y a la derecha mas oscuro (bloques lejos de la claraboya)
export const claro = b => .74 + .34 * (b.iy / (NY - 1)) + .05 * (1 - b.ix / (NX - 1));
export function tarima(E, an, fo) { const G = new T.Group(), ma = [0, 1, 2].map(i => { const R = azar(30 + i), t = tela(512, 64, (g, w, h) => { g.fillStyle = ['#9c7b52', '#8d6d47', '#a98a61'][i]; g.fillRect(0, 0, w, h); for (let k = 0; k < 40; k++) { g.strokeStyle = `rgba(60,38,16,${.08 + R() * .16})`; g.lineWidth = 1 + R() * 2; const y = R() * h; g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(w * .3, y + R() * 8 - 4, w * .6, y + R() * 8 - 4, w, y); g.stroke(); } }); return new T.MeshStandardMaterial({ map: t, roughness: .85 }); });
  const n = Math.max(3, Math.round(fo / .26)); for (let i = 0; i < n; i++) { const m = new T.Mesh(new T.BoxGeometry(an, .028, fo / n * .72), ma[i % 3]); m.position.set(0, .136, (i + .5) / n * fo - fo / 2); G.add(m); }
  for (const x of [-1, 0, 1]) { const m = new T.Mesh(new T.BoxGeometry(.1, .1, fo), ma[1]); m.position.set(x * (an / 2 - .06), .072, 0); G.add(m); const b = new T.Mesh(new T.BoxGeometry(.12, .022, fo), ma[0]); b.position.set(x * (an / 2 - .06), .011, 0); G.add(b); } E.sombras(G); return G; }
// mancha oscura de contacto bajo la pila (el piso no recibe luz ahi)
export function contacto(E, w, h, op = .8) { const t = tela(256, 256, (g, a, b) => { g.clearRect(0, 0, a, b); g.filter = 'blur(20px)'; g.fillStyle = '#000'; g.fillRect(48, 48, a - 96, b - 96); }); const m = new T.Mesh(new T.PlaneGeometry(w * 1.6, h * 1.6).rotateX(-Math.PI / 2), new T.MeshBasicMaterial({ map: t, transparent: true, opacity: op, depthWrite: false, toneMapped: false })); m.position.y = .008; m.renderOrder = -4; E.s.add(m); return m; }
const luces = { desde: [-13, 20, 13], radio: 4.2, area: 13, mapa: 2048, blando: 5, luz: 1.95, domo: .8, ambiente: .36, domoSombra: true };
export const PZ0 = -17, GIRO = -.45;                            // donde queda la pila y cuanto esta girada
const nuevo = (N, o = {}) => { const E = estudio({ N, sinFondo: true, color: '#0c0b0b', ...luces, centro: [0, 4, PZ0], ...o }); camara(E); E.hemi = new T.HemisphereLight('#e6edf8', '#5b4433', o.hemi ?? .78); E.s.add(E.hemi); return E; };
// polvo que levanta el golpe: bocanadas suaves [x, y, z, t0, tamano, fuerza]
export function polvo(E, L, color = '#cdbba5') { const t = tela(256, 256, g => { const R = azar(8); for (let i = 0; i < 26; i++) { const a = R() * 7, r = R() * 62, x = 128 + Math.cos(a) * r, y = 128 + Math.sin(a) * r, q = 26 + R() * 40, d = g.createRadialGradient(x, y, 0, x, y, q); d.addColorStop(0, 'rgba(255,255,255,.16)'); d.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = d; g.fillRect(0, 0, 256, 256); } });
  const ps = L.map((p, i) => { const m = new T.Sprite(new T.SpriteMaterial({ map: t, color, transparent: true, depthWrite: false, opacity: 0, rotation: i * 1.7 })); E.s.add(m); return { m, p }; });
  return tt => { for (const { m, p } of ps) { const u = tt - p[3], v = 1 - Math.exp(-u * 2.6); m.visible = u > 0 && u < 2.2; if (!m.visible) continue; m.position.set(p[0] * (1 + .25 * v), p[1] + v * p[4] * .35, p[2] + v * .9); const q = p[4] * (.35 + 1.15 * v); m.scale.set(q * 1.35, q, 1); m.material.opacity = p[5] * Math.min(1, u * 14) * Math.exp(-u * 1.9); } }; }
const temblor = (t, golpes, f = 1) => { let x = 0, y = 0; for (const [t0, a, d = 9] of golpes) if (t > t0) { const u = t - t0, e = a * Math.exp(-u * d) * f; x += e * Math.sin(u * 61 + 1.3) * .7; y += e * Math.cos(u * 74); } return [x, y]; };
const HEROE = { k: 2.3, cx: 780, cy: 452, dy: -2.9 };
// vineta suave: los bordes un poco mas oscuros, para que lo del medio y el subtitulo manden
export const vineta = (g, f = 1) => { let r = g.createRadialGradient(540, 860, 520, 540, 900, 1250); r.addColorStop(0, 'rgba(8,7,8,0)'); r.addColorStop(1, `rgba(8,7,8,${.62 * f})`); g.fillStyle = r; g.fillRect(0, 0, 1080, 1920); };
async function prueba(N) {
  const E = nuevo(N); await bodega(E); const P = pila(), C = cajas(E, P.length, TAM), q = new T.Quaternion(), ej = new T.Vector3(0, 1, 0), g = new T.Vector3(0, 0, PZ0), v = new T.Vector3(), a = GIRO;
  const co = contacto(E, 5.2, 5); co.position.set(0, .008, PZ0); co.rotation.y = a; for (let i = 0; i < 5; i++) { const t = tarima(E, .95, 4.7); t.position.set((i - 2) * PX, 0, 0).applyAxisAngle(ej, a).add(g); t.rotation.y = a; E.s.add(t); }
  const act = t => { P.forEach((b, i) => { v.set(b.x, b.y, b.z).applyAxisAngle(ej, a).add(g); C.pon(i, v, q.setFromAxisAngle(ej, a + b.g)); C.color(i, t > .5 ? 1 : 0, claro(b)); }); C.listo(); E.mira(HEROE); };
  return { dur: 1, cuadro: k => E.cuadro(k, act, g => vineta(g)) };
}
// ------------------------------------------------------------ 0,00-2,98 · la pared de cajas hasta el techo y la avalancha "de totazo"
const CORTE = 1.12;
async function caos(N) {
  const E = nuevo(N, { centro: [0, 4, -14], area: 15, rapido: [[1.7, 3]], obturador: .6 }); await bodega(E); const meta = await (await fetch('/x/v70/fisica/caos.json')).json(), D = new Float32Array(await (await fetch('/x/v70/fisica/caos.bin')).arrayBuffer()), { n, K, HZ } = meta;
  const C = cajas(E, n, TAM, { semilla: 21 }), a = new T.Quaternion(), b = new T.Quaternion(), v = new T.Vector3(); for (let i = 0; i < n; i++) C.color(i, 0, .74 + .36 * meta.piso[i] / 13); C.listo();
  const co = contacto(E, 11, 2.4, .85); co.position.set(0, .008, -17.5); const R = azar(4), po = polvo(E, Array.from({ length: 44 }, (_, i) => [(R() - .5) * 11, .3 + R() * .8, -14 + R() * 10, 1.72 + R() * .75, 2.2 + R() * 3, .34 + R() * .3]));
  const act = t => { const f = Math.min(K - 1.001, t * HZ), k = Math.floor(f), u = f - k; for (let i = 0; i < n; i++) { const o = (k * n + i) * 7, q = o + n * 7; v.set(lerp(D[o], D[q], u), lerp(D[o + 1], D[q + 1], u), lerp(D[o + 2], D[q + 2], u)); a.set(D[o + 3], D[o + 4], D[o + 5], D[o + 6]); b.set(D[q + 3], D[q + 4], D[q + 5], D[q + 6]); C.pon(i, v, a.slerp(b, u)); } C.listo(); po(t);
    const [sx, sy] = temblor(t, [[1.98, .05], [2.24, .10], [2.5, .11, 7]]); if (t < CORTE) { const p = t / CORTE; E.mira({ k: lerp(1.74, 1.84, p), cx: 780, cy: 462, dx: lerp(-4.7, -4.3, p), dy: -3.6, dz: lerp(-3.4, -4.2, p), gy: -.36, gx: .165, gz: .02 }); } else { const p = (t - CORTE) / (2.98 - CORTE); E.mira({ k: 1.62, cx: 780, cy: 462, dx: .9 + sx, dy: -3.35 + sy + .25 * p, dz: 1.2 + 1.4 * p, gx: .115 + sy * .1, gy: .035, gz: -.035 + sx * .06 }); } };
  return { dur: 3.08, cuadro: k => E.cuadro(k, act, g => vineta(g)) };
}
// ------------------------------------------------------------ piezas comunes de LA PILA
const EJ = new T.Vector3(0, 1, 0), Q0 = new T.Quaternion();
const lugar = (b, out, dx = 0) => out.set(b.x + dx, b.y, b.z).applyAxisAngle(EJ, GIRO).add(new T.Vector3(0, 0, PZ0));
function tarimas(E) { return Array.from({ length: NX }, (_, i) => { const t = tarima(E, .95, 4.7); t.rotation.y = GIRO; E.s.add(t); t.pon = dx => t.position.set((i - (NX - 1) / 2) * PX + dx, 0, 0).applyAxisAngle(EJ, GIRO).add(new T.Vector3(0, 0, PZ0)); t.pon(0); return t; }); }
// ------------------------------------------------------------ 12,76-15,40 · los 12 meses se juntan en UN pedido
const MESES = ['ENE', 'FEB', 'MAR', 'ABR', 'MAY', 'JUN', 'JUL', 'AGO', 'SEP', 'OCT', 'NOV', 'DIC'];
async function doce(N) {
  const E = nuevo(N, { centro: [0, 2, -18], area: 15, rapido: [[1.1, 2.45]], obturador: .6 }), dur = 2.76, bo = await bodega(E), P = pila(), C = cajas(E, P.length, TAM); const R = azar(9);
  const bx = m => (m % 3 - 1) * 4.55, ZA = -27.2, bz = m => ZA + Math.floor(m / 3) * 4.95, AN = 14, FO = 20.4;
  const pin = tela(1400, 2040, (g, w, h) => { g.clearRect(0, 0, w, h); const k = w / AN; g.strokeStyle = g.fillStyle = 'rgba(244,240,228,.93)'; g.lineWidth = .1 * k; g.textAlign = 'center'; g.textBaseline = 'middle'; for (let m = 0; m < 12; m++) { const x = (bx(m) + AN / 2) * k, y = (bz(m) - ZA + 2.2) * k; g.strokeRect(x - 2.12 * k, y - 1.5 * k, 4.24 * k, 4.42 * k); g.font = `700 ${1.36 * k}px Oswald`; g.fillText(MESES[m], x, y + 2.14 * k); }
    const im = g.getImageData(0, 0, w, h), d = im.data, q = azar(2); for (let i = 3; i < d.length; i += 4) if (d[i]) d[i] *= .80 + .2 * q(); g.putImageData(im, 0, 0); });
  const pp = new T.Mesh(new T.PlaneGeometry(AN, FO).rotateX(-Math.PI / 2), new T.MeshLambertMaterial({ map: pin, transparent: true, depthWrite: false })); pp.position.set(0, .006, ZA - 2.2 + FO / 2); pp.receiveShadow = true; pp.renderOrder = -6; E.s.add(pp);
  // cada mes: 4 x 3 cajas, dos pisos y seis arriba
  const B = P.map((b, i) => { const m = b.iy, j = b.iz * NX + b.ix, c = j % 12, f = Math.floor(j / 12), g = (R() - .5) * (f > 1 ? .22 : .06); return { m, f, a: new T.Vector3(bx(m) + (f > 1 ? (c % 3 - 1) * 1.0 + .1 : (c % 4 - 1.5) * .975) + (R() - .5) * .05, f * PY + PY / 2, bz(m) + (f > 1 ? Math.floor(c / 3) * .785 : (Math.floor(c / 4) - 1) * .785) + (R() - .5) * .05), ga: g, t0: 1.12 + .16 * R() + .012 * m, eje: new T.Vector3(R() - .5, R() - .5, R() - .5).normalize(), v: (R() - .5) * 9, lad: (R() - .5) * 5 }; });
  const cae = m => -.40 + m * .102, llega = m => 1.58 + m * .068, co = contacto(E, 5.2, 5, .8); co.position.set(0, .009, PZ0); co.rotation.y = GIRO; const ta = tarimas(E);
  const cs = Array.from({ length: 12 }, (_, m) => { const c = contacto(E, 4, 2.5, .6); c.position.set(bx(m), .007, bz(m)); return c; }), v = new T.Vector3(), f1 = new T.Vector3(), q = new T.Quaternion(), qa = new T.Quaternion(), qb = new T.Quaternion(), qs = new T.Quaternion();
  const po = polvo(E, Array.from({ length: 26 }, (_, i) => { const a = i / 26 * 6.283; return [Math.cos(a) * 4.2, .35, PZ0 + Math.sin(a) * 4, 2.3, 2.2 + R() * 1.6, .34]; }));
  const act = t => { ta.forEach(x => x.visible = t > 1.42); co.material.opacity = .8 * prog(t, 1.5, 1.7);
    cs.forEach((c, m) => c.material.opacity = .6 * prog(t, cae(m) - .05, cae(m) + .02) * (1 - prog(t, 1.2, 1.36)));
    P.forEach((b, i) => { const o = B[i], T0 = cae(o.m) + o.f * .022, L = llega(b.iy) + .02 * R0[i]; if (t < o.t0) { const u = t - T0, y = u < 0 ? Math.min(3.2, 90 * u * u) : .16 * Math.abs(Math.sin(u * 17)) * Math.exp(-u * 13) * (1 + o.f * .4); v.copy(o.a); v.y += y; C.pon(i, v, q.setFromAxisAngle(EJ, o.ga), Math.max(.0001, ease(prog(u, -.26, -.17)))); }
      else { const u = lim((t - o.t0) / (L - o.t0)), w = suave(u) * .55 + u * u * .45; lugar(b, f1); const alto = 4.5 + o.m * .25; const x = lerp(o.a.x, f1.x, w) + Math.sin(u * Math.PI) * o.lad, z = lerp(o.a.z, f1.z, w) + Math.sin(u * Math.PI) * 1.6, y = lerp(o.a.y, f1.y, w) + Math.sin(Math.PI * Math.min(1, u * .98)) * alto; v.set(x, y, z); let d = 0; for (let m = b.iy; m < 12; m++) { const k = t - llega(m); if (k > 0 && k < .5) d += .02 * Math.exp(-k * 16) * Math.cos(k * 40); } if (u >= 1) v.y -= d * (b.iy + 1) / 12;
        qa.setFromAxisAngle(EJ, o.ga); qb.setFromAxisAngle(EJ, GIRO + b.g); q.copy(qa).slerp(qb, suave(u)); qs.setFromAxisAngle(o.eje, o.v * Math.sin(u * Math.PI) * .55 * (1 - u * .4)); q.multiply(qs); C.pon(i, v, q); }
      C.color(i, 0, lerp(1.0, claro(b), prog(t, o.t0, L))); }); C.listo(); po(t); pp.material.opacity = 1 - .75 * prog(t, 1.5, 2.0);
    const g = suave(prog(t, 1.12, 2.22)), h = suave(prog(t, 2.2, dur)), [sx, sy] = temblor(t, [[1.6, .03], [2.33, .13, 7]]), y = lerp(13.7 - .5 * prog(t, 0, 1.12), -2.95, g);
    E.mira({ k: lerp(1.37, 1.90 + .05 * h, g), cx: lerp(CX0, 780, g), cy: lerp(CY0, 466, g), tx: 0, ty: lerp(330, 0, g), dx: sx, dy: y + sy, dz: lerp(-8.2, 1.6, g), gx: lerp(-.99, 0, g), gy: lerp(-YAW, 0, g), gz: .02 * Math.sin(g * Math.PI) + sx * .06 }); };
  const R0 = P.map(() => R()); return { dur, cuadro: k => E.cuadro(k, act, g => vineta(g, .9)) };
}
// ------------------------------------------------------------ el camion, visto de atras (mira a -z)
function camion(E) {
  const G = new T.Group(), M = (c, o = {}) => new T.MeshLambertMaterial({ color: c, ...o }), bl = M('#e4e6e8'), in_ = M('#9ba0a6'), ne = M('#1b1c1f'), go = M('#101113'), me = M('#7d8187'), ro = new T.MeshBasicMaterial({ color: '#ff2a1c' }), am = new T.MeshBasicMaterial({ color: '#ffb43a' });
  const c = (w, h, d, x, y, z, m, r = .02) => { const q = new T.Mesh(r ? new RoundedBoxGeometry(w, h, d, 2, r) : new T.BoxGeometry(w, h, d), m); q.position.set(x, y, z); G.add(q); return q; };
  const L = 6.4, an = 2.5, al = 2.75, y0 = 1.18; c(an, .14, L, 0, y0 - .07, -L / 2, in_); c(an, .09, L, 0, y0 + al, -L / 2, bl); for (const s of [-1, 1]) c(.07, al, L, s * (an / 2 - .035), y0 + al / 2, -L / 2, bl); c(an, al, .08, 0, y0 + al / 2, -L, in_);
  for (const s of [-1, 1]) { c(.13, al + .16, .13, s * (an / 2 - .02), y0 + al / 2, -.02, me); for (let i = 0; i < 9; i++) c(.012, al - .1, .03, s * (an / 2 - .08), y0 + al / 2, -.5 - i * .68, me, 0); } c(an + .12, .17, .14, 0, y0 + al + .02, -.02, me); c(an + .1, .15, .16, 0, y0 - .06, -.02, me);
  for (const x of [-.95, -.3, .3, .95]) c(.16, .05, .03, x, y0 + al + .03, .06, x * x > .5 ? am : ro);
  for (const s of [-1, 1]) { const p = new T.Group(), d = new T.Mesh(new RoundedBoxGeometry(1.2, al - .02, .05, 2, .02), bl); d.position.x = s * .6; p.add(d); const b1 = new T.Mesh(new T.CylinderGeometry(.022, .022, al - .2, 8), me); b1.position.set(s * .95, 0, .05); p.add(b1); const b2 = b1.clone(); b2.position.x = s * .72; p.add(b2); p.position.set(s * (an / 2 + .02), y0 + al / 2, .03); p.rotation.y = -s * 1.32; G.add(p); }
  c(.9, .24, L - .3, 0, .92, -L / 2, ne, 0); c(2.36, .16, .12, 0, .56, -.05, me); for (const s of [-1, 1]) { c(.07, .4, .07, s * .7, .8, -.1, ne, 0); c(.46, .17, .07, s * .93, .78, .02, ne); c(.17, .12, .05, s * 1.04, .78, .05, ro); c(.13, .12, .05, s * .86, .78, .05, am); c(.6, .62, .03, s * .88, .52, -.82, go, 0); }
  c(.52, .16, .02, 0, .76, .02, M('#f1f1ee')); const ru = new T.CylinderGeometry(.5, .5, .3, 28).rotateZ(Math.PI / 2); for (const z of [-1.5, -2.75]) for (const s of [-1, 1]) for (const o of [.72, 1.05]) { const w = new T.Mesh(ru, go); w.position.set(s * o, .5, z); G.add(w); }
  c(2.4, 1.9, 1.9, 0, 1.75, -L - 1.2, bl, .15); E.sombras(G); E.s.add(G); G.y0 = y0; return G;
}
// las 30 cajas (de 360) que si compraron: los 5 pisos de arriba de la quinta parte
const vendida = b => b.parte === NX - 1 && b.iy >= NY - 5, HUECO = .52, CX = 4.75, CZ = -12.0;
const enCamion = (b, v) => { const c = b.iz, f = b.iy - (NY - 5); return v.set(CX + (c % 2 ? .52 : -.52) + ((b.iy * 7 + c * 3) % 5 - 2) * .012, 1.18 + (f % 3) * PY + PY / 2, CZ - .75 - (Math.floor(c / 2) + (f > 2 ? 3 : 0)) * .82); };
const abre = p => i => (i - (NX - 1) / 2) * HUECO * p;
// ------------------------------------------------------------ 19,22-22,16 · no le compraron ni la quinta parte
async function parte(N) {
  const E = nuevo(N, { centro: [.6, 3.6, -15], area: 14, rapido: [[1.1, 2.5]] }), dur = 3.04, bo = await bodega(E), P = pila(), C = cajas(E, P.length, TAM), ta = tarimas(E), cm = camion(E), R = azar(17), R0 = P.map(() => R()), co = contacto(E, 5.2, 5, .8); co.position.set(0, .008, PZ0); co.rotation.y = GIRO; const cc = contacto(E, 2.9, 7.6, .85), po = polvo(E, Array.from({ length: 18 }, (_, i) => [(R() - .5) * 7, .3, PZ0 + 1 + R() * 3.4, 1.2 + R() * .12, 1.7 + R() * 1.4, .3]));
  const v = new T.Vector3(), a = new T.Vector3(), z = new T.Vector3(), q = new T.Quaternion(), qb = new T.Quaternion();
  const act = t => { const p = 1 - Math.exp(-Math.max(0, t - 1.17) * 9) * Math.cos(Math.max(0, t - 1.17) * 13), s = abre(t > 1.17 ? p : 0), va = t > 1.98 ? 1.2 * (t - 1.98) + 13.5 * (t - 1.98) ** 2 : 0, osc = suave(prog(t, 2.0, 2.62)); ta.forEach((x, i) => x.pon(s(i))); co.scale.set(1 + .4 * lim(p) * (t > 1.17 ? 1 : 0), 1, 1);
    const sal = t > 1.45 ? .035 * Math.exp(-60 * (t - 1.92) ** 2) : 0; cm.position.set(CX, -sal, CZ - va); cc.position.set(CX, .009, CZ - 3.4 - va); cc.rotation.y = 0;
    P.forEach((b, i) => { const g0 = GIRO + b.g, on = t > 1.17 ? Math.exp(-(t - 1.17) * 6) * Math.sin((t - 1.17) * 15 - b.iy * .28) * .05 * b.iy / NY : 0; lugar(b, v, s(b.parte) + on); q.setFromAxisAngle(EJ, g0);
      if (vendida(b)) { const f = b.iy - (NY - 5), t0 = 1.40 + (4 - f) * .028 + R0[i] * .07, u = lim((t - t0) / .46); if (u > 0) { enCamion(b, z); const w = suave(u); a.copy(v); v.lerpVectors(a, z, w); v.y = lerp(a.y, z.y, u * u) + Math.sin(u * Math.PI) * 1.5; v.z += Math.sin(u * Math.PI) * 2.0; v.z -= va; q.slerp(qb.setFromAxisAngle(EJ, (R0[i] - .5) * .06), w); } C.color(i, 0, lerp(claro(b), 1.12, lim((t - 1.3) / .4))); }
      else { const gr = suave(prog(t, 2.02 + (NX - 1 - b.parte) * .055 + (NY - b.iy) * .012, 2.24 + (NX - 1 - b.parte) * .055 + (NY - b.iy) * .012)); C.color(i, gr, claro(b) * lerp(1, .80, gr)); }
      C.pon(i, v, q); }); C.listo(); po(t); bo.u.luz.value = lerp(1, .5, osc); E.hemi.intensity = lerp(.78, .6, osc);
    const g = suave(prog(t, .10, 1.12)), h = prog(t, 1.2, dur), [sx, sy] = temblor(t, [[1.17, .10]]); E.mira({ k: lerp(2.0, 1.55, g) + .03 * h, cx: 780, cy: 462, dx: lerp(-.1, 1.5, g) + sx, dy: -2.8 + sy, dz: lerp(1.4, 6.3, g) - .5 * h, ty: lerp(40, 384, g), gz: sx * .05 }); };
  return { dur, cuadro: k => E.cuadro(k, act, g => vineta(g)) };
}
// ------------------------------------------------------------ 39,60-42,86 · eso que casi lo quiebra (gris, partida, a oscuras) fue lo que estaba pidiendo (vuelve el color, se cierra y queda como un regalo)
function mono(E) {                                             // cinta roja de regalo: dos bandas por las caras y el mono arriba
  const G = new T.Group(), ro = new T.MeshPhongMaterial({ color: '#d11f2a', specular: '#ff9a9a', shininess: 38, side: T.DoubleSide, shadowSide: T.DoubleSide }), H = NY * PY + TARIMA + .015, AX = NX * PX / 2 + .035, AZ = NZ * PZ / 2 + .035, an = .5, YB = 6.5, bandas = [];
  const cinta = (w, h, d, x, y, z, eje, t0) => { const m = new T.Mesh(new T.BoxGeometry(w, h, d), ro); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; G.add(m); bandas.push({ m, eje, t0, w, h, d, x, y, z }); };
  cinta(an, H, .03, 0, H / 2, AZ, 'y', 0); cinta(.03, H, an, AX, H / 2, 0, 'y', 0); cinta(an, .03, AZ * 2, 0, H, 0, 'z', .16); cinta(AX * 2, .03, an, 0, H + .004, 0, 'x', .16);
  cinta(NX * PX + .06, an, .03, 0, YB, AZ + .004, 'x', .10); cinta(.03, an, NZ * PZ + .06, AX + .004, YB, 0, 'z', .10);
  const tira = (P, w, n) => { const v = [], id = []; for (let i = 0; i <= n; i++) { const [x, y, z] = P(i / n), k = w(i / n); v.push(x, y - k, z, x, y + k, z); if (i < n) { const q = i * 2; id.push(q, q + 1, q + 2, q + 2, q + 1, q + 3); } } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setIndex(id); g.computeVertexNormals(); return new T.Mesh(g, ro); };
  const B = new T.Group(); for (const s of [-1, 1]) { const l = tira(u => { const a = Math.sin(Math.PI * u) ** .82; return [s * 1.62 * a, .16 * a + .05 * Math.sin(u * 9) * a, .10 + .62 * u * a + .2 * u]; }, u => .15 + .44 * Math.sin(Math.PI * u) ** .8 + .03 * Math.sin(u * 21), 60); l.rotation.z = s * .26; B.add(l);
    const g = new T.BufferGeometry(), v = [], id = [], n = 24; for (let i = 0; i <= n; i++) { const u = i / n, x = s * (.12 + 1.02 * u ** 1.15), y = -.05 - 2.0 * u, z = .16 + .22 * Math.sin(u * 5.2), k = .17 + .13 * u; v.push(x - k, y - s * k * .42, z, x + k, y + s * k * .42, z + .05); if (i < n) { const q = i * 2; id.push(q, q + 1, q + 2, q + 2, q + 1, q + 3); } } g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setIndex(id); g.computeVertexNormals(); B.add(new T.Mesh(g, ro)); }
  const nu = new T.Mesh(new RoundedBoxGeometry(.56, .62, .42, 5, .19), ro); nu.position.z = .42; B.add(nu); B.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); B.position.set(0, YB, AZ + .02); G.add(B); G.rotation.y = GIRO; G.position.set(0, 0, PZ0); E.s.add(G);
  G.pon = (t, t0) => { G.visible = t > t0; for (const b of bandas) { const p = ease(prog(t, t0 + b.t0, t0 + b.t0 + .2)); b.m.visible = p > 0; b.m.scale[b.eje] = Math.max(.001, p); if (b.eje === 'y') b.m.position.y = b.h * p / 2; } const q = prog(t, t0 + .3, t0 + .56), e = entra(q); B.visible = q > 0; B.scale.set(Math.max(.001, e), Math.max(.001, e * (1 + .18 * Math.sin(q * 9) * (1 - q))), Math.max(.001, e)); }; return G;
}
async function vuelve(N) {
  const E = nuevo(N, { centro: [0, 4, PZ0], area: 13, rapido: [[1.1, 1.95]] }), dur = 3.36, bo = await bodega(E), P = pila(), C = cajas(E, P.length, TAM), ta = tarimas(E), R = azar(23), R0 = P.map(() => R()), co = contacto(E, 6.6, 5, .8); co.position.set(0, .008, PZ0); co.rotation.y = GIRO; const mo = mono(E);
  const po = polvo(E, Array.from({ length: 20 }, (_, i) => { const a = i / 20 * 6.283; return [Math.cos(a) * 4, .3, PZ0 + Math.sin(a) * 3.6, 1.68, 1.9 + R() * 1.5, .34]; })), v = new T.Vector3(), q = new T.Quaternion(), qs = new T.Quaternion(), ej = new T.Vector3();
  const TC = 1.22, TL = 1.68;                                  // TC: se prende todo · TL: se cierra y cae lo que faltaba
  const act = t => { const ce = suave(prog(t, TC + .04, TL)) , s = abre(1 - ce), lu = ease(prog(t, TC, TC + .34)), pi = t > TC && t < TC + .22 ? .55 + .45 * Math.sign(Math.sin(t * 90)) * .5 + .2 : 1; ta.forEach((x, i) => x.pon(s(i)));
    const am = .55 * (1 - prog(t, .9, TC)); // las torres se bambolean encima de uno
    P.forEach((b, i) => { const h = b.iy / NY, inc = am * h * h * (.10 + .30 * Math.sin(t * 5.2 + b.parte * .9)) * .55, reb = t > TL ? .05 * h * Math.exp(-(t - TL) * 9) * Math.cos((t - TL) * 30) : 0; lugar(b, v, s(b.parte) + inc * .5); v.z += inc; v.y -= reb; q.setFromAxisAngle(EJ, GIRO + b.g); let esc = 1;
      if (vendida(b)) { const t0 = TC + .1 + (b.iy - (NY - 5)) * .05 + R0[i] * .05, u = prog(t, t0, t0 + .34); esc = u > 0 ? 1 : .0001; v.y += 7.5 * (1 - u * u); ej.set(R0[i] - .5, .3, R0[(i * 7) % 360] - .5).normalize(); qs.setFromAxisAngle(ej, (1 - u) * 1.6); q.multiply(qs); }
      const g = 1 - suave(prog(t, TC + .02 + h * .34 + R0[i] * .05, TC + .16 + h * .34 + R0[i] * .05)); C.color(i, vendida(b) ? 0 : g, claro(b) * lerp(1.06, .78, g)); C.pon(i, v, q, esc); }); C.listo(); po(t); mo.pon(t, 1.98);
    bo.u.luz.value = lerp(.36, 1.08, lu * pi); bo.u.sat.value = lerp(.2, .5, lu); E.hemi.intensity = lerp(.5, .84, lu * pi); E.luz.intensity = lerp(1.2, 2.05, lu * pi);
    const g = suave(prog(t, .95, 1.75)), h = prog(t, 1.7, dur), [sx, sy] = temblor(t, [[.76, .05, 6], [TL, .11, 8]]); E.mira({ k: lerp(1.72, 1.90, g) + .05 * h, cx: 780, cy: lerp(462, 466, g), dx: lerp(.55, 0, g) + sx, dy: lerp(-3.7, -2.95, g) + sy, dz: lerp(-1.6 - .9 * prog(t, 0, 1), 1.7, g), gx: lerp(.19, 0, g), gz: lerp(-.03, 0, g) + sx * .05 }); };
  return { dur, cuadro: k => E.cuadro(k, act, g => vineta(g)) };
}
// ------------------------------------------------------------ 44,50-46,04 · te toca poner la plata para producirlo: los billetes salen de atras de Gabriel y levantan la pila
function billete() { const f = rev => tela(660, 280, (g, w, h) => { g.fillStyle = '#cfdcb8'; g.fillRect(0, 0, w, h); const q = g.createLinearGradient(0, 0, w, h); q.addColorStop(0, 'rgba(62,120,74,.42)'); q.addColorStop(.5, 'rgba(120,160,120,.10)'); q.addColorStop(1, 'rgba(48,104,64,.46)'); g.fillStyle = q; g.fillRect(0, 0, w, h); g.strokeStyle = '#2c5c3b'; g.lineWidth = 7; g.strokeRect(12, 12, w - 24, h - 24); g.lineWidth = 2; g.strokeRect(24, 24, w - 48, h - 48);
    g.lineWidth = 1.1; g.strokeStyle = 'rgba(63,107,76,.55)'; for (let k = 0; k < 26; k++) { g.beginPath(); for (let x = 30; x <= w - 30; x += 6) { const y = h / 2 + Math.sin(x * .021 + k * .24) * (34 + k * 2.4) * Math.cos(k * .3); x === 30 ? g.moveTo(x, y) : g.lineTo(x, y); } g.stroke(); }
    g.fillStyle = '#cfdac2'; g.beginPath(); g.ellipse(w / 2, h / 2, 88, 104, 0, 0, 7); g.fill(); g.lineWidth = 5; g.strokeStyle = '#2c5c3b'; g.stroke(); g.fillStyle = '#1f4a2d'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `800 ${rev ? 96 : 118}px Playfair`; g.fillText('$', w / 2, h / 2 + 2); g.font = '800 62px Playfair'; for (const [x, y] of [[92, 66], [w - 92, 66], [92, h - 62], [w - 92, h - 62]]) g.fillText('100', x, y); }); return [f(0), f(1)]; }
async function plata(N) {
  const E = nuevo(N, { centro: [0, 4, -13], area: 15, rapido: [[0, 2]], obturador: .5 }), dur = 1.66, bo = await bodega(E), P = pila(), C = cajas(E, P.length, TAM), ta = tarimas(E), R = azar(31), co = contacto(E, 5.2, 5, .8); co.position.set(0, .008, PZ0); co.rotation.y = GIRO; ta.forEach(x => x.pon(0));
  const orden = P.map((b, i) => i).sort((a, b) => (P[a].iy + R() * .9) - (P[b].iy + R() * .9)), sale = new Float32Array(360); orden.forEach((i, k) => sale[i] = .10 + 1.22 * (k / 360) ** .92);
  const NB = 190, [t1, t2] = billete(), AN = 1.02, AL = .44, ms = [0, 1, 2].map(v => { const g = new T.PlaneGeometry(AN, AL, 14, 4), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i); p.setZ(i, [.13 * Math.sin(x * 3.1), .2 * x * x + .06 * y, .10 * Math.sin(x * 5 + y * 3)][v]); } g.computeVertexNormals(); return [t1, t2].map((tx, k) => { const m = new T.InstancedMesh(g, new T.MeshLambertMaterial({ map: tx, side: k ? T.BackSide : T.FrontSide }), NB); m.castShadow = !k; m.frustumCulled = false; E.s.add(m); return m; }); });
  const B = Array.from({ length: NB }, (_, k) => { const j = orden[Math.min(359, Math.floor((k + .5) / NB * 360))], b = P[j], f = lugar(b, new T.Vector3()), lado = k % 2 ? 1 : -1; return { t1: sale[j], du: .52 + R() * .16, a: new T.Vector3(lado * (.55 + R() * 1.0), .15 + R() * 1.1, -4.4 - R() * 1.2), c: new T.Vector3(lado * (2.6 + R() * 2.6), 4.4 + R() * 4.2, -9.5 - R() * 3), f, e: new T.Vector3(R() - .5, R() - .5, R() - .5).normalize(), v: 5 + R() * 8, o: R() * 6.28 }; });
  const M = new T.Matrix4(), q = new T.Quaternion(), v = new T.Vector3(), S = new T.Vector3(), w = new T.Vector3();
  const act = t => { P.forEach((b, i) => { const u = prog(t, sale[i], sale[i] + .15), e = u > 0 ? entra(u) : .0001; lugar(b, v); v.y += (1 - ease(u)) * .5; C.pon(i, v, q.setFromAxisAngle(EJ, GIRO + b.g), Math.max(.0001, e)); C.color(i, 0, claro(b) * (1 + .35 * (1 - prog(t, sale[i], sale[i] + .3)))); }); C.listo();
    B.forEach((b, k) => { const u = (t - (b.t1 - b.du)) / b.du, fu = u > 0 && u < 1; const x = lim(u), a = (1 - x) * (1 - x), c = 2 * x * (1 - x), d = x * x; v.set(0, 0, 0).addScaledVector(b.a, a).addScaledVector(b.c, c).addScaledVector(b.f, d); q.setFromAxisAngle(b.e, b.o + b.v * u); const e = fu ? Math.min(1, u * 9) * (1 - prog(u, .88, 1) * .75) : .0001; S.set(e, e, e); M.compose(v, q, S); for (let g = 0; g < 3; g++) for (const m of ms[g]) m.setMatrixAt(k, g === k % 3 ? M : M0); }); ms.flat().forEach(m => m.instanceMatrix.needsUpdate = true);
    const [sx, sy] = temblor(t, [[1.36, .06, 8]]), p = suave(t / dur); E.mira({ k: lerp(1.80, 1.92, p), cx: 780, cy: 466, dx: sx, dy: -2.7 + sy, dz: 1.6, gz: 0 }); };
  const M0 = new T.Matrix4().makeScale(0, 0, 0); return { dur, cuadro: k => E.cuadro(k, act, g => vineta(g)) };
}
export default async ({ N, op }) => ({ prueba, caos, doce, parte, vuelve, plata })[op](N);
