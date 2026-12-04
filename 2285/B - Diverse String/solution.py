for _ in range(int(input())):
    x=[int(i) for i in input().split()]
    s=input()
    c0=s.count("0")
    c1=x[0] - c0
    k=x[1]
    n=x[0]
    if min(c0, c1) <= k:
        print(1+ n*(n+1)//2)
    else:
        z=max(c0, c1) + k
        u=n-z
        print((z*(z+1))//2 + 1 + (u)*(u+1)//2)