from aocd import get_data, submit

data = """

"""
#data=get_data(year=2026, day=x)
data = list(map(int, data.strip().split()))

#submit(res, year=2026, day=x, part='b')