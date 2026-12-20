import os
import shutil
from via_annotation_utils import readViaAnnotation, createViaAnnotation

def splitAnnotations(annotations, train_ratio=0.8):
    """
    Split the annotations into training and testing sets.
    
    Parameters:
        annotations (list): List of ImageAnnotation objects.
        train_ratio (float): Ratio of training data to total data.
        
    Returns:
        tuple: Two lists containing training and testing annotations.
    """
    train_size = int(len(annotations) * train_ratio)
    train_annotations = annotations[:train_size]
    test_annotations = annotations[train_size:]
    
    return train_annotations, test_annotations

def copyImages(annotations, source_dir, dest_dir):
    """
    Copy images corresponding to the annotations from source_dir to dest_dir.
    
    Parameters:
        annotations (list): List of ImageAnnotation objects.
        source_dir (str): Directory where the original images are stored.
        dest_dir (str): Directory where the images will be copied to.
    """
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)
    
    for annotation in annotations:
        src_path = os.path.join(source_dir, annotation.filename)
        dest_path = os.path.join(dest_dir, annotation.filename)
        
        if os.path.exists(src_path):
            shutil.copy(src_path, dest_path)
        else:
            print(f"Warning: {src_path} does not exist and cannot be copied.")

def main():
    annotationFile = '/home/sanderson/master/usp/exercicios/annotation/dataset_904_full.json'
    annotations = readViaAnnotation(annotationFile)
    
    train_annotations, test_annotations = splitAnnotations(annotations, train_ratio=0.8)
    
    # createViaAnnotation(train_annotations, './annotation/train_dataset_904.json')
    # createViaAnnotation(test_annotations, './annotation/test_dataset_904.json')
    # copyImages(train_annotations, './dataset_904/all_images', './output/dataset_904/images')
    copyImages(test_annotations, '/home/sanderson/master/usp/exercicios/dataset_904/all_images', '/home/sanderson/master/usp/exercicios/output/dataset_904/images')

main()