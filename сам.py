#from string import printable as alph
#def con(num,sys):
#   res = ''
#   while num:
#       res += alph[num % sys]
#       num //= sys
#   return res[::-1] if res else '0'
#ans = []
#for N in range(1,10000):
#    R = con(N,3)
#    if N % 3 == 0:
#        R = '1' + R + '02'
#    else:
#        R = R + con(N%3*4,3)
#    R = int(R , 3)
#    if N == 6 or N == 12:
#        print(N,R)
#    if R < 199:
#        ans.append(N)
#print(max(ans))
from turtle import *
tracer(0)
screensize(10000,10000)
m = 10
for i in range(8):
    fd(16*m)
    rt(90)
    fd(22*m)
    rt(90)
up()
fd(5*m)
rt(90)
fd(5*m)
lt(90)
down()
for i in range(8):
    fd(52*m)
    rt(90)
    fd(77*m)
    rt(90)
for x in range(4,20):
    for y in range(-22,-1):
        teleport(x*m,y*m)
        dot(3,'red')
print(17*11)
update()
done()

#from string import printable
#for x in printable[:29]:
#    num_1 = int(f'463{x}7921',29)
#    num_2 = int(f'8241{x}153',29)
#    num = num_1+num_2
#    if num % 28 == 0:
#        print(num // 28)
