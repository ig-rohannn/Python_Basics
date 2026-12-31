a = int(input('num of hello you want'))
for i in range(a):
    print("rohan")



n = int(input("enter ur num"))
for i in range(n,0,-1):
    print(i)


t = int(input(" enter your num for table"))
for i in range (n,n*10+1,n):
    print(i)

#one for methode for  table 

m = int ( input('enter your num ')) 
for i in range(1,11):
    print (f"{m}*{i}= {m*i}")  


s = int(input('enter the num for sum'))
fact = 1
for i in range(1,s+1):
    fact = fact * i 
    print(f"your sum is {fact }")

a = "8883hbguff87b$&((^$#^*&))"

char = 0
dig = 0
spchr = 0

for i in a:
    if i.isdigit():
        dig +=1
    elif i.isalpha():
        char +=1
    else:
        spchr += 1

print(f"your digits are {dig}\nyour alphabets are {char}\nyour special characters are {spchr}")            




    
      