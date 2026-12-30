from PySide6.QtWidgets import QCheckBox, QApplication, QLabel, QMainWindow
import sys
from PySide6.QtCore import Qt
app = QApplication(sys.argv)
class Window(QMainWindow):

    def __init__(self):
        super().__init__()

        check_box = QCheckBox("Click if you like Ice cream")
        check_box.stateChanged.connect(self.state_changed)
        self.setCentralWidget(check_box)
    def state_changed(self, state):
        if state == 2:
            print("Checked")
        elif state == 0:
            print("Un checked")
        

window = Window()
window.show()
app.exec()