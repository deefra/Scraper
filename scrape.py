import requests 
from bs4 import BeautifulSoup

base_url = "https://books.toscrape.com/"
books = []

# build the page url, a page url looks like this "https://books.toscrape.com/catalogue/page-1.html"
def get_page_url(page):
    page_url = f"catalogue/page-{page}.html"
    return base_url + page_url

# scrape all listed books (Books are stored in a <article> tag with the classname "product_pod")
def scrape_pages(max_page_number):
    print("Loading books...")
    
    for page_number in range(1, max_page_number + 1):
        print(f"{page_number / max_page_number * 100:.0f}%") # Calculate how much progress one page is of 100% and display a percentage on each iteration
        page = requests.get(get_page_url(page_number))
        soup = BeautifulSoup(page.content, 'html.parser')
        
        for book_card in soup.find_all("article", class_="product_pod"):
            book_name = book_card.h3.a["title"]
            book_price = book_card.find("p", class_="price_color").get_text(strip=True)
            book_in_stock = book_card.find("p", class_="instock availability").get_text(strip=True)
            books.append({"title": book_name,"price" : book_price,"stock" : book_in_stock})

def search_by_title(title):
    matching_books = []
    for book in books:
        if book["title"].lower() == title.lower():
            matching_books.append(book)
    return matching_books
