#Write a program to store marks of 5 students in a list and calculate average.
l1 = [6, 7, 6, 7 ,6 ,7]
sum = 0
for i in l1:
    sum = sum + i
average = sum/len(l1)
print(average)