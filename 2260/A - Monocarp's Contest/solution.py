t=int(input())
for i in range(t):
    n=int(input())
    L=input().split()
    if n==1:
        if "0" in L:
            print(0)
        else:
            print(-1)
    else:
        if L.count("0")<2:
            print(-1)
        else:
            count=0
            if L[0]!="0":
                count+=1
            if L[-1]!="0":
                count+=1
            print(count)
 