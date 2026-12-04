import math
for i in range(int(input())):
    n=int(input())
    x=input().split()
    n1=int(x[0])
    n2=int(x[-1])
    print(math.gcd(n1, n2))