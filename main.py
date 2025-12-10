import json

FILE = "data.json"

def load_notes():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_notes(notes):
    with open(FILE, "w") as f:
        json.dump(notes, f, indent=4)
def add_note():
    title = input("Enter title: ")
    content = input("Enter content: ")

    notes = load_notes()
    new = {
        "id": len(notes) + 1,
        "title": title,
        "content": content
    }
    notes.append(new)
    save_notes(notes)

    print("Note added successfully!")
def view_notes():
    notes = load_notes()
    for n in notes:
        print(f"\nID: {n['id']}")
        print(f"Title: {n['title']}")
        print(f"Content: {n['content']}")
        print("-" * 20)
def search_notes():
    key = input("Enter search keyword: ").lower()
    notes = load_notes()

    for n in notes:
        if key in n['title'].lower() or key in n['content'].lower():
            print(f"\nID: {n['id']}, Title: {n['title']}")
def edit_note():
    nid = int(input("Enter note ID to edit: "))
    notes = load_notes()

    for n in notes:
        if n["id"] == nid:
            n["title"] = input("New title: ")
            n["content"] = input("New content: ")
            save_notes(notes)
            print("Note updated!")
            return
    print("Note not found!")
def delete_note():
    nid = int(input("Enter note ID to delete: "))
    notes = load_notes()

    notes = [n for n in notes if n["id"] != nid]
    save_notes(notes)
    print("Note deleted!")
def menu():
    while True:
        print("\n=== Personal Knowledge Vault ===")
        print("1. Add Note")
        print("2. View Notes")
        print("3. Search Notes")
        print("4. Edit Note")
        print("5. Delete Note")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1": add_note()
        elif choice == "2": view_notes()
        elif choice == "3": search_notes()
        elif choice == "4": edit_note()
        elif choice == "5": delete_note()
        elif choice == "6": break
        else: print("Invalid choice! Try again")

menu()                                        