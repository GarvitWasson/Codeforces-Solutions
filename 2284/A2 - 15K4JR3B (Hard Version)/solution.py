for _ in range(int(input())):
    n=int(input())
    L=[1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384, 32768, 65536, 131072, 262144, 524288, 1048576, 2097152, 4194304, 8388608, 16777216]
    x=[int(i) for i in input().split()]
    x.sort(reverse=True)
    s1=0
    s2=0
    for i in x:
        if s1>=s2:
            s2+=L[i]
        else:
            s1+=L[i]
    print(s1*s2)