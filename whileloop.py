a = 1
while a <= 30:
   a += 1
   print(a)

for i in range (1,31):
   print(i)

a = int(input("tell your number"))

rev = 0

while a > 0:  
   rev = rev *10 + a % 10

   a = a //10

print(rev)