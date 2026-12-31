from PySide6.QtWidgets import QApplication, QMainWindow, QLineEdit
from PySide6.QtCore import QRegularExpression
import sys

app = QApplication(sys.argv)

class Window(QMainWindow):

    def __init__(self):
        super().__init__()
        self.line = QLineEdit()
        self.show()
        self.line.setMaxLength(100)
        self.line.setPlaceholderText("Please enter your password")
        self.setCentralWidget(self.line)
        self.line.setEchoMode(QLineEdit.Normal)
        #self.line.textChanged.connect(self.changed_text)
        self.line.returnPressed.connect(self.enter_pressed)
        self.line.textEdited.connect(self.edited_text)
        self.line.selectionChanged.connect(self.selection_changed)

    def enter_pressed(self):
        print(self.line.text())
    def selection_changed(self):
        if self.line.selectedText():
            self.line.setText("Dont even try")
            print("Someone tried to copy your password")
    def changed_text(self):
        print(self.line.text())
    def edited_text(self):
        print(self.line.text())


window = Window()
app.exec()

