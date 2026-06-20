from PIL import Image

#Buka gamabar yang ada
img = Image.open("path/to/directory/awl.jpg")

#Simpan gambar ke format lain, mialnya PNG
img.save("path/to/save/awl.png")

#Simpan gambar ke lokasi yaang berbeda dengan nama yang sama
img.save("path/to/save/new_awl.jpg")

#Simpan gambar dengan kualitas yang berbeda (khusus untuk format JPEG)
img.save("path/to/save/awl_quality.jpg", quality=85)