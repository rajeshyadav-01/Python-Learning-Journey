
# Python Program 04 - Loops
# Learning For Loop, While Loop, Break and Continue

# 1. For Loop
print("FOR LOOP")

for i in range(1, 6):
    print(i)


# 2. While Loop
print("\nWHILE LOOP")

i = 1

while i <= 5:
    print(i)
    i += 1


# 3. Break Statement
print("\nBREAK STATEMENT")

for i in range(1, 10):
    if i == 5:
        break
    print(i)


# 4. Continue Statement
print("\nCONTINUE STATEMENT")

for i in range(1, 6):
    if i == 3:
        continue
    print(i)


# 5. Multiplication Table
print("\nMULTIPLICATION TABLE")

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)
