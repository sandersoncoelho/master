"""
This function generates a TPS file containing the coordinates of the detected landmarks for each image.
"""

import json
import os
import matplotlib.pyplot as plt

OUTPUT_METRICS_DIRECTORY = '/home/sanderson/master/usp/exercicios/output/metrics/experiment_80_20'

class ImageCoords:
    def __init__(self, filename, coords):
        self.filename = filename
        self.coords = coords

    def __str__(self):
        return f'ImageCoords(filename={self.filename}, coords={self.coords})'

def read_manual_landmarks(annotationFile):
    annotations = json.load(open(os.path.join('./', annotationFile)))
    image_metadata = annotations['_via_img_metadata']
    image_id_list =  annotations['_via_image_id_list']

    imageCoords = []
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
        # Sort the coordinates by x and then by y
        sorted_coords = sorted(coords, key=lambda p: (p[0], p[1]))
        imageCoords.append(ImageCoords(filename, sorted_coords))
    
    return imageCoords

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
                image_filename = lines[i].split("=", 1)[1].replace('\n', '')
                i += 1
            else:
                raise ValueError("IMAGE não encontrada no arquivo TPS.")

            # ID (optional)
            if i < len(lines) and lines[i].startswith("ID="):
                i += 1

            # Creating an ImageCoords object and adding it to the list
            annotation = ImageCoords(image_filename, coords)
            annotations.append(annotation)

    sorted_annotations = sorted(annotations, key=lambda a: a.filename)
    return sorted_annotations

def calculate_mrse(groundTruthAnnotations, predictionAnnotations):
    if len(groundTruthAnnotations) != len(predictionAnnotations):
        print('Quantity of ground truth annotations and prediction annotations do not match.')
        return
    
    matching_annotations = find_matching_annotations(groundTruthAnnotations, predictionAnnotations)
    d = lambda p1, p2: ((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2) ** 0.5
    s = 0
    k = 0
    
    for gt_annotation, pred_annotation in matching_annotations:
        gt_coords = sorted(gt_annotation.coords, key=lambda p: (p[0], p[1]))
        pred_coords = sorted(pred_annotation.coords, key=lambda p: (p[0], p[1]))

        if len(gt_coords) != len(pred_coords):
            print(f'Quantity of ground truth coordinates and prediction coordinates do not match for image {gt_annotation.filename}.')
            continue
        
        k += len(gt_coords)
        
        for i in range(len(gt_coords)):
            s += d(gt_coords[i], pred_coords[i])

        plot_landmarks(gt_coords, pred_coords, f'{OUTPUT_METRICS_DIRECTORY}/{gt_annotation.filename}')
    
    if k == 0:
        print('No matching annotations found.')
        return
    
    return (s / k)

def find_matching_annotations(groundTruthAnnotations, predictionAnnotations):
    matching_annotations = []
    for gt_annotation in groundTruthAnnotations:
        for pred_annotation in predictionAnnotations:
            if gt_annotation.filename == pred_annotation.filename:
                matching_annotations.append((gt_annotation, pred_annotation))
                break
    return matching_annotations

def plot_landmarks(ground_truth_coords, prediction_coords, output_image_path):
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
    plt.savefig(output_image_path)
    plt.close()


def main():
    groundTruthAnnotationFile = '/home/sanderson/master/usp/exercicios/annotation/test_dataset_904.json'
    groundTruthAnnotations = read_manual_landmarks(groundTruthAnnotationFile)
    print(f'Ground truth annotations length: {len(groundTruthAnnotations)}')

    predictionAnnotationsFile = '/home/sanderson/master/usp/exercicios/output/predictions/content/annotations.tps'
    predictionAnnotations = read_tps_file(predictionAnnotationsFile)
    print(f'Prediction annotations: {len(predictionAnnotations)}')

    mrse = calculate_mrse(groundTruthAnnotations, predictionAnnotations)
    print(f'MRSE: {mrse}')
    

main()

