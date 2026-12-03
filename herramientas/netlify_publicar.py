#!/usr/bin/env python3
"""Publica archivos nuevos en la web de revisión de NXT (nxt-revision.netlify.app) SIN rearmar el sitio entero.
Uso: python3 -I netlify_publicar.py <carpeta_con_archivos_nuevos> "<título del deploy>" [--seco]

Método: deploy por lista de archivos (digest) de la API de Netlify.
  1. Lee la lista completa de archivos del deploy publicado (ruta + sha1).
  2. Le suma o reemplaza los archivos de la carpeta local (misma ruta relativa que en la web).
  3. Crea el deploy con esa lista completa: Netlify pide solo los sha1 que no tiene y se suben solo esos.
Así el resto de la web (todos los clientes) queda igual. El token lo pone el proxy (no hay variable)."""
import sys, os, json, hashlib, subprocess, time, urllib.parse

SITIO = "nxt-revision.netlify.app"
API = "https://api.netlify.com/api/v1"


def curl(metodo, url, cuerpo=None, archivo=None, tipo="application/json"):
    cmd = ["curl", "-sS", "--max-time", "600", "-X", metodo, "-w", "\n%{http_code}", url]
    if cuerpo is not None: cmd += ["-H", "Content-Type: application/json", "--data-binary", json.dumps(cuerpo)]
    if archivo is not None: cmd += ["-H", f"Content-Type: {tipo}", "--data-binary", "@" + archivo]
    r = subprocess.run(cmd, capture_output=True, text=True)
    txt, _, code = r.stdout.rpartition("\n")
    code = int(code or 0)
    try: data = json.loads(txt) if txt.strip() else None
    except json.JSONDecodeError: data = txt
    if code >= 400 or r.returncode: raise SystemExit(f"{metodo} {url} -> {code} {r.stderr.strip()} {str(data)[:400]}")
    return data


def sha1(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()


def main():
    carpeta, titulo = sys.argv[1], sys.argv[2]; seco = "--seco" in sys.argv
    site = curl("GET", f"{API}/sites/{SITIO}")
    sid, pub = site["id"], (site.get("published_deploy") or {}).get("id")
    print("sitio", site["name"], sid, "| deploy publicado", pub)
    dep = curl("GET", f"{API}/deploys/{pub}")
    funcs = dep.get("available_functions") or []
    if funcs: raise SystemExit(f"el deploy publicado tiene funciones {funcs}: este script no las conserva, no publico")
    actuales = curl("GET", f"{API}/sites/{sid}/files")
    lista = {f["path"]: f["sha"] for f in actuales}
    print("archivos en la web hoy:", len(lista))
    nuevos = {}
    for raiz, _, fs in os.walk(carpeta):
        for f in fs:
            p = os.path.join(raiz, f); ruta = "/" + os.path.relpath(p, carpeta).replace(os.sep, "/")
            nuevos[ruta] = (sha1(p), p)
    for ruta, (s, _) in sorted(nuevos.items()):
        print(("reemplaza " if ruta in lista else "agrega   ") + ruta, ("(igual, sin cambios)" if lista.get(ruta) == s else ""))
    digest = dict(lista); digest.update({r: s for r, (s, _) in nuevos.items()})
    print("archivos en el deploy nuevo:", len(digest), "(antes %d)" % len(lista))
    if seco: print("modo seco: no publico"); return
    q = urllib.parse.urlencode({"title": titulo})
    nd = curl("POST", f"{API}/sites/{sid}/deploys?{q}", cuerpo={"files": digest})
    did, req = nd["id"], set(nd.get("required") or [])
    print("deploy nuevo", did, "| Netlify pide subir", len(req), "archivo(s)")
    por_sha = {}
    for r, (s, p) in nuevos.items(): por_sha.setdefault(s, []).append((r, p))
    falta = req - set(por_sha)
    if falta: raise SystemExit(f"Netlify pide archivos que no tengo: {sorted(falta)[:5]} (el deploy {did} queda sin publicar)")
    for s in req:
        for r, p in por_sha[s]:
            curl("PUT", f"{API}/deploys/{did}/files{urllib.parse.quote(r)}", archivo=p, tipo="application/octet-stream")
            print("subido", r, os.path.getsize(p), "bytes")
    for _ in range(120):
        st = curl("GET", f"{API}/deploys/{did}")
        if st["state"] in ("ready", "error"): break
        time.sleep(3)
    print("estado final:", st["state"], st.get("error_message") or "", "| publicado:", st.get("published_at"))
    print("deploy:", st.get("admin_url", ""), st.get("deploy_ssl_url", ""))


if __name__ == "__main__":
    main()
