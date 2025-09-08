import unittest
import mean_var_std

class TestMeanVarStd(unittest.TestCase):
    def test_calculate_correct(self):
        actual = mean_var_std.calculate([0,1,2,3,4,5,6,7,8])
        expected = {
          'mean': [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0],
          'variance': [[6.0, 6.0, 6.0], [0.6666666666666666,
                         0.6666666666666666, 0.6666666666666666], 6.666666666666667],
          'standard deviation': [[2.449489742783178, 2.449489742783178, 2.449489742783178],
                                [0.816496580927726, 0.816496580927726, 0.816496580927726],
                                2.581988897471611],
          'max': [[6, 7, 8], [2, 5, 8], 8],
          'min': [[0, 1, 2], [0, 3, 6], 0],
          'sum': [[9, 12, 15], [3, 12, 21], 36]
        }
        self.assertAlmostEqual(actual['mean'][2], expected['mean'][2])
        self.assertEqual(actual['max'], expected['max'])
        self.assertEqual(actual['min'], expected['min'])
        self.assertEqual(actual['sum'], expected['sum'])
    
    def test_calculate_with_less_than_9_elements(self):
        with self.assertRaises(ValueError) as context:
            mean_var_std.calculate([2,6,2,8,4,0,1,5])
        self.assertEqual(str(context.exception), "List must contain nine numbers.")

if __name__ == "__main__":
    unittest.main()
