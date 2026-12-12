"""Score readings against sealed answers. Usage: score.py <set-name> <image-name> <readings.json>"""
import json, sys, os, statistics, math
base = os.path.join(os.path.dirname(__file__), sys.argv[1])
answers = json.load(open(f'{base}/answers.json'))[sys.argv[2]]
readings = json.load(open(sys.argv[3]))
errs, dxs, dys = [], [], []
for k in sorted(answers, key=int):
    ax, ay = answers[k]; rx, ry = readings[k]
    dx, dy = rx - ax, ry - ay
    e = math.hypot(dx, dy)
    errs.append(e); dxs.append(dx); dys.append(dy)
    print(f'marker {k}: dx {dx:+.1f} dy {dy:+.1f} err {e:.2f}px')
print(f'median {statistics.median(errs):.2f}px  max {max(errs):.2f}px  mean dx {statistics.mean(dxs):+.2f}  mean dy {statistics.mean(dys):+.2f}')
