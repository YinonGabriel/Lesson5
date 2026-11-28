import sys
from PySide6.QtWidgets import (QApplication, QWidget, QLabel, QPushButton,
    QSlider, QDoubleSpinBox, QHBoxLayout, QVBoxLayout, QGridLayout, QFileDialog)
from PySide6.QtCore import Qt, QTimer
from AboutWindow import AboutWindow
from GraphWindow import GraphWindow
from body import Body




class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.about_window = AboutWindow()
        self.graph_window = GraphWindow(self)

        self.dt = 0.05  
        self.current_time = 0.0
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []

        self.timer = QTimer()
        self.timer.setInterval(50)
        self.timer.timeout.connect(self.timer_method)
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.resize(650, 420)

        main_layout = QVBoxLayout()

        top_layout = QHBoxLayout()

        self.left_slider = QSlider(Qt.Vertical)
        self.left_slider.setRange(0, 200)
        self.left_slider.setValue(200)
        self.left_slider.valueChanged.connect(self.left_temperature_changed)


        self.left_body_label = QLabel()
        self.left_body_label.setFixedSize(120, 180)
        self.left_body_label.setStyleSheet("background-color: rgb(255, 0, 0);")


        center_top_layout = QVBoxLayout()
        self.conductivity_label = QLabel("Conductivity")
        self.conductivity_label.setAlignment(Qt.AlignCenter)

        self.conductivity_spin = QDoubleSpinBox()
        self.conductivity_spin.setRange(0.01, 100.0)
        self.conductivity_spin.setValue(1.00)
        self.conductivity_spin.setSuffix(" J/s°C")

        self.connector_label = QLabel()
        self.connector_label.setFixedHeight(30)
        self.connector_label.setStyleSheet("background-color: gray;")

        center_top_layout.addWidget(self.conductivity_label)
        center_top_layout.addWidget(self.conductivity_spin)
        center_top_layout.addWidget(self.connector_label)

        self.right_body_label = QLabel()
        self.right_body_label.setFixedSize(120, 180)
        self.right_body_label.setStyleSheet("background-color: rgb(0, 0, 0);")

        self.right_slider = QSlider(Qt.Vertical)
        self.right_slider.setRange(0, 200)
        self.right_slider.setValue(0)
        self.right_slider.valueChanged.connect(self.right_temperature_changed)

        top_layout.addWidget(self.left_slider)
        top_layout.addWidget(self.left_body_label)
        top_layout.addLayout(center_top_layout)
        top_layout.addWidget(self.right_body_label)
        top_layout.addWidget(self.right_slider)

    
        bottom_layout = QHBoxLayout()

        left_grid = QGridLayout()
        self.left_temp_label = QLabel("200.0 °C")
        self.left_temp_label.setAlignment(Qt.AlignCenter)
        self.left_temp_label.setStyleSheet("background-color: black; border: 1px solid gray;")

        self.left_mass_spin = QDoubleSpinBox()
        self.left_mass_spin.setRange(0.01, 1000.0)
        self.left_mass_spin.setValue(10.00)
        self.left_mass_spin.setSuffix(" kg")

        self.left_hcap_spin = QDoubleSpinBox()
        self.left_hcap_spin.setRange(0.01, 100.0)
        self.left_hcap_spin.setValue(0.40)
        self.left_hcap_spin.setSuffix(" J/kg°C")

        left_grid.addWidget(QLabel("Temp."), 0, 0)
        left_grid.addWidget(self.left_temp_label, 0, 1)
        left_grid.addWidget(QLabel("Mass"), 1, 0)
        left_grid.addWidget(self.left_mass_spin, 1, 1)
        left_grid.addWidget(QLabel("H. Cap."), 2, 0)
        left_grid.addWidget(self.left_hcap_spin, 2, 1)

        buttons_layout = QVBoxLayout()
        self.start_button = QPushButton("Start")
        self.start_button.setCheckable(True)
        self.start_button.clicked.connect(self.start_stop_button_method)

        self.graphs_button = QPushButton("Graphs")
        self.graphs_button.clicked.connect(self.graph_window.show)
        self.about_button = QPushButton("About")
        self.about_button.clicked.connect(self.about_window.show)


        buttons_layout.addWidget(self.start_button)
        buttons_layout.addWidget(self.graphs_button)
        buttons_layout.addWidget(self.about_button)

        
        right_grid = QGridLayout()
        self.right_temp_label = QLabel("0.0 °C")
        self.right_temp_label.setAlignment(Qt.AlignCenter)
        self.right_temp_label.setStyleSheet("background-color: black; border: 1px solid gray;")

        self.right_mass_spin = QDoubleSpinBox()
        self.right_mass_spin.setRange(0.01, 1000.0)
        self.right_mass_spin.setValue(10.00)
        self.right_mass_spin.setSuffix(" kg")

        self.right_hcap_spin = QDoubleSpinBox()
        self.right_hcap_spin.setRange(0.01, 100.0)
        self.right_hcap_spin.setValue(0.40)
        self.right_hcap_spin.setSuffix(" J/kg°C")

        right_grid.addWidget(self.right_temp_label, 0, 0)
        right_grid.addWidget(QLabel("Temp."), 0, 1)
        right_grid.addWidget(self.right_mass_spin, 1, 0)
        right_grid.addWidget(QLabel("Mass"), 1, 1)
        right_grid.addWidget(self.right_hcap_spin, 2, 0)
        right_grid.addWidget(QLabel("H. Cap."), 2, 1)

        bottom_layout.addLayout(left_grid)
        bottom_layout.addLayout(buttons_layout)
        bottom_layout.addLayout(right_grid)

        main_layout.addLayout(top_layout)
        main_layout.addLayout(bottom_layout)
        self.setLayout(main_layout)

    def left_temperature_changed(self):
        temp = self.left_slider.value()
        self.left_temp_label.setText(f"{temp:.1f} °C")
        red = int((temp / 200) * 255)
        self.left_body_label.setStyleSheet(f"background-color: rgb({red}, 0, 0);")

    def right_temperature_changed(self):
        temp = self.right_slider.value()
        self.right_temp_label.setText(f"{temp:.1f} °C")
        red = int((temp / 200) * 255)
        self.right_body_label.setStyleSheet(f"background-color: rgb({red}, 0, 0);")

    def start_stop_button_method(self):
        if self.start_button.isChecked():
            self.start_button.setText("Stop")

            self.body1 = Body(self.left_mass_spin.value(),self.left_hcap_spin.value(),self.left_slider.value())
            self.body2 = Body(self.right_mass_spin.value(),self.right_hcap_spin.value(),self.right_slider.value())
            self.conductivity = self.conductivity_spin.value()

            self.current_time = 0.0
            self.time_history = [0.0]
            self.body1_temp_history = [self.body1.temperature]
            self.body2_temp_history = [self.body2.temperature]

            self.timer.start()
        else:
            self.start_button.setText("Start")
            self.timer.stop()

    def timer_method(self):
        t1 = self.body1.temperature
        t2 = self.body2.temperature

        i1 = self.conductivity * (t2 - t1)
        i2 = self.conductivity * (t1 - t2)

        dq1 = i1 * self.dt
        dq2 = i2 * self.dt

        new_t1 = self.body1.add_heat(dq1)
        new_t2 = self.body2.add_heat(dq2)

        self.current_time += self.dt
        self.time_history.append(self.current_time)
        self.body1_temp_history.append(new_t1)
        self.body2_temp_history.append(new_t2)

        self.left_slider.setValue(round(new_t1))
        self.right_slider.setValue(round(new_t2))

        self.left_temp_label.setText(f"{new_t1:.1f} °C")
        self.right_temp_label.setText(f"{new_t2:.1f} °C")

        red1 = int((new_t1 / 200) * 255)
        red2 = int((new_t2 / 200) * 255)
        self.left_body_label.setStyleSheet(f"background-color: rgb({red1}, 0, 0);")
        self.right_body_label.setStyleSheet(f"background-color: rgb({red2}, 0, 0);")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())