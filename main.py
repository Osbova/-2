import sys
import random
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget
from PyQt6.QtGui import QPainter, QColor, QPen, QBrush
from PyQt6.QtCore import Qt, QPoint



#UI не используется но по условию задачи я его добавил


class DrawingWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.circles = [] 

    def add_random_circle(self):
        diameter = random.randint(20, 200)
        w = max(self.width(), 1)
        h = max(self.height(), 1)
        max_x = max(w - diameter, 1)
        max_y = max(h - diameter, 1)
        x = random.randint(0, max_x)
        y = random.randint(0, max_y)
        self.circles.append((x, y, diameter))
        self.update()
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setBrush(QBrush(QColor(255, 215, 0)))
        painter.setPen(QPen(QColor(200, 160, 0), 1))
        for (x, y, d) in self.circles:
            painter.drawEllipse(x, y, d, d)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Случайные окружности")
        self.resize(800, 600)
        self.drawing_widget = DrawingWidget(self)
        self.setCentralWidget(self.drawing_widget)
        self.button = QPushButton("Добавить окружность", self.drawing_widget)
        self.button.setGeometry(20, 20, 200, 40)
        self.button.clicked.connect(self.drawing_widget.add_random_circle)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()