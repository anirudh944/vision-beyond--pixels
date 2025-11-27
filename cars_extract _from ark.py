import os
import shutil
import json
from PIL import Image

# Paths — change these as needed
BASE = "Exclusively-Dark-Image-Dataset/ExDark"
IMG_DIR = os.path.join(BASE, "Images")
ANN_DIR = os.path.join(BASE, "Json")
OUT_IMG_DIR = "exdark_car/images"
OUT_LABEL_DIR = "exdark_car/labels"

if not os.path.exists(OUT_IMG_DIR):
    os.makedirs(OUT_IMG_DIR)
if not os.path.exists(OUT_LABEL_DIR):
    os.makedirs(OUT_LABEL_DIR)

def bbox_to_yolo(bbox, img_w, img_h):
    x_center = (bbox["xmin"] + bbox["xmax"]) / 2 / img_w
    y_center = (bbox["ymin"] + bbox["ymax"]) / 2 / img_h
    width = (bbox["xmax"] - bbox["xmin"]) / img_w
    height = (bbox["ymax"] - bbox["ymin"]) / img_h
    return x_center, y_center, width, height

count = 0
for ann_file in os.listdir(ANN_DIR):
    if not ann_file.endswith('.json'): continue
    with open(os.path.join(ANN_DIR, ann_file)) as f:
        data = json.load(f)
    image_path = os.path.join(BASE, data["image"])
    lbls = []
    if not os.path.exists(image_path): continue
    with Image.open(image_path) as img:
        w, h = img.size
        for obj in data.get("objects", []):
            if obj["name"].lower() == "car":  # Only cars
                x, y, bw, bh = bbox_to_yolo(obj["bndbox"], w, h)
                lbls.append(f"0 {x} {y} {bw} {bh}\n")  # Class 0 = car
        # If at least one car is found, copy image and write label file
        if lbls:
            fname = os.path.basename(data["image"])
            shutil.copy(image_path, os.path.join(OUT_IMG_DIR, fname))
            label_file = os.path.join(OUT_LABEL_DIR, os.path.splitext(fname)[0] + ".txt")
            with open(label_file, "w") as f:
                f.writelines(lbls)
            count += 1

print(f"Extracted {count} car images with YOLO labels to {OUT_IMG_DIR}/ and {OUT_LABEL_DIR}/")