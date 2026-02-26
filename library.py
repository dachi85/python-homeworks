# ატრიბუტები:
#
# title - სათაური
# author - ავტორი
# is_available - ხელმისაწვდომია თუ არა (საწყისი: True)
# მეთოდები:
#
# abstract მეთოდი: get_info() - ინფორმაციის დაბრუნება
# abstract მეთოდი: get_type() - ელემენტის ტიპის დაბრუნება
# 1.2 მემკვიდრე კლასები (2 ქულა)
# შექმენით ორი კლასი რომლებიც მემკვიდრეობენ LibraryItem-ს:
#
# Book(LibraryItem):
#
# დამატებითი ატრიბუტი: pages (გვერდების რაოდენობა)
# get_info() - დააბრუნოს: "📖 {title} - {author} ({pages} გვ.)"
# get_type() - დააბრუნოს: "წიგნი"
# __str__() - გამოიყენოს get_info()
# Magazine(LibraryItem):
#
# დამატებითი ატრიბუტი: issue_number (ნომრის სერია)
# get_info() - დააბრუნოს: "📰 {title} - {author} (სერია #{issue_number})"
# get_type() - დააბრუნოს: "ჟურნალი"
# __str__() - გამოიყენოს get_info()
from abc import ABC, abstractmethod

class LibraryItem(ABC):
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

    @abstractmethod
    def get_info(self):
        pass

    @abstractmethod
    def get_type(self):
        pass


class Book(LibraryItem):
    def __init__(self, title, author, pages):
        super().__init__(title, author)
        self.pages = pages

    def get_info(self):
        return f"📰 {self.title} - {self.author} ({self.pages} გვ."

    def get_type(self):
        return "წიგნი"

    def __str__(self):
        return self.get_info()


class Magazine(LibraryItem):
    def __init__(self, title, author, issue_number):
        super().__init__(title, author)
        self.issue_number = issue_number

    def get_info(self):
        return f"📰 {self.title} - {self.author} (სერია #{self.issue_number})"

    def get_type(self):
        return "ჟურნალი"

    def __str__(self):
        return self.get_info()