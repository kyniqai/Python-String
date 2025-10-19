# Title: Lab16_StringPartition
# Purpose: Demonstrate splitting a string into three parts using partition().
# Define a sample string.
text = "username:password"  # String with a separator.
# Partition string around the colon.
before, sep, after = text.partition(":")  # Returns a tuple (before, separator, after).
# Print the partitioned results.
print("Before separator:", before)  # Text before ':'.
print("Separator:", sep)  # The ':' character.
print("After separator:", after)  # Text after ':'.