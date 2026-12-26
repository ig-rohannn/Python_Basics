a = 'rohannn'
print(a)

n = int(input("sum of even num"))
even = 0
odd = 0 
for i in range(1,n+1):
    if i%2 == 0:
        even = even + i
    else:
        odd = odd + i    

print(f"your even and odd num sum are {even}, {odd}")

n = int(input('sum of factors'))
for i in range(1,n+1):
     if n%i == 0:
          print(i) 


n = int(input('ente your num perfect or not '))
sum = 0
for i in range(1,n):
    if n%i == 0:
        sum = sum+ i
if sum == n: 
    print("ypur num is perfect")
else:
    print(' your num is not perfect')

#num prime or not

n = int(input('num to cheak prime - '))
count = 0
for i in range(1,n+1):
    if  n%i ==0:
        count = count + 1
 
if count == 2:
 
    print("your num is not prime")



a = "ROHAN"
B = ""
for i in range(len(a)-1,-1,-1):
     
     b= b + a[i]
if b == a:
    print("your string is pallindrome")

else:
    print("your string ]is not pallindrome")