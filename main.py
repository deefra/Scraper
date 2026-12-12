from scrape import scrape_pages, search_by_title

running = True

def ask_page_count():
      while True:
          answer = input("How many pages do you want to scrape? (1-50): ").strip()
          if answer.isdigit() and 1 <= int(answer) <= 50:
              return int(answer)
          print("Please enter a number from 1 to 50.")

def print_menu():
      print()
      print("=" * 30)
      print("BOOK SEARCH".center(30))
      print("=" * 30)
      print("1. Search for a book")
      print("2. Quit")

def print_results(results):
    if not results:
        print("\nNo book found with that title.")
        return
    
    for book in results:
          print()
          print(f"Title: {book['title']}")
          print(f"Price: {book['price']}")
          print(f"Stock: {book['stock']}")

scrape_pages(ask_page_count())

while running:
      print_menu()
      choice = input("Choose an option: ").strip()

      if choice == "1":
          title = input("Book name: ").strip()
          print_results(search_by_title(title))
      elif choice == "2":
          print("Goodbye!")
          running = False
      else:
          print("Please enter 1 or 2.")