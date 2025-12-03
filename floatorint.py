n=float(input())
if n%1==0:
    print("int" , int(n))
else:
    integer_part = int(n)
    decimal_part = round(n - integer_part ,3)
    print("float", integer_part, decimal_part)