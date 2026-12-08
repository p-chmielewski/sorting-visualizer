from PyQt6.QtCore import QThread, pyqtSignal
from sort_engine import SilnikSortujacy


class WatekSortujacy(QThread):
    # Definicja sygnałów klasy QThread
    krok_wykonany = pyqtSignal(list, object)  # stan tablicy, obiekt KrokSortowania
    zakonczono = pyqtSignal(int, int)          # liczba porównań, liczba zamian

    def __init__(self, silnik: SilnikSortujacy, tablica: list[int], opoznienie_ms: int):
        super().__init__()
        self.silnik = silnik
        self.tablica = tablica
        self.opoznienie_ms = opoznienie_ms
        self._zatrzymany = False

    def zatrzymaj(self):
        """Kooperatywne zatrzymanie wątku poprzez ustawienie flagi"""
        self._zatrzymany = True

    def run(self):
        # Wyłuskanie nazwy wariantu do komunikatu startowego
        wariant_nazwa = type(self.silnik).__name__.replace("Sortowanie", "").lower()
        print(f"Watek uruchomiony (wariant: {wariant_nazwa}, n={len(self.tablica)}, opoznienie={self.opoznienie_ms}ms)")

        porownania = 0
        zamiany = 0

        for krok in self.silnik.kroki(self.tablica):
            # Sprawdzenie flagi zatrzymania na początku każdej iteracji
            if self._zatrzymany:
                break

            # Zliczanie statystyk na podstawie wystąpienia par w kroku
            if krok.porownanie is not None:
                porownania += 1
            if krok.zamiana is not None:
                zamiany += 1

            # wysyłamy kopię stanu tablicy (list(krok.stan)),
            # aby wątek GUI nie pracował na tej samej referencji, którą silnik modyfikuje w tle.
            self.krok_wykonany.emit(list(krok.stan), krok)

            # Odczekanie zadanego opóźnienia w milisekundach
            self.msleep(self.opoznienie_ms)

            if krok.koniec:
                break

        # Po zakończeniu pętli lub przerwaniu emitujemy podsumowanie
        self.zakonczono.emit(porownania, zamiany)
        print(f"zakonczono: porownania={porownania} zamiany={zamiany}")