numbers = [10, -5, 20, -15, -30, 40]
pos_count = 0
neg_count = 0

for num in numbers:
    if num > 0:
       pos_count += 1
    elif num < 0:  
       neg_count += 1

print("positive numbers count:", pos_count)
print("negative numbers count:", neg_count)
