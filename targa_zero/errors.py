"""Eccezioni del dominio di Targa Zero."""


class TargaZeroError(Exception):
    """Radice di tutti gli errori dell'applicazione."""


class InvalidPlateError(TargaZeroError, ValueError):
    """La targa non rispetta il formato italiano AA000AA."""

    def __init__(self, plate: str) -> None:
        self.plate = plate
        super().__init__(f"invalid plate: {plate!r} (expected format AA000AA)")


class InvalidFineError(TargaZeroError, ValueError):
    """I dati di una multa non sono coerenti (importo, date, pagamento)."""


class FineNotFoundError(TargaZeroError, LookupError):
    """Nessuna multa con l'id richiesto."""

    def __init__(self, fine_id: int) -> None:
        self.fine_id = fine_id
        super().__init__(f"no fine with id {fine_id}")
