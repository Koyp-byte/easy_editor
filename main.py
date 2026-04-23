from PyQt5.QtWidgets import (
    QApplication, QWidget,
    QFileDialog, QLabel,
    QHBoxLayout, QVBoxLayout,
    QPushButton, QListWidget
)

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
import os
from PIL import Image, ImageFilter, ImageOps
from PIL.ImageFilter import BLUR, CONTOUR, SHARPEN


class ImageProcessor():
    def __init__(self):
        self.image = None
        self.filename = None
        self.dir = None
        self.original_image = None
        self.save_dir = '/Modifilter'
    def loadImage(self, dir, filename):
        self_dir = dir
        self.filename = filename
        image_path = os.path.join(dir, filename)
        self.image = Image.open(image_path)
        self.original_image = self.image.copy()

    def showImage(self, path):
        pixmapimage = QPixmap(path)
        width, height = label_image.width(), label_image.height()
        scaled_pixmap = pixmapimage.scaled(width, height, Qt.KeepAspectRatio)
        label_image.setPixmap(scaled_pixmap)
        label_image.setVisible(True)

    def saveImage(self):
        path = os.path.join(workdir, self.save_dir)
        if not (os.path.exists(path) or os.path.isdir(path)):
            os.mkdir(path)
        fullname = os.path.join(path, self.filename)
        self.image.save(fullname)

    def resetImage(self):
        if self.original_image is None:
            return
        self.image = self.original_image.copy()
        self.showImage(os.path.join(workdir, self.filename))
    

    def do_grayscale(self):
        self.image = ImageOps.grayscale(self.image)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def do_invert(self):
        self.image = ImageOps.invert(self.image)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)


    def do_flip(self):
        self.image = ImageOps.flip(self.image)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)


    def do_mirror(self):
        self.image = ImageOps.mirror(self.image)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)


    def do_colorize(self):
        self.image = ImageOps.colorize(self.image, 'purple', 'black')
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)


    def do_blur(self):
        self.image = self.image.filter(BLUR)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)


    def do_countour(self):
        self.image = self.image.filter(CONTOUR)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)


    def do_sharpen(self):
        self.image = self.image.filter(SHARPEN)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)






app = QApplication([])
window = QWidget()
window.resize(700, 500)
window.setWindowTitle('Easy Editor')

label_image = QLabel('картинка')
dir_button = QPushButton('папка')
files_list = QListWidget()

grayscale_btn = QPushButton('Ч/Б')
colorize_purple_black_btn = QPushButton('Фиол-ёрный')
invert_btn = QPushButton('негатив')
flip_btn = QPushButton('повернуть по вертикале')
mirrir_btn = QPushButton('повернуть по горизонтале')
blur_btn = QPushButton('блюр')
countour_btn = QPushButton('контур')
sharpen_btn = QPushButton('резкость')
save_btn = QPushButton('сохранить')
clear_btn = QPushButton('удалить фильтры')

main_layout = QHBoxLayout()
col_1 = QVBoxLayout()
col_2 = QVBoxLayout()
row_1 = QHBoxLayout()
row_2 = QHBoxLayout()

col_1.addWidget(dir_button)
col_1.addWidget(files_list)

col_2.addWidget(label_image)

row_1.addWidget(grayscale_btn)
row_1.addWidget(colorize_purple_black_btn)
row_1.addWidget(flip_btn)
row_1.addWidget(mirrir_btn)
row_1.addWidget(invert_btn)

row_2.addWidget(blur_btn)
row_2.addWidget(sharpen_btn)
row_2.addWidget(countour_btn)
row_2.addWidget(save_btn)
row_2.addWidget(clear_btn)

col_2.addLayout(row_1)
col_2.addLayout(row_2)

main_layout.addLayout(col_1, 30)
main_layout.addLayout(col_2, 70)

window.setLayout(main_layout)

workdir = ''

def chooseWorkdir():
    global workdir
    workdir = QFileDialog.getExistingDirectory()
    print(workdir)


def filter(files, extensions):
    result = []
    for file in files:
        for ext in extensions:
            if file.endswith(ext):
                result.append(file)
    return result

def showFilenamesList():
    extensions = ['.jpg', '.jpeg', '.png']
    chooseWorkdir()
    files = filter(os.listdir(workdir), extensions)
    files_list.clear()
    for file in files:
        files_list.addItem(file)

def showChosenImage():
    #логика показа картинки в интерфейсе.
    if files_list.currentRow() >= 0:
        filename = files_list.currentItem().text()
        workimage.loadImage(workdir, filename)
        workimage.showImage(os.path.join(workdir, workimage.filename))




workimage = ImageProcessor()


dir_button.clicked.connect(showFilenamesList)
files_list.currentRowChanged.connect(showChosenImage)

save_btn.clicked.connect(workimage.saveImage)
clear_btn.clicked.connect(workimage.resetImage)
colorize_purple_black_btn.clicked.connect(workimage.do_colorize)
grayscale_btn.clicked.connect(workimage.do_grayscale)
invert_btn.clicked.connect(workimage.do_invert)
flip_btn.clicked.connect(workimage.do_flip)
mirrir_btn.clicked.connect(workimage.do_mirror)
blur_btn.clicked.connect(workimage.do_blur)
countour_btn.clicked.connect(workimage.do_countour)
sharpen_btn.clicked.connect(workimage.do_sharpen)

window.show()
app.exec_()















































































