for _ in range(int(input())):
    n=int(input())
    print("?", 1, n, flush = True)
    p=int(input())
    if p==n:
        print("!", "NO", flush = True)
    else:
        print("?", p+1, n)
        p1=int(input())
        if p1>0:
            print("!", "YES")
        else:
            print("!", "NO")