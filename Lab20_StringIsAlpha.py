# Title: Lab20_StringIsAlpha
# Purpose: Demonstrate checking if a string contains only alphabetic characters using isalpha().
# Define sample strings.
alpha_str = "Python"  # String with only letters.
non_alpha_str = "Python3"  # String with a digit.
# Check for purely alphabetic content.
print("Is 'Python' alphabetic?", alpha_str.isalpha())  # Expected True.
print("Is 'Python3' alphabetic?", non_alpha_str.isalpha())  # Expected False.