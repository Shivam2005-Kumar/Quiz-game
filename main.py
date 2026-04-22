print("Welcome to Python Quiz Game!")
score = 0

# Question 1
print("\n1. What does CPU stand for?")
print("a) Central Process Unit")
print("b) Central Processing Unit")
print("c) Computer Personal Unit")
answer = input("Enter your answer: ")

if answer.lower() == "b":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

# Question 2
print("\n2. Which language is used for Python programming?")
print("a) English")
print("b) Machine Code")
print("c) Python")
answer = input("Enter your answer: ")

if answer.lower() == "c":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

# Question 3
print("\n3. What is 5 + 3?")
print("a) 6")
print("b) 8")
print("c) 10")
answer = input("Enter your answer: ")

if answer.lower() == "b":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

print("\nQuiz Over!")
print("Your Score is:", score, "/3")
