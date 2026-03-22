import unittest
from forest_analyzer import count_four_legged_animals

class TestForestAnalyzer(unittest.TestCase):

    # --- Normal Test Cases ---
    def test_mixed_animals(self):
        self.assertEqual(count_four_legged_animals(['lion', 'monkey', 'snake']), 1)

    def test_all_four_legged(self):
        self.assertEqual(count_four_legged_animals(['horse', 'dog', 'cat', 'elephant']), 4)

    def test_no_four_legged(self):
        self.assertEqual(count_four_legged_animals(['spider', 'ant', 'parrot']), 0)

    # --- Edge Test Cases ---
    def test_empty_list(self):
        self.assertEqual(count_four_legged_animals([]), 0)

    def test_case_sensitivity(self):
        self.assertEqual(count_four_legged_animals(['LION', 'Horse', 'DeEr']), 3)

    def test_unknown_animals(self):
        # 'Zebra' isn't in our map, should not count as 4 (safely ignored)
        self.assertEqual(count_four_legged_animals(['lion', 'alien_creature', 'zebra']), 1)

if __name__ == '__main__':
    unittest.main()