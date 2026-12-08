from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QColor, QBrush
from PyQt6.QtCore import Qt


class WidokSlupkowy(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.stan = []
        self.krok = None

    def ustaw_stan(self, stan, krok):
        """Zapisuje nowy stan tablicy oraz obiekt kroku i zleca przerysowanie."""
        self.stan = stan
        self.krok = krok
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        w = self.width()
        h = self.height()
        n = len(self.stan)

        if n == 0:
            return

        max_val = max(self.stan) if max(self.stan) > 0 else 1
        bar_width = w / n

        # Definicje kolorów
        default_color = QColor("blue")  # zwykłe słupki
        compare_color = QColor("orange")   # porównywane
        swap_color = QColor("red")      # zamieniane
        done_color = QColor("green")      #po zakończeniu

        is_done = self.krok and self.krok.koniec

        for i, val in enumerate(self.stan):
            # Wysokość słupka proporcjonalna do wartości elementu
            bar_height = (val / max_val) * (h - 20)
            x = i * bar_width
            y = h - bar_height - 10

            color = default_color
            if is_done:
                color = done_color
            elif self.krok:
                if self.krok.zamiana and i in self.krok.zamiana:
                    color = swap_color
                elif self.krok.porownanie and i in self.krok.porownanie:
                    color = compare_color

            painter.setBrush(QBrush(color))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawRect(int(x), int(y), max(1, int(bar_width - 1)), int(bar_height))