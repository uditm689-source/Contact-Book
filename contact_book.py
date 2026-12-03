"""
Contact Book (Phone Book)

A simple command-line contact book that lets you add, view,
search, and delete contacts. Contacts are stored in memory only.

Usage:
    python contact_book.py
"""

contacts = {}


def add_contact():
    name = input("Enter contact name: ").strip()
    phone = input("Enter phone number: ").strip()
    contacts[name] = phone
    print("Contact added successfully!")


def view_contacts():
    if not contacts:
        print("No contacts found!")
    else:
        print("\n----- Contact List -----")
        for name, phone in contacts.items():
            print(f"{name} : {phone}")


def search_contact():
    name = input("Enter name to search: ").strip()
    if name in contacts:
        print(f"{name} : {contacts[name]}")
    else:
        print("Contact not found!")


def delete_contact():
    name = input("Enter name to delete: ").strip()
    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found!")


def main():
    while True:
        print("\n----- Contact Book Menu -----")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            print("Good Bye!")
            break
        else:
            print("Invalid choice! Please enter 1-5.")


if __name__ == "__main__":
    main()
