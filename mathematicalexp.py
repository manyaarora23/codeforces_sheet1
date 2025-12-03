a,s,b,q,c = input().split()
a = int(a)
s = str(s)
b = int(b)
q = str(q)
c = int(c)
if s == '+':
    if a + b == c :
        print("Yes")
    elif a + b != c:
        print(a+b)
elif s == '-':
    if a - b == c :
        print("Yes")
    elif a - b != c:
        print(a-b)
elif s == '*':
    if a * b == c :
        print("Yes")
    elif a * b != c:
        print(a*b)