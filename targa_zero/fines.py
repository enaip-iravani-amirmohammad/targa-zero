"""La multa e le sue regole: sconto del 30% entro 5 giorni, scadenza a 60 giorni.

Riferimento: art. 202 del Codice della Strada. Le regole qui sono una semplificazione
per l'MVP: l'app mostra sempre "controlla il verbale" accanto agli importi.
"""

from dataclasses import dataclass, replace
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal
from enum import StrEnum
from typing import Self

from targa_zero.errors import InvalidFineError
from targa_zero.plates import Plate

DISCOUNT_RATE = Decimal("0.30")
DISCOUNT_DAYS = 5
PAYMENT_DAYS = 60
CENT = Decimal("0.01")


def to_cents(amount: Decimal) -> Decimal:
    """Arrotonda al centesimo, con il mezzo centesimo per eccesso."""
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def apply_discount(amount: Decimal) -> Decimal:
    """Importo ridotto del 30%: ``42.00`` -> ``29.40``."""
    return to_cents(amount * (1 - DISCOUNT_RATE))


class FineStatus(StrEnum):
    """Lo stato di una multa in un certo giorno."""

    DISCOUNTED = "discounted"  # si può ancora pagare con lo sconto
    DUE = "due"  # sconto scaduto, ma entro i 60 giorni
    OVERDUE = "overdue"  # oltre i 60 giorni: l'importo cresce, vedi il verbale
    PAID = "paid"


@dataclass(frozen=True, slots=True)
class Fine:
    """Una multa (verbale) collegata a una targa.

    ``amount`` è la sanzione (scontabile); ``fees`` sono le spese di notifica e
    procedimento, che si pagano per intero. ``notified_on`` è la data della
    notifica *legale*, non il giorno in cui l'app ha trovato la multa.
    """

    plate: Plate
    reference: str  # numero del verbale, unico per fonte: serve a non duplicare
    amount: Decimal
    violation_date: date
    notified_on: date
    description: str
    place: str = ""
    fees: Decimal = Decimal("0")
    discount_allowed: bool = True  # falso, per esempio, se c'è la sospensione della patente
    paid_on: date | None = None
    id: int | None = None

    def __post_init__(self) -> None:
        if not self.reference.strip():
            raise InvalidFineError("the fine reference must not be empty")
        for name in ("amount", "fees"):
            value = getattr(self, name)
            if not isinstance(value, Decimal) or not value.is_finite():
                raise InvalidFineError(f"{name} must be a finite Decimal, got {value!r}")
        if self.amount <= 0:
            raise InvalidFineError(f"amount must be positive, got {self.amount}")
        if self.fees < 0:
            raise InvalidFineError(f"fees must not be negative, got {self.fees}")
        if self.notified_on < self.violation_date:
            raise InvalidFineError("a fine cannot be notified before the violation")
        if self.paid_on is not None and self.paid_on < self.violation_date:
            raise InvalidFineError("a fine cannot be paid before the violation")

    # --- scadenze -------------------------------------------------------------

    @property
    def discount_deadline(self) -> date | None:
        """Ultimo giorno per pagare con lo sconto (notifica + 5 giorni), o None."""
        if not self.discount_allowed:
            return None
        return self.notified_on + timedelta(days=DISCOUNT_DAYS)

    @property
    def payment_deadline(self) -> date:
        """Ultimo giorno per pagare l'importo pieno senza maggiorazioni."""
        return self.notified_on + timedelta(days=PAYMENT_DAYS)

    @property
    def is_paid(self) -> bool:
        return self.paid_on is not None

    def is_discount_active(self, today: date) -> bool:
        """Vero se oggi si può ancora pagare con lo sconto."""
        deadline = self.discount_deadline
        return not self.is_paid and deadline is not None and today <= deadline

    def discount_days_left(self, today: date) -> int:
        """Giorni che mancano alla fine dello sconto; 0 nell'ultimo giorno e dopo.

        Per distinguere "ultimo giorno" da "scaduto" si usa ``is_discount_active``.
        """
        deadline = self.discount_deadline
        if deadline is None or not self.is_discount_active(today):
            return 0
        return (deadline - today).days

    def status(self, today: date) -> FineStatus:
        if self.is_paid:
            return FineStatus.PAID
        if self.is_discount_active(today):
            return FineStatus.DISCOUNTED
        if today <= self.payment_deadline:
            return FineStatus.DUE
        return FineStatus.OVERDUE

    # --- importi --------------------------------------------------------------

    @property
    def full_amount(self) -> Decimal:
        """La sanzione piena, al centesimo (senza spese)."""
        return to_cents(self.amount)

    @property
    def discounted_amount(self) -> Decimal:
        """La sanzione con lo sconto del 30% (senza spese): il numero grande nella Home."""
        return apply_discount(self.amount)

    def amount_due(self, today: date) -> Decimal:
        """Quanto pagare oggi, spese comprese; 0.00 se è già pagata.

        Oltre i 60 giorni la legge prevede una maggiorazione che qui non si calcola:
        l'app mostra l'importo pieno, lo stato OVERDUE e il rimando al verbale.
        """
        if self.is_paid:
            return Decimal("0.00")
        base = self.discounted_amount if self.is_discount_active(today) else self.full_amount
        return to_cents(base + self.fees)

    # --- cambiamenti: restituiscono una copia, l'originale non cambia ----------

    def mark_paid(self, on: date) -> Self:
        """Copia della multa segnata come pagata il giorno ``on``."""
        if self.is_paid:
            raise InvalidFineError(f"fine {self.reference} is already paid")
        if on < self.violation_date:
            raise InvalidFineError("a fine cannot be paid before the violation")
        return replace(self, paid_on=on)

    def with_id(self, fine_id: int) -> Self:
        return replace(self, id=fine_id)
