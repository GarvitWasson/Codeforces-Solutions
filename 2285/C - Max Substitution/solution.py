MOD=10**9 + 7
def modpow(a, b):
    res=1
    a%=MOD
    while b>0:
        if b%2==1:
            res=(res*a)%MOD
        a=(a*a)%MOD
        b//=2
    return res
for _ in range(int(input())):
    n=int(input())
    L=[int(i) for i in input().split()]
    L.sort(reverse=True)
    ans=1
    f=True
    if n==1:
        print(L[0])
    else:       
        for i in range(n-1):
            if L[i]==L[i+1]:
                f=False
                break
            ans+=modpow(L[i]-1, i+1)
        if f:
            ans+=modpow(L[-1]-1, n)
        print(ans%(10**9 + 7))