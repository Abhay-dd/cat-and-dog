import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from model import build_model
import os

# Define paths
train_dir = 'dataset'

# Data preprocessing
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=40,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode='nearest'
)

train_generator = train_datagen.flow_from_directory(
    train_dir,
    target_size=(150, 150),
    batch_size=32,
    class_mode='binary'
)

# Build and train model
model = build_model()
history = model.fit(
    train_generator,
    steps_per_epoch=100,
    epochs=20
)

# Save the model
model.save('cat_dog_model.h5')

# Print training accuracy
print("Training completed. Model saved as 'cat_dog_model.h5'")