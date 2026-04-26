import os
import numpy as np
from PIL import Image
import tensorflow as tf

def find_good_preset():
    model = tf.keras.models.load_model('models/cnn_model.keras')
    manip_dir = 'dataset/manipulated'
    
    for f in os.listdir(manip_dir):
        if f.endswith('.png'):
            img_path = os.path.join(manip_dir, f)
            img = Image.open(img_path).convert('RGB')
            img_resized = img.resize((128, 128))
            img_array = np.array(img_resized) / 255.0
            img_array = np.expand_dims(img_array, axis=0)
            
            prob = model.predict(img_array, verbose=0)[0][0]
            if prob > 0.8:
                print(f"Found good tampered image: {f} with probability {prob:.4f}")
                return
    print("Could not find a highly confident tampered image.")

if __name__ == '__main__':
    find_good_preset()
