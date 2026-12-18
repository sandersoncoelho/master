#!/bin/bash

IMAGES_DIR="./yolo26/dataset/images/train"
LABELS_DIR="./yolo26/dataset/labels/train"

for image in "$IMAGES_DIR"/*.jpg; do
    # Get filename without extension
    filename=$(basename "$image" .jpg)
    # echo "teste: $filename"

    # Check whether corresponding .txt exists
    if [ ! -f "$LABELS_DIR/$filename.txt" ]; then
        echo "Missing label: $image"
    fi
done

for image in "$IMAGES_DIR"/*.bmp; do
    # Get filename without extension
    filename=$(basename "$image" .bmp)
    # echo "teste: $filename"

    # Check whether corresponding .txt exists
    if [ ! -f "$LABELS_DIR/$filename.txt" ]; then
        echo "Missing label: $image"
    fi
done

for label in "$LABELS_DIR"/*.txt; do
    # Get filename without extension
    filename=$(basename "$label" .txt)
    # echo "teste: $filename"

    # Check whether corresponding .jpg or .bmp exists
    if [ ! -f "$IMAGES_DIR/$filename.jpg" ] && [ ! -f "$IMAGES_DIR/$filename.bmp" ]; then
        echo "Missing image: $label"
    fi
done
