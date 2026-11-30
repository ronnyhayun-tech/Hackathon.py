# SVCTE Hackathon Check-In Tracker


def get_student_name():
    # Keep asking until the user enters a name that is not empty
    while True:
        raw_name = input("Enter student name: ")
        clean_name = raw_name.strip().lower()

        if clean_name == "":
            print("Error: Name cannot be empty. Please try again.")
        else:
            return clean_name


def display_workshops(workshops):
    # Display each workshop with a number starting at 1
    number = 1
    for workshop in workshops:
        print(str(number) + ". " + workshop)
        number = number + 1


def select_workshop(workshops):
    # Show the workshops and approve the user's number choice
    display_workshops(workshops)

    while True:
        choice = input("Enter workshop number: ")
        choice = choice.strip()

        if choice.isdigit():
            choice_num = int(choice)
            if choice_num >= 1 and choice_num <= len(workshops):
                index = choice_num - 1
                selected = workshops[index]
                return selected
            else:
                print("Invalid number. Please choose a number from the list.")
        else:
            print("Invalid input. Please enter a number.")


def get_missing_students(registrations, checked_in):
    # Convert dictionary keys to a set and find the difference
    registered_students = set(registrations.keys())
    missing_students = registered_students - checked_in
    return missing_students


def look_up_registration(registrations):
    # Option 2: Look up a student in the dictionary
    name = get_student_name()

    if name in registrations:
        assigned_workshop = registrations[name]
        print("Workshop: " + assigned_workshop)
    else:
        print("Student not found.")


def check_in_student(registrations, checked_in):
    # Option 3: Check in a registered student
    name = get_student_name()

    if name not in registrations:
        print("Student not found.")
    elif name in checked_in:
        print("This student is already checked in.")
    else:
        checked_in.add(name)
        print(name.title() + " is now checked in.")


def view_attendance_report(workshops, registrations, checked_in):
    # Option 4: View overall attendance and missing students
    total_registered = len(registrations)
    total_checked_in = len(checked_in)

    missing_students = get_missing_students(registrations, checked_in)
    total_missing = len(missing_students)

    print()
    print("========== ATTENDANCE REPORT ==========")
    print()
    print("Registered students:", total_registered)
    print("Checked in:", total_checked_in)
    print("Still waiting for:", total_missing)
    print()

    if total_missing == 0:
        print("Everyone is checked in!")
    else:
        sorted_missing = sorted(missing_students)
        for student in sorted_missing:
            print("- " + student.title())

    # Extra Credit: Attendance Summary for All Workshops
    print()
    print("========== ATTENDANCE BY WORKSHOP ==========")
    print()

    # Create dictionaries to track counts per workshop
    registered_counts = {}
    checked_in_counts = {}

    for workshop in workshops:
        registered_counts[workshop] = 0
        checked_in_counts[workshop] = 0

    # Loop through all registrations and count them
    for student in registrations:
        workshop = registrations[student]
        registered_counts[workshop] = registered_counts[workshop] + 1

        if student in checked_in:
            checked_in_counts[workshop] = checked_in_counts[workshop] + 1

    # Display the counts for each workshop
    for workshop in workshops:
        reg_num = registered_counts[workshop]
        in_num = checked_in_counts[workshop]
        print(workshop + " — " + str(reg_num) + " registered, " + str(in_num) + " checked in")


def remove_one_check_in(checked_in):
    # Option 5: Remove one student using .pop()
    if len(checked_in) == 0:
        print("There are no check-ins to remove.")
    else:
        removed_student = checked_in.pop()
        print("Removed check-in for " + removed_student.title() + ".")


def clear_all_check_ins(checked_in):
    # Option 6: Clear all check-ins after confirmation
    while True:
        answer = input("Are you sure you want to clear all check-ins? (yes/no): ")
        answer = answer.strip().lower()

        if answer == "yes":
            checked_in.clear()
            print("All check-ins have been cleared.")
            break
        elif answer == "no":
            print("Reset canceled.")
            break
        else:
            print("Invalid response. Please type yes or no.")


