import os
import numpy as np
from PIL import Image, ImageDraw
import random

def create_dataset(base_path="dataset", num_samples=1000, img_size=(224, 224)):
    os.makedirs(os.path.join(base_path, "authentic"), exist_ok=True)
    os.makedirs(os.path.join(base_path, "manipulated"), exist_ok=True)
    
    for i in range(num_samples):
        # Create a random background color image
        bg_color = (random.randint(50, 200), random.randint(50, 200), random.randint(50, 200))
        img = Image.new('RGB', img_size, color=bg_color)
        draw = ImageDraw.Draw(img)
        
        # Draw some random shapes
        for _ in range(random.randint(2, 5)):
            shape_type = random.choice(['rectangle', 'ellipse'])
            x1 = random.randint(0, 150)
            y1 = random.randint(0, 150)
            x2 = random.randint(x1+20, 224)
            y2 = random.randint(y1+20, 224)
            color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            if shape_type == 'rectangle':
                draw.rectangle([x1, y1, x2, y2], fill=color)
            else:
                draw.ellipse([x1, y1, x2, y2], fill=color)
                
        # Save authentic
        if i < num_samples // 2:
            img.save(os.path.join(base_path, "authentic", f"auth_{i}.png"))
        else:
            # Create a copy-move forgery or noise
            manip_type = random.choice(['copy_move', 'noise'])
            if manip_type == 'copy_move':
                # Copy a 60x60 region
                box = (40, 40, 100, 100)
                region = img.crop(box)
                img.paste(region, (random.randint(110, 160), random.randint(110, 160)))
            else:
                # Add salt and pepper noise in a specific region
                img_array = np.array(img)
                noise_x, noise_y = random.randint(0, 180), random.randint(0, 180)
                for nx in range(noise_x, min(noise_x+40, 224)):
                    for ny in range(noise_y, min(noise_y+40, 224)):
                        if random.random() > 0.5:
                            img_array[nx, ny] = [255, 255, 255]
                        else:
                            img_array[nx, ny] = [0, 0, 0]
                img = Image.fromarray(img_array)
            img.save(os.path.join(base_path, "manipulated", f"manip_{i}.png"))
            
    print(f"Generated {num_samples} images at {img_size} in '{base_path}'")

if __name__ == "__main__":
    create_dataset(num_samples=1000)
