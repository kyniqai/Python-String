# Title: Lab29_StringTranslate
# Purpose: Demonstrate using translate() with a translation table to modify characters.
# Define a sample string.
text = "hello world"  # Lowercase sample.
# Create a translation table mapping 'h'->'H' and 'w'->'W'.
translation_table = str.maketrans({'h': 'H', 'w': 'W'})  # maketrans() creates mapping.
# Translate the string.
translated = text.translate(translation_table)  # translate() applies the mapping.
# Print the translated string.
print("Translated Text:", translated)  # Expected: Hello World.