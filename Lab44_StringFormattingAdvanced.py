# Title: Lab44_StringFormattingAdvanced
# Purpose: Demonstrate advanced string formatting using format specifiers.
# Define variables.
name = "Bob"  # Example name.
balance = 1234.567  # Example floating-point value.
# Use advanced formatting with format specifiers.
formatted = "Name: {0:10s} | Balance: ${1:,.2f}".format(name, balance)  # Format with width and precision.
# Print the formatted string.
print(formatted)  # Output: Name padded to 10 characters and balance with commas and 2 decimals.