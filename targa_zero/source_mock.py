"""Una fonte di multe finta, per la demo e per i test. Nessun dato reale."""

from collections.abc import Iterable

from targa_zero.fines import Fine
from targa_zero.plates import Plate


class MockFineSource:
    """Restituisce le multe che le sono state date, filtrate per targa.

    Non eredita da ``FineSource``: soddisfa il Protocol e basta.
    """

    name = "mock"

    def __init__(self, fines: Iterable[Fine] = ()) -> None:
        self._fines = list(fines)

    def add(self, fine: Fine) -> None:
        """Simula l'arrivo di una multa nuova (utile nella demo: "arriva una multa!")."""
        self._fines.append(fine)

    def fetch_fines(self, plate: Plate) -> list[Fine]:
        return [fine for fine in self._fines if fine.plate == plate]
