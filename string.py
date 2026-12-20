# in string every charactor have there unicode. to find there unicode
a = 'A' 
print(ord(a))

# unicode to char
A = 65
print(chr(A))


# Indexing 
a = 'ROHAN'   # indexing num in from 0 1 2 3 4 .. and there is minus indexing also 
print(a[2])   

print(a[-1])   # in minus start from -1 -2 -3

b = 'PRAJAPAT' 
print(b[4])

print(b[3],a[2])

#strings slicing 

c = 'sher coder'
print(c[0:4:1]) 
print(c[5:10:1])  
print(a[::])
print(c[::])
print(c[0::])