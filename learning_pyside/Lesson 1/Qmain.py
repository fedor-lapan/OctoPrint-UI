import sys

from PySide6.QtCore import QSize
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton
from PySide6.QtCore import QSize
from PySide6.QtGui import QIcon
# Subclass QMainWindow to customize your application's main window

app = QApplication(sys.argv) # setting up QApplication
window = QMainWindow() # making a Widget object

window.setWindowTitle("Test") # modifying the window object to set a custom parameter
window.setFixedSize(QSize(300, 400)) # another object to modify
window.setWindowIcon(QIcon("game.png"))

window.show() # show window
# ( parent widgets don't show by default  )

app.exec() # launch event loop
