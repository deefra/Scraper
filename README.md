# Book scraper

A small Python project that scrapes books from [Books to Scrape](https://books.toscrape.com/), a site made for practicing web scraping. I'm building it to learn.

When you start it, it asks how many pages you want to scrape (1-50). After that you can search for a book by its full title and see its price and whether it's in stock. Capital letters don't matter.

## Running it

You'll need Python 3. From the project folder:

```bash
python -m venv .venv
.venv\Scripts\activate        # on macOS/Linux: source .venv/bin/activate
pip install requests beautifulsoup4
python main.py
```

## Files

- `main.py` has the menu and starts the program.
- `scrape.py` does the scraping and searching.
