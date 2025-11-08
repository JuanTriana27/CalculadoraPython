from app.operations.multiply import multiply

def test_multiply():
    assert multiply(2, 4) == 8
    assert multiply(-2, 3) == -6
