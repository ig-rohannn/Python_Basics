a = int(input("tell your num"))

while a > 0:
    print (a % 10)
    a = a // 10

a = int(input("tell ur num"))
rev = 0


while a > 0:
    rev = rev *10 + a % 10
    a = a // 10
    print(rev) 