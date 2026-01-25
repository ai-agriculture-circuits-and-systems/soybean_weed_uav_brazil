# Brazilian Soybean Weed UAV Dataset

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-green?logo=creativecommons&logoColor=white)](https://creativecommons.org/licenses/by/4.0/)
[![Version](https://img.shields.io/badge/version-1.0.0-blue?logo=semver&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil)
[![GitHub stars](https://img.shields.io/github/stars/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil?style=flat&logo=github&label=Stars&color=orange&labelColor=orange&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil)
[![GitHub forks](https://img.shields.io/github/forks/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil?style=flat&logo=github&label=Forks&color=yellow&labelColor=yellow&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil)
[![GitHub watchers](https://img.shields.io/github/watchers/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil?style=flat&logo=github&label=Watchers&color=cyan&labelColor=cyan&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil)
[![GitHub issues](https://img.shields.io/github/issues/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil?style=flat&logo=github&label=Issues&color=red&labelColor=red&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil/issues)
[![GitHub pull requests](https://img.shields.io/github/issues-pr/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil?style=flat&logo=github&label=PRs&color=lime&labelColor=lime&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil/pulls)
[![GitHub contributors](https://img.shields.io/github/contributors/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil?style=flat&logo=github&label=Contributors&color=purple&labelColor=purple&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil/graphs/contributors)
[![GitHub last commit](https://img.shields.io/github/last-commit/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil?style=flat&logo=github&label=Last%20Commit&color=gray&labelColor=gray&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil/commits)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.xxxxx-indigo?logo=doi&logoColor=white)](https://doi.org/10.5281/zenodo.xxxxx)

High-resolution UAV-collected imagery for soybean crop, soil, and weed classification in agricultural fields. Suitable for object detection and classification tasks in precision agriculture applications.

- **Project page**: `https://prod-dcd-datasets-cache-zipfiles.s3.eu-west-1.amazonaws.com/3fmjm7ncc6-2.zip`
- **Original paper**: TBD
- **Dataset repository**: `https://github.com/ai-agriculture-circuits-and-systems/soybean_weed_uav_brazil`

## TL;DR

- **Task**: Object Detection, Classification
- **Modality**: RGB
- **Platform**: UAV
- **Real/Synthetic**: Real
- **Images**: 15,336 labeled images
- **Classes**: 4 categories
  - **Soybeans**: 7,376 images
  - **Soils**: 3,249 images
  - **Grasses**: 3,520 images
  - **Broadleaves**: 1,191 images
- **Resolution**: 512×512 pixels
- **Annotations**: COCO JSON (bounding boxes)
- **Total annotations**: 15,336 (one per image for classification)
- **License**: CC BY 4.0 (see LICENSE)
- **Citation**: See below

## Table of Contents
- [Download](#download)
- [Dataset Structure](#dataset-structure)
- [Sample Images](#sample-images)
- [Annotation Schema](#annotation-schema)
- [Stats and Splits](#stats-and-splits)
- [Quick Start](#quick-start)
- [Evaluation and Baselines](#evaluation-and-baselines)
- [Datasheet (Data Card)](#datasheet-data-card)
- [Known Issues and Caveats](#known-issues-and-caveats)
- [License](#license)
- [Citation](#citation)
- [Changelog](#changelog)
- [Contact](#contact)

## Download

- **Original dataset**: `https://prod-dcd-datasets-cache-zipfiles.s3.eu-west-1.amazonaws.com/3fmjm7ncc6-2.zip`
- **This repository**: Hosts structure and conversion scripts only; place the downloaded folders under this directory.
- **Local license file**: See `LICENSE` (CC BY 4.0).

## Dataset Structure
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

## Sample Images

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

## Annotation Schema

- **CSV format** (stored under `{category}/csv/{image_name}.csv`):
  - Format: Columns include `x, y, width, height` (bounding box coordinates in pixels)
  - Each image typically has a single annotation covering the entire image (512×512)
  - Coordinates use the top-left corner as origin (0, 0)

- **COCO format** (generated):
  - Generated using the provided conversion script
  - Follows standard COCO annotation format with images, annotations, and categories
  - Bounding boxes in `[x, y, width, height]` format

- **Label maps**: Each category folder includes a `labelmap.json` for original IDs. In combined mode, categories are assigned as: `soybean=1`, `soil=2`, `grass=3`, `broadleaf=4`.

## Stats and Splits

### Image counts by category

| Category | Train | Val | Test | Total |
|----------|-------|-----|------|-------|
| Soybeans | 5,163 | 1,106 | 1,107 | 7,376 |
| Soils | 2,274 | 487 | 488 | 3,249 |
| Grasses | 2,464 | 528 | 528 | 3,520 |
| Broadleaves | 833 | 178 | 180 | 1,191 |
| **Total** | **10,734** | **2,299** | **2,303** | **15,336** |

Splits provided via `sets/*.txt`. You may define your own splits by editing those files.

## Quick Start

### Using COCO API

```python
from pycocotools.coco import COCO
import json

# Load COCO annotations
coco = COCO('annotations/soybeans_instances_train.json')

# Get all image IDs
img_ids = coco.getImgIds()
print(f"Total images: {len(img_ids)}")

# Get all category IDs
cat_ids = coco.getCatIds()
categories = [coco.loadCats([id])[0]['name'] for id in cat_ids]
print(f"Categories: {categories}")

# Load a specific image and its annotations
img_id = img_ids[0]
img_info = coco.loadImgs([img_id])[0]
ann_ids = coco.getAnnIds(imgIds=[img_id])
anns = coco.loadAnns(ann_ids)

print(f"Image: {img_info['file_name']}")
print(f"Size: {img_info['width']}x{img_info['height']}")
print(f"Annotations: {len(anns)}")
```

### Converting to COCO format

If you need to regenerate COCO annotations from CSV files:

```bash
python scripts/convert_to_coco.py --root . --out annotations --categories soybeans soils grasses broadleaves --splits train val test --combined
```

### Generating CSV files from JSON

```bash
python scripts/json_to_csv.py
```

### Creating dataset splits

```bash
python scripts/create_splits.py
```

### Dependencies

**Required**:
- `Pillow>=9.5` (for image processing)

**Optional**:
- `pycocotools>=2.0.7` (for COCO API)

Install with:
```bash
pip install -r requirements.txt
```

## Evaluation and Baselines

- **Primary metric**: 
  - Detection: mAP@[.50:.95] (mean Average Precision)
  - Classification: Accuracy, Precision, Recall, F1-score (per class and macro-averaged)
- **Baseline results**: TBD

## Datasheet (Data Card)

### Motivation

Soybean crop and weed detection/classification for precision agriculture applications using UAV imagery.

### Composition

The dataset consists of:
- **Image types**: High-resolution RGB images (512×512) collected by UAVs in Brazilian agricultural fields
- **Categories**: 4 categories (soybean crops, soil background, grass weeds, broadleaf weeds)
- **Annotation format**: Bounding boxes in CSV and COCO JSON formats

### Collection Process

- **Source**: Images collected using UAV platforms in Brazil
- **Annotation tool**: Each image is annotated with a bounding box covering the entire image, indicating the category
- **Validation**: Images verified for correct category labels

### Preprocessing

- Images provided in TIFF format at 512×512 resolution
- No additional preprocessing required
- Annotations provided in CSV format and converted to COCO format using the provided conversion script

### Distribution

- Dataset available via download link
- This repository provides standardized structure and conversion scripts
- License: CC BY 4.0

### Maintenance

- Dataset structure has been standardized according to the dataset structure specification
- COCO format annotations are generated from CSV files using the provided conversion script

## Known Issues and Caveats

1. **TIFF Format**: Image format is TIFF (`.tif`), which may require appropriate image loading libraries.
2. **Full-Image Annotations**: Each image typically contains a single annotation covering the entire image (full-image classification approach).
3. **Coordinate System**: Coordinates are in pixel units with origin at the image top-left. Ensure downstream tooling expects absolute COCO boxes.
4. **Classification Approach**: The dataset uses a classification-style annotation approach where each image belongs to a single category.

## License

This dataset is licensed under the Creative Commons Attribution 4.0 International License (CC BY 4.0).

Check the original dataset terms and cite appropriately.

See `LICENSE` file for full license text.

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

- **V1.0.0** (2025): Initial standardized structure and COCO conversion utility

## Contact

- **Maintainers**: Open to contributions via issue tracker
- **Original authors**: TBD
- **Source**: `https://prod-dcd-datasets-cache-zipfiles.s3.eu-west-1.amazonaws.com/3fmjm7ncc6-2.zip`
