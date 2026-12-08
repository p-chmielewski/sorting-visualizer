# Wizualizator sortowania bąbelkowego (PyQt6)

Aplikacja okienkowa w PyQt6, która wizualizuje działanie sortowania bąbelkowego krok po kroku. Projekt zawiera też skrypty do pomiaru liczby operacji i porównania z sortowaniem koktajlowym (cocktail sort).

## Funkcje

- **Animacja sortowania bąbelkowego** na wykresie słupkowym: porównywane słupki są pomarańczowe, zamieniane czerwone, a po zakończeniu całość robi się zielona.
- **Sterowanie animacją:** wylosowanie nowych danych, zatrzymanie, wznowienie, spowolnienie i przyspieszenie.
- **Skalowanie liczby operacji:** zliczanie porównań i zamian dla rosnącego rozmiaru tablicy oraz wykres tych wartości.
- **Porównanie bubble sort i cocktail sort** na danych losowych (pseudolosowych) i na danych prawie posortowanych, aby zobaczyć różnicę w wydajności obu algorytmów.
- **Testy jednostkowe** silnika sortowania (pytest).

## Wymagania

- Python 3.10+
- PyQt6
- matplotlib
- numpy
- pytest (do testów)


## Uruchomienie

Aplikacja z animacją:

```bash
python main.py
```

Wykres skalowania liczby porównań i zamian (zapisuje `sortowanie_skalowanie.png`):

```bash
python skalowanie.py
```

Porównanie bubble sort z cocktail sort (dane losowe i prawie posortowane):

```bash
python porownanie_sortowan.py
```

Testy:

```bash
pytest
```

## Struktura projektu

| Plik | Opis |
|------|------|
| `main.py` | punkt wejścia aplikacji |
| `main_window.py` | główne okno i sterowanie animacją |
| `bar_widget.py` | widget rysujący słupki i podświetlający porównania i zamiany |
| `sort_engine.py` | silnik sortowania jako generator kroków, niezależny od GUI |
| `sort_thread.py` | wątek roboczy (`QThread`) wysyłający kroki do GUI sygnałami |
| `skalowanie.py` | pomiar liczby porównań i zamian oraz wykres |
| `porownanie_sortowan.py` | porównanie bubble sort i cocktail sort |
| `test_sort_engine.py` | testy silnika |

## Jak to działa

Silnik sortowania jest generatorem: przy każdym kroku zwraca obiekt `KrokSortowania` (para porównywana, para zamieniana, kopia stanu tablicy, znacznik końca). Dzięki temu logika sortowania nie zależy od PyQt6 i można ją testować osobno. Wątek `QThread` odbiera kroki, odczekuje zadane opóźnienie i wysyła stan do interfejsu sygnałem `krok_wykonany`. Zatrzymanie działa kooperatywnie, przez flagę sprawdzaną w każdej iteracji.

## Wizualizacja sortowania
![Wizualizacja sortowania](Sortowanie_babelkowe_wizualizacja.png)

## Porównanie sortowania bąbelkowego z sortowaniem koktajlowym
![Porównanie sortowań](porownanie_babelkowe_koktajlowe.png)
