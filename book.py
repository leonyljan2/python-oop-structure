class Book:
    def __init__(self, title, author, publication_year):
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self.available = True 
    
    def borrow_book(self):
        if self.available:
            self.available = False
            print(f"\n✓ You have successfully borrowed '{self.title}'")
        else:
            print(f"\n✗ Sorry, '{self.title}' is currently unavailable.")
    
    def return_book(self):
        if not self.available:
            self.available = True
            print(f"\n✓ Thank you for returning '{self.title}'")
        else:
            print(f"\n✗ '{self.title}' was not borrowed.")
    
    def is_available(self):
        return self.available
    
    def display_info(self):
        status = "Available" if self.available else "Unavailable"
        print("\n" + "="*50)
        print("BOOK INFORMATION")
        print("="*50)
        print(f"Title:            {self.title}")
        print(f"Author:           {self.author}")
        print(f"Publication Year: {self.publication_year}")
        print(f"Status:           {status}")
        print("="*50)
