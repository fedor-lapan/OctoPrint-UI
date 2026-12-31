from PySide6.QtWidgets import QApplication, QMainWindow, QSpinBox
import sys

app = QApplication(sys.argv)

class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.show()
        self.spinbox = QSpinBox()
        self.spinbox.setRange(-10, 10)
        self.spinbox.setSuffix("  dollars a week")
        self.spinbox.setPrefix("I want to make ")
        self.spinbox.setSingleStep(10)
        self.spinbox.lineEdit().setReadOnly(True)

        self.setCentralWidget(self.spinbox)


window = Window()
app.exec()