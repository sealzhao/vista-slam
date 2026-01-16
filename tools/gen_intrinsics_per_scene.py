#!/usr/bin/env python3
import os, glob
from PIL import Image

BASE = "datasets/tumrgbd"
BASE_FX_REF = 525.0  # 基准焦距（可按实际标定替换）
REF_W = 640.0

for d in sorted(glob.glob(os.path.join(BASE, "rgbd_dataset_freiburg1_*"))):
    if not os.path.isdir(d):
        continue
    rgb_dir = os.path.join(d, "rgb")
    # 找首张图片以读取分辨率
    imgs = []
    for ext in ("*.png","*.PNG","*.jpg","*.jpeg","*.bmp"):
        imgs.extend(sorted(glob.glob(os.path.join(rgb_dir, ext))))
    if not imgs:
        print("no images:", rgb_dir)
        continue
    W, H = Image.open(imgs[0]).size
    fx = BASE_FX_REF * (W / REF_W)
    fy = fx
    cx = W / 2.0
    cy = H / 2.0
    out = os.path.join(d, "intrinsics.txt")
    # 写入 3x3 相机矩阵（每行三列），不要放 depth scale 在同一文件中
    with open(out, "w") as f:
        f.write(f"{fx:.6f} 0.0 {cx:.6f}\n")
        f.write(f"0.0 {fy:.6f} {cy:.6f}\n")
        f.write("0.0 0.0 1.0\n")
    print("wrote", out, " WxH=", W, "x", H, " fx=", fx)