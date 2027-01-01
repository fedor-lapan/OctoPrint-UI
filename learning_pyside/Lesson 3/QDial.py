from PySide6.QtWidgets import QApplication, QMainWindow, QDial
import sys

app = QApplication(sys.argv)
class Window(QMainWindow):

    def __init__(self):
        super().__init__()
        self.show()
        self.dial = QDial()
        self.dial.setRange(-40, 40)
        self.dial.setValue(0)
        self.dial.valueChanged.connect(self.value_changed)
        self.setCentralWidget(self.dial)
    def value_changed(self, value):
        print(value)
window = Window()
app.exec()