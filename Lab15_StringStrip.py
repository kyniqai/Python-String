# Title: Lab15_StringStrip
# Purpose: Demonstrate removal of whitespace using strip(), lstrip(), and rstrip().
# Define a string with extra whitespace.
text = "   Extra whitespace to remove   "  # String with leading/trailing spaces.
# Remove whitespace from both ends.
stripped = text.strip()  # strip() removes both leading and trailing whitespace.
# Remove only leading whitespace.
lstripped = text.lstrip()  # lstrip() removes left-side whitespace.
# Remove only trailing whitespace.
rstripped = text.rstrip()  # rstrip() removes right-side whitespace.
# Print all results with quotes showing boundaries.
print("Stripped:", f"'{stripped}'")  # Shows full result.
print("Lstripped:", f"'{lstripped}'")  # Shows left-stripped.
print("Rstripped:", f"'{rstripped}'")  # Shows right-stripped.