books = []

try:
    num_books = int(input("Enter number of books to add: "))
except ValueError:
    num_books = 0

for _ in range(num_books):
    title = str(input("Enter title: "))
    author = str(input("Enter author: "))
    status = input("Enter status (available/borrowed): ").lower()
    books.append({"title": title, "author": author, "status": status})

print("\nLibrary Books:")
for book in books:
    print(f"{book['title']} by {book['author']} - {book['status']}")

borrow_title = input("\nEnter title to borrow: ")
found_to_borrow = False
for book in books:
    if book["title"] == borrow_title:
        found_to_borrow = True
        if book["status"] == "available":
            book["status"] = "borrowed"
            print(f"Successfully borrowed {borrow_title}")
        else:
            print("Error: Book is already borrowed.")
if not found_to_borrow:
    print("Error: Book does not exist.")

return_title = input("\nEnter title to return: ")
found_to_return = False
for book in books:
    if book["title"] == return_title:
        found_to_return = True
        book["status"] = "available"
        print(f"Successfully returned {return_title}")
if not found_to_return:
    print("Error: Cannot return a book not in the system.")

print("\nUpdated Library Books:")
for book in books:
    print(f"{book['title']} by {book['author']} - {book['status']}")