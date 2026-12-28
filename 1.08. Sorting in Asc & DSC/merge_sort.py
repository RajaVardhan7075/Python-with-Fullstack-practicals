def merge(lst, low, mid, high, order):
    temp = []
    left = low
    right = mid + 1

    while left <= mid and right <= high:
        if order == "asc":
            condition = lst[left] <= lst[right]
        else:
            condition = lst[left] >= lst[right]

        if condition:
            temp.append(lst[left])
            left += 1
        else:
            temp.append(lst[right])
            right += 1

    while left <= mid:
        temp.append(lst[left])
        left += 1

    while right <= high:
        temp.append(lst[right])
        right += 1

    for i in range(low, high + 1):
        lst[i] = temp[i - low]


def ms(lst, low, high, order):
    if low >= high:
        return

    mid = (low + high) // 2

    ms(lst, low, mid, order)
    ms(lst, mid + 1, high, order)

    merge(lst, low, mid, high, order)


def merge_sort(lst, order):
    ms(lst, 0, len(lst) - 1, order)


lst = list(map(int, input("Enter list elements: ").split()))

print("Original List:", lst)

asc = lst.copy()
merge_sort(asc, "asc")
print("Ascending Order:", asc)

dsc = lst.copy()
merge_sort(dsc, "dsc")
print("Descending Order:", dsc)
