class PID:
    def __init__(self, kp, ki, kd, limit=float("inf")):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.limit = limit
        self.integral = 0.0
        self.prev_error = None

    def update(self, setpoint, measurement, dt):
        error = setpoint - measurement
        d = 0.0 if self.prev_error is None else (error - self.prev_error) / dt
        self.prev_error = error
        integral = self.integral + error * dt
        output = self.kp * error + self.ki * integral + self.kd * d
        clamped = max(-self.limit, min(self.limit, output))
        if output == clamped or error * output < 0:
            self.integral = integral
        return clamped
