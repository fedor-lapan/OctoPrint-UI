from PySide6.QtWidgets import  QApplication, QMainWindow, QPushButton
import sys

app = QApplication(sys.argv)
window = QMainWindow()
window.setWindowTitle("Signals and Slots")
window.show()
button = QPushButton("Press me")
button.setCheckable(True)
window.setCentralWidget(button)
def button_pressed():
    print("pressed")
def button_released():
    print("released")

button.clicked.connect(button_pressed)
button.released.connect(button_released)

app.exec()