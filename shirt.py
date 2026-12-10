import sys
from PIL import Image, ImageOps
import os



if len(sys.argv) > 3 :
    sys.exit("Too many command-line arguments")
if len(sys.argv) <3 :
    sys.exit("Too few command-line arguments")

input_extension = os.path.splitext(sys.argv[1])[1].lower()
output_extension = os.path.splitext(sys.argv[2])[1].lower()



if input_extension not in (".jpg", ".jpeg", ".png") or output_extension not in (".jpg", ".jpeg", ".png"):
    sys.exit("Invalid output")

if input_extension != output_extension:
    sys.exit("Input and output have different extensions")
try:
   
   photo = Image.open(sys.argv[1])
   shirt = Image.open("TCHONANG0 (123).png")
   print(shirt.size)
   print(shirt.mode)
   print(photo.mode)
   photo = ImageOps.fit(photo,shirt.size)
   photo.paste(shirt,mask=shirt)
   photo.save(sys.argv[2])

   




except FileNotFoundError:
    sys.exit("Input does not exist")
