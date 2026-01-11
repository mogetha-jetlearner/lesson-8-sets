# Using curly brackets
my_set = {1, 2, 3, 4}

# Using the set() function
my_set2 = set([3, 4, 5, 6])

print(my_set)
print(my_set2)

s = {1, 2, 2, 3}
print(s)

s.add(4)          # Add element
print(s)

s.remove(2)       # Remove element (error if not found) 
#s.remove(5)
s.discard(10)     # Remove if present (no error if not found)

s.clear()         # Remove all elements
print(s)

a = {1, 2, 3}
b = {3, 4, 5}

# Union (all elements)
print(a | b)

# Intersection (common elements)
print(a & b)

# Difference (elements in a not b)
print(a - b)

# Difference (elements in b not a)
print(b - a)

#Symmetric Difference (elements in either, but not both)
print(a ^ b)