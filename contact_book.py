FILE_NAME = "contacts.txt"

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{name},{phone},{email}\n")

    print("✅ Contact added successfully!\n")

def view_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            print("\n📒 Contact List:")
            for line in file:
                name, phone, email = line.strip().split(",")
                print(f"Name: {name}, Phone: {phone}, Email: {email}")
            print()
    except FileNotFoundError:
        print("❌ No contacts found.\n")

def search_contact():
    search_name = input("Enter name to search: ").lower()
    found = False

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                name, phone, email = line.strip().split(",")
                if search_name in name.lower():
                    print(f"\n🔍 Found: {name} | {phone} | {email}\n")
                    found = True
        if not found:
            print("❌ Contact not found.\n")
    except FileNotFoundError:
        print("❌ No contacts found.\n")

def delete_contact():
    name_to_delete = input("Enter name to delete: ").lower()
    contacts = []
    deleted = False

    try:
        with open(FILE_NAME, "r") as file:
            contacts = file.readlines()

        with open(FILE_NAME, "w") as file:
            for line in contacts:
                name, phone, email = line.strip().split(",")
                if name.lower() != name_to_delete:
                    file.write(line)
                else:
                    deleted = True

        if deleted:
            print("✅ Contact deleted successfully!\n")
        else:
            print("❌ Contact not found.\n")

    except FileNotFoundError:
        print("❌ No contacts found.\n")

def main():
    while True:
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            print("👋 Exiting Contact Book")
            break
        else:
            print("❌ Invalid choice\n")

if __name__ == "__main__":
    main()
