from itertools import product
ans = 0
for i in range(5,8):
    for val in product('берск',repeat = i):
        ans += 1
print(ans)