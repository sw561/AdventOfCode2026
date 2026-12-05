import pytest
import day3

part1_data = [(
"""
#.#.#
.....
#.#.#
.....
#.#.#
""", 5)]

@pytest.mark.parametrize("m,out", part1_data)
def test_part1(m, out):
    data = [line.strip() for line in m.split()]
    assert day3.solve(data)[0] == out

part2_data = [(
"""
#.###
.##.#
##.##
.#.#.
.##.#
""", 5)]

@pytest.mark.parametrize("m,out", part2_data)
def test_part3(m, out):
    data = [line.strip() for line in m.split()]
    assert day3.solve(data)[1] == out
