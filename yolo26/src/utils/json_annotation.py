import numpy as np
import os
import sys
from utils.file_utils import getFilenames
from via_annotation_utils import ImageAnnotation, createViaAnnotation

# IMAGE_INPUT_DIRECTORY = "./darknet/data/obj/"
# LANDMARKS_LABEL_DIRECTORY = "./obj_npy/"

IMAGE_INPUT_DIRECTORY = "./dataset_904/dataset/images/train/"
# LANDMARKS_LABEL_DIRECTORY = "./dataset_904/dataset/labels/train/"

# IMAGE_INPUT_DIRECTORY = "./output/dataset_904/images/"
LANDMARKS_LABEL_DIRECTORY = "./output/dataset_904/labels/"


def readLandmarks(filename):
   '''
   Read landmarks from a .txt file.
   '''
   landmarks = []
   with open(filename, "r") as f:
      for line in f:
         x, y = map(float, line.strip().split())
         landmarks.append((x, y))
   return landmarks

def main():
   filenameImages = getFilenames(IMAGE_INPUT_DIRECTORY, ["jpg", "bmp"])
   filenameLandmarks = getFilenames(LANDMARKS_LABEL_DIRECTORY, ["txt"])

   if (len(filenameImages) != len(filenameLandmarks)):
      print(f"Error: The number of images ({len(filenameImages)}) does not match the number of landmark files ({len(filenameLandmarks)}).")
      return

   filenameImages.sort()
   filenameLandmarks.sort()

   wingImageAnnotations = []
   	
   for i in range(len(filenameImages)):
      filename = filenameImages[i].replace(IMAGE_INPUT_DIRECTORY, "")
      size = os.path.getsize(filenameImages[i])
      rects = []

      # landmarks = np.load(filenameLandmarks[i], allow_pickle=True).tolist() # read npy file 
      landmarks = np.loadtxt(filenameLandmarks[i], delimiter=' ') # read txt file
      half = 22
	  
      for landmark in landmarks:
         rects.append({"x":landmark[0] - half, "y":landmark[1] - half, "width":44, "height":44})

      wingImageAnnotations.append(ImageAnnotation(filename, size, rects))
   
   n = len(sys.argv)
   indent = 4 if n == 2 and "--pretty" == sys.argv[1] else None

   createViaAnnotation(wingImageAnnotations, "./annotation/dataset_904.json", indent)

	
main()
