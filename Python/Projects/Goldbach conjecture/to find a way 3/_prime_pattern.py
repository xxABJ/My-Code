N = 5000102
s = bytearray([1]) * (N + 1)
s[0] = 0
s[1] = 0
r = int(N ** 0.5)
for i in range(2, r + 1):
    if s[i]:
        st = i * i
        s[st:N + 1:i] = bytearray([0]) * (((N - st) // i) + 1)
res = []
for p in range(2, 5000001):
    if s[p] and s[p+10] and s[p+12] and s[p+18] and s[p+100] and s[p+102]:
        if p > 1051:
            res.append(p)
for p in res:
    print(f"{p}: {p}, {p+10}, {p+12}, {p+18}, {p+100}, {p+102}")
print(f"Total count after 1051: {len(res)}")
