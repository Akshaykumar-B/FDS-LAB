# full_script_no_nltk.py
# Requirements: pandas, matplotlib
# Install if needed:
# pip install pandas matplotlib

import pandas as pd
import string
import matplotlib.pyplot as plt

# -------------------------
# Configuration / Samples
# -------------------------
CSV_PATH = "data.csv"   # file with a column named "feedback"
# If you want a quick test without creating data.csv, uncomment the sample creation below:
# sample = [
#     "I love this product, it works really well!",
#     "The delivery was slow but the product quality is good.",
#     "Absolutely amazing experience, I will buy again.",
#     "Not satisfied with the packaging, but the product is fine.",
#     "Great value for money. Highly recommended!"
# ]
# pd.DataFrame({"feedback": sample}).to_csv(CSV_PATH, index=False)

# -------------------------
# Manual stop-words list
# -------------------------
# (You can extend this list as needed)
STOP_WORDS = {
    "a","an","the","and","or","is","are","was","were","in","on","at","to","for","of",
    "it","this","that","they","them","he","she","i","you","we","us","but","with",
    "be","by","from","as","not","have","has","had","will","would","should","can",
    "could","do","does","did","so","if","then","there","their","my","your","our",
    "its","been","which","what","when","where","how","about","very"
}

# -------------------------
# Preprocessing function
# -------------------------
def preprocess_text(text, stop_words=STOP_WORDS):
    """
    - lowercase
    - remove punctuation
    - split into tokens
    - remove stopwords using membership operator (word not in stop_words)
    """
    if not isinstance(text, str):
        return []
    text = text.lower()
    # remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = text.split()
    # filter with membership operator
    filtered = [w for w in words if w and (w not in stop_words)]
    return filtered

# -------------------------
# Load CSV and preprocess
# -------------------------
try:
    df = pd.read_csv(CSV_PATH)
except FileNotFoundError:
    raise SystemExit(f"CSV file not found: {CSV_PATH}  — create/save sample data at this path first.")

if "feedback" not in df.columns:
    raise SystemExit("CSV must contain a column named 'feedback'.")

# Apply preprocessing and flatten into list of words
df["processed"] = df["feedback"].apply(preprocess_text)
all_words = []
for lst in df["processed"].tolist():
    all_words.extend(lst)

# -------------------------
# Frequency calculation (manual dict, no Counter)
# -------------------------
freq = {}
for w in all_words:
    freq[w] = freq.get(w, 0) + 1

if not freq:
    print("No words found after preprocessing. Check CSV contents and stopwords.")
    raise SystemExit()

# -------------------------
# Get top-N from user (safe default)
# -------------------------
try:
    N_input = input("Enter number of top frequent words to display (default 10): ").strip()
    N = int(N_input) if N_input else 10
    if N <= 0:
        N = 10
except Exception:
    N = 10

# sort by frequency descending
sorted_items = sorted(freq.items(), key=lambda x: x[1], reverse=True)
top_n = sorted_items[:N]

# -------------------------
# Display results
# -------------------------
print(f"\nTop {len(top_n)} words (word: frequency):\n")
for word, count in top_n:
    print(f"{word}: {count}")

# -------------------------
# Plot bar chart
# -------------------------
words = [w for w, c in top_n]
counts = [c for w, c in top_n]

plt.figure(figsize=(10, 5))
plt.bar(words, counts,color='red')
plt.title(f"Top {len(top_n)} Most Frequent Words")
plt.xlabel("Words")
plt.ylabel("Frequency")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# -------------------------
# Optionally save top-n to CSV
# -------------------------
save_csv = input("Save top results to 'top_words.csv'? (y/N): ").strip().lower()
if save_csv == "y":
    out_df = pd.DataFrame(top_n, columns=["word", "frequency"])
    out_df.to_csv("top_words.csv", index=False)
    print("Saved top_words.csv")
