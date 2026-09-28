import os
import shutil

folder="TestFiles"

files=os.listdir(folder)

for file in files:
    extension=os.path.splitext(file)[1].lower()

    if extension in [".jpg",".jpeg",".png"]:
        category="Images"

    elif extension in [".mp3",".wav"]:
        category="Audio"

    elif extension in [".mp4",".mkv"]:
        category="Videos"

    elif extension in [".pdf",".docx",".txt"]:
        category="Documents"

    elif extension in [".py",".c",".java"]:
        category="Programs"

    else:
        category="Others"

    category_folder=os.path.join(folder,category)

    if not os.path.exists(category_folder):
        os.mkdir(category_folder)

    source=os.path.join(folder,file)
    destination=os.path.join(category_folder,file)

    shutil.move(source,destination)
print("Files organized successfully!!!!!")