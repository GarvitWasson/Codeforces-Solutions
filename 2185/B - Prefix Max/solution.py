t=int(input())
for i in range(t):
    n=int(input())
    x=input().split()
    L=[int(i) for i in x]
    print(n*max(L))