for _ in range(int(input())):
    n=int(input())
    if n<4:
        print(-1)
    else:
        for i in range(1, n+1):
            if i==1:
                print("4", end=" ")
            elif i==4:
                print("1", end=" ")
            else:
                print(i, end=" ")
        print()
                