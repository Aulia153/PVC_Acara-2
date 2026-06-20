import os

#tentukan path directory
directory = 'path/to/directory'

#List semua file dalam directory
for filename in os.listdir(directory):
    if filename.endswith(".jpg") or filename.endswith(".png"):
        print(os.path.join(directory, filename))
        