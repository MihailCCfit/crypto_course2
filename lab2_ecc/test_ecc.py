from ecc import Curve, prime
import unittest


class Examples(unittest.TestCase):
    def test_slide24(self):
        self.assertEqual(Curve(53,45,27).multiply(6,47,120), (12,49))

    def test_slide20(self):
        c = Curve(7,1,3)
        cycle = [None,(4,1),(6,6),(5,0),(6,1),(4,6)]
        self.assertCountEqual(c.points(), cycle)
        for i,x in enumerate(cycle):
            for j,y in enumerate(cycle):
                self.assertEqual(c.add(x,y), cycle[(i+j)%6])
        for m in range(-12,13):
            self.assertEqual(c.multiply(4,1,m), cycle[m%6])

    def test_zero(self):
        self.assertIsNone(Curve(5,1,0).multiply(0,0,2))

    def test_input(self):
        self.assertRaises(ValueError, prime, 49)
        self.assertRaises(ValueError, Curve, 7,0,0)
        self.assertRaises(ValueError, Curve(7,1,3).multiply, 0,0,1)
