import json

class ImageAnnotation:
    def __init__(self, filename, size, rects):
      self.filename = filename
      self.size = size
      self.rects = rects

    def __str__(self):
        return f'ImageAnnotation(filename={self.filename}, size={self.size}, rects={self.rects})'
    
def readJsonAnnotation(annotationFile):
    '''
    Read annotations from a .json file.
    '''
    with open(annotationFile, 'r') as f:
        data = json.load(f)
    
    annotations = []
    
    for _, value in data["_via_img_metadata"].items():
        filename = value["filename"]
        size = value["size"]
        rects = [region["shape_attributes"] for region in value["regions"]]
        
        annotation = ImageAnnotation(filename, size, rects)
        annotations.append(annotation)
    
    return annotations