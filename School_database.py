database = {
    "students": [],
    "teachers": [],
    "homeroom_teachers": []
}


def create_user():
    while True:
        print("\n[CREATE] student, teacher, homeroom teacher, end")
        option = input("Select user type: ").lower()

        if option == 'end':
            break

        name = input("Enter first and last name: ")

        if option == 'student':
            class_name = input("Enter class name (e.g., math 01): ")
            database["students"].append({"name": name, "class": class_name})

        elif option == 'teacher':
            subject = input("Enter subject taught: ")
            classes = []
            while True:
                c = input("Enter class taught (press enter to finish): ")
                if not c: break
                classes.append(c)
            database["teachers"].append({"name": name, "subject": subject, "classes": classes})

        elif option == 'homeroom teacher':
            class_led = input("Enter class led: ")
            database["homeroom_teachers"].append({"name": name, "class": class_led})


def manage_database():
    while True:
        print("\n[MANAGE] class, student, teacher, homeroom teacher, end")
        option = input("Select management option: ").lower()

        if option == 'end':
            break

        target = input(f"Enter {option} name to search: ")
        found = False

        if option == 'class':
            print(f"--- Results for Class {target} ---")
            for s in database["students"]:
                if s["class"] == target:
                    print(f"Student: {s['name']}")
                    found = True
            for h in database["homeroom_teachers"]:
                if h["class"] == target:
                    print(f"Homeroom Teacher: {h['name']}")
                    found = True

        elif option == 'student':
            for s in database["students"]:
                if s["name"] == target:
                    found = True
                    s_class = s["class"]
                    print(f"Student attends: {s_class}")
                    for t in database["teachers"]:
                        if s_class in t["classes"]:
                            print(f"Teacher: {t['name']} ({t['subject']})")

        elif option == 'teacher':
            for t in database["teachers"]:
                if t["name"] == target:
                    found = True
                    print(f"Teaches classes: {', '.join(t['classes'])}")

        elif option == 'homeroom teacher':
            for h in database["homeroom_teachers"]:
                if h["name"] == target:
                    found = True
                    for s in database["students"]:
                        if s["class"] == h["class"]:
                            print(f"Leads student: {s['name']}")
        if not found:
            print(f"Error: '{target}' not found in the {option} database.")


# --- Main Program Loop ---
while True:
    print("\nMain Menu: create, manage, end")
    cmd = input("Command: ").lower()

    if cmd == 'create':
        create_user()
    elif cmd == 'manage':
        manage_database()
    elif cmd == 'end':
        print("Program terminated.")
        break
    else:
        print("Unknown command.")
