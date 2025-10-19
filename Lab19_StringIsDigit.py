# Title: Lab19_StringIsDigit
# Purpose: Demonstrate checking if a string is composed only of digits using isdigit().
# Define sample strings.
numeric_str = "12345"  # String containing digits.
non_numeric_str = "123abc"  # String with non-digit characters.
# Check if the string is numeric.
print("Is '12345' all digits?", numeric_str.isdigit())  # Returns True.
print("Is '123abc' all digits?", non_numeric_str.isdigit())  # Returns False.