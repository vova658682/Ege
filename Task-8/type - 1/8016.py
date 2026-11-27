from itertools import product, repeat

alph = sorted('авлор')
ans = []
for pos,val in enumerate(product(alph,repeat = 4),start = 1):
    val = ''.join(val)
    if val[0] == 'л':
        print(pos)
        break