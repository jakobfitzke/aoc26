from aocd import get_data, submit

data = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""
data=get_data(year=2026, day=7)
data = list(map(lambda x:x, data.strip().split("\n")))
symbols = {}
while "SHOVEL" not in symbols:
    nwlines = []
    print(len(data))
    for line in data:
        l = line.split()
        if l[2]=="at":
            symbols[l[0]] = tuple(map(int, l[3].split(",")))
        elif l[2]=="between":
            if l[3] in symbols and l[5] in symbols:
                symbols[l[0]]=((symbols[l[3]][0]+symbols[l[5]][0])//2,(symbols[l[3]][1]+symbols[l[5]][1])//2)
            else:
                nwlines.append(line)
        else:
            if l[4] in symbols:
                x, y = map(int,l[2].split(","))
                symbols[l[0]]=(symbols[l[4]][0]+x,symbols[l[4]][1]+y)
            else:
                nwlines.append(line)
    data = nwlines

print(symbols["SHOVEL"])
#submit(res, year=2026, day=7, part='a')