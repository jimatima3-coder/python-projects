
import os
import shutil

def organize_files(folder):

    categories = {
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
        "Videos": [".mp4", ".mkv", ".mov"],
        "Audio": [".mp3", ".wav"],
        "Archives": [".zip", ".rar"]
    }

    moved = 0

    for filename in os.listdir(folder):

        source = os.path.join(folder, filename)

        if not os.path.isfile(source):
            continue

        extension = os.path.splitext(filename)[1].lower()

        for category, extensions in categories.items():

            if extension in extensions:

                target_folder = os.path.join(folder, category)
                os.makedirs(target_folder, exist_ok=True)

                destination = os.path.join(
                    target_folder, filename
                )

                if not os.path.exists(destination):
                    shutil.move(source, destination)
                    moved += 1

                break

    print("FILE ORGANIZER PRO")
    print("--------------------")
    print("Files organized:", moved)
    print("Organization completed!")

# Safe test folder
test_folder = "organizer_test"
os.makedirs(test_folder, exist_ok=True)

with open(os.path.join(test_folder, "sample.txt"), "w") as f:
    f.write("Sample document")

organize_files(test_folder)
