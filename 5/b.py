from aocd import get_data, submit

data = """
[*7] [*8] [bksp] [0->1] [1->9] [oct] [8] [/2] [9]
"""
#data=get_data(year=2026, day=x)
data = list(map(lambda x:x, data.strip().split()))

num = {"0"}

for i in range(1000):
    nw = set()
    if not i%50:
        print(i)
        print(sum(map(int,num)))
    for x in num:
        xi = int(x)
        '''
        nw.add(x+"9")
        nw.add(xi*9)
        nw.add(xi/2)
        nw.add(x.replace("1", "9"))
        nw.add(oct(xi)[2:])
        nw.add(x[:-1])
        '''
        nw.add(xi*7)
        nw.add(xi*8)
        nw.add(x[:-1])
        nw.add(x.replace("0", "1"))
        nw.add(x.replace("1", "9"))
        nw.add(oct(xi)[2:])
        nw.add(x+"8")
        nw.add(x+"9")
        nw.add(xi/2)
    for x in nw:
        if not x: continue
        x = str(int(x))
        if len(x)<=4:
            num.add(x)

print(sum(map(int,num)))



#submit(res, year=2026, day=5, part='a')