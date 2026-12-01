from datetime import date
from decimal import Decimal

from targa_zero.fines import Fine
from targa_zero.plates import Plate
from targa_zero.ports import FineSource
from targa_zero.source_mock import MockFineSource

MARCO = Plate("AB123CD")
LUCIA = Plate("GH456JK")


def fine_for(plate: Plate, reference: str) -> Fine:
    return Fine(
        plate=plate,
        reference=reference,
        amount=Decimal("42.00"),
        violation_date=date(2026, 11, 20),
        notified_on=date(2026, 12, 1),
        description="Sosta vietata",
    )


def test_mock_source_satisfies_the_protocol() -> None:
    assert isinstance(MockFineSource(), FineSource)


def test_mock_source_filters_by_plate() -> None:
    source = MockFineSource([fine_for(MARCO, "V-1"), fine_for(LUCIA, "V-2")])
    assert [f.reference for f in source.fetch_fines(MARCO)] == ["V-1"]


def test_mock_source_can_receive_new_fines() -> None:
    source = MockFineSource()
    assert source.fetch_fines(MARCO) == []
    source.add(fine_for(MARCO, "V-3"))
    assert len(source.fetch_fines(MARCO)) == 1
