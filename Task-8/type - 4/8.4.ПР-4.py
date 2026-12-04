from itertools import permutations
ans = 0
for val in set(permutations('ПРОБНИК')):
    val = ''.join(val)
    if val[0] in 'ПРБНК' and val[-1] not in 'ОИ':
        val = val.replace('И','*')
        val = val.replace('О', '*')
        if '**' not in val:
          ans += 1
print(ans)
