from datetime import date
from decimal import Decimal
from typing import Any

import pytest

from targa_zero.errors import InvalidFineError
from targa_zero.fines import Fine, FineStatus, apply_discount, to_cents
from targa_zero.plates import Plate

NOTIFIED = date(2026, 12, 1)


def make_fine(**changes: Any) -> Fine:
    """Una multa di esempio: 42,00 euro, notificata il 1 dicembre 2026."""
    data: dict[str, Any] = {
        "plate": Plate("AB123CD"),
        "reference": "V-2026-0001",
        "amount": Decimal("42.00"),
        "violation_date": date(2026, 11, 20),
        "notified_on": NOTIFIED,
        "description": "Sosta vietata",
    }
    data.update(changes)
    return Fine(**data)


# --- importi -----------------------------------------------------------------


@pytest.mark.parametrize(
    ("amount", "expected"),
    [
        ("42.00", "29.40"),  # l'esempio della schermata Home
        ("42", "29.40"),
        ("87.00", "60.90"),
        ("173.00", "121.10"),
        ("0.05", "0.04"),  # 0.035 -> mezzo centesimo per eccesso
        ("10.01", "7.01"),  # 7.007 -> 7.01
    ],
)
def test_apply_discount(amount: str, expected: str) -> None:
    assert apply_discount(Decimal(amount)) == Decimal(expected)


def test_to_cents_rounds_half_up() -> None:
    assert to_cents(Decimal("1.005")) == Decimal("1.01")
    assert to_cents(Decimal("1.004")) == Decimal("1.00")


def test_full_and_discounted_amount() -> None:
    fine = make_fine()
    assert fine.full_amount == Decimal("42.00")
    assert fine.discounted_amount == Decimal("29.40")


def test_amount_due_includes_fees_but_discounts_only_the_sanction() -> None:
    fine = make_fine(fees=Decimal("12.50"))
    assert fine.amount_due(NOTIFIED) == Decimal("41.90")  # 29.40 + 12.50
    assert fine.amount_due(date(2026, 12, 7)) == Decimal("54.50")  # 42.00 + 12.50


def test_amount_due_is_zero_when_paid() -> None:
    fine = make_fine().mark_paid(date(2026, 12, 2))
    assert fine.amount_due(date(2026, 12, 2)) == Decimal("0.00")


# --- scadenze e conto alla rovescia -----------------------------------------------


def test_deadlines() -> None:
    fine = make_fine()
    assert fine.discount_deadline == date(2026, 12, 6)
    assert fine.payment_deadline == date(2027, 1, 30)


@pytest.mark.parametrize(
    ("today", "days_left", "active"),
    [
        (date(2026, 12, 1), 5, True),  # giorno della notifica
        (date(2026, 12, 3), 3, True),  # "ancora 3 giorni" come nella Home
        (date(2026, 12, 6), 0, True),  # ultimo giorno: 0 giorni ma sconto valido
        (date(2026, 12, 7), 0, False),  # scaduto
        (date(2027, 3, 1), 0, False),
    ],
)
def test_discount_countdown(today: date, days_left: int, active: bool) -> None:
    fine = make_fine()
    assert fine.discount_days_left(today) == days_left
    assert fine.is_discount_active(today) is active


def test_no_discount_when_not_allowed() -> None:
    fine = make_fine(discount_allowed=False)
    assert fine.discount_deadline is None
    assert not fine.is_discount_active(NOTIFIED)
    assert fine.discount_days_left(NOTIFIED) == 0
    assert fine.amount_due(NOTIFIED) == Decimal("42.00")
    assert fine.status(NOTIFIED) is FineStatus.DUE


@pytest.mark.parametrize(
    ("today", "status"),
    [
        (date(2026, 12, 1), FineStatus.DISCOUNTED),
        (date(2026, 12, 6), FineStatus.DISCOUNTED),
        (date(2026, 12, 7), FineStatus.DUE),
        (date(2027, 1, 30), FineStatus.DUE),
        (date(2027, 1, 31), FineStatus.OVERDUE),
    ],
)
def test_status(today: date, status: FineStatus) -> None:
    assert make_fine().status(today) is status


# --- pagamento -----------------------------------------------------------------


def test_mark_paid_returns_a_copy() -> None:
    fine = make_fine()
    paid = fine.mark_paid(date(2026, 12, 2))
    assert paid.paid_on == date(2026, 12, 2)
    assert paid.status(date(2026, 12, 2)) is FineStatus.PAID
    assert paid.discount_days_left(date(2026, 12, 2)) == 0
    assert fine.paid_on is None  # l'originale non cambia


def test_mark_paid_twice_is_an_error() -> None:
    paid = make_fine().mark_paid(date(2026, 12, 2))
    with pytest.raises(InvalidFineError, match="already paid"):
        paid.mark_paid(date(2026, 12, 3))


def test_mark_paid_before_violation_is_an_error() -> None:
    with pytest.raises(InvalidFineError, match="before the violation"):
        make_fine().mark_paid(date(2026, 1, 1))


def test_with_id_returns_a_copy() -> None:
    fine = make_fine()
    assert fine.with_id(7).id == 7
    assert fine.id is None


# --- validazione ---------------------------------------------------------------


@pytest.mark.parametrize(
    "changes",
    [
        {"reference": "   "},
        {"amount": Decimal("0")},
        {"amount": Decimal("-1")},
        {"amount": 42.0},  # float: per i soldi si usa Decimal
        {"amount": Decimal("NaN")},
        {"fees": Decimal("-0.01")},
        {"notified_on": date(2026, 11, 19)},  # prima della violazione
        {"paid_on": date(2026, 11, 19)},
    ],
)
def test_invalid_fines(changes: dict[str, Any]) -> None:
    with pytest.raises(InvalidFineError):
        make_fine(**changes)
