# gui_main.py
import sys
import time
import json
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QLineEdit, QMessageBox
)
from PyQt6.QtCore import QTimer
from scraper import get_crypto_price


class CryptoParserGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Крипто-парсер (bynex.by)")
        self.setGeometry(300, 300, 400, 300)

        layout = QVBoxLayout()

        self.label_input = QLabel("Введите пару (например: BTCUSDT):")
        layout.addWidget(self.label_input)

        self.symbol_input = QLineEdit("BTCUSDT")
        layout.addWidget(self.symbol_input)

        self.btn_start = QPushButton("Запустить обновление")
        self.btn_start.clicked.connect(self.start_updates)
        layout.addWidget(self.btn_start)

        self.price_label = QLabel("Курс: --")
        layout.addWidget(self.price_label)

        self.volume_label = QLabel("Объём 24ч: --")
        layout.addWidget(self.volume_label)

        self.change_label = QLabel("Изменение: --")
        layout.addWidget(self.change_label)

        self.setLayout(layout)

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_price)

    def start_updates(self):
        self.symbol = self.symbol_input.text().upper()
        if not self.symbol:
            QMessageBox.critical(self, "Ошибка", "Введите торговую пару!")
            return
        self.update_price()  # Первое обновление
        self.timer.start(10000)  # Каждые 10 секунд

    def update_price(self):
        data = get_crypto_price(self.symbol)
        if "error" in data:
            self.price_label.setText("Ошибка загрузки")
        else:
            self.price_label.setText(f"Курс: ${data['price']}")
            self.volume_label.setText(f"Объём 24ч: {data['volume']}")
            self.change_label.setText(f"Изменение: {data['change_24h']}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CryptoParserGUI()
    window.show()
    sys.exit(app.exec())