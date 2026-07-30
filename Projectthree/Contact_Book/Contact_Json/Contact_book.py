import json
import os

FILE_NAME = "contacts.json"

# -----------------------------
# Load contacts from JSON file
# -----------------------------
def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []
    return []


# -----------------------------
# Save contacts to JSON file
# -----------------------------
def save_contacts():
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


contacts = load_contacts()


# -----------------------------
# Find contact (Case-Insensitive)
# -----------------------------
def find_contact(name):
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            return contact
    return None


# -----------------------------
# Add Contact
# -----------------------------
def add_contact():
    print("\n----- Add Contact -----")

    name = input("Enter Name: ").strip()

    if find_contact(name):
        print("Contact already exists!\n")
        return

    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })

    save_contacts()

    print("Contact added successfully.\n")


# -----------------------------
# View Contacts
# -----------------------------
def view_contacts():

    if not contacts:
        print("\nNo contacts found.\n")
        return

    print("\n========== CONTACT LIST ==========")

    for contact in sorted(contacts, key=lambda x: x["name"].lower()):

        print(f"Name  : {contact['name']}")
        print(f"Phone : {contact['phone']}")
        print(f"Email : {contact['email']}")
        print("-" * 35)

    print()


# -----------------------------
# Search Contact
# -----------------------------
def search_contact():

    name = input("\nEnter name to search: ").strip()

    contact = find_contact(name)

    if contact:
        print("\nContact Found")
        print("-------------------------")
        print(f"Name  : {contact['name']}")
        print(f"Phone : {contact['phone']}")
        print(f"Email : {contact['email']}")
        print()
    else:
        print("Contact not found.\n")


# -----------------------------
# Update Contact
# -----------------------------
def update_contact():

    name = input("\nEnter contact name to update: ").strip()

    contact = find_contact(name)

    if not contact:
        print("Contact not found.\n")
        return

    print("\nLeave blank to keep existing value.")

    phone = input(f"Phone ({contact['phone']}): ").strip()

    email = input(f"Email ({contact['email']}): ").strip()

    if phone:
        contact["phone"] = phone

    if email:
        contact["email"] = email

    save_contacts()

    print("Contact updated successfully.\n")


# -----------------------------
# Delete Contact
# -----------------------------
def delete_contact():

    name = input("\nEnter contact name to delete: ").strip()

    contact = find_contact(name)

    if not contact:
        print("Contact not found.\n")
        return

    contacts.remove(contact)

    save_contacts()

    print("Contact deleted successfully.\n")


# -----------------------------
# Main Menu
# -----------------------------
def menu():

    while True:

        print("========== CONTACT BOOK ==========")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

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
            print("\nContacts saved successfully.")
            print("Thank you for using Contact Book!")
            break

        else:
            print("\nInvalid choice! Please try again.\n")


menu()
