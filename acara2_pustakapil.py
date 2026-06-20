from PIL import Image

#Buka gambar dan tampilkan
image_path = 'path/to/directory/awl.jpg'
img = Image.open(image_path)
img.show()

#memprroses gambar
img_resized = img.resize((100, 100))
img_resized.show()