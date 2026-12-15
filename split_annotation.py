from via_annotation_utils import ImageAnnotation, readJsonAnnotation

def split_annotations(annotations, train_ratio=0.8):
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

def main():
    annotationFile = './annotation/dataset_904.json'
    annotations = readJsonAnnotation(annotationFile)
    
    for annotation in annotations:
        print(annotation)

main()