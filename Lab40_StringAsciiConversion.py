# Title: Lab40_StringAsciiConversion
# Purpose: Demonstrate converting characters to ASCII values and back.
# Define a sample character.
char = "A"  # Example character.
# Get the ASCII value using ord().
ascii_value = ord(char)  # ord() returns ASCII integer.
# Convert the ASCII value back to a character using chr().
converted_back = chr(ascii_value)  # chr() converts integer to character.
# Print ASCII value and converted character.
print(f"ASCII value of '{char}' is {ascii_value}.")  # Display ASCII.
print(f"Character represented by {ascii_value} is '{converted_back}'.")  # Convert back.