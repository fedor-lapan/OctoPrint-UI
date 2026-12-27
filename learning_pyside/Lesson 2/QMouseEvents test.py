from PySide6.QtWidgets import (
QApplication,
QMainWindow
)
import sys

app = QApplication(sys.argv)
window = QMainWindow()
window.setWindowTitle("Test of mouse events")
window.show()
def mouse_pressed(event):
    print("Mouse was pressed")
window.mouseDoubleClickEvent = mouse_pressed

app.exec()