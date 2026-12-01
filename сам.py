from string import printable as alph
from itertools import product
ans = 0
for val in product(alph[:15],repeat = 5):
    val = ''.join(val)
    if val.count('8') == 1 and val[0] != '0':
        for i in alph[10:15]:
            val = val.replace(i,'*')
        if val.count('*') >= 2:
            ans +=1
print(ans)



