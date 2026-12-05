#!/usr/bin/env python

import fileinput

def solve(data):
    # Note that we can operate on the mirror image of the map wlog

    # Use coords (x, y)
    #
    # y
    # ^
    # |
    # |
    # |
    # |
    # |
    # |
    #  --------------------> x

    locs = []
    for y in range(len(data)):
        for x in range(len(data[0])):
            if data[y][x] == "#":
                locs.append(x + 1j * y)

    part1 = 0
    part2 = 0

    def is_hash(com):
        y = int(com.imag)
        x = int(com.real)
        return 0 <= x < len(data[0]) and 0 <= y < len(data) and data[y][x] == "#"

    for ai in range(len(locs)):
        a = locs[ai]
        for bi in range(ai+1, len(locs)):
            b = locs[bi]
            assert b.imag >= a.imag

            # We only want pairs of a certain orientation to avoid double
            # counting
            if b.real <= a.real: continue

            side1 = b - a
            side2 = side1 * 1j

            if is_hash(a + side2) and is_hash(b + side2):
                part2 += 1
                if b.imag == a.imag:
                    part1 += 1

    return part1, part2

if __name__=="__main__":
    
    data = [line.strip() for line in fileinput.input()]

    print(solve(data))

