import tkinter as tk
from tkinter import messagebox
import json
import os

FILE_NAME = "contacts.json"


# --------------------------
# Load Contacts
# --------------------------
def load_contacts():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []


# --------------------------
# Save Contacts
# --------------------------
def save_contacts():
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


contacts = load_contacts()


# --------------------------
# Find Contact (Case-Insensitive)
# --------------------------
def find_contact(name):
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            return contact
    return None


# --------------------------
# Add Contact
# --------------------------
def add_contact():

    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()

    if not name or not phone or not email:
        messagebox.showwarning("Warning", "Please fill all fields.")
        return

    if find_contact(name):
        messagebox.showerror("Error", "Contact already exists.")
        return

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })

    save_contacts()
    refresh_list()
    clear_entries()

    messagebox.showinfo("Success", "Contact Added Successfully")


# --------------------------
# Search Contact
# --------------------------
def search_contact():

    name = name_entry.get().strip()

    contact = find_contact(name)

    if contact:
        phone_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)

        phone_entry.insert(0, contact["phone"])
        email_entry.insert(0, contact["email"])

        messagebox.showinfo("Found", "Contact Found")
    else:
        messagebox.showerror("Not Found", "Contact does not exist.")


# --------------------------
# Update Contact
# --------------------------
def update_contact():

    name = name_entry.get().strip()

    contact = find_contact(name)

    if contact is None:
        messagebox.showerror("Error", "Contact not found.")
        return

    contact["phone"] = phone_entry.get().strip()
    contact["email"] = email_entry.get().strip()

    save_contacts()
    refresh_list()

    messagebox.showinfo("Success", "Contact Updated")


# --------------------------
# Delete Contact
# --------------------------
def delete_contact():

    name = name_entry.get().strip()

    contact = find_contact(name)

    if contact is None:
        messagebox.showerror("Error", "Contact not found.")
        return

    contacts.remove(contact)

    save_contacts()
    refresh_list()
    clear_entries()

    messagebox.showinfo("Deleted", "Contact Deleted")


# --------------------------
# Show Contacts
# --------------------------
def refresh_list():

    contact_list.delete(0, tk.END)

    for contact in sorted(contacts, key=lambda x: x["name"].lower()):
        contact_list.insert(
            tk.END,
            f"{contact['name']} | {contact['phone']} | {contact['email']}"
        )


# --------------------------
# Load Selected Contact
# --------------------------
def select_contact(event):

    if not contact_list.curselection():
        return

    index = contact_list.curselection()[0]

    selected = sorted(contacts, key=lambda x: x["name"].lower())[index]

    clear_entries()

    name_entry.insert(0, selected["name"])
    phone_entry.insert(0, selected["phone"])
    email_entry.insert(0, selected["email"])


# --------------------------
# Clear Fields
# --------------------------
def clear_entries():

    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)


# --------------------------
# GUI
# --------------------------

root = tk.Tk()
root.title("Contact Book")
root.geometry("650x500")
root.resizable(False, False)

title = tk.Label(
    root,
    text="CONTACT BOOK",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Name").grid(row=0, column=0, padx=5, pady=5)

name_entry = tk.Entry(frame, width=35)
name_entry.grid(row=0, column=1)

tk.Label(frame, text="Phone").grid(row=1, column=0, padx=5, pady=5)

phone_entry = tk.Entry(frame, width=35)
phone_entry.grid(row=1, column=1)

tk.Label(frame, text="Email").grid(row=2, column=0, padx=5, pady=5)

email_entry = tk.Entry(frame, width=35)
email_entry.grid(row=2, column=1)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(button_frame,
          text="Add",
          width=12,
          command=add_contact).grid(row=0, column=0, padx=5)

tk.Button(button_frame,
          text="Search",
          width=12,
          command=search_contact).grid(row=0, column=1, padx=5)

tk.Button(button_frame,
          text="Update",
          width=12,
          command=update_contact).grid(row=0, column=2, padx=5)

tk.Button(button_frame,
          text="Delete",
          width=12,
          command=delete_contact).grid(row=0, column=3, padx=5)

tk.Button(button_frame,
          text="Clear",
          width=12,
          command=clear_entries).grid(row=0, column=4, padx=5)

contact_list = tk.Listbox(root, width=80, height=15)
contact_list.pack(pady=10)

contact_list.bind("<<ListboxSelect>>", select_contact)

refresh_list()

root.mainloop()
