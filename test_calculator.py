from calculator import add, multiply

def test_add1():
    assert add(1,2) == 3
def test_add2():
    assert add(-1, 1) == 0
def test_mul1():
    assert multiply(3,4) == 12
def test_mul2():
    assert multiply(-2, 3) == -6