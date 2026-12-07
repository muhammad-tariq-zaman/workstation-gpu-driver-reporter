import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unittest
from main import compare_versions, load_gpus, verdict


class TestWorkstationGpuDriverReporter(unittest.TestCase):
    def gpu(self, driver, latest):
        return {"workstation": "WS-1", "gpu": "GPU",
                "driver": driver, "latest": latest}

    def test_equal_versions_compare_zero(self):
        self.assertEqual(compare_versions("546.17", "546.17"), 0)

    def test_shorter_version_padded(self):
        self.assertEqual(compare_versions("546.17", "546.17.0"), 0)

    def test_older_version_compares_negative(self):
        self.assertEqual(compare_versions("536.99", "546.17"), -1)
        self.assertEqual(compare_versions("23.5.2", "23.11.1"), -1)

    def test_newer_version_compares_positive(self):
        self.assertEqual(compare_versions("546.33", "546.17"), 1)

    def test_outdated_driver(self):
        label, detail = verdict(self.gpu("536.99", "546.17"))
        self.assertEqual(label, "OUTDATED")
        self.assertIn("older than latest", detail)

    def test_current_driver(self):
        label, _ = verdict(self.gpu("23.11.1", "23.11.1"))
        self.assertEqual(label, "CURRENT")

    def test_ahead_driver(self):
        label, detail = verdict(self.gpu("546.33", "546.17"))
        self.assertEqual(label, "AHEAD")
        self.assertIn("newer than latest known", detail)

    def test_unknown_when_no_latest_recorded(self):
        label, detail = verdict(self.gpu("23.5.2", ""))
        self.assertEqual(label, "UNKNOWN")
        self.assertIn("no latest version recorded", detail)

    def test_load_gpus_reads_sample(self):
        gpus = load_gpus(os.path.join(os.path.dirname(__file__),
                                      "sample-gpus.csv"))
        self.assertEqual(len(gpus), 6)
        self.assertEqual(gpus[5]["latest"], "")


if __name__ == "__main__":
    unittest.main()
