from PySide6.QtWidgets import (QWidget, QPushButton, QComboBox,
    QHBoxLayout, QVBoxLayout)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class GraphWindow(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window 
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Graph Window")
        self.resize(650, 420)

        main_layout = QHBoxLayout()

        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        self.ax = self.figure.add_subplot(111)
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")

        controls_layout = QVBoxLayout()

        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2"])

        self.draw_button = QPushButton("Draw")
        self.draw_button.clicked.connect(self.draw_graph)
        self.clear_button = QPushButton("Clear")
        self.clear_button.clicked.connect(self.clear_graph)
        self.export_button = QPushButton("Export to CSV")

        controls_layout.addWidget(self.body_combo)
        controls_layout.addWidget(self.draw_button)
        controls_layout.addWidget(self.clear_button)
        controls_layout.addWidget(self.export_button)
        controls_layout.addStretch()

        main_layout.addWidget(self.canvas, stretch=3)
        main_layout.addLayout(controls_layout, stretch=1)

        self.setLayout(main_layout)

    def draw_graph(self):
        times = self.main_window.time_history

        if len(times) == 0:
            return
        selected_body = self.body_combo.currentText()

        if selected_body == "Body 1":
            temps = self.main_window.body1_temp_history
            self.ax.plot(times, temps, label="Body 1")
        else:
            temps = self.main_window.body2_temp_history
            self.ax.plot(times, temps, label="Body 2")

        self.ax.legend()
        self.canvas.draw()

    def clear_graph(self):
        self.ax.clear()
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.canvas.draw()