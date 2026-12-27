from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton
import sys

app = QApplication(sys.argv)
window = QMainWindow()
window.show()
windows_passed = 1
window.setWindowTitle("Window n1")
button = QPushButton("Press me")
window.setCentralWidget(button)
def title_changed():
    print("\tchanged the title")
window.windowTitleChanged.connect(title_changed)
def window_scrolled():
    global windows_passed
    print("You pressed the button, which means you:\n", end="")
    window.setWindowTitle(f"Window n{windows_passed}")
    windows_passed += 1



button.clicked.connect(window_scrolled)
app.exec()