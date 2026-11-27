# Homework: Student Names List & Set Operations

# Create a list of 10 student names (including some repeats)
names = [
    "Kalkiraj", "Sangeetha", "Kalkiraj", "Sangeetha", "Luxmytharan",
    "Thasvanthy", "Jeyabirunthan", "Krishnasamy", "Kirisambal", "Krishnasamy"
]

# Print all names in sorted order
print("Sorted names (with duplicates):")
print(sorted(names))

# Remove duplicates using a set and print the unique names sorted
unique = set(names)
print("\nUnique sorted names:")
print(sorted(unique))

# Print the number of duplicate entries removed
print("\nNumber of duplicates removed:")
print(len(names) - len(unique))
