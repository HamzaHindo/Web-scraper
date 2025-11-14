class Book:
    def __init__(self, title, rating, price, image_url, in_stock):
        self.title = title
        self.rating = rating
        self.image_url = image_url
        self.price = price
        self.in_stock = in_stock
    def print(self):
        print(f"""
📚 ------------------------ 📚
Title:       {self.title}
Rating:      {self.rating} Stars
Image URL:   {self.image_url}
Price:       {self.price}
Stock:       {self.in_stock}
------------------------
""")