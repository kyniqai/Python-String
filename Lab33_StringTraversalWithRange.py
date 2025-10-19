# Title: Lab33_StringTraversalWithRange
# Purpose: Demonstrate traversing a string using the range() function.
# Define a sample string.
text = "Range"  # Example string.
# Traverse the string by index using range().
for i in range(len(text)):  # range() iterates over index values.
    print(f"Index {i}: {text[i]}")  # Print index and corresponding character.