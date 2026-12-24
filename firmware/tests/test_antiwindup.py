import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pid import PID


class TestAntiWindup(unittest.TestCase):
    def test_integral_tidak_menumpuk_saat_jenuh(self):
        pid = PID(1, 1, 0, -10, 10)
        for _ in range(100):
            pid.update(100, 0, 0.1)
        self.assertEqual(pid.integral, 0.0)


if __name__ == "__main__":
    unittest.main()
