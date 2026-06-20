from PIL import Image

#buka gambar 
img = Image.open ("path/to/directory/awl.jpg")

#konversi gambar ke grayscale dan simpan
img_gray = img.convert("L")
img_gray.save("path/to/save/gray_awl.png")

#simpan gambar dengan kompresi maksimal
img.save("path/tosave/compressed_awl.png", optimize=True)