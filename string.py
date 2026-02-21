# Congratulations Message using 3 Types of Strings with Indexing, Slicing, and Concatenation

# Type 1: Single-quoted string
message1 = 'Congratulations on your success!'
# Indexing: Get first character
first_char = message1[0]
# Slicing: Get first 15 characters
first_part = message1[:15]
# Concatenation: Combine with other strings
message1_enhanced = first_part + " - " + "You are amazing!"
print("Type 1 (Single-quoted):")
print(f"  Original: {message1}")
print(f"  First character (index 0): {first_char}")
print(f"  Sliced (first 15 chars): {first_part}")
print(f"  Concatenated: {message1_enhanced}\n")

# Type 2: Double-quoted string
message2 = "You have achieved something amazing!"
# Indexing: Get character at index 5
char_at_5 = message2[5]
# Slicing: Get characters from index 13 to 23
sliced_part = message2[13:23]
# Concatenation: Combine multiple strings
message2_enhanced = "🌟 " + message2 + " 🌟"
print("Type 2 (Double-quoted):")
print(f"  Original: {message2}")
print(f"  Character at index 5: {char_at_5}")
print(f"  Sliced (index 13 to 23): {sliced_part}")
print(f"  Concatenated: {message2_enhanced}\n")

# Type 3: Triple-quoted string (multiline)
message3_line1 = "🎉 Congratulations!"
message3_line2 = "You did it! This is a wonderful achievement."
message3_line3 = "Keep up the amazing work!"
# Indexing: Get first character of line 1
first_emoji = message3_line1[0]
# Slicing: Get part of line 2
sliced_line2 = message3_line2[0:9]
# Concatenation: Build complete message with newlines
message3_enhanced = message3_line1 + "\n" + message3_line2 + "\n" + message3_line3
print("Type 3 (Triple-quoted/Multiline):")
print(f"  First emoji (index 0): {first_emoji}")
print(f"  Sliced line 2 (first 9 chars): {sliced_line2}")
print(f"  Concatenated full message:")
print(message3_enhanced)
