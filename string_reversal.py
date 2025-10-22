#Create a program to accept a string and display it in reverse order.
string = input()
for i in range(1 ,len(string)+1):
    print(string[-i])