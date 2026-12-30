from PySide6.QtWidgets import QApplication, QComboBox, QMainWindow
import sys
app = QApplication(sys.argv)

class Window(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.show()
        self.setWindowTitle("QComboBox")
        self.box = QComboBox()
        self.box.addItems(["one", "two", "three", "four"])
        self.setCentralWidget(self.box)
        self.box.currentIndexChanged.connect(self.get_index)
        self.box.currentTextChanged.connect(self.get_value)
        self.box.setInsertPolicy(QComboBox.InsertPolicy.InsertAtTop)
        self.setCentralWidget(self.box)

    def get_index(self, index):
        print(index)

    def get_value(self, text):
        print(text)


window = Window()

app.exec()