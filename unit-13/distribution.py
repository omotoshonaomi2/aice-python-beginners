total_items = 25
number_of_groups = 4

shares = total_items // number_of_groups

leftovers = total_items % number_of_groups

is_even = total_items % 2 == 0


print("Total items:", total_items)
print("Number of groups:", number_of_groups)
print("Items per group:", shares)
print("Leftover items:", leftovers)
print("Is the total number even?", is_even)

if is_even:
    print("The total number is even.")
else:
    print("The total number is odd.")

