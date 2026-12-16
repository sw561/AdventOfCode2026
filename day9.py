#!/usr/bin/env python

from collections import deque
import fileinput

# If we define the state using a number, 
#
# 0b000000000000
#       ^^        west
#         ^^      south
#           ^^    east
#             ^^  north
#
#   00        -> no information, could be either
#   01        -> open
#   10        -> closed
#
#
#
# We need to know when states are fully constrained, e.g. 
#   01010000
#   ^^||^^||    -> two open two unknown -> constrained

#   01101011     
#   ^^||^^||    -> one open two closed -> also constrained
#


# Can use int().bit_count() to count non-zero bits
# To count open use bit_count on 
#  n & 0b01010101
#
# To count closed
#  n & 0b10101010

ALL_OPEN = 0b01010101
ALL_CLOSED = 0b10101010
OBSTACLE = ALL_CLOSED
CLOSED = 0b10
OPEN = 0b01

NORTH = 0
EAST = 1
WEST = 2
SOUTH = 3

DIRECTIONS = [0, 1, 2, 3]

def opposite_direction(direction):
    return 3 - direction

def getc(direction, x):
    return (x >> (2 * direction)) & 0b11

def setc(direction, s):
    return s << (2 * direction)

def count_open(x):
    return (x & ALL_OPEN).bit_count()

def count_closed(x):
    return (x & ALL_CLOSED).bit_count()

def constrained(x):
    return count_open(x) == 2 or count_closed(x) == 2

def resolve(x):
    if count_open(x) == 2:
        # Close any directions which are not open
        for direction in DIRECTIONS:
            if getc(direction, x) != OPEN:
                # This direction is not open, so close it
                x |= setc(direction, CLOSED)
    elif count_closed(x) == 2:
        for direction in DIRECTIONS:
            if getc(direction, x) != CLOSED:
                # This direction is not closed, so open it
                x |= setc(direction, OPEN)
    else:
        raise Exception("Can not resolve this yet")
    return x

def neighbours(i, j):
    yield NORTH, i-1, j
    yield SOUTH, i+1, j
    yield WEST,  i, j-1
    yield EAST,  i, j+1

def check(i, j, nrow, ncol):
    return 0 <= i < nrow and 0 <= j < ncol

def checked_neighbours(i, j, nrow, ncol):
    for d, x, y in neighbours(i, j):
        if check(x, y, nrow, ncol):
            yield d, x, y

factory = {
    ".": 0,
    "#": OBSTACLE,
    "|": setc(NORTH, OPEN)   | setc(EAST, CLOSED) | setc(SOUTH, OPEN)  | setc(WEST, CLOSED),
    "L": setc(NORTH, OPEN)   | setc(EAST, OPEN)   | setc(SOUTH, CLOSED)| setc(WEST, CLOSED),
    "J": setc(NORTH, OPEN)   | setc(EAST, CLOSED) | setc(SOUTH, CLOSED)| setc(WEST, OPEN),
    "F": setc(NORTH, CLOSED) | setc(EAST, OPEN)   | setc(SOUTH, OPEN)  | setc(WEST, CLOSED),
    "-": setc(NORTH, CLOSED) | setc(EAST, OPEN)   | setc(SOUTH, CLOSED)| setc(WEST, OPEN),
    "7": setc(NORTH, CLOSED) | setc(EAST, CLOSED) | setc(SOUTH, OPEN)  | setc(WEST, OPEN),
}

def preprocess(m):
    new_m = []
    for row in m.split():
        new_m.append(list(factory[c] for c in '#' + row + '#'))

    ncol = len(new_m[0])
    obs_row = lambda: [factory['#'] for _ in range(ncol)]

    new_m = [obs_row()] + new_m + [obs_row()]

    r = [[state != 0 for state in row] for row in new_m]
    return r, new_m

str_m = {x: char for char, x in factory.items()}

def entire_string(r, m):
    return "\n".join(
        "".join(("." if not r else str_m[x]) for r, x in zip(line_r, line))
            for line_r, line in zip(r, m)
        )

def try_to_resolve_everthing(r, m):
    # Queue of resolved cells, for which we have to contrain the neighbours
    q = deque()
    nrow = len(m)
    ncol = len(m[0])

    for i in range(nrow):
        for j in range(ncol):
            if r[i][j]:
                q.append((i, j))

    while q:
        (i, j) = q.popleft()

        for d, x, y in checked_neighbours(i, j, nrow, ncol):
            if r[x][y]:
                continue

            # original = m[x][y]
            state = getc(d, m[i][j])
            m[x][y] |= setc(opposite_direction(d), state)

            if constrained(m[x][y]):
                # old = m[x][y]
                m[x][y] = resolve(m[x][y])
                r[x][y] = True

                q.append((x, y))

cost_map = {
    factory["|"]: 2,
    factory["-"]: 3,
    factory["F"]: 5,
    factory["7"]: 7,
    factory["L"]: 11,
    factory["J"]: 13,
}

def printing_cost(m):
    nrow = len(m)
    ncol = len(m[0])

    total = 0
    for i in range(1, nrow-1):
        for j in range(1, ncol-1):
            position_factor = (1 + i-1 + 1000 * (j - 1))
            c = cost_map.get(m[i][j], 0)
            total += position_factor * c

    return total

if __name__=="__main__":
    import sys
    with open(sys.argv[1], 'r') as f:
        m_raw = f.read()

    r, m = preprocess(m_raw)
    # print(entire_string(r, m))
    try_to_resolve_everthing(r, m)
    # print(entire_string(r, m))

    print(printing_cost(m))
