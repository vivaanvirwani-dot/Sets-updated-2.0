# Converting a list to a set

sample_list = [1,1,2,2,3,3]

sample_set = set(sample_list)

print(sample_set)

# Show that sets are not indexable
print(sample_set[2])

# Check if an element still exeists in the set
if 4 in sample_set:
    print("Yes")
else:
    print("No")

# Adding element to this set
myset