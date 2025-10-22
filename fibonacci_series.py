n = int(input("Enter the number of terms you want to generate: "))
a = 0
b = 1
print (a)
for i in range (0,n-1):
    c = a + b
    print(c)
    a = b
    b = c