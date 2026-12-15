import unittest
from io import StringIO
from hourly import parse
from run import analyse


def sample(first='0,10,5,0'):
    rest = [f'{h},10,10,1' for h in range(1, 24)]
    return StringIO('hour,observations,valid_co,mean_co\n' + '\n'.join([first]+rest))


class WeightTests(unittest.TestCase):
    def test_means(self):
        detail, summary = analyse(parse(sample()))
        self.assertAlmostEqual(summary[0]['mean_co'], 230/235)
        self.assertAlmostEqual(summary[1]['mean_co'], 23/24)
        self.assertEqual(detail[0]['missing'], 5)

    def test_contributions(self):
        detail, summary = analyse(parse(sample()))
        self.assertAlmostEqual(sum(r['contribution'] for r in detail), summary[1]['change'])

    def test_complete(self):
        self.assertEqual(analyse(parse(sample('0,10,10,0')))[1][1]['change'], 0)

    def test_unequal_hours(self):
        self.assertAlmostEqual(analyse(parse(sample('0,20,10,0')))[1][1]['mean_co'], 230/250)

    def test_invalid_counts(self):
        for first in ['0,10,11,0', '0,10,0,1', '0,10,2,nan']:
            with self.assertRaises(ValueError):
                parse(sample(first))

    def test_hour_keys(self):
        for first in ['1,10,5,0', '24,10,5,0', '']:
            with self.assertRaises(ValueError):
                parse(sample(first))
