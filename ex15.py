import pandas as pd

# -----------------------------------
# Sample dataset of posts and likes
# -----------------------------------
posts_data = pd.DataFrame({
    "post_id": [1, 2, 3, 4, 5, 6, 7],
    "likes": [10, 25, 10, 40, 25, 10, 5]
})

# -----------------------------------
# Frequency distribution of likes
# -----------------------------------
likes_frequency = posts_data["likes"].value_counts()

print("Frequency Distribution of Likes:")
print(likes_frequency)
