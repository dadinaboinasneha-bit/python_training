
import json
import os

questions = [
    {
        "question": "1. Which keyword is used to define a function?",
        "options": ["A. function", "B. def", "C. fun", "D. define"],
        "answer": "B"
    },
    {
        "question": "2. What is the output of 10 // 3?",
        "options": ["A. 3.33", "B. 3", "C. 1", "D. 0"],
        "answer": "B"
    },
    {
        "question": "3. Which data type stores key-value pairs?",
        "options": ["A. List", "B. Tuple", "C. Dictionary", "D. Set"],
        "answer": "C"
    },
    {
        "question": "4. Which method reverses a string using slicing?",
        "options": ["A. [::-1]", "B. [::1]", "C. [0:]", "D. [:0]"],
        "answer": "A"
    },
    {
        "question": "5. Which block handles exceptions?",
        "options": ["A. if-else", "B. for", "C. try-except", "D. def"],
        "answer": "C"
    }
]

# Load previous scores
def load_scores():
    if os.path.exists("scores.json"):
        try:
            with open("scores.json", "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


# Save scores
def save_scores(scores):
    with open("scores.json", "w") as file:
        json.dump(scores, file, indent=4)


# Start quiz
def start_quiz():
    score = 0

    print("\n========== PYTHON QUIZ ==========\n")

    for q in questions:
        print(q["question"])

        for option in q["options"]:
            print(option)

        while True:
            try:
                answer = input("Enter your answer (A/B/C/D): ").upper()

                if answer not in ["A", "B", "C", "D"]:
                    raise ValueError("Choose only A, B, C or D.")

                break

            except ValueError as e:
                print(e)

        if answer == q["answer"]:
            print("Correct answer!\n")
            score += 1
        else:
            print("Wrong answer!")
            print("Correct answer:", q["answer"], "\n")

    print("========== RESULT ==========")
    print("Total Questions:", len(questions))
    print("Correct Answers:", score)
    print("Wrong Answers:", len(questions) - score)
    print("Percentage:", (score / len(questions)) * 100, "%")

    return score


# Main application
def main():
    scores = load_scores()

    while True:
        print("\n===== QUIZ APPLICATION =====")
        print("1. Start Quiz")
        print("2. View Previous Scores")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter your name: ")
            score = start_quiz()

            scores.append({
                "name": name,
                "score": score
            })

            save_scores(scores)

        elif choice == "2":
            if not scores:
                print("No previous scores found!")
            else:
                for item in scores:
                    print(item["name"], "-", item["score"], "/", len(questions))

        elif choice == "3":
            print("Thank you for playing!")
            break

        else:
            print("Invalid choice! Try again.")


main()