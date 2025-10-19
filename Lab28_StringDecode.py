# Title: Lab28_StringDecode
# Purpose: Demonstrate decoding a bytes object back to a string.
# Define a bytes object.
encoded = b"Decode this text"  # Bytes literal.
# Decode the bytes back to a UTF-8 string.
decoded = encoded.decode('utf-8')  # decode() converts bytes to string.
# Print the decoded string.
print("Decoded Text:", decoded)  # Expected output: Decode this text.