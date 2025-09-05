def quiz():
    questions = {
        "What is the capital of Saudi Arabia? ": "Riyadh",
        "What is 5 * 6? ": "30",
        "Who is the founder of Microsoft? ": "Bill Gates",
        "How many planets are in the Solar System? ": "8",
        "Which programming language are we using now? ": "Python"
    }

    score = 0
    for q, ans in questions.items():
        user_answer = input(q).strip()
        if user_answer.lower() == ans.lower():  # case-insensitive check
            score += 2

    print("\nYour final score:", score, "out of 10")

    # Classification
    if score >= 8:
        print("Rating: Excellent 🎉")
    elif score >= 4:
        print("Rating: Good 🙂")
    else:
        print("Rating: Weak ❌")

    # Retry if 2 or fewer correct answers (<= 4 points)
    if score <= 4:
        retry = input("\nYour score is low, do you want to try again? (yes/no): ").strip().lower()
        if retry == "yes":
            quiz()


# Run the program
quiz()
