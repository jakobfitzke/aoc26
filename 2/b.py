from aocd import get_data, submit

data = """
groovyyoyo
"""
data=get_data(year=2026, day=2)
data = list(data.strip())
a = "roygbv"
b = "rvbgyo"
data.sort(key=lambda x : b.find(x))
pos = 0
for x in data:
    pos += 1
    while a[pos%6]!=x:
        pos +=1
print(pos)

submit(pos, year=2026, day=2, part='b')