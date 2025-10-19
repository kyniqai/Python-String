# Title: Lab30_StringSummary
# Purpose: Demonstrate a summary of multiple string operations.
# Define an original string with mixed cases and extra spaces.
original = " hello, PYTHON world! "  # Sample string.
# Remove leading/trailing whitespace.
trimmed = original.strip()  # strip() removes spaces.
# Convert to lowercase.
lowered = trimmed.lower()  # lower() converts to lowercase.
# Capitalize the first letter.
capitalized = lowered.capitalize()  # capitalize() alters first character.
# Replace word for proper case.
replaced = capitalized.replace("python", "Python")  # Replace with correct case.
# Create a final formatted message using an f-string.
final_message = f"Final message: {replaced}"  # f-string embeds the processed string.
# Print all stages of transformation.
print("Original:", original)  # Original text.
print("Trimmed:", trimmed)  # After stripping.
print("Lowered:", lowered)  # Lowercase version.
print("Capitalized:", capitalized)  # Capitalized version.
print("Replaced:", replaced)  # After replacement.
print(final_message)  # Final output.