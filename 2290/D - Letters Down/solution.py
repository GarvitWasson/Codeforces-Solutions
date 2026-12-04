for _ in range(int(input())):
    n=int(input())
    s=[ord(i)-97 for i in input()]
    p=set()
    for i in range(n//2):
        if s[i]>s[-1-i]:
            for q in range(s[i] - s[-1-i]):
                p.add(s[i] - q)
        if s[i]<s[-1-i]:
            for q in range(s[-1-i] - s[i]):
                p.add(s[-1-i] - q)
    print(len(p))