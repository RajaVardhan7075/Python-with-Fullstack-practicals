number = int(input("Enter the length of password: "))
num = int(input("Enter a value: "))

password = ""

for i in range(number):
    num = (num * 7) % 26
    password += chr(65 + num)

print("Password:", password)
