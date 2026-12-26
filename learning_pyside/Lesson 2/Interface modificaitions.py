from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton
import sys

app = QApplication(sys.argv)
window = QMainWindow()
window.show()
window.setWindowTitle("Useless button")
button = QPushButton("Press me but do it wisely")
def button_clicked():
    button.setEnabled(False)
    button.setText("You did it, no way back")
button.clicked.connect(button_clicked)
window.setCentralWidget(button)
app.exec()