import math
a , b , c , d = input().split()
a=int(a)
b=int(b)
c=int(c)
d=int(d)
if b * math.log(a) > d * math.log(c):
    print("YES")
else:
    print("NO")