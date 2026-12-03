from aocd import get_data, submit

data = """
#######
#######
#######
#######
#######
#######
#######
"""
data=get_data(year=2026, day=3)
data = list(data.strip().split())
ct=0
for a in range(len(data)):
    print(a)
    for b in range(len(data[0])):
        for c in range(0,len(data)-a):
            for d in range(1,len(data)-b):
                samples = []
                samples.append(data[a][b])
                if a+c<len(data) and b+d<len(data[0]):
                    samples.append(data[a+c][b+d])
                if 0<=a+c-d<len(data) and 0<=b+d+c<len(data[0]):
                    samples.append(data[a+c-d][b+d+c])
                if 0<=a-d<len(data) and 0<=b+c<len(data[0]):
                    samples.append(data[a-d][b+c])
                if len(samples)==4 and "." not in samples:
                    ct+=1
print(ct)

submit(ct, year=2026, day=3, part='b')