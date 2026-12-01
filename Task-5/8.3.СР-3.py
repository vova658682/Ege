from string import printable as alph
def con(num,sys):
    res = ''
    while num:
        res += alph[num % sys]
        num //= sys
    return res [::-1] if res else '0'
ans = []
for N in range(1,10000):
    R = con(N,9)
    if R[0] == '7':
        R = R.replace('6','*')
        R = R.replace('3','6')
        R = R.replace('*','3')
    else:
        R =  '3'  + R[1:]+ '45'
    R = int(R , 9)
    if R < 2876:
        ans.append([R,N])
print(max(ans))
