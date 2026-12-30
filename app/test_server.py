import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from server import health_payload


class HealthTest(unittest.TestCase):
    def test_health_payload(self):
        self.assertEqual(health_payload(), b'{"status":"ok"}')


if __name__ == "__main__":
    unittest.main()

