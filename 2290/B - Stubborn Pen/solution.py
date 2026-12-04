for _ in range(int(input())):
    n=int(input())
    s=input()
    c=0
    f="R"
    for i in s:
        if i!=f:
            c+=1
        if i=="R":
            f="B"
        else:
            f="R"
    print(c)
            