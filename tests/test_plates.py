import pytest

from targa_zero.errors import InvalidPlateError, TargaZeroError
from targa_zero.plates import Plate, is_valid_plate, normalize_plate


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("AB123CD", "AB123CD"),
        ("ab123cd", "AB123CD"),
        (" AB 123 CD ", "AB123CD"),
        ("ab-123-cd", "AB123CD"),
        ("Gh 042\tzz", "GH042ZZ"),
    ],
)
def test_normalize_plate(raw: str, expected: str) -> None:
    assert normalize_plate(raw) == expected


@pytest.mark.parametrize("raw", ["AB123CD", "ab 123 cd", "ZZ999ZZ", "AA000AA", "HJ456NP"])
def test_valid_plates(raw: str) -> None:
    assert is_valid_plate(raw)


@pytest.mark.parametrize(
    "raw",
    [
        "",
        "AB12CD",  # due cifre
        "AB1234CD",  # quattro cifre
        "A1123CD",  # cifra al posto di lettera
        "ABC123D",  # formato sbagliato
        "IB123CD",  # I non si usa
        "AO123CD",  # O non si usa
        "AB123QD",  # Q non si usa
        "AB123CU",  # U non si usa
        "AB123CDE",  # troppo lunga
        "AB_123_CD",  # separatore non ammesso
        "ÀB123CD",  # lettera accentata
    ],
)
def test_invalid_plates(raw: str) -> None:
    assert not is_valid_plate(raw)


def test_parse_returns_normalized_plate() -> None:
    plate = Plate.parse(" ab 123 cd ")
    assert plate == Plate("AB123CD")
    assert str(plate) == "AB123CD"
    assert plate.display == "AB 123 CD"


def test_parse_invalid_plate_raises_with_original_input() -> None:
    with pytest.raises(InvalidPlateError, match="ab12cd") as info:
        Plate.parse("ab12cd")
    assert info.value.plate == "ab12cd"
    assert isinstance(info.value, TargaZeroError)
    assert isinstance(info.value, ValueError)


def test_constructor_requires_normalized_form() -> None:
    with pytest.raises(InvalidPlateError):
        Plate("ab123cd")


def test_plates_are_hashable_and_immutable() -> None:
    plate = Plate("AB123CD")
    assert {plate: "auto di Marco"}[Plate.parse("ab 123 cd")] == "auto di Marco"
    with pytest.raises(AttributeError):
        plate.value = "ZZ999ZZ"  # type: ignore[misc]
