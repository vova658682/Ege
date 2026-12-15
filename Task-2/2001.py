from itertools import product,permutations
def f(x,y,w,z):
    return (x <= y) or not (w <= z)
tb = [(1,0,0,1),
      (0,0,0,1),
      (1,0,1,1)]
if len(set(tb)) == len(tb):
    for p in permutations('xyzw'):
        if [f(**dict(zip(p,t))) for t in tb ] == [0,0,0]:
            print(*p,sep ='')
