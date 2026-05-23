
sentences = [
    "Hii broooo 😂",
    "Gud mrng frnd 😊",
    "Wat r u doing?",
    "OMG this movieee is awsm 😍",
    "I canttt stop laughing 😂😂",
    "Plzz send d notes",
    "Thx alottt!!!",
    "C u tomorrow",
    "Python izzz easyyy",
    "LOL that was funny 😂"
]


for sentence in sentences:

    print("\nSentence :", sentence)

    print("Identified Problems :")

    if "OMG" in sentence or "LOL" in sentence:
        print("- Slang Word Found")

    if "u" in sentence or "r" in sentence or "Thx" in sentence:
        print("- Abbreviation Found")

    emojis = ["😂", "😊", "😍", "❤️", "😎"]

    for emoji in emojis:
        if emoji in sentence:
            print("- Emoji Found")

    typo_words = [
        "Hii", "broooo", "Gud", "mrng", "frnd",
        "Wat", "movieee", "awsm", "canttt",
        "Plzz", "alottt", "izzz", "easyyy"
    ]

    for word in typo_words:
        if word in sentence:
            print("- Typo / Spelling Mistake Found")

    print("Preprocessing Needed :")
    print("- Lowercase conversion")
    print("- Emoji removal")
    print("- Spelling correction")
    print("- Slang expansion")
    print("- Punctuation removal")