
import unittest
from unittest.mock import patch
from main import IndustrialSystem

class TestIndustrialSystem(unittest.TestCase):

    def setUp(self):
        self.system = IndustrialSystem()

    def test_initial_state(self):
        self.assertFalse(self.system.running)
        self.assertEqual(self.system.total, 0)

    def test_start(self):
        self.assertTrue(self.system.start())
        self.assertTrue(self.system.running)

    def test_stop(self):
        self.system.start()
        self.system.stop()
        position = self.system.position
        self.system.step()
        self.assertFalse(self.system.running)
        self.assertEqual(self.system.position, position)

    def test_emergency_stop(self):
        self.system.start()
        self.system.emergency_stop()
        self.assertFalse(self.system.running)
        self.assertTrue(self.system.emergency)
        self.assertFalse(self.system.start())

    def test_motor_fault(self):
        self.system.start()
        self.system.motor_fault()
        self.assertTrue(self.system.fault)
        self.assertFalse(self.system.running)
        self.assertFalse(self.system.start())

    def test_reset(self):
        self.system.emergency_stop()
        self.system.motor_fault()
        self.system.reset()
        self.assertFalse(self.system.emergency)
        self.assertFalse(self.system.fault)
        self.assertFalse(self.system.running)

    def test_speed_limits(self):
        self.system.set_speed(100)
        self.assertEqual(self.system.speed, 30)
        self.system.set_speed(0)
        self.assertEqual(self.system.speed, 10)

    def test_sensor_detection(self):
        self.system.start()

        for _ in range(3):
            self.system.step()

        self.assertTrue(self.system.sensor)

    @patch("main.random.random", return_value=0.1)
    def test_accepted_product(self, mock_random):
        self.system.start()

        for _ in range(5):
            self.system.step()

        self.assertEqual(self.system.total, 1)
        self.assertEqual(self.system.accepted, 1)
        self.assertEqual(self.system.rejected, 0)

    @patch("main.random.random", return_value=0.99)
    def test_rejected_product(self, mock_random):
        self.system.start()

        for _ in range(5):
            self.system.step()

        self.assertEqual(self.system.total, 1)
        self.assertEqual(self.system.rejected, 1)
        self.assertEqual(self.system.accepted, 0)

    def test_quality_rate(self):
        self.system.total = 10
        self.system.accepted = 8
        self.system.rejected = 2
        self.assertEqual(self.system.quality_rate, 80.0)

    def test_event_log(self):
        self.system.start()
        self.assertEqual(
            self.system.events[0]["message"],
            "Anlage gestartet"
        )

if __name__ == "__main__":
    unittest.main()