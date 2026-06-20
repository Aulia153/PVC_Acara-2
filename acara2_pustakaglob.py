import glob

#Ambil semua file .jpg di dalam direktori
images = glob.glob('path/to/directory/*.jpg')

for image in images:
    print(image)