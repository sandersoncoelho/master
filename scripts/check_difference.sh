#!/bin/bash

IMAGES_DIR="/home/sanderson/master/usp/exercicios/dataset/images/test"
LABELS_DIR="/home/sanderson/master/usp/exercicios/output/predictions/content"

check_jpg_txt_diff() {
    for image in "$IMAGES_DIR"/*.jpg; do
        # Get filename without extension
        filename=$(basename "$image" .jpg)
        # echo "teste: $filename"

        # Check whether corresponding .txt exists
        if [ ! -f "$LABELS_DIR/$filename.txt" ]; then
            echo "Missing label: $image"
        fi
    done
}

check_bmp_txt_diff() {
    for image in "$IMAGES_DIR"/*.bmp; do
        # Get filename without extension
        filename=$(basename "$image" .bmp)
        # echo "teste: $filename"

        # Check whether corresponding .txt exists
        if [ ! -f "$LABELS_DIR/$filename.txt" ]; then
            echo "Missing label: $image"
        fi
    done
}

check_txt_jpg_bmp_diff() {
    for label in "$LABELS_DIR"/*.txt; do
        # Get filename without extension
        filename=$(basename "$label" .txt)
        # echo "teste: $filename"

        # Check whether corresponding .jpg or .bmp exists
        if [ ! -f "$IMAGES_DIR/$filename.jpg" ] && [ ! -f "$IMAGES_DIR/$filename.bmp" ]; then
            echo "Missing image: $label"
        fi
    done
}

# Check for missing .jpg images in different directories
check_jpg_diff() {
    echo "Checking for missing .jpg images in $IMAGES_DIR compared to $LABELS_DIR..."
    for image in "$IMAGES_DIR"/*.bmp; do
        # Get filename without extension
        filename=$(basename "$image" .bmp)
        # echo "teste: $filename"

        # Check whether corresponding .jpg exists in the labels directory
        if [ ! -f "$LABELS_DIR/$filename.jpg" ]; then
            echo "Missing image: $image"
        fi
    done
}

check_jpg_diff