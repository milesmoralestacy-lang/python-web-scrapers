import csv
from bs4 import BeautifulSoup
import requests # Write your code here :-)
with open("books.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Price"])


    for page in range(1, 51):
        response = requests.get(
          f"https://books.toscrape.com/catalogue/page-{page}.html"
        )
        soup = BeautifulSoup(response.text, "html.parser")
        books = soup.find_all("article", class_="product_pod")


        for book in books:
              title = book.h3.a["title"]
              price = book.find("p", class_="price_color").text
              writer.writerow([title, price])



