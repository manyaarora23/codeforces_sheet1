a,b,c=input().split()
a=int(a)
b=int(b)
c=int(c)
maxi = ('-inf')
mini = ('inf')
if a>=b and a>=c:
    maxi =a
    if b>=c:
        mini = c
    else:
        mini = b
elif b>=a and b>=c:
    maxi = b
    if a>=c:
        mini = c
    else:
        mini = a
else:
    maxi = c
    if a>=b:
        mini = b
    else:
        mini = a
if a!=maxi and a!=mini:
    mid = a
elif a==b or b==c:
    mid = b
elif b!=maxi and b!=mini:
    mid = b
else:
    mid = c
print(mini)
print(mid)
print(maxi)
print()
print(a)
print(b)
print(c)