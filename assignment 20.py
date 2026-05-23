from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

documents = [
    "Artificial Intelligence is transforming modern technology and industries",
    "Machine learning and deep learning are important parts of Artificial Intelligence",
    "Natural language processing helps computers understand human language",
    "AI applications are used in healthcare education and banking",
    "Data science combines statistics programming and machine learning"
]

vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(documents)

feature_names = vectorizer.get_feature_names_out()

df = pd.DataFrame(tfidf_matrix.toarray(), columns=feature_names)

print("TF-IDF Matrix:\n")
print(df)

for i in range(len(documents)):
    print(f"\nTop keywords in Document {i+1}:")
    
    row = df.iloc[i]
    top_words = row.sort_values(ascending=False).head(5)
    
    print(top_words)