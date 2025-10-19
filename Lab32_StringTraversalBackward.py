# Title: Lab32_StringTraversalBackward
# Purpose: Demonstrate traversing a string in reverse order.
# Define a sample string.
text = "Backward"  # Example word.
# Traverse the string backwards.
for char in text[::-1]:  # Slicing with a negative step reverses the string.
    print(char, end=" ")  # Print each reversed character.
print()  # New line at end.