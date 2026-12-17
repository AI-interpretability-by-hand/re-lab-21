"""21 · Testing on unfamiliar prompts"""
import json
import math
from itertools import product
from statistics import mean


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def add(a, b, scale=1.):
    return [x + scale*y for x, y in zip(a, b, strict=True)]


def lab21(rng):
    """Enumerate the exact paired bootstrap distribution over four cases."""
    old = [.8, .4, .5, .3]
    new = [.1, .4, -.2, .1]
    d = add(new, old, -1)
    # TODO boot · See README.md for the exercise.
    boot = todo("boot")
    ci = [boot[math.ceil(p*len(boot))-1] for p in (.025, .975)]
    return dict(old=mean(old), new=mean(new), paired=mean(d), draws=len(boot), ci95=ci)


if __name__ == "__main__":
    result = lab21(None)
    print(json.dumps(result, indent=2, allow_nan=False))
