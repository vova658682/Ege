
from itertools import permutations

graph = 'аб бв вж жг де бе бж жд гд же'.split()
matrix = '47 46 6 12567 467 2345 145'.split()

for line in permutations('абвгдже'):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
        print(*line)