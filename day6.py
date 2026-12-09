#!/usr/bin/env python

import fileinput
from collections import defaultdict
from functools import reduce
from math import *

def get_and_check_unique(generator):
    c = list(generator)
    assert len(c) == 1
    return c[0]

def build_map(edges, k1=0, k2=0):
    corners = set(i for i in edges.keys() if len(edges[i]) == 2)
    sides = set(i for i in edges.keys() if len(edges[i]) == 3)

    assert all(i in corners or i in sides or len(edges[i]) == 4
        for i in edges.keys()
        )

    m = int(sqrt(len(edges.keys())))
    assert m**2 == len(edges.keys())

    d = [[-1] * m for _ in range(m)]
    seen = set()
    positions = dict()
    def assign(i, j, x):
        positions[x] = (i, j)
        d[i][j] = x
        seen.add(x)
        return x

    # Choose a corner semi-randomly
    assign(0, 0, list(corners)[k1])

    # Choose an orientation semi-randomly
    (a, b) = edges[d[0][0]]
    if k2 == 1:
        a, b = b, a

    assign(0, 1, a)
    assign(1, 0, b)
    
    # Top row and left side
    for j in range(2, m):
        c = get_and_check_unique(n for n in edges[a] if
            (n in sides or n in corners) and n not in seen
            )
        a = assign(0, j, c)

        c = get_and_check_unique(n for n in edges[b] if
            (n in sides or n in corners) and n not in seen
            )
        b = assign(j, 0, c)

    # Other sides
    for j in range(1, m):
        c = get_and_check_unique(n for n in edges[a] if
            (n in sides or n in corners) and n not in seen
            )
        a = assign(j, -1, c)

        if j == m - 1:
            # Skip the last corner, because we've already seen it
            break

        c = get_and_check_unique(n for n in edges[b] if
            (n in sides or n in corners) and n not in seen
            )
        b = assign(-1, j, c)

    # The rest

    for i in range(1, m - 1):
        for j in range(1, m - 1):
            neighbours = [d[i-1][j], d[i][j-1]]
            c = get_and_check_unique( ci for ci in 
                    reduce((lambda a, b: a & b),
                        (edges[n] for n in neighbours)
                        )
                    if ci not in seen
                )
            assign(i, j, c)

    part1 = d[m//2][m//2]

    # Define coordinates such that 1 is at (47, 30)
    di = 47 - positions[1][0]
    dj = 30 - positions[1][1]
    def coordinates(x):
        (i, j) = positions[x]
        return i + di, j + dj

    # print("coordinates(1):", coordinates(1))
    # print("coordinates(2):", coordinates(2))
    # print("coordinates(3):", coordinates(3))
    # print("coordinates(2026):", coordinates(2026))

    if coordinates(2) == (29, 59) and coordinates(3) == (56, 35):
        part2 = coordinates(2026)
        return part1, part2
    else:
        return None

def find_correct(edges):
    for k1 in range(4):
        for k2 in range(2):
            ret = build_map(edges, k1, k2)
            if ret is not None:
                return ret

if __name__=="__main__":

    edges = defaultdict(set)

    for links in fileinput.input():
        a_s, others = links.split('-')
        a = int(a_s)
        for b_s in others.split(','):
            b = int(b_s)
            edges[a].add(b)
            edges[b].add(a)

    print(find_correct(edges))
