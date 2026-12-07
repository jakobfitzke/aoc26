from aocd import get_data, submit
from pulp import *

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
symbols = set()
for line in data:
    l = line.split()
    symbols.add(l[0])
    if l[2]=="between":
        symbols.add(l[3])
        symbols.add(l[5])
    elif l[2]!="at":
        symbols.add(l[4])
prob = LpProblem()
x=prob.add_variable_dicts("x_%s", symbols)#, cat=LpInteger)
y=prob.add_variable_dicts("y_%s", symbols)#, cat=LpInteger)
for line in data:
    l = line.split()
    symbols.add(l[0])
    if l[2]=="at":
        xn, yn = map(int,l[3].split(","))
        prob += x[l[0]] == xn
        prob += y[l[0]] == yn
    elif l[2]=="between":
        prob += 2*x[l[0]] == x[l[3]] + x[l[5]]
        prob += 2*y[l[0]] == y[l[3]] + y[l[5]]
    else:
        xn, yn = map(int,l[2].split(","))
        prob += x[l[0]] == xn + x[l[4]]
        prob += y[l[0]] == yn + y[l[4]]

stats = prob.solve()
print("Status:", stats.status_str)
print(str(value(x["X"]))+","+str(value(y["X"])))

#submit(res, year=2026, day=7, part='b')