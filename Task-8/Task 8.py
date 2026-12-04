from itertools import *
# Формирует все возможные комбинации с повторениями
for val in product('фокус', repeat=5):
    val = ''.join(val)
for pos,val in enumerate(product('фокус', repeat=5)):
    val = ''.join(val)
#Формирует все возможные перестановки
for val in set(permutations('123',r = 2 )):
    val = ''.join(val)
