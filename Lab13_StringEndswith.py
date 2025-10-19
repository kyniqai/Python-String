# Title: Lab13_StringEndswith
# Purpose: Demonstrate checking if a string ends with a given suffix.
# Define a sample string.
text = "This is a sample string."  # Example sentence.
# Check if the string ends with "string.".
if text.endswith("string."):  # endswith() returns True/False.
    print("The string ends with 'string.'")  # Positive confirmation.
else:
    print("The string does not end with 'string.'")  # Negative confirmation.