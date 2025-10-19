# Title: Lab26_StringFormatMap
# Purpose: Demonstrate formatting a string using a mapping with format_map().
# Create a dictionary for mapping.
data = {"item": "book", "price": 12.99}  # Dictionary with keys.
# Define a template string with named placeholders.
template = "The {item} costs ${price}."  # Template text.
# Replace placeholders using format_map().
formatted = template.format_map(data)  # format_map() uses dictionary for replacements.
# Print the formatted string.
print(formatted)  # Expected: The book costs $12.99.