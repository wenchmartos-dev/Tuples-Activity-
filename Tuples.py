print("=== TUPLE ACTIVITIES ===\n")

# ===================== ACTIVITY 1: Access Elements =====================
print("Activity 1: Access Elements")

# Your colors: purple, orange, black
colors = ("purple", "orange", "black")

# Print the first and last item
print("First item:", colors[0])
print("Last item:", colors[-1])     # -1 means the last item
print("-" * 40)

# ===================== ACTIVITY 2: Slicing =====================
print("Activity 2: Slicing")

numbers = (10, 20, 30, 40, 50)

# Print (20, 30, 40) using slicing
print("Sliced tuple (20, 30, 40):", numbers[1:4])
print("-" * 40)

# ===================== ACTIVITY 3: Tuple Methods =====================
print("Activity 3: Tuple Methods")

nums = (1, 2, 3, 2)

# Count how many times 2 appears
print("Count of 2:", nums.count(2))

# Find the index of 3
print("Index of 3:", nums.index(3))
print("-" * 40)

# ===================== ACTIVITY 4: Tuple Packing & Unpacking =====================
print("Activity 4: Tuple Packing & Unpacking")

# Packing
point = (5, 10)

# Unpacking
x, y = point
print("x =", x)
print("y =", y)
print("-" * 40)

# ===================== ACTIVITY 5 (Challenge): Combine Tuples =====================
print("Activity 5: Combine Tuples (Challenge)")

# Your favorite numbers
t1 = (7, 14)
t2 = (3, 4)

# Combine the two tuples
combined = t1 + t2

# Repeat the combined tuple twice
result = combined * 2

print("t1 =", t1)
print("t2 =", t2)
print("Combined tuple:", combined)
print("Combined and repeated twice:", result)
