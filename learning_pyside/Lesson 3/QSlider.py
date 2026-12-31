from PySide6.QtWidgets import QApplication, QSlider, QMainWindow
import sys

app = QApplication(sys.argv)

class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.show()
        self.slider = QSlider()


