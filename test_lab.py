import math
import unittest
from lab import lab21


def same(value, expected):
    if isinstance(expected, (float, int)):
        if not math.isclose(value, expected, rel_tol=1e-9, abs_tol=1e-10):
            raise AssertionError(f"Observed {value}, expected {expected}")
    else:
        for x, y in zip(value, expected, strict=True):
            same(x, y)


class Chapter21(unittest.TestCase):
    def test_experiment(self):
        r = lab21(None)
        same(r['paired'], -.4)
        same(r['draws'], 256)


if __name__ == "__main__":
    unittest.main()
