import math
N = 5_000_000
MAX = N + 102
s = bytearray(b"\x01") * (MAX + 1)
s[0:2] = b"\x00\x00"
limit = int(math.isqrt(MAX))
for i in range(2, limit + 1):
    if s[i]:
        start = i * i
        step = i
        s[start:MAX+1:step] = b"\x00" * (((MAX - start) // step) + 1)

vals = []
for p in range(2, N + 1):
    if s[p] and s[p+10] and s[p+12] and s[p+18] and s[p+100] and s[p+102]:
        vals.append(p)

vset = set(vals)
pairs630 = [(p, p + 630) for p in vals if (p + 630) in vset]
pairs42 = [(p, p + 42) for p in vals if (p + 42) in vset]
smallest_gt_1051 = next((p for p in vals if p > 1051), None)

print("count=" + str(len(vals)))
print("first25=" + repr(vals[:25]))
print("pairs630=" + repr(pairs630))
print("pairs42=" + repr(pairs42))
print("smallest_gt_1051=" + str(smallest_gt_1051))
