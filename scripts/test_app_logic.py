import os
import numpy as np
from PIL import Image
import tensorflow as tf

def test_inference(img_path):
    model = tf.keras.models.load_model('models/cnn_model.keras')
    
    img = Image.open(img_path).convert('RGB')
    img_resized = img.resize((128, 128))
    img_array = np.array(img_resized) / 255.0
    img_array = np.expand_dims(img_array, axis=0) # Add batch dimension
    
    prediction_prob = model.predict(img_array, verbose=0)[0][0]
    
    print(f"Testing: {img_path}")
    if prediction_prob > 0.5:
        print(f"Result: MANIPULATED (Confidence: {prediction_prob:.2%})")
    else:
        print(f"Result: AUTHENTIC (Confidence: {(1 - prediction_prob):.2%})")
    print("-" * 30)

if __name__ == "__main__":
    print("Running Tests...\n")
    test_inference("dataset/authentic/auth_10.png")
    test_inference("dataset/manipulated/manip_504.png")
