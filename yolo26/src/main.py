from utils.file_utils import getFilenames

filenames = getFilenames("/home/sanderson/master/usp/exercicios/dataset/images/train/", ["jpg", "bmp"])

print(f"Found {len(filenames)} files:")