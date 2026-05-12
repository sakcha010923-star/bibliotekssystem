class Loan:



    def __init__(self, book_title, borrower_name):



        self.book_title = book_title



        self.borrower_name = borrower_name



    def to_dict(self):



        return {



            "book_title": self.book_title,



            "borrower_name": self.borrower_name



        }