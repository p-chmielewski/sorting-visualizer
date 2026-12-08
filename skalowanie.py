import random
import matplotlib.pyplot as plt
from sort_engine import SortowanieBabelkowe


def zmierz_wydajnosc(silnik_klasa, rozmiary, ziarno=50):
    wyniki = []

    # Przykładowa instancja do pobrania nazwy wariantu do wydruków i wykresu
    silnik_temp = silnik_klasa()
    wariant_nazwa = type(silnik_temp).__name__.replace("Sortowanie", "").lower()

    for n in rozmiary:
        random.seed(ziarno)
        tablica = [random.randint(1, 10000) for _ in range(n)]
        silnik = silnik_klasa()
        porownania = 0
        zamiany = 0

        for krok in silnik.kroki(tablica):
            if krok.porownanie is not None:
                porownania += 1
            if krok.zamiana is not None:
                zamiany += 1

        print(f"Wariant: {wariant_nazwa} | n={n} -> porownania={porownania}, zamiany={zamiany}")
        wyniki.append((n, porownania, zamiany))

    return wariant_nazwa, wyniki


if __name__ == "__main__":
    rozmiary = [10, 50, 100, 200, 400]
    silnik_klasa = SortowanieBabelkowe
    wariant_nazwa, wyniki = zmierz_wydajnosc(silnik_klasa, rozmiary)

    ns = [w[0] for w in wyniki]
    porownania = [w[1] for w in wyniki]
    zamiany = [w[2] for w in wyniki]

    # Rysowanie wykresu liniowego w matplotlib
    plt.figure(figsize=(10, 6))
    plt.plot(ns, porownania, marker='o', linestyle='-', linewidth=2, label='Porównania', color = "green")
    plt.plot(ns, zamiany, marker='s', linestyle='--', linewidth=2, label='Zamiany', color = "purple")

    plt.title(f"Skalowanie algorytmu sortowania – wariant: {wariant_nazwa}", fontsize=14)
    plt.xlabel("Rozmiar tablicy (n)", fontsize=12)
    plt.ylabel("Liczba operacji", fontsize=12)
    plt.legend(fontsize=11)
    plt.grid(True, linestyle=':', alpha=0.7)

    nazwa_pliku = "sortowanie_skalowanie.png"
    plt.savefig(nazwa_pliku, dpi=300)
    print(f"Zapisano wykres: {nazwa_pliku}")

    plt.show()