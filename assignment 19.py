
import string

stopwords = ["is", "a", "the", "and", "to", "in", "of"]

sentences = [
    "Hello!!! How are you?",
    "This is a SIMPLE text cleaning program.",
    "Python, is easy and powerful."
]

def clean_text(text):

    text = text.lower()

    text = text.translate(str.maketrans('', '', string.punctuation))

    words = text.split()

    cleaned_words = []

    for word in words:
        if word not in stopwords:
            cleaned_words.append(word)

    cleaned_text = " ".join(cleaned_words)

    return cleaned_text


for sentence in sentences:
    print("\nOriginal Sentence:")
    print(sentence)

    print("Cleaned Sentence:")
    print(clean_text(sentence))