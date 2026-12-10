from PIL import Image
from PIL import ImageFilter


class ImageEditor:
    def __init__(self, file):
        self.file_name:str = file
        self.original:Image.Image = None
        self.changed = []

    def open(self):
        try:
            self.original = Image.open(self.file_name)
        except:
            print("File not found!")
        self.original.show()

    def do_bw(self):
        gray = self.original.convert("L")
        self.changed.append(gray)
        gray.save("_grayscale.".join(self.file_name.split(".")[-2:]))


myImage = ImageEditor("pes.jpg")
myImage.open()
myImage.do_bw()