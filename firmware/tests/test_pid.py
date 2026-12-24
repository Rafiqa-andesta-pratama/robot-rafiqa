import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pid import PID


class TestPID(unittest.TestCase):
    def test_proporsional(self):
        self.assertAlmostEqual(PID(2, 0, 0).update(10, 0, 0.1), 20)

    def test_batas_output(self):
        self.assertEqual(PID(100, 0, 0).update(10, 0, 0.1), 100)


if __name__ == "__main__":
    unittest.main()
