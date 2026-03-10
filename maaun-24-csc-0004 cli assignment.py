# Define a list of dictionaries containing questions, options, and correct answers
quiz_questions = [
    {
        "question": "What is the capital of Nigeria?",
        "options": ["Abuja", "Lagos", "Ibadan", "Kano"],
        "correct_answer": "Abuja"
    },
    {
        "question": "Which of the following is a popular Nigerian dish?",
        "options": ["Pizza", "Sushi", "Jollof Rice", "Tacos"],
        "correct_answer": "Jollof Rice"
    },
    {
        "question": "What is the largest city in Nigeria?",
        "options": ["Abuja", "Lagos", "Ibadan", "Kano"],
        "correct_answer": "Lagos"
    }
]

def calculate_score(score, total_questions):
    """Calculate the percentage score"""
    return (score / total_questions) * 100

def evaluate_answer(user_answer, correct_answer):
    """Check if the user's answer is correct"""
    return user_answer.lower() == correct_answer.lower()

def run_quiz(questions):
    """Run the quiz and return the final score"""
    score = 0
    total_questions = len(questions)
    
    for i, question in enumerate(questions, start=1):
        print(f"\nQuestion {i}: {question['question']}")
        for j, option in enumerate(question['options'], start=1):
            print(f"{j}. {option}")
        
        user_answer = input("Enter the number of your answer: ")
        try:
            user_answer_index = int(user_answer) - 1
            if user_answer_index < 0 or user_answer_index >= len(question['options']):
                print("Invalid answer. Please try again.")
                continue
            user_answer = question['options'][user_answer_index]
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        
        if evaluate_answer(user_answer, question['correct_answer']):
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect. The correct answer is {question['correct_answer']}.")
    
    return score, total_questions

def main():
    score, total_questions = run_quiz(quiz_questions)
    percentage = calculate_score(score, total_questions)
    print(f"\nQuiz complete! Your score is {score}/{total_questions} ({percentage:.2f}%)")
    if percentage >= 50:
        print("You passed!")
    else:
        print("You failed. Better luck next time!")


