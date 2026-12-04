t=int(input())
for i in range(t):
    n=int(input())
    x=set(input().split())
    L=sorted([int(i) for i in x])
 
    c=1
    m=1
    for i in L:
        if i+1 in L:
            c+=1
        else:
            c=1
            continue
        if c>m:
            m=c
    print(m)
 
            