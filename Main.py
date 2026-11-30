import sys

from PySide6.QtWidgets import QApplication, QHBoxLayout, QWidget


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Heat Transfer")
        self.setupUI()

    def setupUI(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(0)

        left_body = QWidget()
        left_body.setFixedSize(140, 200)
        left_body.setStyleSheet("background-color: rgb(255, 0, 0);")

        connector = QWidget()
        connector.setFixedSize(100, 20)
        connector.setStyleSheet("background-color: rgb(128, 128, 128);")

        right_body = QWidget()
        right_body.setFixedSize(140, 200)
        right_body.setStyleSheet("background-color: rgb(0, 0, 0);")

        layout.addWidget(left_body)
        layout.addWidget(connector)
        layout.addWidget(right_body)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())