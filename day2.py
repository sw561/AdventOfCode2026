#!/usr/bin/env python

import fileinput
from collections import Counter


positions = {letter: i for i, letter in enumerate("roygbv")}
N_POSITIONS = len(positions)

def part1(instructions):

    pos = positions["r"]
    total_steps = 0

    for target in instructions:
        steps = (positions[target] - pos - 1) % N_POSITIONS + 1
        total_steps += steps
        pos = positions[target]

    return total_steps

def part2(instructions):
    c = Counter(instructions)

    pos = positions["r"]
    total_steps = 0

    for target in "rvbgyo":
        for _ in range(c.get(target, 0)):
            steps = (positions[target] - pos - 1) % N_POSITIONS + 1
            total_steps += steps
            pos = positions[target]

    return total_steps


if __name__=="__main__":

    data = next(fileinput.input()).strip()

    print(part1(data))
    print(part2(data))
