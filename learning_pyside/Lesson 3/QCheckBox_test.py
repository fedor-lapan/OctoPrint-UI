from PySide6.QtWidgets import QApplication, QMainWindow, QCheckBox, QLabel
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
import sys

app = QApplication(sys.argv)

class Window(QMainWindow):

    def __init__(self):
        super().__init__()
        self.topics = []

        self.setWindowTitle("Pizza order")
        main_text = QLabel("Welcome to Papa Jones Piza !\nI hope yo have a great time ordering here !")
        main_text.setAlignment(
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop
        )
        main_text.setFont(QFont("Chalkboard", 30))
        default_font = QApplication.font()
        default_font.setPointSize(20)

        self.order_cb = QCheckBox("First of all, do you even want to order ?", main_text)
        self.order_cb.setChecked(True)
        self.order_cb.setFont(default_font)
        self.order_cb.move(5, 100)
        self.order_cb.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.order_cb.toggled.connect(self.shut_down)

        self.info_label = QLabel("info:\n", main_text)
        self.info_label.move(1000, 0)
        self.info_label.setFont(default_font)

        self.dough_cb = QCheckBox("Include dough to your pizza?", main_text)
        self.dough_cb.move(5, 150)
        self.dough_cb.setFont(default_font)
        self.dough_cb.toggled.connect(self.dough)
        self.dough_cb.setChecked(True)


        self.setCentralWidget(main_text)
    def shut_down(self):
        app.closeAllWindows()
        print("We only want real customers, no bots, SORRY : (")
        return True
    def dough(self, status):
        if status is True:
            self.topics.append("dough")
        else:
            self.topics.remove("dough")
        self.update_info()
    def update_info(self):
        string = "info:\n"
        for topic in self.topics:
            string += topic + "\n"
        self.info_label.setText((string))


window = Window()
window.show()
app.exec()