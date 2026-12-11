import unittest
from unittest.mock import Mock,patch
from calc import plus

def result(a,b):
    print(plus(a,b))

class Test(unittest.TestCase):
    def test1(self):
        self.assertEqual(plus(2,3),5)

    def test2(self):
        with self.assertRaises(ValueError):
            plus("2",3)

    def test3(self):
        with patch("builtins.print",new_callable=Mock) as p:
            result(2, 3)
            p.assert_called_once_with(5)

if __name__ == "__main__":
    unittest.main()
