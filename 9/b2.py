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
dt=get_data(year=2026, day=9)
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

nodes = [(i, j) for i in range(h) for j in range(w) if dt[i][j] != "#"]
node_set = set(nodes)
N = len(nodes)

arcs = []
edge = {}
neighbors = {u: [] for u in nodes}

for i, j in nodes:
    for di, dj in [(0, 1), (1, 0)]:
        ni, nj = i + di, j + dj

        if (ni, nj) in node_set:
            u, v = (i, j), (ni, nj)

            e = gridv[i][j + 1] if di == 0 else gridh[i + 1][j]

            arcs.extend([(u, v), (v, u)])
            edge[u, v] = e
            edge[v, u] = e

            neighbors[u].append(v)
            neighbors[v].append(u)

flow = {
    (u, v): prob.add_variable(
        f"flow_{u[0]}_{u[1]}_{v[0]}_{v[1]}", lowBound=0
    )
    for u, v in arcs
}

for u, v in arcs:
    prob += flow[u, v] <= (N - 1) * edge[u, v]
root = nodes[0]

for u in nodes:
    prob += (
        lpSum(flow[u, v] for v in neighbors[u])
        - lpSum(flow[v, u] for v in neighbors[u])
        == (N - 1 if u == root else -1)
    )

print("start solve")
stats = prob.solve(COIN_CMD(msg=True))
print("finished solve")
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