def register_new_student(workshops, registrations):
    # Option 7: Add a new student to registrations
    name = get_student_name()

    if name in registrations:
        print("This student is already registered.")
    else:
        chosen_workshop = select_workshop(workshops)
        registrations[name] = chosen_workshop
        print(name.title() + " is registered for " + chosen_workshop + ".")


def change_student_workshop(workshops, registrations):
    # Option 8: Change an existing student's workshop
    name = get_student_name()

    if name not in registrations:
        print("Student not found.")
    else:
        current_workshop = registrations[name]
        print("Current workshop: " + current_workshop)

        new_workshop = select_workshop(workshops)
        registrations[name] = new_workshop
        print(name.title() + "'s workshop has been changed to " + new_workshop + ".")


def view_workshop_check_ins(workshops, registrations, checked_in):
    # Option 9: View checked-in students for one specific workshop
    chosen_workshop = select_workshop(workshops)

    # Build a set of students registered for this workshop
    workshop_students = set()
    for student in registrations:
        if registrations[student] == chosen_workshop:
            workshop_students.add(student)

    # Use set intersection to find who is registered AND checked in
    workshop_checked_in = workshop_students.intersection(checked_in)

    print()
    print("========== " + chosen_workshop.upper() + " CHECK-INS ==========")
    print()
    print("Checked in:", len(workshop_checked_in))

    if len(workshop_checked_in) == 0:
        print("No students have checked in for this workshop yet.")
    else:
        sorted_students = sorted(workshop_checked_in)
        for student in sorted_students:
            print("- " + student.title())


def display_menu():
    print()
    print("========== HACKATHON CHECK-IN ==========")
    print()
    print("1. View Workshops")
    print("2. Look Up a Registration")
    print("3. Check In a Student")
    print("4. View Attendance Report")
    print("5. Remove One Check-In")
    print("6. Clear All Check-Ins")
    print("7. Register a New Student")
    print("8. Change a Student's Workshop")
    print("9. View Check-Ins for One Workshop")
    print("10. Exit")
    print()


# Main Program
workshops = ("Game Design", "AI Chatbots", "Robotics")

registrations = {
    "maya": "Game Design",
    "jordan": "AI Chatbots",
    "alex": "Robotics",
    "sam": "Game Design",
    "taylor": "AI Chatbots"
}

checked_in = set()

choice = ""
while choice != "10":
    display_menu()
    choice = input("Enter your choice: ")
    choice = choice.strip()

    if choice == "1":
        display_workshops(workshops)
    elif choice == "2":
        look_up_registration(registrations)
    elif choice == "3":
        check_in_student(registrations, checked_in)
    elif choice == "4":
        view_attendance_report(workshops, registrations, checked_in)
    elif choice == "5":
        remove_one_check_in(checked_in)
    elif choice == "6":
        clear_all_check_ins(checked_in)
    elif choice == "7":
        register_new_student(workshops, registrations)
    elif choice == "8":
        change_student_workshop(workshops, registrations)
    elif choice == "9":
        view_workshop_check_ins(workshops, registrations, checked_in)
    elif choice == "10":
        print("Goodbye! Thanks for helping at the hackathon.")
    else:
        print("Invalid choice. Please enter a number between 1 and 10.")

 
# Reflection Questions
#
# 1. Why is a tuple a good choice for the workshop names? When would a list be a better choice?
# A tuple is good because the workshops are fixed and shouldn't change during the event.
# A list would be better if we wanted to add or remove workshops later on.
#
# 2. What changes in the dictionary when you register a new student? What changes when you move
# an existing student to a different workshop?
# When you register a new student, it adds a brand new key and value to the dictionary.
# When you move an existing student, the key stays the same and only their workshop value changes.
#
# 3. Which menu option uses set difference, and which uses set intersection? Explain what each
# operation finds.
# Option 4 uses set difference to find the registered students who haven't checked in yet.
# Option 9 uses set intersection to find students who are both registered for that workshop and checked in.
#
# 4. What does .pop() return? Why do you check whether the set is empty before calling it?
# .pop() removes and returns a random item from the set. You have to check if the set is empty
# first because using .pop() on an empty set will give an error and crash the program.
#
# 5. After using .clear(), what happens to the check-ins and the registrations?
# The checked_in set becomes completely empty, while the registrations dictionary stays the same
# with all the students still saved in it.