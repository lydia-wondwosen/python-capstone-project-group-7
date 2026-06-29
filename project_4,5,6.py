# 4)	 Movie Ticket Booking Simulation
# -	Simulate a movie theater booking system that:
# •	Shows a list of available movie titles, showtimes, and seat prices.
# •	Asks the user to choose a movie and number of tickets.
# •	 Confirms total price and asks if they want to book another movie.
# •	 Ends when they say "no" and displays total bookings and cost.

movies = {
    "1": {"title": "Dolovia", "showtime": "2:00 PM", "price": 300},
    "2": {"title": "ken zerafi", "showtime": "4:00 PM", "price": 300},
    "3": {"title": "Kenja", "showtime": "6:00 PM", "price": 300}
}

total_bookings = 0
total_cost = 0

while True:
    print("\n Available Movies")
    print("-------------------")

    for key, movie in movies.items():
        print(key, "-", movie["title"], "|", movie["showtime"], "| Price:", movie["price"])

    choice = input("\nChoose a movie (enter number): ")

    if choice in movies:
        selected_movie = movies[choice]

        tickets = int(input("How many tickets do you want? "))

        cost = tickets * selected_movie["price"]

        print("\nBooking Confirmation")
        print("Movie:", selected_movie["title"])
        print("Showtime:", selected_movie["showtime"])
        print("Tickets:", tickets)
        print("Total Price:", cost)

        confirm = input("Do you want to book this movie? (yes/no): ")

        if confirm.lower() == "yes":
            total_bookings += 1
            total_cost += cost
            print(" Booking successful!")

        else:
            print("Booking cancelled.")

    else:
        print(" Invalid movie choice")

    another = input("\nDo you want to book another movie? (yes/no): ")

    if another.lower() == "no":
        break


print("\n Booking Summary")
print("------------------")
print("Total bookings:", total_bookings)
print("Total cost:", total_cost)
print("Thank you for using our movie booking system!")



# 5)	Create a basic quiz game that:
# •	Contains a list of 5–10 questions stored in a dictionary (or list of dictionaries [{}, {}] ).
# •	Ask the user each question and records their answers.
# •	At the end, displays:
# o	 The user's score (e.g., 7/10)
# o	Correct answers for any questions they got wrong

questions = [
    {
        "question": "What is the capital city of Ethiopia?",
        "answer": "Addis Ababa"
    },
    {
        "question": "How many continents are there in the world?",
        "answer": "7"
    },
    {
        "question": "How many planets are in the Solar System?",
        "answer": "8"
    },
    {
        "question": "Who wrote Romeo and Juliet?",
        "answer": "William Shakespeare"
    },
    {
        "question": "What is 5 * 9?",
        "answer": "40"
    }
]


score = 0
wrong_answers = []


print("Welcome to the Quiz Game")
print("---------------------------")


for q in questions:
    user_answer = input(q["question"] + " ")

    if user_answer.lower() == q["answer"].lower():
        print("Correct")
        score += 1
    else:
        print("Wrong")
        wrong_answers.append({
            "question": q["question"],
            "correct": q["answer"]
        })


print("\nQuiz Finished!")
print("Your score:", score, "/", len(questions))


if len(wrong_answers) > 0:
    print("\nCorrect answers for questions you missed:")

    for item in wrong_answers:
        print("\nQuestion:", item["question"])
        print("Correct answer:", item["correct"])

else:
    print("Perfect score!")


# 6)	You receive log records:
# logs = [
#     {"user": "alice", "action": "login"},
#     {"user": "bob", "action": "login"},
#     {"user": "alice", "action": "purchase"},
#     {"user": "", "action": "login"},
#     {"user": "charlie", "action": None},
#     {"user": "bob", "action": "logout"}
# ]

# Build a program that:
# •	Remove invalid records where:
# o	user is empty OR
# o	action is missing (None)
# o	Count actions per user (dictionary)
# o	Count frequency of each action (dictionary)
# o	Cleaned record count
# o	User activity summary
# o	Most common action


# Expected Output
# Cleaned Records: 4

# User Activity:
# {
#     "alice": 2,
#     "bob": 2,
#     "charlie": 0
# }

# Action Counts:
# {
#     "login": 2,
#     "purchase": 1,
#     "logout": 1
# }

# Most Common Action: login

logs = [
    {"user": "alice", "action": "login"},
    {"user": "bob", "action": "login"},
    {"user": "alice", "action": "purchase"},
    {"user": "", "action": "login"},
    {"user": "charlie", "action": None},
    {"user": "bob", "action": "logout"}
]

cleaned_logs = []
for log in logs:
    if log["user"] != "" and log["action"] is not None:
        cleaned_logs.append(log)

all_users = []
for log in logs:
    user = log["user"]
    if user != "" and user not in all_users:
        all_users.append(user)


user_activity = {user: 0 for user in all_users}
action_counts = {}


for log in cleaned_logs:
    user = log["user"]
    action = log["action"]

    user_activity[user] += 1
    action_counts[action] = action_counts.get(action, 0) + 1


most_common_action = max(action_counts, key=action_counts.get)

print("Cleaned Records:", len(cleaned_logs))
print("\nUser Activity:")
print(user_activity)
print("\nAction Counts:")
print(action_counts)
print("\nMost Common Action:", most_common_action)