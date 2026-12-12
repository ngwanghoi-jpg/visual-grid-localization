"""Generate calibration images with sealed ground-truth answers.
Usage: generate.py <set-name> <seed>
MB must write readings BEFORE opening answers.json (scoring script does the comparison).
"""
import json, random, sys, os
from PIL import Image, ImageDraw, ImageFont

name, seed = sys.argv[1], int(sys.argv[2])
rng = random.Random(seed)
base = os.path.join(os.path.dirname(__file__), name)
os.makedirs(base, exist_ok=True)
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28)

def markers(im, pts, style):
    d = ImageDraw.Draw(im)
    for i, (x, y) in enumerate(pts, 1):
        if style == 'cross':
            d.ellipse([x-9, y-9, x+9, y+9], fill=(30, 30, 40))
            d.line([(x-16, y), (x+16, y)], fill=(200, 60, 90), width=3)
            d.line([(x, y-16), (x, y+16)], fill=(200, 60, 90), width=3)
        elif style == 'ring':
            d.ellipse([x-10, y-10, x+10, y+10], outline=(20, 20, 20), width=3)
            d.ellipse([x-2, y-2, x+2, y+2], fill=(200, 40, 40))
        d.text((x+20, y-14), str(i), fill=(20, 20, 20), font=font)
    return im

answers = {}
# image 1: plain background, cross markers (like vision-check)
pts = [(rng.randint(60, 940), rng.randint(60, 940)) for _ in range(12)]
im = Image.new('RGB', (1000, 1000), (232, 234, 238))
markers(im, pts, 'cross').save(f'{base}/img1-plain.png')
answers['img1-plain'] = {str(i+1): list(p) for i, p in enumerate(pts)}
# image 2: busy background (random soft blobs), ring markers
im = Image.new('RGB', (1000, 1000), (210, 200, 190))
d = ImageDraw.Draw(im)
for _ in range(300):
    x, y, r = rng.randint(0, 1000), rng.randint(0, 1000), rng.randint(20, 90)
    c = tuple(rng.randint(150, 240) for _ in range(3))
    d.ellipse([x-r, y-r, x+r, y+r], fill=c)
pts = [(rng.randint(60, 940), rng.randint(60, 940)) for _ in range(12)]
markers(im, pts, 'ring').save(f'{base}/img2-busy.png')
answers['img2-busy'] = {str(i+1): list(p) for i, p in enumerate(pts)}
# image 3: smaller canvas, cross markers (different scale)
pts = [(rng.randint(40, 600), rng.randint(40, 440)) for _ in range(12)]
im = Image.new('RGB', (640, 480), (225, 230, 235))
markers(im, pts, 'cross').save(f'{base}/img3-small.png')
answers['img3-small'] = {str(i+1): list(p) for i, p in enumerate(pts)}

json.dump(answers, open(f'{base}/answers.json', 'w'), indent=1)
print(f'generated {base}: img1-plain, img2-busy, img3-small (answers sealed)')
