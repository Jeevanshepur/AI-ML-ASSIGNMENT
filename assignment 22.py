from nltk.corpus import wordnet as wn
import nltk

# Download WordNet
nltk.download('wordnet')

# Word pairs
word_pairs = [
    ("car", "automobile"),
    ("teacher", "educator"),
    ("happy", "joyful"),
    ("big", "large"),
    ("computer", "laptop")
]

# Find semantic similarity
for word1, word2 in word_pairs:

    syn1 = wn.synsets(word1)
    syn2 = wn.synsets(word2)

    if syn1 and syn2:
        similarity = syn1[0].wup_similarity(syn2[0])

        print(f"\nWords: {word1} - {word2}")
        print("Semantic Similarity:", similarity)

    else:
        print("No similarity found")