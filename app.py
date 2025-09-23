import gradio as gr
import tensorflow as tf
import numpy as np
from PIL import Image
import cv2
import os

# Check if model file exists
model_path = 'cat_dog_model.h5'
if not os.path.exists(model_path):
    raise FileNotFoundError(f"Model file '{model_path}' not found. Please run train.py first.")

# Load the trained model
model = tf.keras.models.load_model(model_path)

def classify_image(image):
    # Preprocess the image
    image = np.array(image)
    image = cv2.resize(image, (150, 150))
    image = image / 255.0
    image = np.expand_dims(image, axis=0)

    # Predict
    prediction = model.predict(image)[0][0]
    label = "Dog" if prediction > 0.5 else "Cat"
    confidence = prediction if prediction > 0.5 else 1 - prediction
    return f"{label} (Confidence: {confidence:.2%})"

# Gradio interface
iface = gr.Interface(
    fn=classify_image,
    inputs=gr.Image(type="pil"),
    outputs="text",
    title="Cat vs Dog Classifier",
    description="Upload an image of a cat or dog to classify it."
)

if __name__ == "__main__":
    iface.launch()