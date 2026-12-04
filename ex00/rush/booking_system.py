#!/usr/bin/env python3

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

bookings = []
next_booking_id = 1


def show_courses():
    print("\nAvailable Classes:")
    for number, course in courses.items():
        print(number, "-", course["name"])


def find_booking(booking_id):
    for booking in bookings:
        if booking["id"] == booking_id:
            return booking
    return None


def book_class():
    global next_booking_id

    show_courses()

    try:
        choice = int(input("\nChoose your class (1-4): "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    if choice not in courses:
        print("Invalid class selection.")
        return

    course = courses[choice]

    if len(course["seats"]) == 0:
        print("Sorry, this class is fully booked.")
        return

    print("\nSelected Class:", course["name"])
    print("Available Seats:", course["seats"])

    seat = input("Choose your seat: ").strip().upper()

    if seat not in course["seats"]:
        print("Sorry, this seat is unavailable.")
        return

    name = input("Enter your full name: ").strip()

    if name == "":
        print("Name cannot be empty.")
        return

    for booking in bookings:
        if booking["name"].lower() == name.lower() and booking["course_id"] == choice:
            print("This student already has a booking for this class.")
            return

    course["seats"].remove(seat)

    booking = {
        "id": next_booking_id,
        "name": name,
        "course_id": choice,
        "course": course["name"],
        "seat": seat
    }

    bookings.append(booking)
    next_booking_id += 1

    print("\n===== BOOKING SUCCESSFUL =====")
    print("Booking ID:", booking["id"])
    print("Student Name:", name)
    print("Course:", course["name"])
    print("Seat Number:", seat)
    print("Remaining Seats:", len(course["seats"]))


def view_bookings():
    if len(bookings) == 0:
        print("\nThere are no bookings yet.")
        return

    print("\n===== ALL BOOKINGS =====")

    for booking in bookings:
        print(
            "ID:", booking["id"],
            "| Name:", booking["name"],
            "| Course:", booking["course"],
            "| Seat:", booking["seat"]
        )


def search_booking():
    keyword = input("\nEnter a student name to search: ").strip().lower()

    if keyword == "":
        print("Search name cannot be empty.")
        return

    matches = []

    for booking in bookings:
        if keyword in booking["name"].lower():
            matches.append(booking)

    if len(matches) == 0:
        print("No matching bookings found.")
    else:
        print("\n===== SEARCH RESULTS =====")

        for booking in matches:
            print(
                "ID:", booking["id"],
                "| Name:", booking["name"],
                "| Course:", booking["course"],
                "| Seat:", booking["seat"]
            )


def cancel_booking():
    try:
        booking_id = int(input("\nEnter booking ID to cancel: "))
    except ValueError:
        print("Invalid booking ID.")
        return

    booking = find_booking(booking_id)

    if booking is None:
        print("Booking ID not found.")
        return

    courses[booking["course_id"]]["seats"].append(booking["seat"])
    bookings.remove(booking)

    print("Booking cancelled successfully.")
    print("Seat", booking["seat"], "is now available again.")


def class_summary():
    print("\n===== CLASS SUMMARY =====")

    total_booked = 0
    total_available = 0

    for course_id, course in courses.items():
        booked_count = 0

        for booking in bookings:
            if booking["course_id"] == course_id:
                booked_count += 1

        available_count = len(course["seats"])

        total_booked += booked_count
        total_available += available_count

        print("\n" + course["name"])
        print("Booked seats:", booked_count)
        print("Available seats:", available_count)

    print("\nTotal bookings:", total_booked)
    print("Total available seats:", total_available)


def update_student_name():
    try:
        booking_id = int(input("\nEnter booking ID to update: "))
    except ValueError:
        print("Invalid booking ID.")
        return

    booking = find_booking(booking_id)

    if booking is None:
        print("Booking ID not found.")
        return

    new_name = input("Enter the new student name: ").strip()

    if new_name == "":
        print("Name cannot be empty.")
        return

    booking["name"] = new_name
    print("Student name updated successfully.")


def show_menu():
    print("\n====================================")
    print("   ENGLISH LIVE CLASS BOOKING SYSTEM")
    print("====================================")
    print("1. Book a Class")
    print("2. View All Bookings")
    print("3. Search Booking")
    print("4. Cancel Booking")
    print("5. Class Summary")
    print("6. Update Student Name")
    print("7. Exit")


def main():
    while True:
        show_menu()

        try:
            choice = int(input("\nChoose an option (1-7): "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if choice == 1:
            book_class()
        elif choice == 2:
            view_bookings()
        elif choice == 3:
            search_booking()
        elif choice == 4:
            cancel_booking()
        elif choice == 5:
            class_summary()
        elif choice == 6:
            update_student_name()
        elif choice == 7:
            print("\nThank you for using English Live Class Booking System!")
            print("Goodbye!")
            break
        else:
            print("Invalid menu choice.")


if __name__ == "__main__":
    main()
