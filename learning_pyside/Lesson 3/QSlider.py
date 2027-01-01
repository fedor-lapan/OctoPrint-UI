from PySide6.QtWidgets import QApplication, QSlider, QMainWindow
import sys

app = QApplication(sys.argv)

class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.show()
        self.slider = QSlider()
        self.slider.setRange(-10, 10)

        self.slider.valueChanged.connect(self.value_changed)
        self.slider.sliderMoved.connect(self.position_changed)
        self.slider.sliderPressed.connect(self.pressed)
        self.slider.sliderReleased.connect(self.released)

        self.setCentralWidget(self.slider)

    def value_changed(self, value):
        print(value)

    def position_changed(self, position):
        print(position)

    def pressed(self):
        print("Pressed")

    def released(self):
        print("Released")
window = Window()
app.exec()