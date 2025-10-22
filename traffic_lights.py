color = input("Enter the color of the light: ")
if color == "green":
    print("GO")
elif color == "orange":
    print("GET READY")
elif color == "red":
    print("STOP")
else:
   raise ValueError("The value entered is invalid. Please input red, orange or green.")