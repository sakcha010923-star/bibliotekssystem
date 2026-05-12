class Book:



    def __init__(self, title, author, available=True):



        self.title = title



        self.author = author



        self.available = available



    def to_dict(self):



        return {



            "title": self.title,



            "author": self.author,



            "available": self.available



        }