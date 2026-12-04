t=int(input())
for i in range(t):
    n=int(input())
    ans=""
    for k in range(n):
        ans+=str(k+1)
        if k!=n-1:
            ans+=" "
    print(ans)