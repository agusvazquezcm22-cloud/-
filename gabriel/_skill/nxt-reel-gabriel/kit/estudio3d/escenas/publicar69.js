// El celular listo para publicar el anuncio... y la carta de "Perdón" (sin tachar) le cae encima antes de tocar el boton.
import { T, estudio, tela, foto, papel, X, Y, lim, ease, suave, lerp, prog, entra } from '/estudio.js';
import { telefono } from '/escenas/chat69.js'; import { hojaPerdon } from '/escenas/carta69.js';
export default async ({ N }) => {
  const E = estudio({ N, desde: [-7, 10, 15], radio: 2.6, rapido: [[0, .2], [.6, 1.15]] }), { s, c, D } = E, dur = 2.5, W = 1260, H = Math.round(1260 * 17.7 / 8.4), F = (t, p = 600) => `${p} ${t}px "Inter Display"`;
  const im = await new Promise(ok => { const i = new Image(); i.onload = () => ok(i); i.src = '/x/v69/tex/anuncio.jpg'; });
  const tex = tela(W, H, g => {
    g.fillStyle = '#fff'; g.fillRect(0, 0, W, H); g.textBaseline = 'middle'; g.fillStyle = '#111114'; g.font = F(66, 700); g.textAlign = 'center'; g.fillText('Nueva publicación', W / 2, 250); g.strokeStyle = '#111114'; g.lineWidth = 9; g.lineCap = 'round'; g.beginPath(); g.moveTo(76, 226); g.lineTo(122, 272); g.moveTo(122, 226); g.lineTo(76, 272); g.stroke(); g.fillStyle = '#e4e4e8'; g.fillRect(0, 336, W, 3);
    const h = 1010, r = Math.max(W / im.width, h / im.height); g.save(); g.beginPath(); g.rect(0, 339, W, h); g.clip(); g.drawImage(im, W / 2 - im.width * r / 2, 339 + h / 2 - im.height * r / 2, im.width * r, im.height * r); g.restore();
    g.fillStyle = '#2f7cf6'; g.beginPath(); g.roundRect(70, 1440, W - 140, 200, 52); g.fill(); g.fillStyle = '#fff'; g.font = F(92, 700); g.fillText('Publicar', W / 2, 1544); g.fillStyle = '#d9d9de'; for (let i = 0; i < 4; i++) g.fillRect(80, 1740 + i * 90, 860 - i * 130, 26);
  });
  const tel = telefono(E, tex), H1 = hojaPerdon(9.3); s.add(H1);
  const act = t => {
    const a = entra(prog(t, -.16, .26)), g = t > .98 ? Math.exp(-(t - .98) * 11) * Math.sin((t - .98) * 40) : 0; tel.position.set(0, lerp(-5.2, -.98, a) - Math.abs(g) * .12, -.3 - Math.max(0, g) * .3); tel.rotation.set(-.04 + g * .03, lerp(-.3, .07, a) - .05 * t, lerp(-.05, 0, a) + g * .012);
    const p = prog(t, .62, .98), e = p * p * (1.6 - .6 * p); H1.visible = p > 0; H1.position.set(lerp(2.6, .1, e), lerp(9.5, 3.05, e), lerp(8.5, .62, e)); H1.rotation.set(lerp(.9, .015, e) + g * .06, lerp(-.7, .03, e), lerp(-.55, -.075, e) + g * .035); const k = 1 + .045 * suave(t / dur); c.position.set(0, .1, D / k); c.lookAt(0, 0, 0);
  };
  return { dur, cuadro: k => E.cuadro(k, act) };
};
