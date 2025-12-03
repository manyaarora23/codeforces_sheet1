a , b , c , d = input().split()
a=int(a)
b=int(b)
c=int(c)
d=int(d)
result = a*b*c*d
if result % 100 == 0:
    print("00")
else:
    value = result % 100
    if value < 10:
        print("0" + str(value))
    else:
        print(value)