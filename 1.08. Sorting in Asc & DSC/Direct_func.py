lst = list(map(int, input("Enter list elements: ").split()))

print("Original List:", lst)

# Ascending Order
asc = lst.copy()
asc.sort()
print("Ascending Order:", asc)

# Descending Order
dsc = lst.copy()
dsc.sort(reverse=True)
print("Descending Order:", dsc)
