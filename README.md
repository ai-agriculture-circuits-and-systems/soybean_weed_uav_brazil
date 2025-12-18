# Brazilian Soybean Weed UAV Dataset

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/) 
[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](#changelog)

High-resolution UAV-collected imagery for soybean crop, soil, and weed classification in agricultural fields. Suitable for object detection and classification tasks in precision agriculture applications.

- Project page: `https://prod-dcd-datasets-cache-zipfiles.s3.eu-west-1.amazonaws.com/3fmjm7ncc6-2.zip`

## TL;DR
- Task: detection, classification
- Modality: RGB 
- Platform: UAV (Unmanned Aerial Vehicle)
- Real/Synthetic: real
- Images: Soybeans 7,376; Soils 3,249; Grasses 3,520; Broadleaves 1,191 (Total: 15,336)
- Resolution: 512×512 pixels
- Annotations: per-image CSV (x, y, width, height) and JSON (COCO format)
- License: CC BY 4.0 (see License)
- Citation: see below

## Table of contents
- [Download](#download)
- [Dataset structure](#dataset-structure)
- [Sample images](#sample-images)
- [Annotation schema](#annotation-schema)
- [Stats and splits](#stats-and-splits)
- [Quick start](#quick-start)
- [Evaluation and baselines](#evaluation-and-baselines)
- [Datasheet (data card)](#datasheet-data-card)
- [Known issues and caveats](#known-issues-and-caveats)
- [License](#license)
- [Citation](#citation)
- [Changelog](#changelog)
- [Contact](#contact)

## Download
- Original dataset: `https://prod-dcd-datasets-cache-zipfiles.s3.eu-west-1.amazonaws.com/3fmjm7ncc6-2.zip`
- This repo hosts structure and conversion scripts only; place the downloaded folders under this directory.
- Local license file: see `LICENSE` (Creative Commons Attribution 4.0).

## Dataset structure
```
soybean_weed_uav_brazil/
├── soybeans/
│   ├── csv/                      # CSV per image
│   ├── json/                     # JSON per image
│   ├── images/                   # TIFF images
│   ├── labelmap.json
│   └── sets/                     # train.txt / val.txt / test.txt (plus all.txt, train_val.txt)
├── soils/
│   ├── csv/
│   ├── json/
│   ├── images/
│   ├── labelmap.json
│   └── sets/
├── grasses/
│   ├── csv/
│   ├── json/
│   ├── images/
│   ├── labelmap.json
│   └── sets/
├── broadleaves/
│   ├── csv/
│   ├── json/
│   ├── images/
│   ├── labelmap.json
│   └── sets/
├── annotations/                  # COCO JSON output (generated)
├── scripts/
│   ├── convert_to_coco.py        # conversion utility
│   ├── json_to_csv.py            # JSON to CSV converter
│   └── create_splits.py         # dataset split generator
├── LICENSE
├── README.md
└── requirements.txt
```
- Splits: `sets/train.txt`, `sets/val.txt`, `sets/test.txt` (and also `all.txt`, `train_val.txt`) list image basenames (no extension). If missing, all images are used.

## Sample images

Below are example images for each category in this dataset. Paths are relative to this README location.

<table>
  <tr>
    <th>Category</th>
    <th>Sample</th>
  </tr>
  <tr>
    <td><strong>Soybean</strong></td>
    <td>
      <img src="soybeans/images/19.tif" alt="Soybean example" width="260"/>
      <div align="center"><code>soybeans/images/19.tif</code></div>
    </td>
  </tr>
  <tr>
    <td><strong>Soil</strong></td>
    <td>
      <img src="soils/images/19.tif" alt="Soil example" width="260"/>
      <div align="center"><code>soils/images/19.tif</code></div>
    </td>
  </tr>
  <tr>
    <td><strong>Grass</strong></td>
    <td>
      <img src="grasses/images/19.tif" alt="Grass example" width="260"/>
      <div align="center"><code>grasses/images/19.tif</code></div>
    </td>
  </tr>
  <tr>
    <td><strong>Broadleaf</strong></td>
    <td>
      <img src="broadleaves/images/19.tif" alt="Broadleaf example" width="260"/>
      <div align="center"><code>broadleaves/images/19.tif</code></div>
    </td>
  </tr>
</table>

## Annotation schema
- CSV per-image schemas (stored under each category's `csv/` folder):
  - Columns include `x, y, width, height` (bounding box coordinates in pixels).
  - Each image typically has a single annotation covering the entire image (512×512).
- COCO-style (generated):
```json
{
  "info": {"year": 2025, "version": "1.0.0", "description": "Brazilian Soybean Weed UAV <category> <split>", "url": "https://prod-dcd-datasets-cache-zipfiles.s3.eu-west-1.amazonaws.com/3fmjm7ncc6-2.zip"},
  "images": [{"id": 1, "file_name": "soybeans/images/19.tif", "width": 512, "height": 512}],
  "categories": [{"id": 1, "name": "soybean", "supercategory": "soybean_weed"}],
  "annotations": [{"id": 1, "image_id": 1, "category_id": 1, "bbox": [0, 0, 512, 512], "area": 262144, "iscrowd": 0}]
}
```

- Label maps: each category folder includes a `labelmap.json` for original IDs. In combined mode, categories are assigned as: `soybean=1`, `soil=2`, `grass=3`, `broadleaf=4`.

## Stats and splits
- **Soybeans**: 7,376 images (train: 5,163, val: 1,106, test: 1,107)
- **Soils**: 3,249 images (train: 2,274, val: 487, test: 488)
- **Grasses**: 3,520 images (train: 2,464, val: 528, test: 528)
- **Broadleaves**: 1,191 images (train: 833, val: 178, test: 180)
- **Total**: 15,336 images
- Splits provided via `sets/*.txt`. You may define your own splits by editing those files.

## Quick start
Python (COCO):
```python
from pycocotools.coco import COCO
coco = COCO("annotations/soybeans_instances_train.json")
img_ids = coco.getImgIds()
img = coco.loadImgs(img_ids[0])[0]
ann_ids = coco.getAnnIds(imgIds=img['id'])
anns = coco.loadAnns(ann_ids)
```

Convert CSV to COCO JSON:
```bash
python scripts/convert_to_coco.py --root . --out annotations --categories soybeans soils grasses broadleaves --splits train val test --combined
```

Generate CSV files from JSON:
```bash
python scripts/json_to_csv.py
```

Create dataset splits:
```bash
python scripts/create_splits.py
```

Dependencies:
```bash
python -m pip install -r requirements.txt
```

Optional for the COCO API example:
```bash
python -m pip install pycocotools
```

## Evaluation and baselines
- Metric: mAP@[.50:.95] for detection; accuracy for classification tasks.
- Baseline results: TBD (to be updated with reference implementations).

## Datasheet (data card)
- **Motivation**: Soybean crop and weed detection/classification for precision agriculture applications using UAV imagery.
- **Composition**: High-resolution RGB images (512×512) collected by UAVs in Brazilian agricultural fields, organized into 4 categories: soybean crops, soil background, grass weeds, and broadleaf weeds.
- **Collection process**: Images collected using UAV platforms in Brazil. Each image is annotated with a bounding box covering the entire image, indicating the category.
- **Preprocessing**: Images are provided in TIFF format at 512×512 resolution. No additional preprocessing required.
- **Distribution**: Dataset available via download link. This repo provides standardized structure and conversion scripts.
- **Maintenance**: Community contributions via issue tracker.

## Known issues and caveats
- Image format is TIFF (`.tif`), which may require appropriate image loading libraries.
- Each image typically contains a single annotation covering the entire image (full-image classification approach).
- Coordinates are in pixel units with origin at the image top-left. Ensure downstream tooling expects absolute COCO boxes.
- The dataset uses a classification-style annotation approach where each image belongs to a single category.

## License
- Creative Commons Attribution 4.0 (`LICENSE`). Check the original dataset terms and cite appropriately.

## Citation
If you use this dataset, please cite:

```bibtex
@dataset{soybean_weed_uav_brazil_2025,
  title={Brazilian Soybean Weed UAV Dataset},
  author={Dataset Contributors},
  year={2025},
  url={https://prod-dcd-datasets-cache-zipfiles.s3.eu-west-1.amazonaws.com/3fmjm7ncc6-2.zip},
  license={CC BY 4.0}
}
```

## Changelog
- V1.0.0: initial standardized structure and COCO conversion utility

## Contact
- Maintainers: Open to contributions via issue tracker.
- Original authors: See dataset source for attribution.
- Source: `https://prod-dcd-datasets-cache-zipfiles.s3.eu-west-1.amazonaws.com/3fmjm7ncc6-2.zip`
