#ans = []
#for N in range(1,10000):
#    R = f'{N:b}'
#    if N % 2 == 0:
#        R = '10' + R
#    else:
#        R = '1' + R + '01'
#    R = int(R,2)
#    if R >= 190:
#        ans.append(N)
#print(min(ans))
#num = 2* 729**1021-2*243**1022+81**1023-2*27**1024-2025
#cnt = 0
#while num:
#    if num % 3 == 0: cnt+=1
#    num//= 3
#print(cnt)
#from string import printable
#for x in printable[:29]:
#    num_1= int(f'923{x}874',29)
#    num_2= int(f'524{x}6152',29)
#    num = num_1 + num_2
#    if num % 28 == 0:
#        print(num//28)
#ans = []
#for x in range(1,27000):
#    num = 3*27**9+2*27**6+27**3-x
#    cnt = 0
#    while num:
#        if num % 27 == 0:cnt+=1
#        num //= 27
#    if cnt == 6:
#        ans.append(x)
#print(min(ans))
#print(ans)
