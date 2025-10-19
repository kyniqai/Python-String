# Title: Lab25_StringZfill
# Purpose: Demonstrate left-padding a numeric string with zeros using zfill().
# Define a numeric string.
number_str = "42"  # Short numeric string.
# Pad string to 5 characters with zeros on the left.
padded = number_str.zfill(5)  # zfill() pads with zeros.
# Print the padded result.
print("Padded Number:", padded)  # Expected output: 00042.