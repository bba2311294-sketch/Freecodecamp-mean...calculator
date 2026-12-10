import unittest
import mean_var_std


class UnitTests(unittest.TestCase):

    def test_calculate(self):
        actual = mean_var_std.calculate(
            [26, 6, 5, 8, 1, 5, 5, 11, 1]
        )
        expected = {
            'mean': [
                [13.0, 6.0, 3.6666666666666665],
                [12.333333333333334, 4.666666666666667, 5.666666666666667],
                7.555555555555555,
            ],
            'variance': [
                [
                    108.66666666666667,
                    16.666666666666668,
                    3.5555555555555554,
                ],
                [
                    90.88888888888889,
                    8.222222222222221,
                    17.555555555555557,
                ],
                54.839506172839506,
            ],
            'standard deviation': [
                [10.424330514559199, 4.08248290463863, 1.8856180831641267],
                [9.53356630227634, 2.8674417556808756, 4.189929116345526],
                7.405370090198635,
            ],
            'max': [[26, 11, 5], [26, 8, 11], 26],
            'min': [[5, 1, 1], [5, 1, 1], 1],
            'sum': [[39, 18, 11], [37, 14, 17], 68],
        }

        self.assertEqual(set(actual.keys()), set(expected.keys()))
        for key in expected:
            self.assertEqual(len(actual[key]), len(expected[key]))
            for a_item, e_item in zip(actual[key], expected[key]):
                if isinstance(e_item, list):
                    self.assertEqual(len(a_item), len(e_item))
                    for a_val, e_val in zip(a_item, e_item):
                        self.assertAlmostEqual(a_val, e_val, places=7)
                else:
                    self.assertAlmostEqual(a_item, e_item, places=7)

    def test_calculate_with_few_digits(self):
        self.assertRaises(
            ValueError, mean_var_std.calculate, [2, 6, 1, 5, 5, 7, 5]
        )


if __name__ == "__main__":
    unittest.main()

