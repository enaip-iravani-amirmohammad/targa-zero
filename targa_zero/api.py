"""L'API di Targa Zero."""

from fastapi import APIRouter, FastAPI
from pydantic import BaseModel

from targa_zero.errors import InvalidPlateError
from targa_zero.plates import Plate

router = APIRouter(prefix="/api/v1")


class PlateCheck(BaseModel):
    """Risposta alla validazione di una targa."""

    valid: bool
    normalized: str | None = None
    display: str | None = None


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/plates/validate")
def validate_plate(plate: str) -> PlateCheck:
    """Controlla la targa mentre l'utente la scrive."""
    try:
        parsed = Plate.parse(plate)
    except InvalidPlateError:
        return PlateCheck(valid=False)
    return PlateCheck(valid=True, normalized=parsed.value, display=parsed.display)


def create_app() -> FastAPI:
    app = FastAPI(title="Targa Zero", version="0.1.0")
    app.include_router(router)
    return app


app = create_app()
