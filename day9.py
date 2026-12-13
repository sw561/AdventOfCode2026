#!/usr/bin/env python

from collections import deque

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

OBSTACLE = 0b10101010 # all closed
CLOSED = 0b10
OPEN = 0b01

def opposite_state(x):
    if x == OPEN: return CLOSED
    elif x == CLOSED: return OPEN

def north(x):
    return x

def get_north(x):
    return x & 0b11

def east(x):
    return x << 2

def get_east(x):
    return (x >> 2) & 0b11

def south(x):
    return x << 4

def get_south(x):
    return (x >> 4) & 0b11

def west(x):
    return x << 6

def get_west(x):
    return (x >> 6) & 0b11

def count_open(x):
    return (x & 0b01010101).bit_count()

def count_closed(x):
    return (x & 0b10101010).bit_count()

def constrained(x):
    return count_open(x) == 2 or count_closed(x) == 2

# def resolved(x):
#     # Can also be an obstacle
#     if (c:=count_closed(x)) == 2:
#         return count_open(x) == 2
#     else:
#         return c == 4

def resolve(x):
    if count_open(x) == 2:
        # Close any directions which are not open
        for shift in [0, 2, 4, 6]:
            if (x >> shift) & 0b11 != 0b01:
                # This direction is not open, so close it
                x |= (0b10 << shift)
    elif count_closed(x) == 2:
        for shift in [0, 2, 4, 6]:
            if (x >> shift) & 0b11 != 0b10:
                # This direction is not closed, so open it
                x |= (0b01 << shift)
    else:
        raise Exception("Can not resolve this yet")
    return x

UP = 0
RIGHT = 1
LEFT = 2
DOWN = 3

DIRECTIONS = list(range(4))

def opposite(direction):
    return 3 - direction

get_direction_func = {
    UP: get_north,
    RIGHT: get_east,
    LEFT: get_west,
    DOWN: get_south,
}

set_direction_func = {
    UP: north,
    RIGHT: east,
    LEFT: west,
    DOWN: south,
}

def modify_index(i, j, direction):
    if direction == UP:
        return i-1, j
    if direction == DOWN:
        return i+1, j
    if direction == LEFT:
        return i, j-1
    if direction == RIGHT:
        return i, j+1


factory = {
    ".": 0,
    "#": OBSTACLE,
    "|": north(OPEN)   | east(CLOSED) | south(OPEN)  | west(CLOSED),
    "L": north(OPEN)   | east(OPEN)   | south(CLOSED)| west(CLOSED),
    "J": north(OPEN)   | east(CLOSED) | south(CLOSED)| west(OPEN),
    "F": north(CLOSED) | east(OPEN)   | south(OPEN)  | west(CLOSED),
    "-": north(CLOSED) | east(OPEN)   | south(CLOSED)| west(OPEN),
    "7": north(CLOSED) | east(CLOSED) | south(OPEN)  | west(OPEN),
}

resolve_init = {
    ".": False,
    "#": True,
    "|": True,
    "L": True,
    "J": True,
    "F": True,
    "-": True,
    "7": True,
}

str_m = {x: char for char, x in factory.items()}

def to_str(resolved, x):
    if not resolved:
        return "."
    else:
        return str_m[x]

m_raw = """
######
...#..
......
F...F.
L..7..
......
...#..
######"""

m = [[factory[char] for char in '#' + line + '#'] for line in m_raw.split()]
r = [[resolve_init[char] for char in '#' + line + '#'] for line in m_raw.split()]

for line_r, line in zip(r, m):
    print("".join(to_str(r, x) for r, x in zip(line_r, line)))
print("===============")


# Queue of resolved cells, for which we have to contrain the neighbours
d = deque()
nrow = len(m)
ncol = len(m[0])

for i in range(nrow):
    for j in range(ncol):
        if r[i][j]:
            d.append((i, j))

while d:
    (i, j) = d.popleft()

    for di in DIRECTIONS:
        (ii, jj) = modify_index(i, j, di)
        if not (0 <= ii < nrow and 0 <= jj < ncol):
            continue

        if r[ii][jj]:
            continue

        original = m[ii][jj]
        
        state = get_direction_func[di](m[i][j])

        m[ii][jj] |= set_direction_func[opposite(di)](state)

        if constrained(m[ii][jj]):
            old = m[ii][jj]
            m[ii][jj] = resolve(old)
            r[ii][jj] = True

            d.append((ii, jj))



for line_r, line in zip(r, m):
    print("".join(to_str(r, x) for r, x in zip(line_r, line)))
print("===============")

import pdb; pdb.set_trace()

