import csv
import os
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QComboBox, QPushButton, QMessageBox
)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


class GraphWindow(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window  
        self.setWindowTitle("Graph Window")
        self.resize(620, 420)

        main_layout = QHBoxLayout(self)

        self.figure = Figure(figsize=(5, 4))
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.ax = self.figure.add_subplot(111)
        self._style_axes()
        main_layout.addWidget(self.canvas, stretch=3)

        controls_layout = QVBoxLayout()

        self.body_selector = QComboBox()
        self.body_selector.addItems(["Body 1", "Body 2"])

        self.draw_button = QPushButton("Draw")
        self.draw_button.clicked.connect(self.draw_graph)

        self.clear_button = QPushButton("Clear")
        self.clear_button.clicked.connect(self.clear_graph)

        self.export_button = QPushButton("Export to CSV")
        self.export_button.clicked.connect(self.export_to_csv)

        for widget in (self.body_selector, self.draw_button, self.clear_button, self.export_button):
            widget.setFixedHeight(36)
            controls_layout.addWidget(widget)

        controls_layout.addStretch()
        main_layout.addLayout(controls_layout, stretch=1)

    def _style_axes(self):
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.ax.grid(True, linestyle="--", alpha=0.5)
        self.figure.tight_layout()

    def draw_graph(self):
        times = self.main_window.time_history
        if not times:
            QMessageBox.warning(self, "No Data", "No simulation data yet. Run the simulation first.")
            return

        selected_body = self.body_selector.currentText()

        if selected_body == "Body 1":
            temps = self.main_window.body1_temp_history
            self.ax.plot(times, temps, color="red", linewidth=2, label="Body 1")
        else:
            temps = self.main_window.body2_temp_history
            self.ax.plot(times, temps, color="blue", linewidth=2, label="Body 2")

        self.ax.legend()
        self.canvas.draw()

    def clear_graph(self):
        self.ax.clear()
        self._style_axes()
        self.canvas.draw()

    def export_to_csv(self):
        times = self.main_window.time_history
        t1_list = self.main_window.body1_temp_history
        t2_list = self.main_window.body2_temp_history

        if not times:
            QMessageBox.warning(self, "No Data", "No simulation data to export.")
            return

        filename = "heat_transfer_results.csv"
        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Time (s)", "Body 1 Temp (°C)", "Body 2 Temp (°C)"])
            for t, t1, t2 in zip(times, t1_list, t2_list):
                writer.writerow([round(t, 2), round(t1, 2), round(t2, 2)])

        
        os.startfile(filename)