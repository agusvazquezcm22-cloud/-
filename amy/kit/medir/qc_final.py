"""Control final de un video terminado: ficha técnica, volumen, y transcripción de lo que quedó contra el guion.
uso: qc_final.py video palabras.json modelo_whisper [parte/partes]
  - ficha: tamaño, cuadros por segundo, duración, códecs, peso
  - volumen: LUFS integrado y pico real (ebur128)
  - voz: Whisper en trozos de 13 s cada 12 s, sin texto de ayuda; se quedan las palabras a más de 0,5 s de los bordes; se comparan
    en orden con las palabras del montaje. «1/2» y «2/2» reparten los trozos entre dos procesos."""
import sys, json, subprocess, difflib, unicodedata, re, numpy as np
vid, pal, modelo = sys.argv[1:4]; pa, pn = map(int, sys.argv[4].split("/")) if len(sys.argv) > 4 else (1, 1)
if pa == 1:
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", vid], capture_output=True, text=True, check=True).stdout)
    for s in j["streams"]: print({k: s.get(k) for k in ("codec_name", "width", "height", "r_frame_rate", "nb_frames", "pix_fmt", "color_space", "sample_rate", "channels", "duration") if s.get(k)})
    print("peso %.1f MB | %.1f Mbps | dura %.2f s" % (int(j["format"]["size"]) / 1e6, int(j["format"]["bit_rate"]) / 1e6, float(j["format"]["duration"])))
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", vid, "-map", "0:a:0", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    f = r[r.rfind("Summary"):]; print("volumen: I", re.search(r"I:\s+(-?[\d.]+) LUFS", f).group(1), "LUFS | LRA", re.search(r"LRA:\s+(-?[\d.]+)", f).group(1), "| pico", re.search(r"Peak:\s+(-?[\d.]+)", f).group(1), "dBFS")
import torch, whisper
torch.set_num_threads(max(1, 4 // pn)); m = whisper.load_model(modelo, device="cpu")
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", vid, "-map", "0:a:0", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
dur = len(a) / 16000; W = []; ini = np.arange(0, dur, 12.0); mio = [i for i in range(len(ini)) if i * pn // len(ini) == pa - 1]
for i in mio:
    t = ini[i]; r = m.transcribe(a[int(t * 16000):int((t + 13) * 16000)], language="es", word_timestamps=True, condition_on_previous_text=False, temperature=0.0, fp16=False)
    for s in r["segments"]:
        for w in s["words"]:
            c = (w["start"] + w["end"]) / 2
            if (c >= 0.5 or t == 0) and c < 12.5: W.append((round(t + w["start"], 2), w["word"].strip()))
W.sort(); n = lambda w: re.sub(r"[^a-z0-9%]", "", "".join(c for c in unicodedata.normalize("NFD", w.lower()) if unicodedata.category(c) != "Mn"))
t0, t1 = ini[mio[0]] + (0.5 if mio[0] else 0), min(ini[mio[-1]] + 12.5, dur)
G = [(q["s"], q["w"]) for q in json.load(open(pal))["palabras"] if t0 <= (q["s"] + q["e"]) / 2 < t1]; x, y = [n(q[1]) for q in G], [n(q[1]) for q in W]
sm = difflib.SequenceMatcher(None, x, y, autojunk=False); ig = sum(b.size for b in sm.get_matching_blocks()); print(f"voz {t0:.0f}-{t1:.0f} s: {len(x)} palabras del guion, {ig} iguales")
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op != "equal": print("  %7.2f s  guion «%s»  oído «%s»" % (G[min(i1, len(G) - 1)][0], " ".join(q[1] for q in G[i1:i2]), " ".join(q[1] for q in W[j1:j2])))
