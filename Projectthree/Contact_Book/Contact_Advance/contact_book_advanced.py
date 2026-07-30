import tkinter as tk
from tkinter import messagebox, filedialog
import sqlite3
import csv
import re


# -----------------------------
# Database Setup
# -----------------------------

conn = sqlite3.connect("contacts.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS contacts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE,
    phone TEXT,
    email TEXT
)
""")

conn.commit()


selected_id = None


# -----------------------------
# Validation Functions
# -----------------------------

def validate_phone(phone):

    pattern = r"^[0-9]{10}$"

    return re.match(pattern, phone)



def validate_email(email):

    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

    return re.match(pattern, email)



# -----------------------------
# Add Contact
# -----------------------------

def add_contact():

    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()


    if not name or not phone or not email:
        messagebox.showwarning(
            "Warning",
            "Enter all details"
        )
        return


    if not validate_phone(phone):

        messagebox.showerror(
            "Error",
            "Phone number must contain 10 digits"
        )

        return


    if not validate_email(email):

        messagebox.showerror(
            "Error",
            "Invalid email format"
        )

        return


    try:

        cursor.execute(
            """
            INSERT INTO contacts(name,phone,email)
            VALUES(?,?,?)
            """,
            (name,phone,email)
        )


        conn.commit()

        messagebox.showinfo(
            "Success",
            "Contact Added"
        )


        clear_fields()
        display_contacts()


    except sqlite3.IntegrityError:

        messagebox.showerror(
            "Error",
            "Contact already exists"
        )



# -----------------------------
# Search Contact
# -----------------------------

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


        phone_entry.delete(0,tk.END)
        email_entry.delete(0,tk.END)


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



# -----------------------------
# Update Contact
# -----------------------------

def update_contact():

    global selected_id


    if selected_id is None:

        messagebox.showwarning(
            "Warning",
            "Search contact first"
        )

        return


    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()



    if not validate_phone(phone):

        messagebox.showerror(
            "Error",
            "Invalid phone number"
        )

        return



    if not validate_email(email):

        messagebox.showerror(
            "Error",
            "Invalid email"
        )

        return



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
        "Contact Updated"
    )


    selected_id=None

    clear_fields()

    display_contacts()



# -----------------------------
# Delete Contact
# -----------------------------

def delete_contact():

    global selected_id


    if selected_id is None:

        messagebox.showwarning(
            "Warning",
            "Select contact first"
        )

        return


    cursor.execute(
        "DELETE FROM contacts WHERE id=?",
        (selected_id,)
    )


    conn.commit()


    messagebox.showinfo(
        "Success",
        "Contact Deleted"
    )


    selected_id=None

    clear_fields()

    display_contacts()



# -----------------------------
# Display Sorted Contacts
# -----------------------------

def display_contacts():

    contact_list.delete(
        0,
        tk.END
    )


    cursor.execute(
        """
        SELECT * FROM contacts
        ORDER BY LOWER(name)
        """
    )


    records = cursor.fetchall()


    for contact in records:

        contact_list.insert(
            tk.END,
            f"{contact[0]} | {contact[1]} | {contact[2]} | {contact[3]}"
        )



# -----------------------------
# Select Contact
# -----------------------------

def select_contact(event):

    global selected_id


    selected = contact_list.curselection()


    if not selected:
        return


    data = contact_list.get(
        selected[0]
    )


    contact_id=data.split("|")[0].strip()


    cursor.execute(
        "SELECT * FROM contacts WHERE id=?",
        (contact_id,)
    )


    contact=cursor.fetchone()


    selected_id=contact[0]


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



# -----------------------------
# Export CSV
# -----------------------------

def export_csv():

    file=filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[
            ("CSV Files","*.csv")
        ]
    )


    if file:

        cursor.execute(
            "SELECT name,phone,email FROM contacts"
        )


        records=cursor.fetchall()


        with open(file,"w",newline="") as f:

            writer=csv.writer(f)

            writer.writerow(
                [
                    "Name",
                    "Phone",
                    "Email"
                ]
            )


            writer.writerows(records)



        messagebox.showinfo(
            "Success",
            "Contacts exported"
        )



# -----------------------------
# Import CSV
# -----------------------------

def import_csv():

    file=filedialog.askopenfilename(
        filetypes=[
            ("CSV Files","*.csv")
        ]
    )


    if file:


        with open(file,"r") as f:

            reader=csv.DictReader(f)


            for row in reader:

                try:

                    if validate_phone(row["Phone"]) and validate_email(row["Email"]):

                        cursor.execute(
                            """
                            INSERT INTO contacts
                            (name,phone,email)
                            VALUES(?,?,?)
                            """,
                            (
                                row["Name"],
                                row["Phone"],
                                row["Email"]
                            )
                        )

                except:

                    pass



        conn.commit()

        display_contacts()


        messagebox.showinfo(
            "Success",
            "Contacts imported"
        )



# -----------------------------
# Clear Fields
# -----------------------------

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



# -----------------------------
# GUI
# -----------------------------

root=tk.Tk()

root.title(
    "Advanced Contact Book"
)

root.geometry(
    "750x550"
)



tk.Label(
    root,
    text="CONTACT BOOK",
    font=("Arial",20,"bold")
).pack(
    pady=10
)



frame=tk.Frame(root)

frame.pack()



tk.Label(frame,text="Name").grid(
    row=0,
    column=0
)

name_entry=tk.Entry(
    frame,
    width=35
)

name_entry.grid(
    row=0,
    column=1
)



tk.Label(frame,text="Phone").grid(
    row=1,
    column=0
)


phone_entry=tk.Entry(
    frame,
    width=35
)

phone_entry.grid(
    row=1,
    column=1
)



tk.Label(frame,text="Email").grid(
    row=2,
    column=0
)


email_entry=tk.Entry(
    frame,
    width=35
)

email_entry.grid(
    row=2,
    column=1
)



buttons=tk.Frame(root)

buttons.pack(
    pady=10
)



tk.Button(
    buttons,
    text="Add",
    width=12,
    command=add_contact
).grid(row=0,column=0)



tk.Button(
    buttons,
    text="Search",
    width=12,
    command=search_contact
).grid(row=0,column=1)



tk.Button(
    buttons,
    text="Update",
    width=12,
    command=update_contact
).grid(row=0,column=2)



tk.Button(
    buttons,
    text="Delete",
    width=12,
    command=delete_contact
).grid(row=0,column=3)



tk.Button(
    buttons,
    text="Import CSV",
    width=12,
    command=import_csv
).grid(row=1,column=0)



tk.Button(
    buttons,
    text="Export CSV",
    width=12,
    command=export_csv
).grid(row=1,column=1)



tk.Button(
    buttons,
    text="Clear",
    width=12,
    command=clear_fields
).grid(row=1,column=2)



contact_list=tk.Listbox(
    root,
    width=95,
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
