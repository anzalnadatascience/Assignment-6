nested_list = [1, 2, [3, 4]]
sub_list = [5, 6]

# Extend the sub-list inside the nested list
nested_list[2].extend(sub_list)
print("Extended nested list:", nested_list)
