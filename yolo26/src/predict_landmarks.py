"""
predict_landmarks.py

This script uses a YOLO model to predict landmarks in images, annotate the images with the detected landmarks,
and save the results. It also generates a TPS file containing the coordinates of the detected landmarks
for each image.
"""

import cv2
from pathlib import Path
from utils.file_utils import getFilenames
from ultralytics import YOLO

def predict_landmarks(model, image_path, output_directory):
    # Read the image
    image = cv2.imread(image_path)

    # Perform inference
    results = model(image)

    # Extract coordinates of detected landmarks
    coords = []
    for result in results:
        for box in result.boxes:
            cx, cy, w, h = box.xywh[0]
            coords.append((int(cx), int(cy)))

    # Sort the coordinates by x and then by y
    sorted_coords = sorted(coords, key=lambda p: (p[0], p[1]))

    landmark_number = 1
    for x, y in sorted_coords:
        cv2.circle(
            image,
            (x, y),
            5,
            (0, 0, 255),
            -1
        )
        cv2.putText(
            image,
            f"{landmark_number}",
            (x + 10, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 0, 0),
            1
        )
        landmark_number += 1

    # Save the annotated image
    output_image_path = f'{output_directory}/{Path(image_path).stem}.jpg'
    cv2.imwrite(output_image_path, image)

    return sorted_coords
    # generate_tps(image_path, sorted_coords, 0, "output.tps")


def generate_tps(imageAnnotations, output_tps_path):
    with open(output_tps_path, 'w') as f:
        for annotation in imageAnnotations:
            f.write(f"LM={len(annotation.coords)}\n")
            for x, y in annotation.coords:
                f.write(f"{x} {y}\n")
            f.write(f"IMAGE={annotation.filename}\n")
            f.write(f"ID={annotation.id}\n")

class ImageAnnotationTps:
    def __init__(self, id, filename, coords):
        self.id = id
        self.filename = filename
        self.coords = coords

    def __str__(self):
        return f'ImageAnnotation(id={self.id}, filename={self.filename}, coords={self.coords})'

def main():
    # Load the YOLO model
    model = YOLO("/content/best.pt")

    input_directory = "/content/dataset/images/test"
    extensions = ["/*.jpg", "/*.bmp"]
    output_directory = "/content/output"
    output_tps_path = "/content/output/annotations.tps"
    filenames = getFilenames(input_directory, extensions)
    id=0
    imageAnnotations = []

    print(f"Found {len(filenames)} images to process.")

    for input_image_path in filenames:
        print(f"Processing image: {input_image_path}")
        sorted_coords = predict_landmarks(model, input_image_path, output_directory)
        imageAnnotations.append(ImageAnnotationTps(id, input_image_path, sorted_coords))
        id += 1
    
    generate_tps(imageAnnotations, output_tps_path)

main()
