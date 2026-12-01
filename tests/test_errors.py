from targa_zero.errors import FineNotFoundError, TargaZeroError


def test_fine_not_found_error() -> None:
    error = FineNotFoundError(99)
    assert error.fine_id == 99
    assert str(error) == "no fine with id 99"
    assert isinstance(error, TargaZeroError)
    assert isinstance(error, LookupError)
