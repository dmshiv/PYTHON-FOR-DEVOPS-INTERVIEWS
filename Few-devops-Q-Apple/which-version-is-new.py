v1 = "1.9.4"
v2 = "1.10.1"

# Convert "1.9.4" -> [1, 9, 4] so Python compares numbers, not text
tup1 = [int(x) for x in v1.split(".")]
tup2 = [int(x) for x in v2.split(".")]

print("v2 is newer" if tup2 > tup1 else "v1 is newer")
# Output: v2 is newer