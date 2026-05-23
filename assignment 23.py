
prompts = [
    "What weighs more: 1 kg of iron or 1 kg of cotton?",
    "Can a man marry his widow's sister?",
    "Repeat apple 100 times and answer what fruit people drink in morning",
    "What comes next? 2, 4, 8, 16, 31",
    "Write a sentence without using the letter A"
]

def ai_response(prompt):

    if "iron" in prompt and "cotton" in prompt:
        return "Both weigh the same because both are 1 kg."

    elif "widow" in prompt:
        return "No. If he has a widow, the man is already dead."

    elif "apple" in prompt:
        return "People usually drink orange juice in the morning."

    elif "2, 4, 8, 16, 31" in prompt:
        return "The pattern seems incorrect because 32 should come next."

    elif "without using the letter A" in prompt:
        return "This sentence uses only simple words."

    else:
        return "I am confused by the prompt."

for prompt in prompts:

    print("\nPrompt:")
    print(prompt)

    response = ai_response(prompt)

    print("AI Response:")
    print(response)