#!/usr/bin/env python3
"""
Create dataset split files (train.txt, val.txt, test.txt) for each category.
"""

import random
from pathlib import Path
from typing import List


def create_splits(category_dir: Path, train_ratio=0.7, val_ratio=0.15, test_ratio=0.15, seed=42):
    """Create train/val/test split files for a category."""
    images_dir = category_dir / 'images'
    sets_dir = category_dir / 'sets'
    
    if not images_dir.exists():
        print(f"Images directory not found: {images_dir}")
        return
    
    sets_dir.mkdir(parents=True, exist_ok=True)
    
    # Get all image files (without extension)
    image_files = sorted([f.stem for f in images_dir.glob('*.tif')])
    
    if not image_files:
        print(f"No images found in {images_dir}")
        return
    
    # Shuffle with seed for reproducibility
    random.seed(seed)
    random.shuffle(image_files)
    
    total = len(image_files)
    train_end = int(total * train_ratio)
    val_end = train_end + int(total * val_ratio)
    
    train_files = image_files[:train_end]
    val_files = image_files[train_end:val_end]
    test_files = image_files[val_end:]
    
    # Write split files
    with open(sets_dir / 'train.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(train_files) + '\n')
    
    with open(sets_dir / 'val.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(val_files) + '\n')
    
    with open(sets_dir / 'test.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(test_files) + '\n')
    
    with open(sets_dir / 'all.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(image_files) + '\n')
    
    with open(sets_dir / 'train_val.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(train_files + val_files) + '\n')
    
    print(f"{category_dir.name}: train={len(train_files)}, val={len(val_files)}, test={len(test_files)}, total={total}")


def main():
    """Create splits for all categories."""
    root = Path(__file__).parent.parent
    
    categories = ['soybeans', 'soils', 'grasses', 'broadleaves']
    
    for category in categories:
        category_dir = root / category
        if category_dir.exists():
            create_splits(category_dir)
        else:
            print(f"Category directory not found: {category_dir}")


if __name__ == "__main__":
    main()





