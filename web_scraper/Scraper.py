import requests
from .Book import Book
from bs4 import BeautifulSoup
import re

class Scraper:
    def __init__(self, url):
        self.url = url

    def getHTMLContent(self):
        try:
            response = requests.get(self.url)
            response.raise_for_status() 

            html_content = response.text
            return html_content
        except requests.exceptions.HTTPError as err:
            print(f"Error fetching URL: {err}")
            
        except requests.exceptions.RequestException as e:
            print(f"Could not connect to URL: {e}")

    def scrapeFromHTML(self):
        soup = BeautifulSoup(self.getHTMLContent(), 'html.parser')
        return soup

    def getList(self):
        
        scrape = self.scrapeFromHTML()
        products_pod = scrape.find_all('article', class_='product_pod') 

        books = []

        for product_pod in products_pod:
            title = product_pod.img['alt'].strip()
            img = product_pod.img['src'].strip()
            rating = product_pod.p
            rating = rating['class'][-1].strip()
            price = product_pod.select_one("p.price_color").text.strip()[1:]
            in_stock = product_pod.select_one("p.instock").text.strip()

            book = Book(title=title, image_url=img, price=price, rating=rating, in_stock=in_stock)
            books.append(book)

        return books
    
    def getPageNumbers(self):
        scrape = self.scrapeFromHTML()
        pageLimit = scrape.select_one('ul.pager li.current').text
        pattern = r'\d+'
        page_numbers = re.findall(pattern, pageLimit)

        for number in page_numbers:
            number = int(number)
        return page_numbers

