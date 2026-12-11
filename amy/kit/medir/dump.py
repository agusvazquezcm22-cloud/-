"""Vuelca cuadros 540x960 (crudo girado / 4, ya en SDR) de un tramo de un crudo: fr/<clip>_<t>.jpg"""
import sys, subprocess, os
sys.path.insert(0, sys.argv[1])            # kit
import amy_montaje as M
raw, outd, fps = sys.argv[2], sys.argv[3], float(sys.argv[4])
for spec in sys.argv[5:]:
    clip, a, b = spec.split(":"); a, b = float(a), float(b)
    name = os.path.splitext(clip)[0]
    vf = f"fps={fps},scale=540:960:flags=area,{M.TM}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", f"{raw}/{clip}", "-vf", vf,
                    "-q:v", "3", "-start_number", "0", f"{outd}/{name}_%04d.jpg"], check=True)
    n = len([f for f in os.listdir(outd) if f.startswith(name + "_")])
    open(f"{outd}/{name}_info.txt", "w").write(f"{a} {fps} {n}\n")
    print(clip, a, b, n)
