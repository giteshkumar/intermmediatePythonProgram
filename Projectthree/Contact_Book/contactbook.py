# Contact Book Application

contacts = {}

def add_contact():
    name = input("Enter Name: ").strip()

    if name in contacts:
        print("Contact already exists!\n")
        return

    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()

    contacts[name] = {
        "Phone": phone,
        "Email": email
    }

    print("Contact added successfully!\n")


def view_contacts():
    if not contacts:
        print("No contacts found.\n")
        return

    print("\n------ Contact List ------")
    for name, details in contacts.items():
        print(f"Name : {name}")
        print(f"Phone: {details['Phone']}")
        print(f"Email: {details['Email']}")
        print("-" * 25)
    print()


def search_contact():
    name = input("Enter name to search: ").strip()

    if name in contacts:
        print("\nContact Found")
        print(f"Name : {name}")
        print(f"Phone: {contacts[name]['Phone']}")
        print(f"Email: {contacts[name]['Email']}\n")
    else:
        print("Contact not found.\n")


def update_contact():
    name = input("Enter contact name to update: ").strip()

    if name not in contacts:
        print("Contact not found.\n")
        return

    phone = input("Enter new phone number: ").strip()
    email = input("Enter new email: ").strip()

    contacts[name]["Phone"] = phone
    contacts[name]["Email"] = email

    print("Contact updated successfully.\n")


def delete_contact():
    name = input("Enter contact name to delete: ").strip()

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully.\n")
    else:
        print("Contact not found.\n")


def menu():
    while True:
        print("====== CONTACT BOOK ======")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_contact()

        elif choice == "2":
            view_contacts()

        elif choice == "3":
            search_contact()

        elif choice == "4":
            update_contact()

        elif choice == "5":
            delete_contact()

        elif choice == "6":
            print("Thank you for using Contact Book!")
            break

        else:
            print("Invalid choice! Please try again.\n")


menu()
