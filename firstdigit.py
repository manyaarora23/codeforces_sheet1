x = int(input())
while(x>0):
    digit=x%10
    x = x//10
if(digit%2==0):
    print("EVEN")
else:
    print("ODD")