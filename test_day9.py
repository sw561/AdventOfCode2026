import pytest
import day9

example1 = """
...#..
......
F...F.
L..7..
......
...#.."""

expected1 = """
########
#F-7#F7#
#L.....#
#F..JF.#
#L..7..#
#F.....#
#L-J#LJ#
########"""

@pytest.mark.parametrize("example,expected", [(example1, expected1)])
def test_fillout(example, expected):
    r, m = day9.preprocess(example)

    day9.try_to_resolve_everthing(r, m)
    s = day9.entire_string(r, m)
    assert s == expected.strip()


example2 = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""

expected2 = 1853455

@pytest.mark.parametrize("example,expected", [(example2, expected2)])
def test_score(example, expected):
    r, m = day9.preprocess(example)

    day9.try_to_resolve_everthing(r, m)
    assert day9.printing_cost(m) == expected
