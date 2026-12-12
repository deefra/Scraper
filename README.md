# Book scraper

A small Python script that scrapes books from [Books to Scrape](https://books.toscrape.com/), a site made for practicing web scraping.

It's a work in progress. Right now it goes through the first page and collects each book's title, price and availability. It doesn't print or save anything yet, so running it won't show any output.

## Running it

You'll need Python 3. From the project folder:

```bash
python -m venv .venv
.venv\Scripts\activate        # on macOS/Linux: source .venv/bin/activate
pip install requests beautifulsoup4
python scrape.py
```

If you want to scrape more than one page, change `max_page_number` at the top of `scrape.py`.
