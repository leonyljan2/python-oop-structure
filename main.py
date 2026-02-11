from book import Book

def main():
    """Main function to run the Library Book Management System"""
    
    print("="*50)
    print("LIBRARY BOOK MANAGEMENT SYSTEM")
    print("="*50)
    
    # Get book information from user
    print("\nEnter Book Details:")
    title = input("Book Title: ")
    author = input("Author Name: ")
    publication_year = input("Publication Year: ")
    
    # Create a Book object
    book = Book(title, author, publication_year)
    
    print(f"\n✓ Book '{title}' has been added to the system!")
    
    # Main menu loop
    while True:
        print("\n" + "="*50)
        print("MENU OPTIONS")
        print("="*50)
        print("1. Display Book Information")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. Check Availability")
        print("5. Exit")
        print("="*50)
        
        choice = input("\nEnter your choice (1-5): ")
        
        if choice == "1":
            book.display_info()
        
        elif choice == "2":
            book.borrow_book()
        
        elif choice == "3":
            book.return_book()
        
        elif choice == "4":
            if book.is_available():
                print(f"\n✓ '{book.title}' is currently AVAILABLE")
            else:
                print(f"\n✗ '{book.title}' is currently UNAVAILABLE")
        
        elif choice == "5":
            print("\n" + "="*50)
            print("Thank you for using the Library Management System!")
            print("="*50)
            break
        
        else:
            print("\n✗ Invalid choice! Please enter a number between 1-5.")

if __name__ == "__main__":
    main()
