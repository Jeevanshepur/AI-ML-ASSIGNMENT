reviews = [
    "The movie was fantastic and amazing",
    "I loved the acting and storyline",
    "The film was boring and too long",
    "Terrible screenplay and poor direction",
    "The movie was average but enjoyable"
]

positive_words = ["fantastic", "amazing", "loved", "enjoyable"]
negative_words = ["boring", "terrible", "poor"]

for review in reviews:
    
    positive_score = 0
    negative_score = 0

    words = review.lower().split()

    for word in words:
        if word in positive_words:
            positive_score += 1

        if word in negative_words:
            negative_score += 1

    if positive_score > negative_score:
        sentiment = "Positive"

    elif negative_score > positive_score:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    print("\nReview:", review)
    print("Sentiment:", sentiment)