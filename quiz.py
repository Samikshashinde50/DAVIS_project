import matplotlib.pyplot as plt

# 📂 Load previous scores
def load_history():
    scores = []
    try:
        with open("results.txt", "r") as f:
            for line in f:
                scores.append(int(line.strip()))
    except:
        pass
    return scores

# 💾 Save score
def save_score(score):
    with open("results.txt", "a") as f:
        f.write(str(score) + "\n")

# 📈 Show progress graph
def show_progress(history):
    if len(history) == 0:
        return
    
    attempts = list(range(1, len(history) + 1))
    
    plt.figure()
    plt.plot(attempts, history, marker='o')
    plt.title("Progress Over Attempts")
    plt.xlabel("Attempt Number")
    plt.ylabel("Score")
    plt.show()

# 🧠 Quiz Logic
def start_quiz():
    questions = [
        {"question": "Which language is dynamically typed?", "options": ["A. C","B. Java","C. Python","D. C++"], "answer": "C"},
        {"question": "Keyword to define function in Python?", "options": ["A. func","B. def","C. function","D. define"], "answer": "B"},
        {"question": "Which is NOT a programming language?", "options": ["A. HTML","B. Python","C. Java","D. C++"], "answer": "A"},
        {"question": "Which is used for styling?", "options": ["A. HTML","B. CSS","C. Python","D. SQL"], "answer": "B"},
        {"question": "Data analysis libraries?", "options": ["A. NumPy","B. Pandas","C. Matplotlib","D. All"], "answer": "D"},
        {"question": "Comment symbol in Python?", "options": ["A. //","B. #","C. <!-- -->","D. **"], "answer": "B"},
        {"question": "Compiled language?", "options": ["A. Python","B. JavaScript","C. C++","D. HTML"], "answer": "C"},
        {"question": "Input function in Python?", "options": ["A. input()","B. get()","C. read()","D. scan()"], "answer": "A"}
    ]

    score = 0

    for q in questions:
        print("\n" + q["question"])
        for opt in q["options"]:
            print(opt)

        ans = input("Enter answer (A/B/C/D): ").upper()

        if ans == q["answer"]:
            print("✅ Correct")
            score += 1
        else:
            print("❌ Wrong")

    total = len(questions)
    wrong = total - score

    print("\n🎯 Final Score:", score, "/", total)

    # 💾 Save score
    save_score(score)

    # 📊 BAR CHART
    plt.figure()
    plt.bar(["Correct", "Wrong"], [score, wrong])
    plt.title("Quiz Result Analysis")
    plt.xlabel("Type")
    plt.ylabel("Count")
    plt.show()

    # 🥧 PIE CHART
    plt.figure()
    plt.pie([score, wrong], labels=["Correct", "Wrong"], autopct='%1.1f%%')
    plt.title("Performance Distribution")
    plt.show()

    # 📈 PROGRESS GRAPH
    history = load_history()
    show_progress(history)

# 🔁 Multiple attempts loop
while True:
    start_quiz()
    again = input("\nTry again? (yes/no): ").lower()
    if again != "yes":
        print("👋 Thank you!")
        break