n = int(input("Enter the number of values want to add in a list : "))
numbers = []
for i in range(n):
  num = int(input(f"Enter the value of {i+1} : "))
  numbers.append(num)
Avg = sum(numbers) / n
print(f"Average value of the list is : {Avg} ")
