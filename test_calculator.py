import unittest
from unittest.mock import MagicMock, patch
from prayer_times_calculator import PrayerTimesCalculator


class TestPrayerTimesCalculatorParams(unittest.TestCase):
    def test_zero_valued_school_and_midnight_mode_are_sent(self):
        calc = PrayerTimesCalculator(
            latitude=21.4225,
            longitude=39.8262,
            calculation_method="makkah",
            date="2026-01-01",
            school="shafi",
            midnightMode="standard",
        )
        fake_resp = MagicMock()
        fake_resp.status_code = 200
        fake_resp.json.return_value = {
            "data": {
                "timings": {"Fajr": "05:30"},
                "date": {"readable": "01 Jan 2026"},
            }
        }
        with patch("prayer_times_calculator.pray_times_calculator.requests.get", return_value=fake_resp) as mock_get:
            calc.fetch_prayer_times()
            params = mock_get.call_args.kwargs["params"]
            self.assertEqual(params.get("school"), 0)
            self.assertEqual(params.get("midnightMode"), 0)


if __name__ == "__main__":
    unittest.main()
