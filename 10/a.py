from aocd import get_data, submit
import queue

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
    d = [[-1 for j in range(w)] for i in range(h)]
    q=queue.Queue()
    for x in posa:
        d[x[0]][x[1]] = 0
        q.put(x)
    while not q.empty():
        cur = q.get()
        off = [(-1, 0), (0, -1), (0, 1), (1, 0)]
        for o in off:
            n = (cur[0]+o[0], cur[1]+o[1])
            if not 0<=n[0]<h or not 0<=n[1]<w or d[n[0]][n[1]]!=-1 or grid[n[0]][n[1]]=="#":
                continue
            d[n[0]][n[1]] = d[cur[0]][cur[1]]+1
            q.put(n)
    res = sum(d[p[0]][p[1]] for p in poss)
    pro *= res
    print(res)

print(pro)
#submit(pro, year=2026, day=10, part='a')