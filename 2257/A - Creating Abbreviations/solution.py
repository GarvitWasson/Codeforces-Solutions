for i in range(int(input())):
    L=[]
    x=input().split()
    n=int(x[0])
    m=int(x[1])
    for j in range(n):
        L.append(input()[0].upper())
    flag = "YES"
    for k in range(m):
        for l in input():
            if l not in L:
                flag = "NO"
                break
    print(flag)