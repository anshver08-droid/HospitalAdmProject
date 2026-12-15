"""Basic checks for Hospital Admissions and Bed Occupancy Dashboard calculations and supplied data."""
import unittest
from src import analytics

class AnalyticsTests(unittest.TestCase):
    def test_dataset_loaded(self):
        self.assertGreater(len(analytics.ADMISSIONS), 0)
        self.assertGreater(len(analytics.DAILY), 0)

    def test_overview_has_valid_metrics(self):
        result = analytics.overview()
        self.assertGreater(result["admissions"], 0)
        self.assertGreaterEqual(result["occupancy_pct"], 0)
        self.assertLessEqual(result["occupancy_pct"], 100)
        self.assertGreaterEqual(result["alos_days"], 0)

    def test_department_performance(self):
        rows = analytics.department_performance()
        self.assertEqual(len(rows), analytics.ADMISSIONS.department_name.nunique())
        self.assertTrue(all(0 <= row["occupancy"] <= 100 for row in rows))

    def test_capacity_scenario_does_not_increase_occupancy(self):
        base = analytics.capacity_scenario(0)
        expanded = analytics.capacity_scenario(20)
        self.assertLessEqual(expanded["scenario_average"], base["scenario_average"])
        self.assertLessEqual(expanded["peak_scenario"], base["peak_scenario"])

    def test_filters_include_all(self):
        result = analytics.filters()
        self.assertEqual(result["departments"][0], "All")
        self.assertEqual(result["months"][0], "All")

if __name__ == "__main__":
    unittest.main()
