l1, r1, l2, r2 = input().split()
l1 = int(l1)
r1 = int(r1)
l2 = int(l2)
r2 = int(r2)

if r1 < l2 or r2 < l1:
    print(-1)
else:                    
    print(max(l1, l2), min(r1, r2))