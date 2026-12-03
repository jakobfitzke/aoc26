from aocd import get_data, submit

data = """
#####
#####
#####
#####
#####
"""
data=get_data(year=2026, day=3)
data = list(data.strip().split())
ct=0
for a in range(len(data)):
    for b in range(len(data[0])):
        for c in range(1,len(data)-max(a,b)):
            if "." not in [data[a][b], data[a][b+c], data[a+c][b], data[a+c][b+c]]:
                ct+=1
print(ct)

submit(ct, year=2026, day=3, part='a')