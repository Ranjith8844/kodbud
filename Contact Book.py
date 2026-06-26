# Contact Book using List of Dictionaries

contacts = []

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    contact = {
        "Name": name,
        "Phone": phone,
        "Email": email
    }

    contacts.append(contact)
    print("\nContact added successfully!\n")


def view_contacts():
    if len(contacts) == 0:
        print("\nNo contacts available.\n")
    else:
        print("\n----- Contact List -----")
        for i, contact in enumerate(contacts, start=1):
            print(f"\nContact {i}")
            print("Name :", contact["Name"])
            print("Phone:", contact["Phone"])
            print("Email:", contact["Email"])


def search_contact():
    search_name = input("Enter name to search: ")

    found = False

    for contact in contacts:
        if contact["Name"].lower() == search_name.lower():
            print("\nContact Found")
            print("Name :", contact["Name"])
            print("Phone:", contact["Phone"])
            print("Email:", contact["Email"])
            found = True
            break

    if not found:
        print("\nContact not found.\n")


def delete_contact():
    delete_name = input("Enter name to delete: ")

    for contact in contacts:
        if contact["Name"].lower() == delete_name.lower():
            contacts.remove(contact)
            print("\nContact deleted successfully!\n")
            return

    print("\nContact not found.\n")


while True:
    print("\n========== CONTACT BOOK ==========")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        delete_contact()

    elif choice == "5":
        print("\nThank you for using Contact Book!")
        break

    else:
        print("\nInvalid choice! Please try again.")
        