import random
import pytest
from sort_engine import SortowanieBabelkowe


@pytest.fixture
def silnik():
    """Fixture dostarczająca świeżą instancję silnika do każdego testu."""
    return SortowanieBabelkowe()


def test_wynik_posortowany(silnik):
    """ Dla losowej tablicy wynik końcowy jest posortowany rosnąco"""
    random.seed(42)
    oryginal = [random.randint(1, 100) for _ in range(25)]

    kroki = list(silnik.kroki(oryginal))
    ostatni_krok = kroki[-1]

    assert ostatni_krok.stan == sorted(oryginal)


def test_zachowanie_elementow(silnik):
    """ Zbiór elementów po sortowaniu jest identyczny jak przed sortowaniem (brak utraty/duplikatów)"""
    random.seed(123)
    oryginal = [random.randint(1, 50) for _ in range(20)]

    kroki = list(silnik.kroki(oryginal))
    ostatni_krok = kroki[-1]

    assert sorted(ostatni_krok.stan) == sorted(oryginal)


def test_koniec_jest_ostatni(silnik):
    """ KrokSortowania z koniec=True jest zawsze ostatnim wyemitowanym krokiem."""
    oryginal = [5, 2, 9, 1, 5, 6, 3]
    kroki = list(silnik.kroki(oryginal))

    for krok in kroki[:-1]:
        assert not krok.koniec

    assert kroki[-1].koniec


def test_wariant_a_specific():
    """ Dla tablicy posortowanej program konczy sie po jednym przejsciu"""
    silnik = SortowanieBabelkowe()
    posortowana = [1, 2, 3, 4, 5, 6]
    kroki = list(silnik.kroki(posortowana))

    zamiany_count = sum(1 for k in kroki if k.zamiana is not None)
    assert zamiany_count == 0

    kroki_robocze = [k for k in kroki if not k.koniec]
    assert len(kroki_robocze) == len(posortowana) - 1
    assert kroki[-1].koniec