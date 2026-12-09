#!/usr/bin/env python

# Only works for part 1

import fileinput

cache = {}
funcs = {}

def cached(name, f):
    def g():
        if name in cache:
            return cache[name]
        ret = f()
        cache[name] = ret
        return ret
    return g

def parse(defs):
    rets = []
    defs = defs.split()
    name = defs[0]
    if "at" in defs:
        position = defs[-1]
        a, b = [int(x) for x in position.split(',')]
        def f():
            return a, b
        funcs[name] = f

    elif "between" in defs:
        ps = [defs[-3], defs[-1]]
        def f():
            p0 = funcs[ps[0]]()
            p1 = funcs[ps[1]]()
            dx = p1[0] - p0[0]
            dy = p1[1] - p0[1]
            return p0[0] + dx//2, p0[1] + dy//2
        funcs[name] = cached(name, f)

    elif "from" in defs:
        ds = defs[2]
        fro = defs[-1]
        dx, dy = [int(x) for x in ds.split(',')]
        def f():
            px, py = funcs[fro]()
            return px + dx, py + dy

        funcs[name] = cached(name, f)

    else:
        assert False

    return f

if __name__=="__main__":

    for defs in fileinput.input():
        defs = defs.strip()
        name = defs.split()[0]
        funcs[name] = cached(name, parse(defs))

    print(funcs["SHOVEL"]())
