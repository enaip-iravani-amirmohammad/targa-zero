"""La targa: formato italiano delle autovetture (dal 1994), per esempio ``AB123CD``."""

import re
from dataclasses import dataclass
from typing import Self

from targa_zero.errors import InvalidPlateError

# Le lettere I, O, Q e U non si usano nelle targhe (si confondono con 1, 0 e V).
_LETTER = "[A-HJ-NPR-TV-Z]"
PLATE_PATTERN = re.compile(rf"{_LETTER}{{2}}[0-9]{{3}}{_LETTER}{{2}}")


def normalize_plate(raw: str) -> str:
    """Toglie spazi e trattini e porta in maiuscolo: ``" ab 123-cd "`` -> ``"AB123CD"``."""
    return "".join(raw.split()).replace("-", "").upper()


def is_valid_plate(raw: str) -> bool:
    """Vero se ``raw``, una volta normalizzata, è una targa valida."""
    return PLATE_PATTERN.fullmatch(normalize_plate(raw)) is not None


@dataclass(frozen=True, slots=True)
class Plate:
    """Una targa valida e già normalizzata. Immutabile: si può usare come chiave."""

    value: str

    def __post_init__(self) -> None:
        # Il costruttore accetta solo la forma normalizzata: per l'input dell'utente c'è parse().
        if not isinstance(self.value, str) or PLATE_PATTERN.fullmatch(self.value) is None:
            raise InvalidPlateError(str(self.value))

    @classmethod
    def parse(cls, raw: str) -> Self:
        """Costruisce la targa da quello che scrive l'utente (spazi, minuscole, trattini)."""
        normalized = normalize_plate(raw)
        if PLATE_PATTERN.fullmatch(normalized) is None:
            raise InvalidPlateError(raw)
        return cls(normalized)

    @property
    def display(self) -> str:
        """La targa come si legge sull'auto: ``"AB 123 CD"``."""
        return f"{self.value[:2]} {self.value[2:5]} {self.value[5:]}"

    def __str__(self) -> str:
        return self.value
