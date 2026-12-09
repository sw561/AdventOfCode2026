#!/usr/bin/env python

import fileinput
from math import sqrt, floor

"""
Step 5:
abcdeacbedccaed
    ^^^^^      vvvvv
abcdeacbedccaedebcae
     |[][-][--][---]

First 5 + 5 * 6 // 2  = 20
01234
     5
      67
        890
           1234
               56789


-----1
      22
        333
           4444
               55555


"""

def index(starting_length, block):
    # This is the len of the string after adding the nth block
    return starting_length + block * (block + 1) // 2

def block(starting_length, index):
    # Solve the quadratic
    # index * 2 = starting_length * 2 + block * (block + 1)
    #  0 = 2 * (starting_length - index) + block + block**2

    a = 1
    b = 1
    c = 2 * (starting_length - index)

    if index < starting_length: return 0

    block = (-b + sqrt(1 - 4 * c)) / 2
    return floor(block) + 1

def read_from(starting_length, i):
    # This is where the letter will have been copied from
    b = block(starting_length, i)
    end_block = index(starting_length, b)
    if b == 0:
        raise ValueError

    j = end_block - i - 1
    rf = b + j - 1

    return rf

def calculate(starting_string, index):
    starting_length = len(starting_string)

    while index >= starting_length:
        index = read_from(starting_length, index)

    return starting_string[index]

def build_password(starting_string, pw_start, pw_length):
    return "".join(calculate(starting_string, index)
        for index in range(
            pw_start - 1, pw_start - 1 + pw_length
            )
        )

