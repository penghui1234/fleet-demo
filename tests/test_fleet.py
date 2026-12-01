import unittest

from cars.fleet import fleet_stats, get_car, load_fleet


class TestFleet(unittest.TestCase):
    def test_falcon_top_speed(self):
        """旗舰车型 falcon 官方标称极速 320km/h。"""
        self.assertEqual(get_car("falcon")["top_speed_kmh"], 320)

    def test_fleet_stats_count(self):
        """统计结果中的车型数与实际配置一致。"""
        self.assertEqual(fleet_stats()["count"], len(load_fleet()))


if __name__ == "__main__":
    unittest.main()
