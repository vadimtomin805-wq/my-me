import sys
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel,
    QPushButton, QFrame
)

APP_NAME = "NEXUS Messenger"
APP_VERSION = "1.0.0"


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"{APP_NAME} — {APP_VERSION}")
        self.resize(760, 500)
        self.setMinimumSize(560, 380)

        root = QWidget()
        root.setObjectName("root")
        layout = QVBoxLayout(root)
        layout.setContentsMargins(36, 32, 36, 32)
        layout.setSpacing(16)

        title = QLabel("NEXUS")
        title.setObjectName("title")
        subtitle = QLabel("MESSENGER")
        subtitle.setObjectName("subtitle")

        card = QFrame()
        card.setObjectName("card")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(26, 24, 26, 24)
        card_layout.setSpacing(12)

        status = QLabel("✓  Приложение успешно запущено")
        status.setObjectName("status")
        description = QLabel(
            "Установка прошла успешно, и приложение работает.\n\n"
            "Это стартовая тестовая версия NEXUS Messenger.\n"
            "Регистрация, отправка сообщений и подключение к серверу "
            "пока не реализованы."
        )
        description.setObjectName("description")
        description.setWordWrap(True)

        close_button = QPushButton("Закрыть")
        close_button.setCursor(Qt.PointingHandCursor)
        close_button.clicked.connect(self.close)

        card_layout.addWidget(status)
        card_layout.addWidget(description)
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addStretch()
        layout.addWidget(card)
        layout.addStretch()
        layout.addWidget(close_button, alignment=Qt.AlignRight)

        self.setCentralWidget(root)
        self.setStyleSheet("""
            QWidget#root {
                background: #171923;
                color: #f4f5fb;
                font-family: "Segoe UI";
            }
            QLabel#title {
                color: #ffffff;
                font-size: 34px;
                font-weight: 800;
                letter-spacing: 2px;
            }
            QLabel#subtitle {
                color: #9da6c5;
                font-size: 11px;
                font-weight: 700;
                letter-spacing: 4px;
            }
            QFrame#card {
                background: #222637;
                border: 1px solid #343b54;
                border-radius: 18px;
            }
            QLabel#status {
                color: #65e6a5;
                font-size: 20px;
                font-weight: 700;
            }
            QLabel#description {
                color: #c7cbe0;
                font-size: 14px;
                line-height: 1.5;
            }
            QPushButton {
                background: #5865f2;
                color: white;
                border: 0;
                border-radius: 9px;
                padding: 11px 24px;
                font-size: 14px;
                font-weight: 600;
            }
            QPushButton:hover { background: #7180ff; }
            QPushButton:pressed { background: #4652d8; }
        """)


def main():
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setFont(QFont("Segoe UI", 10))
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
