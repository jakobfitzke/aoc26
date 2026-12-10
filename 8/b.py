from aocd import get_data, submit

data = """
Seed: abcde
Password start: 60
Password length: 8
"""
data=get_data(year=2026, day=8)
data = list(map(lambda x:x, data.strip().split()))
seed = data[1]
start = int(data[4]) + 100000000000000 - 99999998250188 - 1
length = int(data[7])
# print(len("wsgmctdp"))
# cur = len("wsgmctdp")
# i = 1
# while True:
#     if cur < 100000000001568 < cur+i:
#         print(cur, cur+i, i)
#         break
#     cur += i
#     i+=1
# 99999998250188 100000012392324 14142136
#                                 1751379
# for i in range(8000):
#     if not i%100: print(i)
#     seed += seed[i:2*i+1][::-1]
# print(seed[14142136:2*14142136+1][::-1])
#            10361372

N = 14142136
len0 = len(seed) + N * (N - 1) // 2

i = 0
while len(seed) < 2 * N - 1:
    seed+=seed[i:2*i+1][::-1]
    i += 1

s = seed[N-1:2*N-1][::-1]

assert len(s) == N

start = 10**14 + 1568 - len0 - 1
length = 16
print(s[start:start+length])


#submit(res, year=2026, day=8, part='b')