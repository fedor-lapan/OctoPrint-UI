from PySide6.QtWidgets import QLabel, QApplication, QMainWindow
import sys
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
app = QApplication(sys.argv)
class Window(QMainWindow):

    def __init__(self):
        super().__init__()
        image_label = QLabel()
        image_label.setPixmap(QPixmap("otje.webp"))
        image_label.setScaledContents(True)
        image_label.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight
        )


        label = QLabel("Otje the cat: ", image_label)
        font = label.font()
        font.setPointSize(30)
        label.move(20, 20)
        label.setFont(font)
        label.setAlignment(
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop
        )
        self.setCentralWidget(image_label)
window = Window()
window.show()
app.exec()