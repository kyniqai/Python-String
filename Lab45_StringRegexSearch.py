# Title: Lab45_StringRegexSearch
# Purpose: Demonstrate using regular expressions (regex) to search within a string.
import re  # Import regex module.
# Define a sample string.
text = "The rain in Spain falls mainly in the plain."  # Sample text.
# Define a regex pattern to find words starting with 'S' or 's'.
pattern = r"\bs\w+"  # \b indicates word boundary.
# Use re.findall to extract matching words (case-insensitive search).
matches = re.findall(pattern, text, re.IGNORECASE)  # Find all words starting with 's'.
# Print the list of matched words.
print("Words starting with 's':", matches)  # Expected matches list.