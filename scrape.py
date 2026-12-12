import requests 
from bs4 import BeautifulSoup

base_url = "https://books.toscrape.com/"
max_page_number = 1

# build the page url, a page url looks like this "https://books.toscrape.com/catalogue/page-1.html"
def get_page_url(page):
    page_url = f"catalogue/page-{page}.html"
    return base_url + page_url

# scrape all listed books (Books are stored in a article tag with the classname "product_pod")
def scrape_all_pages():
    books = []

    for page_number in range(1, max_page_number + 1):
        page = requests.get(get_page_url(page_number))
        soup = BeautifulSoup(page.text, 'html.parser')

        for book_card in soup.find_all("article", class_="product_pod"):
            book_name = book_card.h3.a["title"]
            book_price = book_card.find("p", class_="price_color").get_text(strip=True)
            book_in_stock = book_card.find("p", class_="instock availability").get_text(strip=True)
            books.append({book_name, book_price, book_in_stock})


scrape_all_pages()