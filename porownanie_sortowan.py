import random
import matplotlib.pyplot as plt
import numpy as np

# algorytmy z licznikami
def bubble_sort(tablica):
    a = list(tablica)
    n = len(a)
    porownania = 0
    zamiany = 0

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            porownania += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                zamiany += 1
                swapped = True
        if not swapped:
            break
    return porownania, zamiany

def cocktail_sort(tablica):
    a = list(tablica)
    n = len(a)
    porownania = 0
    zamiany = 0

    start = 0
    end = n - 1
    swapped = True

    while swapped:
        swapped = False
        # Przejście w prawo (znajdujemy maksimum na końcu)
        for i in range(start, end):
            porownania += 1
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                zamiany += 1
                swapped = True

        if not swapped:
            break

        swapped = False
        end -= 1

        # Przejście w lewo (znajdujemy minimum na początku)
        for i in range(end - 1, start - 1, -1):
            porownania += 1
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                zamiany += 1
                swapped = True

        start += 1

    return porownania, zamiany



# generowanie danych i sprawdzenie dzialania
def generuj_dane_losowe(n, ziarno):
    rng = random.Random(ziarno)
    return [rng.randint(1, 10000) for _ in range(n)]


def generuj_dane_prawie_posortowane(n, ziarno, procent_zmian=0.05):
    rng = random.Random(ziarno)
    tablica = list(range(1, n + 1))
    liczba_zamian = max(1, int((n * procent_zmian) / 2))

    for _ in range(liczba_zamian):
        i = rng.randint(0, n - 1)
        j = rng.randint(0, n - 1)
        tablica[i], tablica[j] = tablica[j], tablica[i]

    return tablica


if __name__ == "__main__":
    rozmiary = [10, 50, 100, 200, 400]
    ziarno = 50

    algorytmy = {
        "Bąbelkowe": bubble_sort,
        "Koktajlowe": cocktail_sort
    }

    wyniki_losowe = {nazwa: {"porownania": [], "zamiany": []} for nazwa in algorytmy}
    wyniki_prawie = {nazwa: {"porownania": [], "zamiany": []} for nazwa in algorytmy}

    for n in rozmiary:
        dane_los = generuj_dane_losowe(n, ziarno)
        dane_prawie = generuj_dane_prawie_posortowane(n, ziarno, procent_zmian=0.05)

        for nazwa, funkcja_sortujaca in algorytmy.items():
            # Test na danych losowych
            p_los, z_los = funkcja_sortujaca(dane_los)
            wyniki_losowe[nazwa]["porownania"].append(p_los)
            wyniki_losowe[nazwa]["zamiany"].append(z_los)

            # Test na danych prawie posortowanych
            p_prawie, z_prawie = funkcja_sortujaca(dane_prawie)
            wyniki_prawie[nazwa]["porownania"].append(p_prawie)
            wyniki_prawie[nazwa]["zamiany"].append(z_prawie)

    # rysowanie wykresow
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    x = np.arange(len(rozmiary))
    szerokosc = 0.35

    # panel 1 - dane losowe
    ax1 = axes[0]
    i = 0
    for nazwa, dane in wyniki_losowe.items():
        offset = (i - 0.5) * szerokosc
        ax1.bar(x + offset, dane["porownania"], width=szerokosc, label=f"{nazwa} (Porównania)")
        i += 1

    ax1.set_title("Dane Losowe", fontsize=13, fontweight='bold')
    ax1.set_xlabel("Rozmiar tablicy (n)", fontsize=11)
    ax1.set_ylabel("Liczba operacji", fontsize=11)
    ax1.set_xticks(x)
    ax1.set_xticklabels(rozmiary)
    ax1.legend()
    ax1.grid(axis='y', linestyle=':', alpha=0.7)

    # panel 2 - dane prawie posortowane
    ax2 = axes[1]
    i = 0
    for nazwa, dane in wyniki_prawie.items():
        offset = (i - 0.5) * szerokosc
        ax2.bar(x + offset, dane["porownania"], width=szerokosc, label=f"{nazwa} (Porównania)")
        i += 1

    ax2.set_title("Dane Prawie Posortowane (5% zmian)", fontsize=13, fontweight='bold')
    ax2.set_xlabel("Rozmiar tablicy (n)", fontsize=11)
    ax2.set_ylabel("Liczba operacji", fontsize=11)
    ax2.set_xticks(x)
    ax2.set_xticklabels(rozmiary)
    ax2.legend()
    ax2.grid(axis='y', linestyle=':', alpha=0.7)

    plt.suptitle("Porównanie: Sortowanie Bąbelkowe vs Koktajlowe", fontsize=15, fontweight='bold')
    plt.tight_layout()

    nazwa_pliku = "porownanie_babelkowe_koktajlowe.png"
    plt.savefig(nazwa_pliku, dpi=300)
    print(f"Zapisano wykres: {nazwa_pliku}")
    plt.show()