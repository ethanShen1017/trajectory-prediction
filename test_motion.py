import unittest
from motion import predict, score, curve


class Motion(unittest.TestCase):
    def setUp(self):
        self.history = [(i,curve(i)) for i in (0,2,5)]

    def test_uneven(self):
        self.assertEqual(predict(self.history,[1,3],1),[curve(6),curve(8)])

    def test_line(self):
        self.assertEqual(predict([(i,(i,2*i)) for i in (0,1,2)],[2]),[(4,8)])

    def test_bad_clock(self):
        with self.assertRaises(ValueError):
            predict(self.history[::-1],[1])

    def test_invalid_axis(self):
        with self.assertRaises(ValueError):
            predict(self.history+[(6,(3,5))],[1])

    def test_invalid_horizon(self):
        with self.assertRaises(ValueError):
            predict(self.history,[float('nan')])

    def test_metric(self):
        self.assertEqual(score([(0,0),(0,0)],[(3,4),(0,1)]),{'average':3,'final':1})

    def test_unaligned(self):
        with self.assertRaises(ValueError):
            score([(0,0)],[])
