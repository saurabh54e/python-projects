import re
import time
from datetime import datetime

def validate_user():
    try:
        name = input("Enter your name: ").strip()
        student_id = input("Enter your ID (Format: AB1234): ").strip().upper()

        # Name: letters and spaces only; ID: 2 uppercase letters + 4 digits
        if not re.fullmatch(r"[A-Za-z ]+", name) or not re.fullmatch(r"[A-Z]{2}\d{4}", student_id):
            raise ValueError("Invalid name or ID format.")

        return name, student_id
    except ValueError as ve:
        print(ve)
        exit()


def conduct_quiz():
    questions = [
        {
            "question": "1. What is the capital of France?\n(a) Berlin\n(b) Madrid\n(c) Paris\n(d) Rome\n",
            "answer": "c"
        },
        {
            "question": "2. Who wrote 'Macbeth'?\n(a) Charles Dickens\n(b) William Shakespeare\n(c) J.K. Rowling\n(d) Jane Austen\n",
            "answer": "b"
        },
        {
            "question": "3. What is the result of 15 + 27?\n(a) 42\n(b) 32\n(c) 52\n(d) 47\n",
            "answer": "a"
        },
        {
            "question": "4. What does CPU stand for?\n(a) Central Process Unit\n(b) Central Processing Unit\n(c) Computer Personal Unit\n(d) Central Peripheral Unit\n",
            "answer": "b"
        },
        {
            "question": "5. What is the boiling point of water?\n(a) 50°C\n(b) 90°C\n(c) 100°C\n(d) 110°C\n",
            "answer": "c"
        },
        {
            "question": "6. What is the default position value of an HTML element in CSS?\n(a) Relative\n(b) Absolute\n(c) Static\n(d) Fixed\n",
            "answer": "c"
        },
        {
            "question": "7. In the CSS box model, which property is not part of the box but can affect layout?\n(a) padding\n(b) margin\n(c) border\n(d) content\n",
            "answer": "b"
        },
        {
            "question": "8. Which media query will apply styles only when the screen width is between 768px and 1024px??\n(a) @media screen and (min-width: 768px, max-width: 1024px)\n(b) @media (width >= 768px) and (width <= 1024px)\n(c) @media screen and (min-width: 768px) and (max-width: 1024px)\n(d) @media (screen-width: 768px to 1024px)\n",
            "answer": "c"
        },
        {
            "question": "9. Which pseudo-class applies styling to an element only when it is the first child of its parent?\n(a) :first-child\n(b) :nth-child(1)\n(c) :first-of-type\n(d) :only-child\n",
            "answer": "a"
        },
        {
            "question": "10. In CSS Flexbox, what does the flex: 1 shorthand actually do?\n(a) Sets flex-grow: 1, flex-shrink: 0, flex-basis: auto\n(b) Sets flex-grow: 1, flex-shrink: 1, flex-basis: 0%\n(c) Sets flex-grow: 0, flex-shrink: 1, flex-basis: 1px\n(d) Sets flex-grow: 1, flex-shrink: 1, flex-basis: auto\n",
            "answer": "b"
        },
    ]

    score = 0

    for q in questions:
        try:
            user_ans = input(q["question"]).lower()
            if user_ans == q["answer"]:
                score += 1
        except Exception as e:
            print(f"Error in answering question: {e}")
    
    return score

def log_score(name, student_id, score):
    
    try:
        with open("exam_scores.txt", "a") as f:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"{timestamp} | Name: {name} | ID: {student_id} | Score: {score}/10\n")
    except Exception as e:
        print(f"Failed to log score: {e}")

def main():
    name, student_id = validate_user()
    print("\nWelcome to the Online Examination System!\nAnswer the following questions:\n")
    score = conduct_quiz()
    print(f"\n{name}, your score is: {score}/10")
    log_score(name, student_id, score)

if __name__ == "__main__":
    main()
