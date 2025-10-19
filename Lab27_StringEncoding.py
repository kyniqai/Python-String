# Title: Lab27_StringEncoding
# Purpose: Demonstrate encoding a string into bytes using a specified encoding.
# Define a sample string.
text = "Encode this text"  # Sample text.
# Encode the string into UTF-8 bytes.
encoded = text.encode('utf-8')  # encode() returns bytes.
# Print the encoded byte string.
print("Encoded Bytes:", encoded)  # Output: bytes representation.