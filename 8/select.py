start = 1568 + 100000000000000 - 99999998250188-1
length = 16
print(start, length)
s = input()
print(len(s))

assert(len(s)==14142136+1)
N = 14142136
s = s[N-1:2*N-1][::-1]
assert len(s) == N