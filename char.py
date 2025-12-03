ch = input()

if 'a' <= ch <= 'z':
    ch = chr(ord(ch) - 32)
elif 'A' <= ch <= 'Z':
    ch = chr(ord(ch) + 32)

print(ch)
