# ==========================================
# MediVision AI
# Image Processing Module
# ==========================================

import os
import cv2
import numpy as np

# Supported image size for AI model
IMAGE_SIZE = (224, 224)


def load_image(image_path):
    """
    Load an image from disk.
    """

    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Unable to read image.")

    return image


def preprocess_image(image_path):
    """
    Load, resize and normalize image.
    Returns NumPy array ready for AI model.
    """

    image = load_image(image_path)

    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    image = cv2.resize(image, IMAGE_SIZE)

    image = image.astype("float32") / 255.0

    image = np.expand_dims(image, axis=0)

    return image


def predict_image(image_path):
    """
    Demo prediction function.

    Replace this function later with
    TensorFlow model prediction.
    """

    image = preprocess_image(image_path)

    # Dummy prediction

    return {

        "disease": "Possible Pneumonia",

        "confidence": "96%",

        "doctor": "Pulmonologist",

        "advice": "Consult a pulmonologist for confirmation.",

        "processed_shape": image.shape

    }


if __name__ == "__main__":

    test_image = "static/uploads/test.jpg"

    if os.path.exists(test_image):

        result = predict_image(test_image)

        print(result)

    else:

        print("Place a test image inside static/uploads/")