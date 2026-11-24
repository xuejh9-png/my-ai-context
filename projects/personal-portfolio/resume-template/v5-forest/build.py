from pathlib import Path
import argparse
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from weasyprint import HTML

ROOT = Path(__file__).resolve().parent

def texture():
    rng = np.random.default_rng(24)
    H, B = 3450, 650
    Y, X = np.mgrid[0:H, 0:B]
    X, Y = X / (B - 1), Y / (H - 1)
    def noise(sz):
        a = rng.normal(0, 1, sz).astype('float32')
        return cv2.resize(a, (B, H), interpolation=cv2.INTER_CUBIC)
    large = noise((16, 5))
    medium = noise((110, 20))
    fine = rng.normal(0, 1, (H, B))
    fib = noise((H // 3, B // 2))
    light = 4.3*np.exp(-((X-.18)**2/.38+(Y-.14)**2/.36))-3.2*Y+1.9*large+1.0*medium+1.45*fine+.5*fib
    edge = np.exp(-np.minimum(X,1-X)*28)*1.6+np.exp(-np.minimum(Y,1-Y)*43)*1.2
    arr = np.array([24,57,48.])+light[...,None]+edge[...,None]*np.array([1.8,.8,.3])
    Image.fromarray(np.clip(arr,0,255).astype('uint8')).save(ROOT/'matte_green.jpg',quality=94,subsampling=0)

def portrait(path):
    dst = ROOT/'portrait_green.png'
    if path:
        with Image.open(path) as im:
            ImageOps.fit(im.convert('RGB'), (295,413), method=Image.Resampling.LANCZOS).save(dst)
    elif not dst.exists():
        im = Image.new('RGB', (295,413), '#9da69a')
        d = ImageDraw.Draw(im)
        d.ellipse((92,74,203,185), fill='#d4d8d1')
        d.ellipse((35,205,260,465), fill='#d4d8d1')
        im.save(dst)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--photo', type=Path, help='Local portrait already prepared with sage-grey background')
    ap.add_argument('--output', type=Path, default=ROOT/'resume.pdf')
    args = ap.parse_args()
    texture()
    portrait(args.photo)
    HTML(filename=str(ROOT/'resume.html')).write_pdf(str(args.output))
    print(args.output)

if __name__ == '__main__':
    main()
