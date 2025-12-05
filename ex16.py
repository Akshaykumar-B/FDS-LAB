import pandas as pd
from collections import Counter
import string

# ---------------------------------------
# Sample Customer Reviews Dataset
# ---------------------------------------
reviews_data = pd.DataFrame({
    "review_id": [1, 2, 3],
    "review_text": [
        "This product is amazing! I really love the quality.",
        "Good product, but the delivery was slow.",
        "Amazing quality and great value for the price."
    ]
})

# ---------------------------------------
# Combine all reviews into one text
# ---------------------------------------
all_reviews = " ".join(reviews_data["review_text"])

# Step 1: Convert to lowercase
all_reviews = all_reviews.lower()

# Step 2: Remove punctuation
all_reviews = all_reviews.translate(str.maketrans("", "", string.punctuation))

# Step 3: Split into words
words = all_reviews.split()

# Step 4: Count word frequency
word_frequency = Counter(words)

# Step 5: Display results
print("Word Frequency Distribution:\n")
for word, freq in word_frequency.items():
    print(f"{word}: {freq}")
