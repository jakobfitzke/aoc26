from aocd import get_data, submit

data = """
vvvvvv
"""
data=get_data(year=2026, day=2)
data = data.strip()
a = "roygbv"
pos = 0
for x in data:
    pos += 1
    while a[pos%6]!=x:
        pos +=1
print(pos)

submit(pos, year=2026, day=2, part='a')