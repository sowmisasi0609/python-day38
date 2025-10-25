library = {}

def add_book(book_id, title, author, copies):
    library[book_id] = {"title": title, "author": author, "copies": copies}
    print(f"✅ Book '{title}' added successfully!")

def update_book_copies(book_id, change):
    if book_id in library:
        library[book_id]["copies"] += change
        if library[book_id]["copies"] < 0:
            library[book_id]["copies"] = 0
        print(f"📖 Book '{library[book_id]['title']}' updated successfully! Copies now: {library[book_id]['copies']}")
    else:
        print("❌ Book not found!")

def remove_book(book_id):
    if book_id in library:
        removed_title = library[book_id]["title"]
        del library[book_id]
        print(f"🗑️ Book '{removed_title}' removed successfully!")
    else:
        print("❌ Book not found!")

def list_books():
    if library:
        print("\n📚 Available Books in Library:")
        for book_id, details in library.items():
            print(f"ID: {book_id}, Title: {details['title']}, Author: {details['author']}, Copies: {details['copies']}")
    else:
        print("📭 No books available in the library.")

add_book("Book001", "Python Programming", "Guido van Rossum", 5)
add_book("Book002", "Data Science Essentials", "Andrew Ng", 3)
update_book_copies("Book001", -1)  
update_book_copies("Book002", +2)  
remove_book("Book002")
list_books()
