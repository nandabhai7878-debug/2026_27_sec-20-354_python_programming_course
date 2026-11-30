# Get a sentence from the user
sentence = input("Enter a sentence: ")

# Split sentence into words
words = sentence.split()

# Create an empty dictionary
word_count = {}

# Count word occurrences
for word in words:
    word_count[word] = word_count.get(word, 0) + 1

# Display word frequencies
print("Word Frequencies:")
for word, count in word_count.items():
    print(word, ":", count)