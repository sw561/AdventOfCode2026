#!/usr/bin/env python

import fileinput
import numpy as np
from scipy.linalg import null_space
from numpy.linalg import lstsq

class Register:
    def __init__(self):
        self.n = 0
        self.registry = {}
        self.names = []

    def register(self, var):
        if var in self.registry:
            return self.registry[var]
        self.registry[var] = self.n
        self.names.append(var)
        self.n += 1
        return self.registry[var]

def parse(r, defs, row_counter, part=0):
    # List of nonzero entries for the matrix with (i, j, x)
    nonzero = []
    name = defs[0]
    name_i = r.register(name)

    if "at" in defs:
        position = defs[-1]
        x, y = [int(x) for x in position.split(',')]

        nonzero.append((row_counter, name_i, 1))
        b = x if part == 0 else y

    elif "between" in defs:
        p1_i = r.register(defs[-3])
        p2_i = r.register(defs[-1])

        nonzero.append((row_counter, name_i, 2))
        nonzero.append((row_counter, p1_i, -1))
        nonzero.append((row_counter, p2_i, -1))
        b = 0

    elif "from" in defs:
        dx, dy = [int(x) for x in defs[2].split(',')]
        fro_i = r.register(defs[-1])

        nonzero.append((row_counter, name_i, 1))
        nonzero.append((row_counter, fro_i, -1))
        b = dx if part == 0 else dy

    else:
        assert False

    return nonzero, b

def main(part):
    # Part is 0 to work on x coordinates, 1 for y
    r = Register()

    nonzero_entries = []
    bs = []
    for i, line in enumerate(fileinput.input()):
        nz, b = parse(r, line.strip().split(), i, part=part)
        nonzero_entries += nz
        bs.append(b)

    n = r.n

    m = np.zeros((len(bs), n))
    for i, j, x in nonzero_entries:
        m[i][j] = x

    b = np.array(bs, dtype=float)

    ns = null_space(m)
    ns_sum = np.sum(ns, axis=1)

    assert ns_sum[r.registry["SHOVEL"]] < 1e-12
    assert ns_sum[r.registry["X"]] < 1e-12

    sol, residuals, rank, s = lstsq(m, b)

    return sol[r.registry["SHOVEL"]], sol[r.registry["X"]]

if __name__=="__main__":
    part1_x, part2_x = main(0)
    part1_y, part2_y = main(1)

    print(part1_x, part1_y)
    print(part2_x, part2_y)

