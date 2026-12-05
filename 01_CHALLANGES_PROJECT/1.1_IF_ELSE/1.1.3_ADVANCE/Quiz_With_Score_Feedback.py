

# Quiz with Score Feedback – Ask 3 questions; based on correct answers, give a rating (all correct → "Genius", 2 → "Good", etc.).

score = 0
ans1 = input("Capital of India? ").lower()
if ans1 == "new delhi":
    score += 1
ans2 = input("2 + 2 * 2 = ? ")
if ans2 == "6":
    score += 1
ans3 = input("Python is a ... (language/tool)? ").lower()
if ans3 == "language":
    score += 1
print("Score:", score)
if score == 3:
    print("Genius!")
elif score == 2:
    print("Good job!")
elif score == 1:
    print("Keep practicing")
else:
    print("Try again!")
