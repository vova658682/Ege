from itertools import permutations
graph = 'аб ав бв бг вб вд дг дз дв зе зд ег'.split()
matrix = '67 567 456 35 234 123 12 '.split()
for line in permutations('абвгдез'):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
        print(*line)