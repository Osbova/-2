import sys
import random

from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QPushButton
from PyQt6.QtGui import QPainter, QColor, QPen, QBrush
from PyQt6.QtCore import Qt


class Ui_MainWindow:

    def setupUi(self, MainWindow: QMainWindow):
        MainWindow.setWindowTitle("Случайные окружности")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        MainWindow.setCentralWidget(self.centralwidget)
        self.btn_add = QPushButton("Добавить окружность", self.centralwidget)
        self.btn_add.setGeometry(20, 20, 200, 40)


class DrawingWidget(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.circles = []

    def add_random_circle(self):
        diameter = random.randint(20, 120)

        color = QColor(
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255),
        )

        w = max(self.width(), 1)
        h = max(self.height(), 1)
        x = random.randint(0, max(w - diameter, 1))
        y = random.randint(0, max(h - diameter, 1))

        self.circles.append((x, y, diameter, color))
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        for (x, y, d, color) in self.circles:
            painter.setBrush(QBrush(color))
            darker = QColor(
                max(color.red() - 60, 0),
                max(color.green() - 60, 0),
                max(color.blue() - 60, 0),
            )
            painter.setPen(QPen(darker, 2))
            painter.drawEllipse(x, y, d, d)


class MainWindow(QMainWindow, Ui_MainWindow):

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.canvas = DrawingWidget(self)
        self.setCentralWidget(self.canvas)

        self.btn_add.setParent(self.canvas)
        self.btn_add.move(20, 20)

        self.btn_add.clicked.connect(self.canvas.add_random_circle)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()