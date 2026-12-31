from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QMainWindow, QApplication, QListWidget, QListWidgetItem
from PySide6.QtCore import QSize
import sys
app = QApplication(sys.argv)
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("My App")

        listwidget = QListWidget()
        listwidget.addItems(["One", "Two", "Three"])
        qlistitem = QListWidgetItem(QIcon("otje.webp"), "Otje")
        listwidget.setIconSize(QSize(200, 200))
        listwidget.addItem(qlistitem)

        # In QListWidget there are two separate signals for the item, and the str
        listwidget.currentItemChanged.connect(self.index_changed)
        listwidget.currentTextChanged.connect(self.text_changed)

        self.setCentralWidget(listwidget)

    def index_changed(self, index):  # Not an index, index is a QListWidgetItem
        print(index.icon())

    def text_changed(self, text):  # text is a str
        print(text)


window = MainWindow()
window.show()
app.exec()