numbers = [1, 2, 3, 2, 4, 2, 5]
item_to_remove = 2

while item_to_remove in numbers:
    numbers.remove(item_to_remove)

print("List after removing all occurrences:", numbers)
