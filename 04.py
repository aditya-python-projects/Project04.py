import os
import shutil

path = "C:/Users/YourName/Downloads"

files = os.listdir(path)

for file in files:
    if ".jpg" in file:
        shutil.move(path + "/" + file, path +"/Images/" + file)
    elif ".pdf" in file:
        shutil.move(path + "/" + file, path +"/PDFs" + file)    