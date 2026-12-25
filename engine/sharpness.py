"""Sharpness measurement: Laplacian variance + Tenengrad on sampled frames (PIL/numpy, no cv2).
Usage: python3 cli.py sharpness output/test_v4.mp4 output/test_v5.mp4"""
import subprocess, io
import numpy as np
from PIL import Image

def measure(path, times=(0.5, 2.0, 4.0, 6.0, 8.0)):
    laps, tens, size = [], [], None
    for t in times:
        p = subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',path,
                            '-frames:v','1','-f','image2pipe','-vcodec','png','-'],
                           capture_output=True)
        if not p.stdout: continue
        im = Image.open(io.BytesIO(p.stdout)).convert('L')
        size = im.size
        a = np.asarray(im, dtype=np.float64)
        lap = -4*a[1:-1,1:-1] + a[:-2,1:-1] + a[2:,1:-1] + a[1:-1,:-2] + a[1:-1,2:]
        gx = a[1:-1,2:] - a[1:-1,:-2]; gy = a[2:,1:-1] - a[:-2,1:-1]
        laps.append(lap.var()); tens.append((gx*gx + gy*gy).mean())
    return dict(laplacian_var=float(np.mean(laps)), tenengrad=float(np.mean(tens)),
                frames=len(laps), width=size[0], height=size[1])
