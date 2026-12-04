t=int(input())
for i in range(t):
    n=int(input())
    x=[int(i)%4 for i in input().split()]
    print(max(x.count(1) + x.count(3), x.count(2), x.count(0)))
    