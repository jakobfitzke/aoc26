from aocd import get_data, submit

data = """
Seed: wsgmctdp
Password start: 1568
Password length: 16
"""
#data=get_data(year=2026, day=8)
data = list(map(lambda x:x, data.strip().split()))
seed = data[1]
start = int(data[4])
length = int(data[7])
for i in range(100):
    seed += seed[i:2*i+1][::-1]
print(seed[start-1:start+length-1])

#submit(res, year=2026, day=8, part='a')