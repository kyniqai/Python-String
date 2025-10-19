# Title: Lab36_StringIterationWhileLoop
# Purpose: Demonstrate iterating over a string using a while-loop.
# Define a sample string.
text = "WhileLoop"  # Example text.
# Set initial index.
index = 0  # Starting index.
# Loop until the end of the string.
while index < len(text):  # Continue while index is less than string length.
    print(f"Character at {index}: {text[index]}")  # Print current character and index.
    index += 1  # Increment index.