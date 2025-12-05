from collections import Counter
import string

# Step 1: Read text from file
with open("sample_text.txt", "r", encoding="utf-8") as file:
	text = file.read()

# Step 2: Convert text to lowercase
text = text.lower()

# Step 3: Remove punctuation
text = text.translate(str.maketrans("", "", string.punctuation))

# Step 4: Split text into words
words = text.split()

# Step 5: Calculate word frequency using Counter
word_freq = Counter(words)

# Step 6: Display the frequency distribution
print("Word Frequency Distribution:")
for word, freq in word_freq.items():
	print(f"{word}: {freq}")

