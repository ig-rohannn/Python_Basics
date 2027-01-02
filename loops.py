#for loop .... range function

a = range(1,21,1)

for i in a:
    print(i)

for i in range(15,1,-1):
    print(i)

#lets print a table of 7
for i in range (7,71,7):
    print(i)

# now you  can print any table from this

n = int(input( "which table you want"))
for i in range ( n,n*10+1,n):
    print(i)


a = 'range function'  