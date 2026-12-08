from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional, Tuple


@dataclass
class KrokSortowania:
    porownanie: Optional[Tuple[int, int]]
    zamiana: Optional[Tuple[int, int]]
    stan: list[int]
    koniec: bool


class SilnikSortujacy(ABC):
    @abstractmethod
    def kroki(self, tablica):
        pass



class SortowanieBabelkowe(SilnikSortujacy):
    def kroki(self, tablica):
        A = list(tablica)
        n = len(A)
        if n <= 1:
            yield KrokSortowania(porownanie=None, zamiana=None, stan=list(A), koniec=True)
            return
        zamiana = True
        while zamiana:
            zamiana = False
            j = 0
            while j < n - 1:
                porownanie_para = (j, j + 1)
                zamiana_para = None
                if A[j] > A[j + 1]:
                    A[j], A[j + 1] = A[j + 1], A[j]
                    zamiana = True
                    zamiana_para = (j, j + 1)
                yield KrokSortowania(
                    porownanie=porownanie_para,
                    zamiana=zamiana_para,
                    stan=list(A),
                    koniec=False
                )
                j += 1

        yield KrokSortowania(
            porownanie=None,
            zamiana=None,
            stan=list(A),
            koniec=True
        )

