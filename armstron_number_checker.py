n = int(input("input your number: "))
original = n
result = 0
while n > 0:
    a = n%10
    result = result + a**len(str(original))
    n = n//10
print(result)
if result == original:
    print("n is an armstrong number")
else:
    print("n is not an armstrong number")
