from PySide6.QtWidgets import QMainWindow, QApplication
from PySide6.QtCore import QTime
from PySide6.QtGui import QIcon
import sys

MODIFIERS_MAC = {
    "ShiftModifier": "Shift key",
    "ControlModifier": "Command key",
    "AltModifier": "Option key",
    "MetaModifier": "Control key",
    "KeypadModifier": "numeric keypad key",
}
app = QApplication(sys.argv)
app.setWindowIcon(QIcon("game.png"))
class Window(QMainWindow):
    def __init__(self):
        self.presses = 0
        super().__init__()
        self.setWindowTitle("Final Exam")
        self.resize(500, 300)
    def update(self):
        self.setWindowTitle(f"Times tested: {self.presses}")
    def mousePressEvent(self, e):
        self.presses += 1
        print(f"Input: Pressed\nButton used: {e.button().name}",end="\n")
        self.determine_pos(e)
        self.determine_modifier(e)
        print(f"Time: {QTime.currentTime().toString("hh:mm")}")
        print("=========================================================")
        self.update()
    def mouseReleaseEvent(self, e):
        print(f"Input: Release\nButton used: {(e.button().name)}", end="\n")
        self.determine_pos(e)
        self.determine_modifier(e)
        print(f"Time: {QTime.currentTime().toString("hh:mm")}")
        print("=========================================================")

    def mouseDoubleClickEvent(self, e):
        print(f"\tInput: Double Click\nButton:{e.button().name}", end="\n")
        self.determine_pos(e)
        self.determine_modifier(e)
        print("=========================================================")

    def determine_pos(self, e):
        print(f"Position: x= {round(e.position().x())}, y= {round(e.position().y())}", end="\n")

    def determine_modifier(self, e):
        if e.modifiers():
            print(f"Modifier: {MODIFIERS_MAC[e.modifiers().name]}", end="\n")
        else:
            print("Modifier: None", end="\n")

window = Window()
window.show()
app.exec()