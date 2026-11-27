#from turtle import *
#screensize(10000,10000)
#tracer(0)
#m = 10
#for i in range(3):
#    fd(27*m)
#    rt(90)
#    fd(12*m)
#    rt(90)
#up()
#fd(4*m)
#rt(90)
#fd(6*m)
#lt(90)
#down()
#for i in range(4):
#    fd(83*m)
#    rt(90)
#    fd(77*m)
#    rt(90)
#for x in range(-10,30):
#    for y in range(-10,10):
#        teleport(x*m,y*m)
#        dot(3,'red')
#print(28*13+84*78-24*7)
#update()
#done()
#num = 3* 3125**8 +2*625**7-4*625**6+3*125**5-2*25**4-2025
#cnt = 0
#while num:
#    if num % 25 == 0:cnt+=1
#    num //= 25
#print(cnt)
#from string import printable
#for x in printable[:22]:
#    num_1=int(f'12313{x}57',22)
#    num_2=int(f'1{x}34561',22)
#    num = num_1+num_2
#    if num % 21 == 0:
#        print(num // 21)
#ans = []
#for x in range(1,2031):
#    num = 6**2030+6**100-x
#    cnt = 0
#    while num:
#        if num % 6 == 0:
#            cnt +=1
#        num //= 6
#    ans.append(cnt)
#print(max(ans))
from itertools import count

ans = []
for N in range(1,10000):
    R = f'{N:b}'
    if R.count('1') % 2 == 0:
        R = R + '0'
        R = '10' + R[2:]
    else:
        R = R + '1'
        R = '11'+R[2:]
    R = int(R,2)
    if N in (6,4):
        print(N,R)
    if R <= 19:
        ans.append(N)
print(max(ans))



