# Simple KBC Game

print("Welcome to KBC Game Show!\n")

questions = [
    {"question": "What is the capital of Pakistan?",
     "options": ["A. Karachi", "B. Islamabad", "C. Quetta"],
     "answer": "b"
    },
    {"question": "Who is the father of Modern computers?",
     "options": ["A. Anderson Bey", "B. Charles Babbage", "C. Hinon Marchi"],
     "answer": "b"
    },
    {"question": "Which planet is known as the Red Planet?",
     "options": ["A. Earth", "B. Mars", "C. Jupiter"],
     "answer": "b"
    },
    {"question": "What is H2O commonly known as?",
     "options": ["A. Water", "B. Hydrogen", "C. Oxygen"],
     "answer": "a"
    }
]

score = 0

for q in questions:
    print("\n" + q["question"])
    for opt in q["options"]:
        print(opt)
    userinput = input("Enter the correct option (A/B/C): ").lower()
    
    if userinput == q["answer"]:
        print("Correct Guess! ✅")
        score += 1
    else:
        print("Wrong Guess ❌")

print(f"\nThanks for playing! You got {score} out of {len(questions)} correct.")

if score == 1:
    print("You win a Motorbike!")
elif score == 2:
    print("You win a Bicycle!")
elif score == 3:
    print("You win a Tablet!")
elif score == 4:
    print("Hurrah! You won an air ticket for Umrah!")
else:
    print("Sorry, you won nothing. Better luck next time!")

    

