
prompt_examples = [
    {
        "task": "Resume",
        "weak": "Create a resume",
        "strong": "Create a professional resume for a BCA student skilled in Java, SQL, and Python with project experience."
    },

    {
        "task": "Business Idea",
        "weak": "Give me a business idea",
        "strong": "Suggest a low-investment technology business idea for college students."
    },

    {
        "task": "Study Plan",
        "weak": "Make a study plan",
        "strong": "Create a 30-day Core Java study plan with 2 hours daily practice for beginners."
    }
]

def generate_ai_output(prompt):

    if len(prompt) < 30:
        return "Output is vague because the prompt lacks details."

    else:
        return "Output is accurate and detailed because the prompt gives clear instructions."

for item in prompt_examples:

    print("\n==========================")
    print("Task:", item["task"])

    print("\nWeak Prompt:")
    print(item["weak"])

    print("AI Output:")
    print(generate_ai_output(item["weak"]))

    print("\nStrong Prompt:")
    print(item["strong"])

    print("AI Output:")
    print(generate_ai_output(item["strong"]))