#from turtle import *
#tracer(0)
#m = 10
#for i in range(2):
#    fd(3*m)
#    rt(90)
#    fd(20*m)
#    rt(90)
#up()
#bk(8*m)
#rt(90)
#fd(9*m)
#lt(90)
#down()
#for i in range(2):
#    fd(16*m)
#    rt(90)
#    fd(8*m)
#    rt(90)
#for x in range(-10,10):
#    for y in range(-17,10):
#        teleport(x*m,y*m)
#        dot(3,'red')
#print((4*21)+(17*9)-9*4)
#update()
#done()
#num = 3 * 3125**8+ 2* 625**7 - 4* 625**6 + 3*125**5-2*25**4-2025
#cnt = 0
#while num:
#    if num % 25 == 0:cnt+=1
#    num //= 25
#print(cnt)
#from string import printable as alph
#for x in alph[:22]:
#    num_1 = int(f'27{x}98876',22)
#    num_2 = int(f'26{x}51',22)
#    num_3 = int(f'711{x}5',22)
#    num = num_1+num_2+num_3
#    if num % 21 ==0:
#        print(num // 21)

#for x in range(1,2031):
#    num = 7**170 + 7**100 - x
#    cnt = 0
#    while num:
#        if num %  7 == 0 :cnt += 1
#        num //= 7
#    if cnt == 71:
#        ans.append(x)
#print(max(ans))
from string import printable as alph
def convert2(num,sys):
   res = ''
   while num:
       res += alph[num % sys]
       num //= sys
   return res[::-1] if res else '0'
ans = []
for N in range(1,10000):
   R = convert2(N,2)
   if N % 3 == 0:
       R = R + R[-3:]
   else:
       R = R + f'{N%3*3:b}'
   R = int(R ,2)
   ans.append([abs(130-R),N])
print(max(ans,key =lambda x:(x[0],x[-1])))




















