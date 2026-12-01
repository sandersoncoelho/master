import cv2
from pathlib import Path
from file_utils import getFilenames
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
    output_image_path = f'{output_directory}{Path(output_image_path).stem}.jpg'
    cv2.imwrite(output_image_path, image)

    return sorted_coords
    # generate_tps(image_path, sorted_coords, 0, "output.tps")


def generate_tps(image_path, coords, ID, output_tps_path):
    with open(output_tps_path, 'w') as f:
        f.write(f"LM={len(coords)}\n")
        for x, y in coords:
            f.write(f"{x} {y}\n")
        f.write(f"IMAGE={image_path}\n")
        f.write(f"ID={ID}\n")

class ImageAnnotationTps:
    def __init__(self, filename, coords):
        self.filename = filename
        self.coords = coords

    def __str__(self):
        return f'ImageAnnotation(filename={self.filename}, coords={self.coords})'

def main():
    coords = [(14, 38), (3, 67), (5, 7), (5, 10)]
    image_path = "01_Apis_cerana.jpg"
    ID=0

    # Load the YOLO model
    model = YOLO("/content/best.pt")

    input_directory = "./images/augmentation"
    extensions = ["/*.png"]
    output_directory = "./images/result"
    filenames = getFilenames(input_directory, extensions)

    for input_image_path in filenames:
        print(f"Processing image: {input_image_path}")
        sorted_coords = predict_landmarks(model, input_image_path, output_directory)

    # generate_tps(image_path, coords, ID, "output.tps")
    # landmark = 1
    # for x, y in coords:
    #     print(f"Coordinate: {x}, {y}, landmark: {landmark}")
    #     landmark += 1

main()
        
# import ultralytics
# ultralytics.checks()