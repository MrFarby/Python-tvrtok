from PyQt5.QtWidgets import (
    QApplication, QWidget,
    QHBoxLayout, QVBoxLayout,
    QPushButton, QListWidget, QLabel
)


app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Prázdne okno')

row = QHBoxLayout()
main_win.setLayout(row)

col1 = QVBoxLayout()
row.addLayout(col1)

folder = QPushButton("Folder")
col1.addWidget(folder)

image_list = QListWidget()
col1.addWidget(image_list)

col2 = QVBoxLayout()
row.addLayout(col2)

image = QLabel("image")
col2.addWidget(image)

tools = QHBoxLayout()
col2.addLayout(tools)

left = QPushButton("Left")
tools.addWidget(left)

right = QPushButton("Right")
tools.addWidget(right)

mirror = QPushButton("Mirror")
tools.addWidget(mirror)

sharpness = QPushButton("Sharpness")
tools.addWidget(sharpness)

black_and_white = QPushButton("B&W")
tools.addWidget(black_and_white)

main_win.show()
app.exec()