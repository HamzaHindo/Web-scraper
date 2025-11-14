from web_scraper.Scraper import Scraper
from web_scraper.Book import Book
from util import getInput, getRangeInput
import sys

next_page = 1
list_number = 1
first_run = True
min_page = 0
max_page = 0

while True:
    try:
        # Until sys.exit()
        books = []
        scraper = Scraper(f"https://books.toscrape.com/catalogue/page-{list_number}.html")
        if not first_run:
            books = scraper.getList()
            for book in books:
                book.print()
        if first_run:
            page_numbers = scraper.getPageNumbers()
            min_page = page_numbers[0]
            max_page = page_numbers[1]
        list_number = next_page
        choice = getInput([f"Get Next Page #{next_page}", f"Get a spacific page {min_page} - {max_page}"])
        if choice == 1:
            next_page+=1
        elif choice == 2:
            choice = getRangeInput("Page:", min_val=min_page, max_val=max_page)
            list_number = choice
        elif choice == 0:
            sys.exit("Good Bye!")
        first_run = False
    except KeyboardInterrupt:
        sys.exit("Good bye!")