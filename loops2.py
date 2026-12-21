#loops for strings
a = " ROHAN IS GOD OF ALL TIME"
print(len(a))

for i in range(len(a)):
    print(a[i])      
#break continue else
 
for i in range(1,21):
    if i == 15:
        continue
    print(i)



#else statement 
for i in range(1,21):
    if i == 55:
        print("break statment is excuted")
        break
else:
    print("break statement is not executed")    
 