from PIL import Image

#Buka Gambar
img = Image.open("path/to/directory/awl.jpg")

#Ubah ukuran gambar
img_resized = img.resize((800, 600)) #mengubah ukuraan menjadi 800x600 pixel

#simpan gambar yang telah diubah ukurannya
img_resized.save("path/to/save/resized_awl.jpg")