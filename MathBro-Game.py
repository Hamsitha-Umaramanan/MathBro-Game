import random
import datetime
import os
fo=None

#open a text file with
fo=open("Textfile.txt","r")
print(fo.read())

fo.close()



# Function to generate random arithmetic questions
def generate_question(mode):
    # Placeholder question and answer, used in play_game
    question = ''
    correct_answer = 0
    user_answer = 0
    if mode == 'demo':
        # Only addition with operands from 0 to 5
        a = random.randint(0, 5)
        b = random.randint(0, 5)
        question = f"{a} + {b}"
        correct_answer = a + b
        user_answer = int(input(f"What is {a} + {b}? "))
        
    elif mode == 'easy':
        # Addition and subtraction with operands from 0 to 10
        a = random.randint(0, 10)
        b = random.randint(0, 10)
        operation = random.choice(['+', '-'])
        if operation == "+":
            question = f"{a} + {b}"
            correct_answer = a + b
        else:
            question = f"{a} - {b}"
            correct_answer = a - b
        user_answer = int(input(f"What is {question}? "))
    
    elif mode == 'medium':
        # Addition and subtraction with operands from 0 to 10
        a = random.randint(0, 10)
        b = random.randint(0, 10)
        operation = random.choice(['+', '-'])
        if operation == "+":
            question = f"{a} + {b}"
            correct_answer = a + b
        else:
            question = f"{a} - {b}"
            correct_answer = a - b
        user_answer = int(input(f"What is {question}? "))
    
    elif mode == 'hard':
        # Addition, subtraction, and multiplication with operands from 0 to 20
        a = random.randint(0, 20)
        b = random.randint(0, 20)
        c = random.randint(0, 20)
        operation = random.choice(['+', '-', '*'])

        if operation == "+":
            question = f"{a} + {b} + {c}"
            correct_answer = a + b + c
        elif operation == "-":
            question = f"{a} - {b} - {c}"
            correct_answer = a - b - c
        else:
            question = f"{a} * {b} * {c}"
            correct_answer = a * b * c

        user_answer = int(input(f"What is {question}? "))
        
    return question, correct_answer, user_answer

# Function to save game results to a text file
def save_game_results(session_results):
    # Get current date and time for file name
    now = datetime.datetime.now()
    date_str = now.strftime("%Y%m%d_%H%M")
    random_numbers = random.randint(100, 999)
    file_name = f"{date_str}_{random_numbers}.txt"

    with open(file_name, 'w') as f:
        f.write(f"Session Date: {now.strftime('%Y-%m-%d')}\n")
        f.write(f"Session Time: {now.strftime('%H:%M:%S')}\n")
        f.write(f"Total Questions: {session_results['total_questions']}\n")
        f.write(f"Correct Answers: {session_results['correct_answers']}\n")
        f.write(f"Marks: {session_results['marks']}%\n")
        f.write(f"Game Mode: {session_results['mode']}\n")
        f.write("Questions and Answers:\n")
        
        for record in session_results['questions']:
            f.write(f"Q: {record['question']}  Your Answer: {record['user_answer']}  Status: {record['status']}\n")
            if record['status'] == 'X':
                f.write(f"  Correct Answer: {record['correct_answer']}\n")

# Function to play the game
def play_game(mode):
    questions = []
    correct_answers = 0
    total_questions = 0

    # Determine number of questions based on the mode
    if mode == 'demo':
       num_questions = 3
    elif mode == 'easy':
        num_questions = 5
    elif mode == 'medium':
        num_questions = 10   
    elif mode == 'hard':
        num_questions = 10

    # Ask the questions
    for _ in range(num_questions):
        total_questions += 1
        question, correct_answer, user_answer = generate_question(mode)
        
        # Check answer and record result
        if user_answer == correct_answer:
            status = 'Correct'
            correct_answers += 1
        else:
            status = 'Incorrect'
        
        questions.append({
            'question': question,
            'user_answer': user_answer,
            'status': status,
            'correct_answer': correct_answer
        })

    # Calculate marks
    marks = (correct_answers / total_questions) * 100

    # Save the game results
    session_results = {
        'mode': mode,
        'questions': questions,
        'correct_answers': correct_answers,
        'total_questions': total_questions,
        'marks': marks
    }

    save_game_results(session_results)

    print(f"Game Over! You got {correct_answers}/{total_questions} correct. Your score: {marks:.2f}%")

# Main function to handle user input and start the game
def main():
    print("1. Demo Mode (default)")
    print("2. Easy Mode (-e)")
    print("3. Medium Mode (-m)")
    print("4. Hard Mode (-h)")
    print("5. View past sessions")

    while True:
        mode = input("Enter your choice: ").strip()

        if mode == '1' or mode == 'demo':
            mode = 'demo'
        elif mode == '2' or mode == '-e':
            mode = 'easy'
        elif mode == '3' or mode == '-m':
            mode = 'medium'
        elif mode == '4' or mode == '-h':
            mode = 'hard'
        elif mode == '5':
            mode = 'session_results'
            
        else:
            print("Exiting the game.")
            break
        
        play_game(mode)  # Start the game

# Run the main function
if __name__ == "__main__":
    main()
