import pytest
from app.operations.divide import divide

def test_divide():
    assert divide(10, 2) == 5

    with pytest.raises(ZeroDivisionError):
        divide(1, 0)
