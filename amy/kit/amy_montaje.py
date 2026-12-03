"""Montaje de imagen para los reels de Amy: recorta cada tramo del crudo 4K (HDR del iPhone),
lo pasa a SDR, lo lleva a 1080x1920 a 30 cps y lo encadena en corte seco.

Cada tramo: dict(src, t0, n, crop=(w, x0, y0), speed=1.0)
  - crop en coordenadas del crudo ya girado; el alto es w*16/9.
  - speed < 1 da cámara lenta real (los crudos vienen a 60 cps)."""
import subprocess, numpy as np

W, H, FPS = 1080, 1920, 30
TM = ("zscale=t=linear:npl=140,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=2,"
      "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=saturation=0.9")


def es_hdr(src):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_transfer", "-of", "csv=p=0", src],
                       capture_output=True, text=True)
    return "arib-std-b67" in r.stdout or "smpte2084" in r.stdout


def cuadros(seg):
    """Generador de cuadros BGR 1080x1920 de un tramo."""
    w, x0, y0 = seg["crop"]; h = int(round(w * 16 / 9 / 2)) * 2; sp = seg.get("speed", 1.0)
    vf = f"setpts=(PTS-STARTPTS)/{sp},fps={FPS},crop={w}:{h}:{x0}:{y0},scale={W}:{H}:flags=lanczos"
    vf += "," + TM if seg.get("hdr", es_hdr(seg["src"])) else ",format=yuv420p"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{seg['t0']:.4f}", "-i", seg["src"], "-frames:v", str(seg["n"]), "-vf", vf,
                          "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    last = None
    for _ in range(seg["n"]):
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        last = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(); yield last
    p.stdout.close(); p.wait()


def render(segs, salida, overlay=None, cola=0):
    """Encadena los tramos; overlay(img, f) dibuja encima (p. ej. la tarjeta Seguir); cola = cuadros
    extra congelando el último. Devuelve el número de cuadros."""
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "10", "-pix_fmt", "yuv420p", salida], stdin=subprocess.PIPE)
    f = 0; last = None
    for seg in segs:
        k = 0
        for img in cuadros(seg):
            if overlay: overlay(img, f)
            enc.stdin.write(img.tobytes()); last = img; f += 1; k += 1
        while k < seg["n"]:                      # si el crudo se acaba antes, se sostiene el último cuadro
            img = last.copy()
            if overlay: overlay(img, f)
            enc.stdin.write(img.tobytes()); f += 1; k += 1
    for _ in range(cola):
        img = last.copy()
        if overlay: overlay(img, f)
        enc.stdin.write(img.tobytes()); f += 1
    enc.stdin.close(); enc.wait()
    return f
