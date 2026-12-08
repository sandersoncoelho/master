"""
This function generates a TPS file containing the coordinates of the detected landmarks for each image.
"""

import json
import os
import matplotlib.pyplot as plt

class ImageAnnotation:
    def __init__(self, filename, coords):
        self.filename = filename
        self.coords = coords

    def __str__(self):
        return f'ImageAnnotation(filename={self.filename}, coords={self.coords})'

def read_manual_landmarks(annotationFile):
    annotations = json.load(open(os.path.join('./', annotationFile)))
    image_metadata = annotations['_via_img_metadata']
    image_id_list =  annotations['_via_image_id_list']

    imageAnnotations = []
    for keyFilename in image_id_list:
        filename = image_metadata[keyFilename]['filename']
        regions = image_metadata[keyFilename]['regions']
        coords = []
        for i in range(len(regions)):
            region = regions[i]['shape_attributes']
            coords.append(get_centroid_coord(
                region['x'],
                region['y'],
                region['width'],
                region['height']))
        sorted_coords = sorted(coords, key=lambda p: (p[0], p[1]))
        imageAnnotations.append(ImageAnnotation(filename, sorted_coords))
    
    return imageAnnotations

def get_centroid_coord(x, y, width, height):
    x_center = x + width / 2
    y_center = y + height / 2
    return (x_center, y_center)

def read_tps_file(tpsFile):
    annotations = []

    with open(tpsFile, 'r') as f:
        lines = f.readlines()

    i = 0

    while i < len(lines):
        if lines[i].startswith("LM="):

            # Quantity of landmarks
            num_landmarks = int(lines[i].split("=")[1])
            i += 1

            # Reading the coordinates of the landmarks
            coords = []

            for _ in range(num_landmarks):
                x, y = map(float, lines[i].split())
                coords.append((x, y))
                i += 1

            # Reading the image filename
            if lines[i].startswith("IMAGE="):
                image_filename = lines[i].split("=", 1)[1]
                i += 1
            else:
                raise ValueError("IMAGE não encontrada no arquivo TPS.")

            # ID (optional)
            if i < len(lines) and lines[i].startswith("ID="):
                i += 1

            # Creating an ImageAnnotation object and adding it to the list
            annotation = ImageAnnotation(image_filename, coords)
            annotations.append(annotation)

    return annotations

def calculate_mrse(ground_truth_coords, prediction_coords):
    if len(ground_truth_coords) != len(prediction_coords):
        print('Quantity of ground truth coordinates and prediction coordinates do not match.')
        return
    
    d = lambda p1, p2: ((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2) ** 0.5
    k = len(ground_truth_coords)
    s = 0

    for i in range(0, k):
        s += d(ground_truth_coords[i], prediction_coords[i])

    return (s / k)

def plot_landmarks(ground_truth_coords, prediction_coords):
    ground_truth_coords = sorted(ground_truth_coords, key=lambda p: (p[0], p[1]))
    prediction_coords = sorted(prediction_coords, key=lambda p: (p[0], p[1]))

    plt.figure(figsize=(8, 8))
    plt.scatter(*zip(*ground_truth_coords), color='blue', label='Ground Truth', marker='o')
    plt.scatter(*zip(*prediction_coords), color='red', label='Prediction', marker='x')

    for i in range(len(ground_truth_coords)):
        plt.plot([ground_truth_coords[i][0], prediction_coords[i][0]], 
                 [ground_truth_coords[i][1], prediction_coords[i][1]], 
                 color='gray', linestyle='--')

    plt.title('Landmark Comparison')
    plt.xlabel('X Coordinate')
    plt.ylabel('Y Coordinate')
    plt.legend()
    plt.grid()
    plt.axis('equal')
    plt.show()


def main():
    # annotationFile = './annotation/via_project_20Nov2026_17h36m_aug.json'
    # imageAnnotations = read_manual_landmarks(annotationFile)
    # ground_truth_coords = imageAnnotations[0].coords
    # print(f'Ground truth coordinates: {ground_truth_coords}')

    # prediction_coords = read_tps_file('./output/predictions/output_01_Apis_cerana_aug_0.tps')
    # print(f'Prediction coordinates: {prediction_coords}')

    # mrse = calculate_mrse(ground_truth_coords, prediction_coords)
    # print(f'MRSE: {mrse}')

    # plot_landmarks(ground_truth_coords, prediction_coords)

    read_tps_file('./output/predictions/output_01_Apis_cerana_aug_0.tps')

    

main()

