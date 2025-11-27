import os
import random
import shutil

IMAGES_DIR = 'exdark_car/images'
LABELS_DIR = 'exdark_car/labels'
OUT_DIR = 'exdark_car'   # For train.txt and val.txt

# Make subdirs for YOLO:
TRAIN_IMG = os.path.join(OUT_DIR, 'images/train')
VAL_IMG = os.path.join(OUT_DIR, 'images/val')
TRAIN_LBL = os.path.join(OUT_DIR, 'labels/train')
VAL_LBL = os.path.join(OUT_DIR, 'labels/val')
os.makedirs(TRAIN_IMG, exist_ok=True)
os.makedirs(VAL_IMG, exist_ok=True)
os.makedirs(TRAIN_LBL, exist_ok=True)
os.makedirs(VAL_LBL, exist_ok=True)

img_files = [f for f in os.listdir(IMAGES_DIR) if f.endswith('.jpg')]
random.shuffle(img_files)
split = int(0.8 * len(img_files))  # 80% train, 20% val

for i, f in enumerate(img_files):
    src_img = os.path.join(IMAGES_DIR, f)
    src_lbl = os.path.join(LABELS_DIR, f.replace('.jpg', '.txt'))
    if i < split:
        shutil.copy(src_img, os.path.join(TRAIN_IMG, f))
        shutil.copy(src_lbl, os.path.join(TRAIN_LBL, f.replace('.jpg', '.txt')))
    else:
        shutil.copy(src_img, os.path.join(VAL_IMG, f))
        shutil.copy(src_lbl, os.path.join(VAL_LBL, f.replace('.jpg', '.txt')))

print(f"Train imgs: {split}, Val imgs: {len(img_files)-split}")