# Title: Lab17_StringRPartition
# Purpose: Demonstrate splitting a string from the right using rpartition().
# Define a sample string with multiple separators.
text = "one:two:three"  # String containing two ':'.
# Partition from the right at the last occurrence.
before, sep, after = text.rpartition(":")  # rpartition() splits at the last occurrence.
# Print each part.
print("Before last separator:", before)  # Part before the last ':'.
print("Separator:", sep)  # The ':' separator.
print("After separator:", after)  # Part after the last ':'.