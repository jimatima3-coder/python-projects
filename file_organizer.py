
import os
import shutil

folder = input("Enter folder path: ")

for filename in os.listdir(folder):
    file_path = os.path.join(folder, filename)

    if os.path.isfile(file_path):
        extension = filename.split(".")[-1].lower()

        if extension == "pdf":
            destination = "PDF_Files"
        elif extension in ["jpg", "png", "jpeg"]:
            destination = "Images"
        else:
            destination = "Other_Files"

        os.makedirs(destination, exist_ok=True)
        shutil.move(file_path, os.path.join(destination, filename))

print("Files organized successfully!")
