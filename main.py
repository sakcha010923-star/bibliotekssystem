import json



from book import Book



from borrower import Borrower



from loan import Loan



books = []



borrowers = []



loans = []



def save_books():



    with open("books.json", "w") as file:



        json.dump([book.to_dict() for book in books], file, indent=4)



def add_book():



    title = input("Enter book title: ")



    author = input("Enter author name: ")



    new_book = Book(title, author)



    books.append(new_book)



    save_books()



    print("Book added successfully!")



def show_books():



    if not books:



        print("No books found.")



    else:



        for book in books:



            print(f"{book.title} by {book.author}")



while True:



    print("\n--- Library System ---")



    print("1. Add Book")



    print("2. Show Books")



    print("3. Exit")



    choice = input("Choose an option: ")



    try:



        if choice == "1":



            add_book()



        elif choice == "2":



            show_books()



        elif choice == "3":



            print("Program ended.")



            break



        else:



            print("Invalid choice.")



    except Exception as e:



        print("An error occurred:", e)