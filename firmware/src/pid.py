class PID:
    def __init__(self, kp, ki, kd, out_min=-100.0, out_max=100.0):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.out_min, self.out_max = out_min, out_max
        self.integral = 0.0
        self.prev_error = None

    def update(self, setpoint, measured, dt):
        error = setpoint - measured
        derivative = 0.0 if self.prev_error is None else (error - self.prev_error) / dt
        self.prev_error = error
        integral = self.integral + error * dt
        out = self.kp * error + self.ki * integral + self.kd * derivative
        # anti-windup: integral ditahan saat output jenuh dan error mendorong ke arah jenuh
        if not ((out > self.out_max and error > 0) or (out < self.out_min and error < 0)):
            self.integral = integral
        out = self.kp * error + self.ki * self.integral + self.kd * derivative
        return max(self.out_min, min(self.out_max, out))
