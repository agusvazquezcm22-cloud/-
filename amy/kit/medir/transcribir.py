#!/usr/bin/env python3
"""Transcripción con tiempos por palabra (Whisper medium, español), un JSON por archivo.
Uso: python3 -I transcribir.py <modelo.pt> <carpeta_salida> <archivo> [archivo ...]
JSON: {"text", "segs": [{"s","e","t"}], "words": [{"w","s","e","p"}]}"""
import sys, os, json, warnings; warnings.filterwarnings("ignore")
import torch, whisper
mod, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
torch.set_num_threads(int(os.environ.get("HILOS", "4")))
m = whisper.load_model(mod, device="cpu")
for f in sys.argv[3:]:
    r = m.transcribe(f, language="es", word_timestamps=True, condition_on_previous_text=False, fp16=False, temperature=0.0)
    ws = [{"w": w["word"], "s": round(float(w["start"]), 3), "e": round(float(w["end"]), 3), "p": round(float(w["probability"]), 3)} for s in r["segments"] for w in s.get("words", [])]
    n = os.path.basename(f).rsplit(".", 1)[0]
    json.dump({"text": r["text"], "segs": [{"s": round(s["start"], 2), "e": round(s["end"], 2), "t": s["text"]} for s in r["segments"]], "words": ws},
              open(f"{out}/{n}.json", "w"), ensure_ascii=False, indent=0)
    print(f"== {n}", flush=True)
    for s in r["segments"]: print(f"  [{s['start']:6.2f} - {s['end']:6.2f}] {s['text'].strip()}", flush=True)
