#!/usr/bin/env python

import fileinput
from collections import deque

def bksp(state):
    return state // 10

def my_oct(state):
    new_state_str = oct(state)[2:]
    if len(new_state_str) > 4:
        return state
    else:
        return int(new_state_str)

def transform(a, b):
    chr_a = str(a)
    def f(state):
        t = [b if x == chr_a else int(x) for x in str(state)]
        return sum(x * 10**i for i, x in enumerate(reversed(t)))
    return f

def multiply(val):
    def f(state):
        new = val * state
        return new if new < 10_000 else state
    return f

def divide(val):
    def f(state):
        return state // val
    return f

def my_append(val):
    def f(state):
        new = state * 10 + val
        return new if new < 10_000 else state
    return f
    
def do_dfs(func_tuples, total_steps):
    ret = {}
    path = []

    def dfs(state, steps_remaining):
        if state not in ret:
            ret[state] = path[:]

        if steps_remaining == 0:
            return

        for c, f in func_tuples:
            path.append(c)
            dfs(f(state), steps_remaining - 1)
            path.pop()

    dfs(0, total_steps)

    return ret

def dfs_part2(func_tuples):
    seen = set()

    q = deque([])
    q.append(0)
    seen.add(0)

    while q:
        state = q.popleft()

        for c, f in func_tuples:
            new = f(state)
            if new in seen: continue
            q.append(new)
            seen.add(new)

    return seen

def get_func_tuples(commands):
    func_tuples = []

    print(commands)
    for command in commands:
        command = command[1:-1]

        if command == "bksp":
            func_tuples.append((command, bksp))
        elif command == "oct":
            func_tuples.append((command, my_oct))
        elif "->" in command:
            args = [int(x) for x in command.split("->")]
            func_tuples.append((command, transform(*args)))
        elif "*" in command:
            arg = int(command[1:])
            func_tuples.append((command, multiply(arg)))
        elif "/" in command:
            arg = int(command[1:])
            func_tuples.append((command, divide(arg)))
        else:
            func_tuples.append((command, my_append(int(command))))
    
    return func_tuples

def part1(func_tuples):
    ret = do_dfs(func_tuples, 3)
    return sum(ret.keys())

def part2(func_tuples):
    seen = dfs_part2(func_tuples)
    return sum(seen)

if __name__=="__main__":

    commands = next(fileinput.input()).strip().split()
    func_tuples = get_func_tuples(commands)

    print(part1(func_tuples))
    print(part2(func_tuples))
