import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractSpinBox,
    QApplication,
    QDoubleSpinBox,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)

from AboutWindow import AboutWindow


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Heat Transfer")
        self.about_window = AboutWindow()
        self.setupUI()

    def setupUI(self):
        layout = QGridLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setHorizontalSpacing(0)
        layout.setVerticalSpacing(10)

        left_body = QWidget()
        left_body.setFixedSize(140, 200)
        left_body.setStyleSheet("background-color: rgb(255, 0, 0);")

        connector = QWidget()
        connector.setFixedSize(100, 20)
        connector.setStyleSheet("background-color: rgb(128, 128, 128);")

        right_body = QWidget()
        right_body.setFixedSize(140, 200)
        right_body.setStyleSheet("background-color: rgb(0, 0, 0);")

        left_slider = QSlider(Qt.Orientation.Vertical)
        left_slider.setRange(-100, 500)
        left_slider.setValue(20)
        left_slider.setFixedHeight(200)
        left_slider.setFixedWidth(20)

        right_slider = QSlider(Qt.Orientation.Vertical)
        right_slider.setRange(-100, 500)
        right_slider.setValue(20)
        right_slider.setFixedHeight(200)
        right_slider.setFixedWidth(20)

        left_temperature = QDoubleSpinBox()
        left_temperature.setRange(-100, 500)
        left_temperature.setDecimals(0)
        left_temperature.setSuffix(" °C")
        left_temperature.setReadOnly(True)
        left_temperature.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        left_temperature.setValue(left_slider.value())
        left_slider.valueChanged.connect(left_temperature.setValue)

        right_temperature = QDoubleSpinBox()
        right_temperature.setRange(-100, 500)
        right_temperature.setDecimals(0)
        right_temperature.setSuffix(" °C")
        right_temperature.setReadOnly(True)
        right_temperature.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        right_temperature.setValue(right_slider.value())
        right_slider.valueChanged.connect(right_temperature.setValue)

        left_mass = QDoubleSpinBox()
        left_mass.setRange(0.01, 1_000_000)
        left_mass.setDecimals(2)
        left_mass.setValue(1.0)
        left_mass.setSuffix(" kg")

        right_mass = QDoubleSpinBox()
        right_mass.setRange(0.01, 1_000_000)
        right_mass.setDecimals(2)
        right_mass.setValue(1.0)
        right_mass.setSuffix(" kg")

        left_heat_capacity = QDoubleSpinBox()
        left_heat_capacity.setRange(0.01, 1_000_000)
        left_heat_capacity.setDecimals(2)
        left_heat_capacity.setValue(1.0)
        left_heat_capacity.setSuffix(" J/kg°C")

        right_heat_capacity = QDoubleSpinBox()
        right_heat_capacity.setRange(0.01, 1_000_000)
        right_heat_capacity.setDecimals(2)
        right_heat_capacity.setValue(1.0)
        right_heat_capacity.setSuffix(" J/kg°C")

        def make_fields(fields):
            panel = QWidget()
            panel.setFixedWidth(168)
            fields_layout = QVBoxLayout(panel)
            fields_layout.setContentsMargins(0, 0, 0, 0)
            for label, spinbox in fields:
                field_layout = QVBoxLayout()
                field_layout.setContentsMargins(0, 0, 0, 0)
                field_layout.addWidget(QLabel(label))
                spinbox.setFixedWidth(168)
                field_layout.addWidget(spinbox)
                fields_layout.addLayout(field_layout)
            return panel

        left_fields = make_fields(
            (
                ("temperature", left_temperature),
                ("mass", left_mass),
                ("heat capacity", left_heat_capacity),
            )
        )
        right_fields = make_fields(
            (
                ("temperature", right_temperature),
                ("mass", right_mass),
                ("heat capacity", right_heat_capacity),
            )
        )

        left_side = QWidget()
        left_side.setFixedWidth(168)
        left_side_layout = QHBoxLayout(left_side)
        left_side_layout.setContentsMargins(0, 0, 0, 0)
        left_side_layout.setSpacing(8)
        left_side_layout.addWidget(left_slider)
        left_side_layout.addWidget(left_body)

        right_side = QWidget()
        right_side.setFixedWidth(168)
        right_side_layout = QHBoxLayout(right_side)
        right_side_layout.setContentsMargins(0, 0, 0, 0)
        right_side_layout.setSpacing(8)
        right_side_layout.addWidget(right_body)
        right_side_layout.addWidget(right_slider)

        conductivity_label = QLabel("Conductivity")
        conductivity = QDoubleSpinBox()
        conductivity.setRange(0.01, 1000)
        conductivity.setDecimals(2)
        conductivity.setValue(1.0)
        conductivity.setSuffix(" J/s°C")
        conductivity.setFixedWidth(100)

        conductivity_layout = QVBoxLayout()
        conductivity_layout.setContentsMargins(0, 0, 0, 0)
        conductivity_layout.addWidget(
            conductivity_label, alignment=Qt.AlignmentFlag.AlignCenter
        )
        conductivity_layout.addWidget(conductivity)

        start_button = QPushButton("Start")
        start_button.setCheckable(True)
        graphs_button = QPushButton("Graphs")
        about_button = QPushButton("About")
        about_button.clicked.connect(self.about_window.show)

        buttons_panel = QWidget()
        buttons_panel.setFixedWidth(100)
        buttons_layout = QVBoxLayout(buttons_panel)
        buttons_layout.setContentsMargins(0, 0, 0, 0)
        buttons_layout.setSpacing(8)
        for button in (start_button, graphs_button, about_button):
            button.setFixedSize(100, 32)
            buttons_layout.addWidget(button)

        layout.addLayout(conductivity_layout, 0, 1)
        layout.addWidget(left_side, 1, 0)
        layout.addWidget(connector, 1, 1, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(right_side, 1, 2)
        layout.addWidget(left_fields, 2, 0)
        layout.addWidget(
            buttons_panel,
            2,
            1,
            alignment=Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter,
        )
        layout.addWidget(right_fields, 2, 2)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())