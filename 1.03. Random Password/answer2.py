import random

length = int(input("Enter the length of password: "))

password = ""

for i in range(length):
    num = random.randint(33, 126)
    password += chr(num)

print("Password:", password)
