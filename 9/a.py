from aocd import get_data, submit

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

for _ in range(1000):
    for i in range(len(dt)):
        for j in range(len(dt[0])):
            if dt[i][j] != ".": continue
            l, r, u, d = -1, -1, -1, -1
            u = 0 if i==0 else m[dt[i-1][j]][3]
            d = 0 if i==len(dt)-1 else m[dt[i+1][j]][2]
            l = 0 if j==0 else m[dt[i][j-1]][1]
            r = 0 if j==len(dt[0])-1 else m[dt[i][j+1]][0]
            ll=[l, r, u, d]
            if (max(ll.count(x) for x in [0, 1])>1):
                for x in m:
                    if x in [".", "#"]: continue
                    for k in range(4):
                        if ll[k]!=-1 and ll[k]!=m[x][k]: break
                    else:
                        dt[i][j]=x
                        break

for x in dt:
    print("".join(x))

res = 0

for i in range(len(dt)):
    for j in range(len(dt[0])):
        res += (1 + i + 1000*j) * base[dt[i][j]]

print(res)

submit(res, year=2026, day=9, part='a')