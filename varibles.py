#variables define as storage in py. we can not use num in starting of varibles. 
# u jst have to use "=" to make varible. no space , no special char. .

ciggrate = "1 cigg. in day only"
RohanPrajapat =  "pune" #camel case
rohanPrajapat = "pune"  #pascal case
rohan_prajapat = "PUNE" #Snake case

#but what type of storage in used to store in varibles?
#we used to store data types in varibles. 

a = 12
print(type(a))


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