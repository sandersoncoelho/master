'''
Map VIA annotation to YOLO input format
'''

import cv2
import json
import os
import re
import subprocess
from pathlib import Path

class ImageAnnotation:
    def __init__(self, filename, boundingBoxes):
        self.filename = filename
        self.boundingBoxes = boundingBoxes

    def __str__(self):
        return f'ImageAnnotation(filename={self.filename}, boundingBoxes={self.boundingBoxes})'

class BoundingBox:
    def __init__(self, x_center, y_center, width, height):
        self.x_center = x_center
        self.y_center = y_center
        self.width = width
        self.height = height
    
    def __str__(self):
        return f'{self.x_center} {self.y_center} {self.width} {self.height}'

def createBoundingBox(x, y, width, height, width_img, height_img):
    x_center = (x + width / 2) / width_img
    y_center = (y + height / 2) / height_img
    width_normalized = width / width_img
    height_normalized = height / height_img

    return BoundingBox(x_center, y_center, width_normalized, height_normalized)

def getImageAnnotations(annotationFile, imageDirectory):
    annotations = json.load(open(os.path.join('./', annotationFile)))
    image_metadata = annotations['_via_img_metadata']
    image_id_list =  annotations['_via_image_id_list']
    image_id_list.sort()

    imageAnnotations = []
    for keyFilename in image_id_list:
        filename = image_metadata[keyFilename]['filename']
        print(filename)
        image = cv2.imread(f'{imageDirectory}/{filename}')
        height_img, width_img = image.shape[:2]
        # print(f'Image size: {width_img}x{height_img}')

        regions = image_metadata[keyFilename]['regions']
        print(f'Number of regions: {len(regions)}')

        boundingBoxes = []
        for i in range(len(regions)):
            region = regions[i]['shape_attributes']
            boundingBoxes.append(createBoundingBox(
                region['x'],
                region['y'],
                region['width'],
                region['height'],
                width_img,
                height_img
            ))
        imageAnnotations.append(ImageAnnotation(
            filename=filename,
            boundingBoxes=boundingBoxes
        ))
        # break

    return imageAnnotations


def writeBoundingBoxToLabelFiles(imageAnnotations, imageLabelsDirectory):
    for imageAnnotation in imageAnnotations:
        filename = f'{imageLabelsDirectory}/{Path(imageAnnotation.filename).stem}.txt'
        with open(filename, 'w') as file:
            for boundingBox in imageAnnotation.boundingBoxes:       
                # print(filename)
                print(boundingBox)
                
                # print(allBoundingBox[filenameKey])
                line = f'0 {boundingBox.x_center} {boundingBox.y_center} {boundingBox.width} {boundingBox.height}\n'
                # print(line)
                file.write(line)


def main():
    # annotationFile = './annotation/via_project_17Mar2025_21h26m.json'
    # annotationFile = './annotation/via_project_1May2025_15h8m.json'
    # annotationFile = './annotation/via_project_8May2025_22h50m.json'
    # annotationFile = './annotation/via_project_12Out2026_21h31m.json'
    # annotationFile = './annotation/via_project_20Nov2026_17h36m_aug.json'

    annotationFile = './annotation/train_dataset_904.json'
    imageDirectory = './dataset_904/dataset/images/train'
    imageLabelsDirectory = './output/dataset_904/labels'


    imageAnnotations = getImageAnnotations(annotationFile, imageDirectory)

    writeBoundingBoxToLabelFiles(imageAnnotations, imageLabelsDirectory)

main()

def checkGPU():
    try:
        subprocess.check_output('nvidia-smi')
        print('Nvidia GPU detected!')
    except Exception: # this command not being found can raise quite a few different errors depending on the configuration
        print('No Nvidia GPU in system!')

# checkGPU()