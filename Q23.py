original_tuple = (1, 2, 3)

# Step 1: Convert tuple to list
temp_list = list(original_tuple)

# Step 2: Add new element to list
temp_list.append(4)

# Step 3: Convert list back to tuple
updated_tuple = tuple(temp_list)

print("Original tuple:", original_tuple)
print("Updated tuple:", updated_tuple)
