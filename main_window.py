import random
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QSlider, QLabel
)
from PyQt6.QtCore import Qt
from bar_widget import WidokSlupkowy
from sort_engine import SortowanieBabelkowe
from sort_thread import WatekSortujacy


class OknoGlowne(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sortowanie - wariant: babelkowe")
        self.resize(800, 600)

        # Konfiguracja początkowa tablicy
        self.n = 30
        self.tablica_startowa = [random.randint(10, 100) for _ in range(self.n)]
        self.aktualny_stan = list(self.tablica_startowa)

        self.watek = None
        self.porownania_licznik = 0
        self.zamiany_licznik = 0

        # Główny układ okna
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # Widok słupkowy
        self.widok_slupkowy = WidokSlupkowy()
        self.widok_slupkowy.ustaw_stan(self.aktualny_stan, None)
        main_layout.addWidget(self.widok_slupkowy, stretch=1)

        # Etykieta statystyk
        self.label_info = QLabel("Porównania: 0 | Zamiany: 0")
        self.label_info.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(self.label_info)

        # Panel sterowania (przyciski i suwak)
        controls_layout = QHBoxLayout()

        self.btn_start = QPushButton("Start")
        self.btn_stop = QPushButton("Stop")
        self.btn_stop.setEnabled(False)
        self.btn_losuj = QPushButton("Losuj ponownie")

        controls_layout.addWidget(self.btn_start)
        controls_layout.addWidget(self.btn_stop)
        controls_layout.addWidget(self.btn_losuj)

        # Suwak prędkości (opóźnienia w ms)
        self.slider_label = QLabel("Opóźnienie: 50 ms")
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setRange(5, 500)
        self.slider.setValue(50)
        self.slider.valueChanged.connect(self.zmien_opoznienie)

        controls_layout.addWidget(self.slider_label)
        controls_layout.addWidget(self.slider)

        main_layout.addLayout(controls_layout)

        # Połączenie przycisków ze slotami
        self.btn_start.clicked.connect(self.start_sortowania)
        self.btn_stop.clicked.connect(self.stop_sortowania)
        self.btn_losuj.clicked.connect(self.losuj_ponownie)

    def losuj_ponownie(self):
        if self.watek and self.watek.isRunning():
            return
        self.tablica_startowa = [random.randint(10, 100) for _ in range(self.n)]
        self.aktualny_stan = list(self.tablica_startowa)
        self.porownania_licznik = 0
        self.zamiany_licznik = 0
        self.label_info.setText("Porównania: 0 | Zamiany: 0")
        self.widok_slupkowy.ustaw_stan(self.aktualny_stan, None)

    def zmien_opoznienie(self, value):
        self.slider_label.setText(f"Opóźnienie: {value} ms")
        if self.watek and self.watek.isRunning():
            self.watek.opoznienie_ms = value

    def start_sortowania(self):
        if self.watek and self.watek.isRunning():
            return

        self.porownania_licznik = 0
        self.zamiany_licznik = 0
        self.label_info.setText("Porównania: 0 | Zamiany: 0")

        # Inicjalizacja silnika i wątku roboczego
        silnik = SortowanieBabelkowe()
        opoznienie = self.slider.value()

        self.watek = WatekSortujacy(silnik, self.tablica_startowa, opoznienie)
        self.watek.krok_wykonany.connect(self.obsluz_krok)
        self.watek.zakonczono.connect(self.obsluz_zakonczenie)

        # Blokada przycisków na czas sortowania
        self.btn_start.setEnabled(False)
        self.btn_losuj.setEnabled(False)
        self.btn_stop.setEnabled(True)

        self.watek.start()

    def stop_sortowania(self):
        if self.watek and self.watek.isRunning():
            self.watek.zatrzymaj()

    def obsluz_krok(self, stan, krok):
        self.aktualny_stan = stan
        self.widok_slupkowy.ustaw_stan(stan, krok)

        if krok.porownanie is not None:
            self.porownania_licznik += 1
        if krok.zamiana is not None:
            self.zamiany_licznik += 1

        self.label_info.setText(f"Porównania: {self.porownania_licznik} | Zamiany: {self.zamiany_licznik}")

    def obsluz_zakonczenie(self, porownania, zamiany):
        self.porownania_licznik = porownania
        self.zamiany_licznik = zamiany
        self.label_info.setText(f"Porównania: {porownania} | Zamiany: {zamiany}")

        # Przywrócenie interfejsu
        self.btn_start.setEnabled(True)
        self.btn_losuj.setEnabled(True)
        self.btn_stop.setEnabled(False)