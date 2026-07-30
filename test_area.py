import unittest
from area import rektangel, cirkel, triangel

class TestArea(unittest.TestCase):

    def test_rektangel(self):
        self.assertEqual(rektangel(5, 4), 20)

    def test_rektangel_noll(self):
        self.assertEqual(rektangel(9, 0), 0)

    def test_cirkel(self):
        self.assertEqual(cirkel(5), 78.5)

    def test_cirkel_noll(self):
        self.assertEqual(cirkel(0), 0)

    def test_triangel(self):
        self.assertEqual(triangel(6, 4), 12)

    def test_triangel_noll(self):
        self.assertEqual(triangel(0, 12), 0)

if __name__ == "__main__":
    unittest.main()