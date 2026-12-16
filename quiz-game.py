import random

print("Welcome to the Quiz")

questions = ["Which is the largest planet in our solar system?",
             "What is the capital of Australia?",
             "What is the chemical symbol for gold?",
             "Who wrote Romeo and Juliet?",
             "Which planet is known as the Red Planet?",
             "What is the largest ocean on Earth?",
             "What is the largest organ of the human body?",
             "What is the currency of Japan?",
             "In which city is the Eiffel Tower?",
             "How many sides does a hexagon have?",]

answers = ['B', 'C', 'D', 'A', 'B', 'D', 'C', 'A', 'B', 'B']

options = [
            ["A) Earth", "B) Jupiter", "C) Saturn", "D) Neptune"],
            ["A) Sydney", "B) Melbourne", "C) Canberra", "D) Perth"],
            ["A) Ag", "B) Go", "C) Gd", "D) Au"],
            ["A) William Shakespeare", "B) Charles Dickens", "C) Jane Austen", "D) Mark Twain"],
            ["A) Venus", "B) Mars", "C) Mercury", "D) Uranus"],
            ["A) Atlantic Ocean", "B) Indian Ocean", "C) Arctic Ocean", "D) Pacific Ocean"],
            ["A) Heart", "B) Liver", "C) Skin", "D) Lung"],
            ["A) Yen", "B) Won", "C) Yuan", "D) Ringgit"],
            ["A) Rome", "B) Paris", "C) Madrid", "D) Berlin"],
            ["A) Five", "B) Six", "C) Seven", "D) Eight"]
          ]

score = 0
index = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

def asking_question():
    global score, index
    for i in range(5):
        number = random.randint(0, 9-i)
        selected = index[number]
        print(questions[selected])
        answer = (answers[selected])
        for option in options[selected]:
            print(option)
      
      
        unexpected_answer = True
        # Lowercase answers are accepted; invalid choices are prompted again.
        while unexpected_answer == True:
            user_answer = input("Enter option: ")
            user_answer = user_answer.upper()
            if user_answer == answer:
                score += 10
                print("correct answer")
                unexpected_answer = False
            elif user_answer in ('A', 'B', 'C', 'D'):
                print("wrong answer, answer is ", answer)
                unexpected_answer = False
            else:
                unexpected_answer = True
        
        index.pop(number)

    print("final score: ", score)


def play_again():
    global index, score
    
    while True:
        again = input("Do you want to play again? (Y/N): ").strip().upper()

        if again in ("Y", "YES"):
            score = 0
            index = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
            asking_question()
        elif again in ("N", "NO"):
            break
        else:
            print("Please enter Y or N.")
        

asking_question()
play_again()