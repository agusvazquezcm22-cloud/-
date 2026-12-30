#!/usr/bin/env python3
"""Que dijo de verdad: puntua varias versiones de una frase contra el audio (Whisper turbo). La de numero mas alto (menos negativo) es la que mejor encaja.
  python3 cual_dijo.py crudo.mp4 't0-t1|version a|version b|...' ['t0-t1|...']"""
import sys, subprocess, numpy as np, torch, whisper
from whisper.tokenizer import get_tokenizer
torch.set_num_threads(4); src = sys.argv[1]; raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout; A = np.frombuffer(raw, np.float32)
M = whisper.load_model('turbo'); tk = get_tokenizer(M.is_multilingual, num_languages=M.num_languages, language='es', task='transcribe')
for q in sys.argv[2:]:
    t, *V = q.split('|'); a, b = map(float, t.split('-')); x = whisper.pad_or_trim(torch.tensor(A[max(0, int((a - .08) * 16000)):int((b + .10) * 16000)].copy())); mel = whisper.log_mel_spectrogram(x, M.dims.n_mels)[None]
    with torch.no_grad():
        F = M.encoder(mel); R = []
        for v in V:
            ini = list(tk.sot_sequence_including_notimestamps); T = tk.encode(' ' + v.strip()); s = torch.tensor([ini + T + [tk.eot]]); lp = torch.log_softmax(M.decoder(s[:, :-1], F)[0].float(), -1); n = len(ini) - 1; g = lp[torch.arange(n, s.shape[1] - 1), s[0, n + 1:]]; R.append((float(g.sum()), float(g.mean()), v))
    print(t); [print(f'   {s:7.2f}  {m:6.3f}  {v}') for s, m, v in sorted(R, reverse=True)]
