import os
import shutil

# folders
executables_folder = "Executables"
images_folder = "Images"
documents_folder = "Documents"

# file type lists
exe_ext = [".exe"]
image_ext = [".jpg", ".jpeg", ".png", ".bmp", ".gif", ".webp", ".tiff"]

# create folders if they don't exist
os.makedirs(executables_folder, exist_ok=True)
os.makedirs(images_folder, exist_ok=True)
os.makedirs(documents_folder, exist_ok=True)

# scan current directory
for file in os.listdir("."):
    if os.path.isfile(file):
        _, ext = os.path.splitext(file)
        ext = ext.lower()

        if ext in exe_ext:
            shutil.move(file, os.path.join(executables_folder, file))
        elif ext in image_ext:
            shutil.move(file, os.path.join(images_folder, file))
        else:
            shutil.move(file, os.path.join(documents_folder, file))

print("Files organized successfully.")