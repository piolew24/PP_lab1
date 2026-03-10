import unittest
import script


class MyTestCase(unittest.TestCase):
    def testAddEmptyString(self):
        self.assertEqual(script.Add(""), 0)

    def testAddTwoNumbersWithCommaSeparator(self):
        self.assertEqual(script.Add("2, 3"), 5)

    def testAddOneNumber(self):
        self.assertEqual(script.Add("2"), 2)

    def testAddMoreThanTwoNumbers(self):
        self.assertEqual(script.Add("1, 2, 3, 4, 5"), 15)

    def testAddValueError(self):
        with self.assertRaises(ValueError):
            script.Add("c,d")

    def testAddTwoNumbersWithNewLineSeparator(self):
        self.assertEqual(script.Add("2\n3"), 5)

    def testAddNumbersWithNewLineSeparatorAtTheEnd(self):
        with self.assertRaises(ValueError):
            script.Add("2\n3\n")

    def testAddNumbersWithCommaSeparatorAtTheEnd(self):
        with self.assertRaises(ValueError):
            script.Add("2,3,")

    def testAddMoreThanTwoNumbersWithMixedSeparators(self):
        self.assertEqual(script.Add("1,2\n3"), 6)
