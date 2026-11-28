from PySide6.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

class AboutWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("About - Heat Transfer")
        self.resize(400, 450)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)

        title_label = QLabel("Heat Transfer Simulation")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #d9534f;")

    
        image_label = QLabel()
        pixmap = QPixmap("HEATTRANS.png")
        image_label.setPixmap(pixmap.scaled(250, 180, Qt.KeepAspectRatio))
        image_label.setAlignment(Qt.AlignCenter)


        info_label = QLabel("סימולציית מעבר חום בין שני גופים\n"
            "נוצר במסגרת קורס פיזיקה במחשב\n"
            "מגיש: ינון גבריאל דבי")
        info_label.setAlignment(Qt.AlignCenter)
        info_label.setStyleSheet("font-size: 14px; margin: 10px;")

        
        github_url = "https://github.com/YinonGabriel/Lesson5"
        link_label = QLabel(f'<a href="{github_url}">לחץ כאן למעבר לפרויקט ב-GitHub</a>')
        link_label.setAlignment(Qt.AlignCenter)
        link_label.setOpenExternalLinks(True)
        link_label.setStyleSheet("font-size: 14px; margin: 10px;")

       
        close_button = QPushButton("Close")
        close_button.clicked.connect(self.close)

        layout.addWidget(title_label)
        layout.addWidget(image_label)
        layout.addWidget(info_label)
        layout.addWidget(link_label)
        layout.addWidget(close_button)

        self.setLayout(layout)