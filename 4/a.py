from aocd import get_data, submit

data = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???

"""
data=get_data(year=2026, day=4)
res = 0
data = list(map(lambda x:x, data.strip().split()))
for dat in data:
    for i in range(1, len(dat)+1):
        l = ["?" for _ in range(i)]
        for j in range(len(dat)):
            if l[j%i]=="?":
                l[j%i]=dat[j]
            elif l[j%i] != dat[j] and dat[j]!="?":
                break
        else:
            res += i
            break

print(res)
submit(res, year=2026, day=4, part='a')