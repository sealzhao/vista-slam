#!/usr/bin/env python3
import subprocess, os, glob, sys

BASE = "datasets/tumrgbd"
CFG = "configs/tumrgbd.yaml"
OUT_ROOT = "output/tumrgbd"
os.makedirs(OUT_ROOT, exist_ok=True)

for d in sorted(glob.glob(os.path.join(BASE, "rgbd_dataset_freiburg1_*"))):
    if not os.path.isdir(d): continue
    scene = os.path.basename(d).replace("rgbd_dataset_freiburg1_", "")
    imgs = os.path.join(d, "rgb", "*.png")
    out = os.path.join(OUT_ROOT, scene)
    os.makedirs(out, exist_ok=True)
    cmd = [sys.executable, "run.py", "--config", CFG, "--images", imgs, "--output", out]
    print("Running:", " ".join(cmd))
    subprocess.check_call(cmd)