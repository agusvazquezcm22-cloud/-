"""Textos de los reels de Amy (subtítulos, títulos, números) y los sonidos que van con ellos.
Arma el JSON que lee amy_render.py y la lista de eventos de amy_sonidos.py.

Estilo minimalista (pedido de Amy): Montserrat Light blanca; la palabra clave en SemiBold verde de marca.
Contra el «parece IA»: pocas claves en verde (≈1 cada 5-7 s) y clic solo en esas."""
import json
import amytext as T

VERDE = [188, 205, 157]
TR = -0.07


class Textos:
    def __init__(self, tm, fuentes, ts=52.5, base=1081, sombra_fuerte=False):
        """tm(t) -> cuadro de salida. fuentes: {"light": ruta, "semibold": ruta}."""
        self.tm, self.FU, self.TS, self.BASE = tm, fuentes, ts, base
        self.subs, self.notas, self.titulos, self.ev = [], [], [], []
        if sombra_fuerte:   # ropa o fondo claro detrás del texto
            self.SH = {"sombra_op": 0.8, "sombra_sigma": 7, "sombra_gan": 3.0, "sombra_dy": 2}
            self.SH2 = {"sombra_op": 0.78, "sombra_sigma": 11, "sombra_gan": 3.0, "sombra_dy": 2}
        else:
            self.SH = {"sombra_op": 0.55, "sombra_sigma": 5, "sombra_dy": 2}
            self.SH2 = {"sombra_op": 0.5, "sombra_sigma": 9, "sombra_dy": 2}

    def adv(self, t, fu, tam):
        return T.line_alpha(t, self.FU[fu], tam, TR)[1]

    def cap(self, t0, t1, partes, base=None, clic=True):
        """Subtítulo. partes: texto, o lista [(texto, es_clave)] para meter una clave verde en la línea."""
        base = base or self.BASE; f0, f1 = self.tm(t0), self.tm(t1)
        if f1 <= f0: return
        if isinstance(partes, str):
            self.subs.append({"f0": f0, "f1": f1, "texto": partes, "base": base}); return
        ws = [self.adv(t, "semibold" if k else "light", self.TS) for t, k in partes]
        x = 540 - (sum(ws) + TR * self.TS * (len(partes) - 1)) / 2
        for (t, k), w in zip(partes, ws):
            self.notas.append({"f0": f0, "f1": f1, "estilo": "clave" if k else "sub_parte",
                               "lineas": [dict(texto=t, fuente="semibold" if k else "light", tam=self.TS, tracking=TR, x=round(x, 1), base=base)]})
            x += w + TR * self.TS
        if clic and any(k for _, k in partes): self.ev.append({"f": f0, "tipo": "clave"})

    def titulo(self, t0, t1, lineas, tam=92, base=1090, clic=True, centrado=False):
        """Título de 2-3 líneas alineadas a la izquierda (bloque centrado). lineas: [(texto, es_clave, t_aparece|None, tam|None)]."""
        w = max(self.adv(t, "semibold" if k else "light", tz or tam) for t, k, _, tz in lineas)
        x = round(540 - w / 2, 1); out = []; y = base
        for i, (t, k, tv, tz) in enumerate(lineas):
            z = tz or tam
            if i: y += round(0.9 * z) if z == tam else 76
            d = dict(texto=t, fuente="semibold" if k else "light", tam=z, tracking=TR, base=y,
                     estilo="titulo_clave" if k else "titulo_fino")
            if centrado: d.update(x=540, alinear="center")
            else: d["x"] = x
            if tv is not None: d["f_ver"] = self.tm(tv)
            if k and clic: self.ev.append({"f": self.tm(tv if tv is not None else t0), "tipo": "clave"})
            out.append(d)
        self.titulos.append({"f0": self.tm(t0), "f1": self.tm(t1), "lineas": out})

    def titulo_linea(self, t0, t1, partes, tam=110, base=1090, clic=True):
        """Título de una sola línea centrada que mezcla Light blanca y SemiBold verde. partes: [(texto, es_clave, t_aparece|None)]."""
        ws = [self.adv(t, "semibold" if k else "light", tam) for t, k, _ in partes]
        x = 540 - (sum(ws) + TR * tam * (len(partes) - 1)) / 2; out = []
        for (t, k, tv), w in zip(partes, ws):
            d = dict(texto=t, fuente="semibold" if k else "light", tam=tam, tracking=TR, x=round(x, 1), base=base,
                     estilo="titulo_clave" if k else "titulo_fino")
            if tv is not None: d["f_ver"] = self.tm(tv)
            if k and clic: self.ev.append({"f": self.tm(tv if tv is not None else t0), "tipo": "clave"})
            out.append(d); x += w + TR * tam
        self.titulos.append({"f0": self.tm(t0), "f1": self.tm(t1), "lineas": out})

    def numero(self, t0, t1, txt, base=985, clic=True):
        """Número grande en verde cuando Amy enumera."""
        self.titulos.append({"f0": self.tm(t0), "f1": self.tm(t1), "lineas": [dict(
            texto=txt, fuente="semibold", tam=250, tracking=0, x=round(540 - self.adv(txt, "semibold", 250) / 2, 1), base=base, estilo="titulo_clave")]})
        if clic: self.ev.append({"f": self.tm(t0), "tipo": "clave"})

    def evento(self, f, tipo):
        self.ev.append({"f": int(f), "tipo": tipo})

    def guardar(self, video, salida, proyecto, eventos, niveles=None):
        P = {"video": video, "salida": salida, "limpiar_original": False, "fuentes": self.FU,
             "estilo": {"subtitulo": {"fuente": "light", "tam": self.TS, "tracking": TR, "x_centro": 540, "base": self.BASE, **self.SH},
                        "sub_parte": self.SH, "clave": {"color": VERDE, **self.SH},
                        "titulo_fino": self.SH2, "titulo_clave": {"color": VERDE, **self.SH2}},
             "subtitulos": self.subs, "titulos": self.titulos, "notas": self.notas}
        json.dump(P, open(proyecto, "w"), ensure_ascii=False, indent=1)
        E = {"fps": 30, "eventos": sorted(self.ev, key=lambda e: e["f"])}
        if niveles: E["niveles"] = niveles
        json.dump(E, open(eventos, "w"))
        return P, E
