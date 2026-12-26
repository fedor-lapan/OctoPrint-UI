from PySide6.QtWidgets import QApplication, QPushButton, QMainWindow
import sys

app = QApplication(sys.argv)
window =  QMainWindow()
window.setWindowTitle("Receiving data")
def button_pressed():
    global state
    state = not state
    print("Pressed", state)
state = False
button = QPushButton("Press me pls")
button.setCheckable(True)
button.pressed.connect(button_pressed)
window.setCentralWidget(button)
button.setChecked(state)

window.show()
app.exec()()