import pytest
import day2

part1_data = [
    ("obbvb",  16),
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35),
]
@pytest.mark.parametrize("instructions,out", part1_data)
def test_part1(instructions, out):
    assert day2.part1(instructions) == out

part2_data = [
    ("rybryb", 32),
]
@pytest.mark.parametrize("instructions,out", part2_data)
def test_part2(instructions, out):
    assert day2.part2(instructions) == out
