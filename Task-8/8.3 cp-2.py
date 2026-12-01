from itertools import product
alph = ''.join('МОЛЬ')
ans = 0
for val in product(alph,repeat = 5):
    val = ''.join(val)
    if 'ОЬ' not in val and 'ЬЬ' not in val and val[0] != 'Ь':
        ans +=1
print(ans)