for _ in range(int(input())):
    x=[int(i) for i in input().split()]
    L=[int(i) for i in input().split()]
    k=x[1]
    s=0
    for i in range(x[0]):
        if i%(k+1)==0:
            s+=L[i]
    if s%2==0:
        print("Bob")
    else:
        print("Alice")