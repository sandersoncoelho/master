import json

class ImageAnnotation:
    def __init__(self, filename, size, rects):
      self.filename = filename
      self.size = size
      self.rects = rects

    def __str__(self):
        return f'ImageAnnotation(filename={self.filename}, size={self.size}, rects={self.rects})'
    
def createEmptyViaContent():
    return {
        "_via_settings":{
            "ui":{
                "annotation_editor_height":25,
                "annotation_editor_fontsize":0.8,
                "leftsidebar_width":18,
                "image_grid":{
                    "img_height":80,
                    "rshape_fill":"none",
                    "rshape_fill_opacity":0.3,
                    "rshape_stroke":"yellow",
                    "rshape_stroke_width":2,
                    "show_region_shape":True,
                    "show_image_policy":"all"
                },
                "image":{
                    "region_label":"__via_region_id__",
                    "region_color":"__via_default_region_color__",
                    "region_label_font":"10px Sans",
                    "on_image_annotation_editor_placement":"NEAR_REGION"
                }
            },
            "core":{
                "buffer_size":18,
                "filepath":{},
                "default_filepath":""
            },
            "project":{
                "name":"via_project_8May2025_22h50m"
            }
        },
        "_via_img_metadata":{},
        "_via_attributes":{
            "region":{},
            "file":{}
        },
        "_via_data_format_version":"2.0.10",
        "_via_image_id_list":[]
    }
    
def readViaAnnotation(annotationFile):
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

def createReactRegion(rect):
    '''
    Create a region dictionary for a rectangle.
    '''
    return {
        "shape_attributes":{
            "name":"rect",
            "x":rect["x"],
            "y":rect["y"],
            "width":rect["width"],
            "height":rect["height"]
        },
        "region_attributes":{}
	}

def createMetadata(filename, size, rects):
	regions = [createReactRegion(react) for react in rects]

	return {
		f"{filename}{size}": {
            "filename": filename,
			"size": size,
			"regions": regions,
			"file_attributes":{},
		}
	}

def applyAnnotationsToViaContent(annotations, viaContent):
    '''
    Apply a list of ImageAnnotation objects to the VIA content structure.
    '''
    for annotation in annotations:
        metadata = createMetadata(annotation.filename, annotation.size, annotation.rects)
        viaContent["_via_img_metadata"].update(metadata)
        viaContent["_via_image_id_list"].append(f"{annotation.filename}{annotation.size}")

def writeViaContentToFile(viaContent, outputFile, indent=None):
    '''
    Write the VIA content structure to a .json file.
    '''
    with open(outputFile, 'w') as f:
        json.dump(viaContent, f, indent = indent)

def createViaAnnotation(annotations, outputFile, indent=None):
    '''
    Create a VIA annotation file from a list of ImageAnnotation objects.
    '''
    viaContent = createEmptyViaContent()
    applyAnnotationsToViaContent(annotations, viaContent)
    writeViaContentToFile(viaContent, outputFile, indent)