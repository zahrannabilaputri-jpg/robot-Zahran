from pid import PID

def test_proportional():
    assert PID(2, 0, 0).update(10, 0, 0.1) == 20

def test_anti_windup():
    pid = PID(1, 1, 0, limit=10)
    for _ in range(100):
        out = pid.update(100, 0, 0.1)
    assert out == 10
    assert pid.integral == 0
