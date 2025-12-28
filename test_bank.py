from bank import value

def test_hello():
    assert value("Hello all!") == 0
    assert value("hello there") == 0

def test_h():
    assert value("Hi all!") == 20
    assert value("how are you?") == 20

def test_w():
    assert value("What's up?") == 100
    assert value("what are you doing?") == 100
