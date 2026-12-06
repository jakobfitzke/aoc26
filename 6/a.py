from aocd import get_data, submit
import queue
import re

data = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""
data=get_data(year=2026, day=6)
print(max(map(int, re.split(r"[-,\s\n]+",data.strip()))))
print(min(map(int, re.split(r"[-,\s\n]+",data.strip()))))
data=data.strip().split()
adj = [[] for i in range(2026)]

for i, line in enumerate(data):
    no, a = line.split("-")
    no = int(no)-1
    nei = list(map(lambda x:int(x)-1, a.split(",")))
    for x in nei:
        adj[x].append(no)
        adj[no].append(x)

print(list(filter(lambda x:len(x[1])==2, enumerate(adj))))

dist = [-1 for i in range(2026)]
q = queue.Queue()
for x in filter(lambda x:len(x[1])==2, enumerate(adj)):
    q.put(x[0])
    dist[x[0]]=0
while not q.empty():
    cur = q.get()
    for x in adj[cur]:
        if dist[x]==-1:
            dist[x]=dist[cur]+1
            q.put(x)

res = max(enumerate(dist), key=lambda x:x[1])[0]+1
print(res)

submit(res, year=2026, day=6, part='a')