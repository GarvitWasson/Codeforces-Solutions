for _ in range(int(input())):
    L=[int(i) for i in input().split()]
    L.sort()
    new=[L[i]-L[0] for i in range(3)]
    if new==[0, 1, 2]:
        print("YES")
    else:
        print("NO")
        
    