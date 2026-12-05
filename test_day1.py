import pytest

import day1

def test_day1():
    with open("day1_example.in", 'r') as f:
        data = [int(line) for line in f.readlines()]

    assert day1.solve(data) == 186276
    assert day1.solve(data, part2=True) == 193050
