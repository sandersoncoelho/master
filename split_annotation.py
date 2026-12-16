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

def main():
    annotationFile = './annotation/dataset_904_full.json'
    annotations = readViaAnnotation(annotationFile)
    
    train_annotations, test_annotations = splitAnnotations(annotations, train_ratio=0.8)
    
    createViaAnnotation(train_annotations, './annotation/train_dataset_904.json')
    createViaAnnotation(test_annotations, './annotation/test_dataset_904.json')

main()