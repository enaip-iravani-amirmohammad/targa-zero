"""I contratti (porte) che il servizio usa senza sapere chi li implementa."""

from typing import Protocol, runtime_checkable

from targa_zero.fines import Fine
from targa_zero.plates import Plate


@runtime_checkable
class FineSource(Protocol):
    """Una fonte di multe: oggi finta (MockFineSource), domani una vera."""

    name: str

    def fetch_fines(self, plate: Plate) -> list[Fine]:
        """Tutte le multe note alla fonte per questa targa (anche quelle già viste)."""
        ...
