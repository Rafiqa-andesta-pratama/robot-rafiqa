import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pid import PID

pid = PID(kp=2.0, ki=1.0, kd=0.0)
speed, dt = 0.0, 0.05
for step in range(101):
    u = pid.update(50.0, speed, dt)
    speed += (u - speed) * dt / 0.5  # motor orde 1
    if step % 20 == 0:
        print(f"t={step * dt:.1f}s speed={speed:.2f} u={u:.2f}")
