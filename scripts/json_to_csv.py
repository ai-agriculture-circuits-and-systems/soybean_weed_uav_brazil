#!/usr/bin/env python3
"""
Convert JSON annotation files to CSV format.
Each JSON file contains annotations for a single image.
"""

import json
import csv
from pathlib import Path
from typing import List, Dict


def json_to_csv(json_path: Path, csv_path: Path):
    """Convert a single JSON annotation file to CSV format."""
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Extract image info
    if not data.get('images') or not data.get('annotations'):
        # Empty annotations, create empty CSV
        with open(csv_path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['#item', 'x', 'y', 'width', 'height', 'label'])
        return
    
    image_info = data['images'][0]
    annotations = data['annotations']
    
    # Write CSV file
    with open(csv_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['#item', 'x', 'y', 'width', 'height', 'label'])
        
        for idx, ann in enumerate(annotations):
            bbox = ann['bbox']  # [x, y, width, height]
            category_id = ann['category_id']
            writer.writerow([
                idx,
                bbox[0],
                bbox[1],
                bbox[2],
                bbox[3],
                category_id
            ])


def process_category(category_dir: Path):
    """Process all JSON files in a category directory."""
    json_dir = category_dir / 'json'
    csv_dir = category_dir / 'csv'
    
    if not json_dir.exists():
        print(f"JSON directory not found: {json_dir}")
        return
    
    csv_dir.mkdir(parents=True, exist_ok=True)
    
    json_files = sorted(json_dir.glob('*.json'))
    print(f"Processing {len(json_files)} JSON files in {category_dir.name}...")
    
    for json_file in json_files:
        csv_file = csv_dir / f"{json_file.stem}.csv"
        try:
            json_to_csv(json_file, csv_file)
        except Exception as e:
            print(f"Error processing {json_file}: {e}")
    
    print(f"Completed {category_dir.name}: {len(json_files)} CSV files generated")


def main():
    """Main function to convert all JSON files to CSV."""
    root = Path(__file__).parent.parent
    
    categories = ['soybeans', 'soils', 'grasses', 'broadleaves']
    
    for category in categories:
        category_dir = root / category
        if category_dir.exists():
            process_category(category_dir)
        else:
            print(f"Category directory not found: {category_dir}")


if __name__ == "__main__":
    main()





