
import unittest

from app import run_all_models


class TestMonitoringModels(unittest.TestCase):

    def test_model_evaluation(self):

        results = run_all_models()

        # Check all three models
        self.assertEqual(len(results), 3)

        # Check accuracy values
        for accuracy in results.values():
            self.assertGreaterEqual(accuracy, 0)
            self.assertLessEqual(accuracy, 1)


if __name__ == "__main__":
    unittest.main()
