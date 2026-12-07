print("1.Fahrenheit : ")
print("2.Celsius : ")
a=int(input("Select your choice 1 or 2 : "))
if a==1:
  Fahrenhiet = float(input("Enter your Fahrenheit value : "))
  Celsius = (Fahrenhiet - 32) * 5 / 9
  print(f"Your Celsius value is : {Celsius:.2f} C")
elif a==2:
  Celsius = float(input("Enter your Celsius value : "))
  Fahrenhiet = (Celsius * 9 / 5) + 32
  print(f"Your Fahrenhiet value is : {Fahrenhiet:.2f} F")
else:
  print("Enter the valid choice")
