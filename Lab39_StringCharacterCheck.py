# Title: Lab39_StringCharacterCheck
# Purpose: Demonstrate checking each character in a string for a condition (vowel check).
# Define a sample string.
text = "Check"  # Example string.
# Define vowels for check.
vowels = "aeiouAEIOU"  # String of vowels.
# Iterate to check each character if it is a vowel.
for char in text:  # Loop through each character.
    if char in vowels:  # Check if character is a vowel.
        print(f"{char} is a vowel.")  # Print confirmation.
    else:
        print(f"{char} is not a vowel.")  # Print alternative.