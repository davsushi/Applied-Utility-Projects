import ast

class Book:
    def __init__(self,title,author,genre,status):
        self.title=title
        self.author=author
        self.genre=genre
        self.status=status

    def __str__(self):
        return(f"Title: {self.title}\nAuthor: {self.author}\nGenre: {self.genre}\nStatus: {self.status}\n"+'-'.center(80, '-')+"\n")
    
    def convert_to_tuple(self):
        return (self.title,self.author,self.genre,self.status)
    

raw_book_list = []
book_list = []


# Read from file and populate raw_book_list, then load that into portfolio appropriately later
try:
    with open("plibrec.txt", "r") as f:
        for entry in f:
            entry = entry.strip()  # Remove leading/trailing whitespaces and newline
            if not entry:
                continue
            tup = ast.literal_eval(entry)  # Safely convert string to Python tuple
            raw_book_list.append(tup)
except Exception:
    print("Error occurred in reading records")            


# Convert tuples to Book objects
def convert_to_book():
    global raw_book_list, book_list
    for x in raw_book_list:
        b = Book(*x)  # *x unpacks tuple elements into title, author, genre, status
        book_list.append(b)

convert_to_book()


def entry():
    valid_status = {"read", "unread", "incomplete"}
    while True:
        title = input("Enter title: ").strip()     # Strip whitespace from input
        author = input("Enter author: ").strip()
        genre = input("Enter genre: ").strip()
        status = input("Enter status (read/unread/incomplete): ").strip().lower()

        if not author or not genre or not title:
            print("Title, author, and genre cannot be empty. Please try again.")
            continue

        if status not in valid_status:
            print("Status must be one of: read, unread, incomplete. Please try again.")
            continue

        break

    b = Book(title, author, genre, status)
    global book_list
    book_list.append(b)


def display_all():
    global book_list
    # Sort book_list alphabetically by title (case-insensitive)
    sorted_books = sorted(book_list, key=lambda b: b.title.lower())  # .lower() ensures consistent alphabetical sorting
    for b in sorted_books:
        print(b)


def search_title():
    title = input("Enter title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return

    global book_list
    found = False
    for b in book_list:
        if b.title.lower() == title.lower():
            print(b)
            found = True
            
    if not found:
        print("No such book exists in the database")


def search_author():
    author = input("Enter author: ").strip()
    if not author:
        print("Author cannot be empty.")
        return

    global book_list
    found = False
    for b in book_list:
        if b.author.lower() == author.lower():
            print(b)
            found = True

    if not found:
        print("No books by this author exist in the database")


def delete_book():
    title = input("Enter title of book to delete: ").strip()
    global book_list
    for i, b in enumerate(book_list):
        if b.title.lower() == title.lower():
            del book_list[i]
            print(f"Deleted book '{title}'.")
            return
    print("No such book exists to delete.")


def update_status():
    title = input("Enter title of book to update: ").strip()
    status = input("Enter new status (read/unread/incomplete): ").strip().lower()
    valid_status = {"read", "unread", "incomplete"}
    if status not in valid_status:
        print("Invalid status.")
        return

    global book_list
    for b in book_list:
        if b.title.lower() == title.lower():
            b.status = status
            print(f"Updated status of '{title}' to '{status}'.")
            return
    print("No such book exists to update.")


def save_records():
    try:
        with open("plibrec.txt", "w") as f:  # overwrite file
            for b in book_list:
                f.write(str(b.convert_to_tuple()) + "\n")
        print("Records saved.")
    except Exception:
        print("Error occurred in writing records")


def menu():
    while True:
        print("\n1. Add Book\n2. Display All\n3. Search by Title\n4. Search by Author\n5. Delete Book\n6. Update Status\n7. Save & Exit\n")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            entry()
        elif choice == "2":
            display_all()
        elif choice == "3":
            search_title()
        elif choice == "4":
            search_author()
        elif choice == "5":
            delete_book()
        elif choice == "6":
            update_status()
        elif choice == "7":
            save_records()
            break
        else:
            print("Invalid choice. Try again.")

menu()