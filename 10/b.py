from aocd import get_data, submit
import heapq

data = """
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""
data=get_data(year=2026, day=10)
data = list(map(lambda x:x, data.strip().split("\n\n")))
pro = 1

def heuristic(state):
    return max(abs(a[0]-s[0]) + abs(a[1]-s[1])
               for a, s in zip(state, poss))

for task in data:
    grid = list(map(list, task.split("\n")))
    h = len(grid)
    w = len(grid[0])
    posa = []
    poss = []
    for i in range(h):
        for j in range(w):
            if grid[i][j] == "@":
                posa.append((i,j))
            if grid[i][j] == "S":
                poss.append((i,j))
    posa = tuple(posa)
    poss = tuple(poss)
    dist = {posa: 0}
    q = [(heuristic(posa), 0, posa)]
    while q:
        _, g, cur = heapq.heappop(q)
        if g != dist[cur]:
            continue
        if cur == poss:
            break
        if not len(dist)%10000: print(len(q))
        off = [(-1, 0), (0, -1), (0, 1), (1, 0)]
        for o in off:
            nw = list(cur)
            for i in range(len(cur)):
                no = (cur[i][0]+o[0], cur[i][1]+o[1])
                if grid[no[0]][no[1]] == "#":
                    no = cur[i]
                nw[i] = no
            nw = tuple(nw)
            ng = g + 1
            if ng < dist.get(nw, float("inf")):
                dist[nw] = ng
                heapq.heappush(q, (ng + heuristic(nw), ng, nw))
    res = dist[poss]
    pro *= res
    print(res)

print(pro)
#submit(pro, year=2026, day=10, part='b')