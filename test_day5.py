import pytest

import day5

def test_day5():
    with open("day5_example.in", 'r') as f:
        commands = f.read().strip().split()

    func_tuples = day5.get_func_tuples(commands)

    assert day5.part1(func_tuples) == 4268
    assert day5.part2(func_tuples) == 35332647

