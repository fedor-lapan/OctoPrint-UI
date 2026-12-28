from PySide6.QtWidgets import (
QApplication,
QMainWindow
)
import sys

app = QApplication(sys.argv)

class MyWindow(QMainWindow):
    def mouseDoubleClickEvent(self, event, /) -> None:
        print("Mouse was double clicked")


window = MyWindow()
window.setWindowTitle("Test of mouse events")
window.show()
#window.mo
#window.mouseDoubleClickEvent = mouse_pressed

app.exec()