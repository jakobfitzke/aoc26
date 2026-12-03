from aocd import get_data, submit

data = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""
data=get_data(year=2026, day=1)
data = map(int, data.split())
counts = {}
for x in data:
    if x in counts:
        counts[x] += 1
    else: counts[x]=1
l = []
for x in counts:
    l.append((counts[x], x))
l.sort(reverse=True)
print(l[0][1]*l[1][1]*l[2][1])
res = l[0][1]*l[1][1]*l[2][1]

submit(res, year=2026, day=1, part='b')