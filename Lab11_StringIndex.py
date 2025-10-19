# Title: Lab11_StringIndex
# Purpose: Demonstrate using index() to locate a substring, raising error if not found.
# Define a sample string.
text = "Use index to locate a substring."  # Example sentence.
# Get the index of the substring "index".
position = text.index("index")  # index() returns the index or raises ValueError.
# Print the result.
print("Index of 'index':", position)  # Expected output: location of "index".