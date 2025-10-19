# Title: Lab08_StringSplit
# Purpose: Demonstrate splitting a string into a list of substrings.

# Define a sentence to split.
sentence = "split,this,string,by,commas"  # String with commas as separators.
# Split the string into a list wherever there is a comma.
parts = sentence.split(",")  # The split() method divides the string.
# Print the list of parts.
print(parts)  # Output: ['split', 'this', 'string', 'by', 'commas']