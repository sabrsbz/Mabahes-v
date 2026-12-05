
def add_note():
    note = input("Enter your note: ")

    with open("notes.txt", "a", encoding="utf-8") as file:
        file.write(note + "\n")

    print("Note saved successfully!")


def show_notes():
    try:
        with open("notes.txt", "r", encoding="utf-8") as file:
            notes = file.readlines()

            if len(notes) == 0:
                print("No notes found!")
            else:
                print("\n--- All Notes ---")
                for i, note in enumerate(notes, start=1):
                    print(f"{i}. {note.strip()}")

    except FileNotFoundError:
        print("No notes file found!")


while True:
    print("\n1. Add Note")
    print("2. Show Notes")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_note()

    elif choice == "2":
        show_notes()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
