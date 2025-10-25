paragraph = input("Enter a paragraph: ")

words = paragraph.lower().split()
unique_words = set(words)

common_words = frozenset({"is", "a", "the", "and", "to", "of", "in"})

filtered_words = unique_words.difference(common_words)

print("\n Total Unique Words (excluding common words):", len(filtered_words))
print(" Unique Words:")
for word in filtered_words:
    print("-", word)
