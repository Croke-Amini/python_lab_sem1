n = int(input("enter the number here: "))
c = 1
for i in range (2,n):
    if n%i == 0:
        c = 1
        break
    else:
        c = 0
if c == 0:
    print("given number is prime")
elif c == 1:
    print("given number is not prime")