t=int(input())
for i in range(t):
    x=input().split()
    y=input()
    n=int(x[0])
    k=int(x[1])
    c=0
    for p in range(n//k):
        if "0" not in y[p*k:(p+1)*k]:
            c+=1
    print(c)