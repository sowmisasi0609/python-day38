contacts = {}
def add_contact(name, phone, email):
    contacts[name] = {"phone": phone, "email": email}
    print(f"✅ Contact '{name}' added successfully!")

def update_contact(name, key, value):
    if name in contacts:
        contacts[name][key] = value
        print(f" Contact '{name}' updated successfully!")
    else:
        print(" Contact not found!")

def delete_contact(name):
    if name in contacts:
        del contacts[name]
        print(f" Contact '{name}' deleted successfully!")
    else:
        print(" Contact not found!")

def search_contact(name):
    if name in contacts:
        print(f"\n Contact Found:\nName: {name}\nPhone: {contacts[name]['phone']}\nEmail: {contacts[name]['email']}")
    else:
        print(" Contact not found!")

def display_contacts():
    if contacts:
        print("\n📒 All Contacts:")
        for name, details in contacts.items():
            print(f"Name: {name}, Phone: {details['phone']}, Email: {details['email']}")
    else:
        print(" No contacts available.")

# ---- Sample Execution ----
add_contact("Anu", "9876543210", "anu@example.com")
add_contact("Banu", "9123456789", "banu@example.com")
update_contact("Anu", "phone", "9999999999")
search_contact("Banu")
delete_contact("Anu")
display_contacts()
