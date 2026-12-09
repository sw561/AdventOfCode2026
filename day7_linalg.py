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

def parse(r, defs, row_counter):
    # List of nonzero entries for the matrix with (i, j, x)
    nonzero = []
    name = defs[0]
    name_i = r.register(name)

    if "at" in defs:
        position = defs[-1]
        x, y = [int(x) for x in position.split(',')]

        nonzero.append((row_counter, name_i, 1))
        b1 = x
        b2 = y

    elif "between" in defs:
        p1_i = r.register(defs[-3])
        p2_i = r.register(defs[-1])

        nonzero.append((row_counter, name_i, 2))
        nonzero.append((row_counter, p1_i, -1))
        nonzero.append((row_counter, p2_i, -1))
        b1 = b2 = 0

    elif "from" in defs:
        dx, dy = [int(x) for x in defs[2].split(',')]
        fro_i = r.register(defs[-1])

        nonzero.append((row_counter, name_i, 1))
        nonzero.append((row_counter, fro_i, -1))
        b1 = dx
        b2 = dy

    else:
        assert False

    return nonzero, b1, b2

def main():
    r = Register()

    nonzero_entries = []
    bs1 = []
    bs2 = []
    for i, line in enumerate(fileinput.input()):
        nz, b1, b2 = parse(r, line.strip().split(), i)
        nonzero_entries += nz
        bs1.append(b1)
        bs2.append(b2)

    n = r.n

    m = np.zeros((len(bs1), n))
    for i, j, x in nonzero_entries:
        m[i][j] = x

    b1 = np.array(bs1, dtype=float)
    b2 = np.array(bs2, dtype=float)

    ns = null_space(m)
    ns_sum = np.sum(ns, axis=1)

    assert ns_sum[r.registry["SHOVEL"]] < 1e-12
    assert ns_sum[r.registry.get("X", 0)] < 1e-12

    sol, residuals, rank, s = lstsq(m, np.column_stack((b1, b2)))

    return sol[r.registry["SHOVEL"]], sol[r.registry.get("X", 0)]

if __name__=="__main__":
    part1, part2 = main()

    print(part1)
    print(part2)

