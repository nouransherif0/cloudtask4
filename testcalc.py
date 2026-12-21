import unittest
from calc import add, sub, mul, div

# unit tests for calculator
class testcalc(unittest.TestCase):

    def testadd(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def testsub(self):
        self.assertEqual(sub(10, 4), 6)
        self.assertEqual(sub(0, 5), -5)

    def testmul(self):
        self.assertEqual(mul(3, 4), 12)
        self.assertEqual(mul(5, 0), 0)

    def testdiv(self):
        self.assertEqual(div(8, 2), 4)
        self.assertEqual(div(9, 3), 3)

    def testdivzero(self):
        with self.assertRaises(ValueError):
            div(5, 0)

if __name__ == '__main__':
    unittest.main()
