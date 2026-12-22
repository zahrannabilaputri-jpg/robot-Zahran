from pid import PID

def test_proportional():
    assert PID(2, 0, 0).update(10, 0, 0.1) == 20
