from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import Qt
import sys

app = QApplication(sys.argv)
window = QMainWindow()

class Mouse:
    def __init__(self, window):
        """
        This class rebinds specific mouse events to serial output
        :param window: QMainWindow type, for event access
        """
        window.mousePressEvent = self.pressed
        window.mouseDoubleClickEvent = self.double_click
        return None
    def pressed(self, e):
        if e.button== Qt.MouseButton.RightButton:
            print("Left pressed")
        print("test")
        print(e)
    def double_click(self, e):
        print("Double click")

mouse = Mouse(window)
window.show()
app.exec()
