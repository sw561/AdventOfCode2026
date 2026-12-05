#!/usr/bin/env python

import fileinput
from collections import Counter

def solve(data, part2=False):
    c = Counter(data)

    entries = sorted(c.keys(), key=lambda x: c[x], reverse=(not part2))

    return entries[0] * entries[1] * entries[2]

if __name__=="__main__":
    
    data = [int(line) for line in fileinput.input()]

    print(solve(data))
    print(solve(data, part2=True))
