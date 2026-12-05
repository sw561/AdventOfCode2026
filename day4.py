#!/usr/bin/env python

import fileinput

basis = "roygbv"

def attempt(barcode, i):
    solution = ["?"] * i
    for j in range(len(barcode)):
        if barcode[j] != "?":
            if solution[j % i] not in ["?", barcode[j]]:
                return False, ""
            solution[j % i] = barcode[j]

    return True, solution

def solve(barcode):
    for i in range(1, len(barcode)+1):
        c, s = attempt(barcode, i)
        if not c: continue
        return len(s)

if __name__=="__main__":

    part1 = 0
    part2_barcode = ""
    for barcode in fileinput.input():
        part1 += solve(barcode.strip())
        part2_barcode = part2_barcode + barcode.strip()

    print(part1)
    print(solve(part2_barcode))
