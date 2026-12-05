#!/usr/bin/env python

import fileinput
from collections import deque

def bksp(state):
    if len(state) == 1:
        return [0]
    new_state = state[:]
    new_state.pop()
    return new_state

def value(state):
    return sum(x * 10**i for i, x in enumerate(reversed(state)))

def my_oct(state):
    new_state = [int(x) for x in oct(value(state))[2:]]
    if len(new_state) > 4:
        return state[:]
    else:
        return new_state

def transform(a, b):
    def f(state):
        new_state = [b if si == a else si for si in state]
        return new_state
    return f

def multiply(val):
    def f(state):
        new_state = [int(x) for x in str(val * value(state))]
        if len(new_state) > 4:
            return state[:]
        return new_state
    return f

def divide(val):
    def f(state):
        return [int(x) for x in str(value(state) // val)]
    return f

def my_append(val):
    def f(state):
        if len(state) == 1 and state[0] == 0:
            return [val]
        elif len(state) == 4:
            return state[:]
        else:
            new_state = state[:]
            new_state.append(val)
            return new_state
    return f
    
def do_dfs(func_tuples, total_steps):
    ret = {}
    path = []

    def dfs(state, steps_remaining):
        if (v := value(state)) not in ret:
            ret[v] = path[:]

        if steps_remaining == 0:
            return

        for c, f in func_tuples:
            path.append(c)
            dfs(f(state), steps_remaining - 1)
            path.pop()

    dfs([0], total_steps)

    return ret

def dfs_part2(func_tuples):
    seen = set()

    q = deque([])
    q.append([0])

    while q:
        state = q.popleft()
        if (v := value(state)) in seen:
            continue
        seen.add(v)

        for c, f in func_tuples:
            new_state = f(state)
            v = value(new_state)
            if v in seen: continue
            q.append(new_state)

    return seen

if __name__=="__main__":

    func_tuples = []

    commands = next(fileinput.input())
    for command in commands.strip().split():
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

    part1 = do_dfs(func_tuples, 3)
    # for i, j in part1.items():
    #     print(i, j)

    print(sum(part1.keys()))

    part2 = dfs_part2(func_tuples)
    print(sum(part2))
