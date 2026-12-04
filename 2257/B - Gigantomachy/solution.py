t=int(input())
for i in range(t):
    x=input()
    b1=int(x.split()[0])
    b2=int(x.split()[1])
    a1 = int(input().split()[0])
    a2=int(input().split()[0])
 
    if a1+b1 < a2+b2:
        print(2)
    else:
        print(1)