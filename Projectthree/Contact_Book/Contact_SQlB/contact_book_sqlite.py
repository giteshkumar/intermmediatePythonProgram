import tkinter as tk
from tkinter import messagebox
import sqlite3


# -------------------------------
# Database Connection
# -------------------------------

conn = sqlite3.connect("contacts.db")
cursor = conn.cursor()


# Create Table

cursor.execute("""
CREATE TABLE IF NOT EXISTS contacts
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE,
    phone TEXT,
    email TEXT
)
""")

conn.commit()


selected_id = None


# -------------------------------
# Add Contact
# -------------------------------

def add_contact():

    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()


    if not name or not phone or not email:
        messagebox.showwarning(
            "Warning",
            "Please enter all details"
        )
        return


    try:

        cursor.execute(
            """
            INSERT INTO contacts(name, phone, email)
            VALUES (?, ?, ?)
            """,
            (name, phone, email)
        )

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Contact Added Successfully"
        )

        clear_fields()
        display_contacts()


    except sqlite3.IntegrityError:

        messagebox.showerror(
            "Error",
            "Contact name already exists"
        )


# -------------------------------
# Display Contacts
# -------------------------------

def display_contacts():

    contact_list.delete(0, tk.END)


    cursor.execute(
        "SELECT * FROM contacts ORDER BY name"
    )

    records = cursor.fetchall()


    for contact in records:

        contact_list.insert(
            tk.END,
            f"{contact[0]} | {contact[1]} | {contact[2]} | {contact[3]}"
        )



# -------------------------------
# Search Contact
# Case Insensitive
# -------------------------------

def search_contact():

    name = name_entry.get().strip()


    cursor.execute(
        """
        SELECT * FROM contacts
        WHERE LOWER(name)=LOWER(?)
        """,
        (name,)
    )


    contact = cursor.fetchone()


    if contact:

        global selected_id

        selected_id = contact[0]


        name_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)


        name_entry.insert(
            0,
            contact[1]
        )

        phone_entry.insert(
            0,
            contact[2]
        )

        email_entry.insert(
            0,
            contact[3]
        )


    else:

        messagebox.showerror(
            "Not Found",
            "Contact not found"
        )



# -------------------------------
# Update Contact
# Name + Phone + Email
# -------------------------------

def update_contact():

    global selected_id


    if selected_id is None:

        messagebox.showwarning(
            "Warning",
            "Search and select contact first"
        )

        return


    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()



    cursor.execute(
        """
        UPDATE contacts

        SET name=?,
            phone=?,
            email=?

        WHERE id=?

        """,
        (
            name,
            phone,
            email,
            selected_id
        )
    )


    conn.commit()


    messagebox.showinfo(
        "Success",
        "Contact Updated Successfully"
    )


    selected_id = None

    clear_fields()

    display_contacts()



# -------------------------------
# Delete Contact
# -------------------------------

def delete_contact():

    global selected_id


    if selected_id is None:

        messagebox.showwarning(
            "Warning",
            "Search contact first"
        )

        return


    cursor.execute(
        "DELETE FROM contacts WHERE id=?",
        (selected_id,)
    )


    conn.commit()


    messagebox.showinfo(
        "Deleted",
        "Contact Deleted Successfully"
    )


    selected_id = None

    clear_fields()

    display_contacts()



# -------------------------------
# Select Contact From List
# -------------------------------

def select_contact(event):

    global selected_id


    selected = contact_list.curselection()


    if not selected:
        return


    data = contact_list.get(selected[0])


    contact_id = data.split("|")[0].strip()


    cursor.execute(
        "SELECT * FROM contacts WHERE id=?",
        (contact_id,)
    )


    contact = cursor.fetchone()


    selected_id = contact[0]


    clear_fields()


    name_entry.insert(
        0,
        contact[1]
    )


    phone_entry.insert(
        0,
        contact[2]
    )


    email_entry.insert(
        0,
        contact[3]
    )



# -------------------------------
# Clear Fields
# -------------------------------

def clear_fields():

    name_entry.delete(
        0,
        tk.END
    )

    phone_entry.delete(
        0,
        tk.END
    )

    email_entry.delete(
        0,
        tk.END
    )



# -------------------------------
# Tkinter GUI
# -------------------------------

root = tk.Tk()

root.title(
    "Contact Book - SQLite Database"
)

root.geometry(
    "700x500"
)


title = tk.Label(
    root,
    text="CONTACT BOOK",
    font=("Arial",18,"bold")
)

title.pack(
    pady=10
)



frame = tk.Frame(root)

frame.pack()



# Name

tk.Label(
    frame,
    text="Name"
).grid(
    row=0,
    column=0,
    padx=10,
    pady=5
)


name_entry = tk.Entry(
    frame,
    width=35
)

name_entry.grid(
    row=0,
    column=1
)



# Phone

tk.Label(
    frame,
    text="Mobile Number"
).grid(
    row=1,
    column=0,
    padx=10,
    pady=5
)


phone_entry = tk.Entry(
    frame,
    width=35
)

phone_entry.grid(
    row=1,
    column=1
)



# Email

tk.Label(
    frame,
    text="Email"
).grid(
    row=2,
    column=0,
    padx=10,
    pady=5
)


email_entry = tk.Entry(
    frame,
    width=35
)

email_entry.grid(
    row=2,
    column=1
)



# Buttons

button_frame = tk.Frame(root)

button_frame.pack(
    pady=10
)



tk.Button(
    button_frame,
    text="Add",
    width=12,
    command=add_contact
).grid(
    row=0,
    column=0,
    padx=5
)



tk.Button(
    button_frame,
    text="Search",
    width=12,
    command=search_contact
).grid(
    row=0,
    column=1,
    padx=5
)



tk.Button(
    button_frame,
    text="Update",
    width=12,
    command=update_contact
).grid(
    row=0,
    column=2,
    padx=5
)



tk.Button(
    button_frame,
    text="Delete",
    width=12,
    command=delete_contact
).grid(
    row=0,
    column=3,
    padx=5
)



tk.Button(
    button_frame,
    text="Clear",
    width=12,
    command=clear_fields
).grid(
    row=0,
    column=4,
    padx=5
)



# Contact List

contact_list = tk.Listbox(
    root,
    width=90,
    height=15
)

contact_list.pack(
    pady=10
)


contact_list.bind(
    "<<ListboxSelect>>",
    select_contact
)



display_contacts()


root.mainloop()


conn.close()
