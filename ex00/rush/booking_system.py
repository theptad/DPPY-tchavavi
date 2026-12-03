print("====================================")
print("   ENGLISH LIVE CLASS BOOKING SYSTEM")
print("====================================")

courses = {
    1: {
        "name": "English Grammar",
        "seats": ["A1", "A2", "A3", "B1", "B2"]
    },
    2: {
        "name": "English Conversation",
        "seats": ["A1", "A2", "A3", "B1", "B2"]
    },
    3: {
        "name": "English Listening",
        "seats": ["A1", "A2", "A3", "B1", "B2"]
    },
    4: {
        "name": "English Writing",
        "seats": ["A1", "A2", "A3", "B1", "B2"]
    }
}

print("\nAvailable Classes:")

for number, course in courses.items():
    print(number, "-", course["name"])

choice = int(input("\nChoose your class (1-4): "))

if choice in courses:

    course = courses[choice]

    print("\nSelected Class:", course["name"])
    print("Available Seats:", course["seats"])

    seat = input("Choose your seat: ").upper()

    if seat in course["seats"]:

        name = input("Enter your full name: ")

        course["seats"].remove(seat)

        print("\n===== BOOKING SUCCESSFUL =====")
        print("Student Name:", name)
        print("Course:", course["name"])
        print("Seat Number:", seat)
        print("Remaining Seats:", len(course["seats"]))
        print("Thank you for booking!")

    else:
        print("Sorry, this seat is unavailable.")

else:
    print("Invalid class selection.")
