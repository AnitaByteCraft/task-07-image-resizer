import os
from PIL import Image

# -----Input and output folders------
input_folder = "images"        # =>(Folder where your images are stored)
output_folder = "resized"      # =>(Folder to save resized images)

# ------Desired size (width, height)------
size = (400, 400)

# -------Create output folder if not exists------
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# -------Process each file in input folder------
for file_name in os.listdir(input_folder):
    try:
        # Build full path
        file_path = os.path.join(input_folder, file_name)
        
        # Open image
        with Image.open(file_path) as img:
            # Resize
            resized_img = img.resize(size)
            
            # Save in output folder as PNG
            output_path = os.path.join(output_folder, os.path.splitext(file_name)[0] + ".png")
            resized_img.save(output_path)
            
            print(f"✅ {file_name} resized and saved as {output_path}")
    except Exception as e:
        print(f"⚠️ Could not process {file_name}: {e}")
