import os
import numpy as np
from PIL import Image
import imgaug.augmenters as iaa
from pathlib import Path
from utils.file_utils import getFilenames

def load_image(image_path):
    return Image.open(image_path).convert('RGB')

def save_image(image, save_path):
    image.save(save_path)

def pil_to_numpy(img):
    return np.array(img)

def numpy_to_pil(img_np):
    return Image.fromarray(img_np)

def get_safe_augmentation_pipeline():
    return iaa.Sequential([
        iaa.Affine(
            rotate=(-15, 15),
            scale=(0.95, 1.05),
            translate_percent={"x": (-0.03, 0.03), "y": (-0.03, 0.03)},
            mode='edge'
        ),
        iaa.Multiply((0.9, 1.1)),
        iaa.AdditiveGaussianNoise(scale=(0, 0.01 * 255)),
        iaa.GaussianBlur(sigma=(0, 0.5)),
    ])

def pad_image(image_np, pad_percent=0.2):
    h, w, _ = image_np.shape
    pad_h = int(h * pad_percent)
    pad_w = int(w * pad_percent)
    padded = np.pad(image_np, ((pad_h, pad_h), (pad_w, pad_w), (0, 0)), mode='edge')
    return padded, (pad_h, pad_w, h, w)

def crop_to_original_size(image_np, pad_h, pad_w, orig_h, orig_w):
    return image_np[pad_h:pad_h+orig_h, pad_w:pad_w+orig_w]

def augment_image_safely(image_path, output_dir, n_augmented=10):
    os.makedirs(output_dir, exist_ok=True)
    
    original_img = load_image(image_path)
    original_np = pil_to_numpy(original_img)
    orig_h, orig_w = original_np.shape[:2]

    augmenter = get_safe_augmentation_pipeline()
    filename = Path(image_path).stem

    for i in range(n_augmented):
        padded_np, (pad_h, pad_w, _, _) = pad_image(original_np, pad_percent=0.2)
        augmented_np = augmenter(image=padded_np)
        cropped_np = crop_to_original_size(augmented_np, pad_h, pad_w, orig_h, orig_w)
        augmented_img = numpy_to_pil(cropped_np)
        
        save_path = os.path.join(output_dir, f"{filename}_aug_{i}.png")
        print(f"Generating: {save_path}")
        save_image(augmented_img, save_path)        



# Example usage
if __name__ == "__main__":
    output_directory = "./output/augmentation"
    input_directory = "./dataset_904/dataset/images/train"
    extensions = ["/*.jpg", "/*.bmp"]
    filenames = getFilenames(input_directory, extensions)

    for input_image_path in filenames:
        print(f"Processing image: {input_image_path}")
        augment_image_safely(input_image_path, output_directory, n_augmented=1)
        
