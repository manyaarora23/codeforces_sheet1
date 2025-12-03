num=int(input())
year = num//365
remainder = num%365
month = remainder//30
remainder2 = remainder%30
day = remainder2
print(year , "years")
print(month , "months")
print(day , "days")