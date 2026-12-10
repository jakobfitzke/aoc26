from aocd import get_data, submit
from pulp import *

dt = """
...#..
......
F...F.
L..7..
......
...#..
"""
# dt=get_data(year=2026, day=9)
dt = list(map(lambda x:list(x), dt.strip().split()))

m = {
    ".": [-1, -1, -1, -1],
    "#": [0, 0, 0, 0],
    "F": [0, 1, 0, 1],
    "L": [0, 1, 1, 0],
    "J": [1, 0, 1, 0],
    "7": [1, 0, 0, 1],
    "|": [0, 0, 1, 1],
    "-": [1, 1, 0, 0],
}

base = {
    ".": 0,
    "#": 0,
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

h = len(dt)
w = len(dt[0])

prob = LpProblem()
gridh=prob.add_variable_matrix("gridh", (range(h+1), range(w)), cat="Binary")
gridv=prob.add_variable_matrix("gridv", (range(h), range(w+1)), cat="Binary")
for i in range(w):
    prob += gridh[0][i] == 0 
    prob += gridh[h][i] == 0 
for i in range(h):
    prob += gridv[i][0] == 0 
    prob += gridv[i][w] == 0

for i in range(h):
    for j in range(w):
        c = dt[i][j]
        if m[c][0] != -1: prob += gridv[i][j] == m[c][0]
        if m[c][1] != -1: prob += gridv[i][j+1] == m[c][1]
        if m[c][2] != -1: prob += gridh[i][j] == m[c][2]
        if m[c][3] != -1: prob += gridh[i+1][j] == m[c][3]
        if c==".":
            prob += gridv[i][j] + gridv[i][j+1] + gridh[i][j] + gridh[i+1][j] == 2

stats = prob.solve()
print("Status:", stats.status_str)

for i in range(h):
    for j in range(w):
        l = [value(gridv[i][j]), value(gridv[i][j+1]), value(gridh[i][j]), value(gridh[i+1][j])]
        for x in m:
            if l == m[x]:
                dt[i][j] = x
                break

for x in dt:
    print("".join(x))

res = 0

for i in range(len(dt)):
    for j in range(len(dt[0])):
        res += (1 + i + 1000*j) * base[dt[i][j]]

print(res)

#submit(res, year=2026, day=9, part='b')8