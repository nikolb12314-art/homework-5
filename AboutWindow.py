from PySide6.QtWidgets import QApplication, QWidget, QLabel
from PySide6.QtGui import QPixmap

class AboutWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('About Me')
        self.email = QLabel('nikol.b12314@gmail.com', self)
        self.email.setGeometry(20,20,300,80)
        self.email.setStyleSheet('font-size: 16px; color: purple')
        self.my_name = QLabel('Nikol Butvinik', self)
        self.my_name.setGeometry(20,20,300,30)
        self.my_name.setStyleSheet('font-size: 20px; color: purple')

        self.image_label = QLabel(self)
        pixmap = QPixmap('photo.jpeg')
        pixmap = pixmap.scaled(200, 200)
        self.image_label.setPixmap(pixmap)
        self.image_label.setGeometry(50, 100, 200, 200)

        self.github_link = QLabel('<a href="https://github.com/nikolb12314-art/homework-5">GitHub Repository</a>', self)
        self.github_link.setGeometry(20, 20, 300, 120)
        self.github_link.setStyleSheet('font-size: 16px;')
        self.github_link.setOpenExternalLinks(True)

if __name__ == '__main__':
    app = QApplication()
    window = AboutWindow()
    window.show()
    app.exec()