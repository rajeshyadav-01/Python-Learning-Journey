
age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible")
else:
    print("Not eligible")


# If-Elif-Else

marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")


# Logical Operators

username = "Rajesh"
password = "1234"

if username == "Rajesh" and password == "1234":
    print("Login successful")
else:
    print("Invalid login")
