for i in range(int(input())):
    n=int(input())
    s=input()
    q=[]
    w=[]
    e=[]
    r=[]
    for i in range(n):
        rem = i%4
        if rem==1:
            q.append(1)
            w.append(1)
            e.append(0)
            r.append(0)
        elif rem==2:
            q.append(1)
            w.append(0)
            e.append(0)
            r.append(1)
        elif rem==3:
            q.append(0)
            w.append(0)
            e.append(1)
            r.append(1)
        else:
            q.append(0)
            w.append(1)
            e.append(1)
            r.append(0)
    i=0
    count = [True for p in range(4)]
    ansl=[True for i in range(4)]
    while i < n and count.count(True) >0:
        if s[i]!="?":
            if int(s[i])!=q[i]:
                count[0] = False
            if int(s[i])!=w[i]:
                count[1] = False
            if int(s[i])!=e[i]:
                count[2] = False
            if int(s[i])!=r[i]:
                count[3]= False
        i+=1
    print(count.count(True))