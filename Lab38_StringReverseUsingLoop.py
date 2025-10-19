# Title: Lab38_StringReverseUsingLoop
# Purpose: Demonstrate reversing a string using a loop.
# Define a sample string.
text = "LoopReverse"  # Example string.
# Initialize an empty string to store reversed result.
reversed_text = ""  # Start with an empty string.
# Loop over the original string to build reversed string.
for char in text:  # Iterate over each character.
    reversed_text = char + reversed_text  # Prepend current character.
# Print the reversed string.
print("Reversed using loop:", reversed_text)  # Output the reversed string.