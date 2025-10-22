n = int(input("enter the number here: "))
sum = 0
while n>0:
    a = n%10
    sum += a
    n //= 10
print(sum)