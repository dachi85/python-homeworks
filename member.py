# მოიმპორტეთ: import random
#
# შექმენით Member კლასი:
#
# ატრიბუტები:
#
# name - წევრის სახელი
# member_id - ავტომატურად გენერირებული ID: random.randint(1000, 9999)
# __borrowed_items - ნასესხები ელემენტების სია (private, საწყისი: [])
# მეთოდები:
#
# @property - borrowed_items (დააბრუნოს სია)
# borrow_item(item) - try/except ბლოკით:
# თუ item.is_available == False → დააგდოს ValueError("ეს ელემენტი უკვე გატანილია!")
# წინააღმდეგ შემთხვევაში: დაამატოს სიაში, item.is_available = False
# return_item(item) - try/except ბლოკით:
# თუ item არ არის სიაში → დააგდოს ValueError("ეს ელემენტი არ გიგატანია!")
# წინააღმდეგ შემთხვევაში: ამოიღოს სიიდან, item.is_available = True
# @staticmethod - library_info() - დაბეჭდოს: "ბიბლიოთეკა გახსნილია 9:00-18:00"
#  __str__() - დააბრუნოს: "{name} (ID: {member_id}) - ნასესხები: {len(borrowed_items)} ელემენტი"

import random
class Member:
    def __init__(self, name):
        self.name = name
        self. member_id = random.randint(1000, 9999)
        self.__borrowed_items = []


    @property
    def borrowed_items(self):
        return self.__borrowed_items

    def borrow_item(self, item):
        try:
            if not item.is_available:
                raise ValueError("ეს ელემენტი უკვე გატანილია!")
            self.__borrowed_items.append(item)
            item.is_available = False
        except ValueError as e:
            raise e

    def return_item(self, item):
        try:
            if item not in self.__borrowed_items:
                raise ValueError("ეს ელემენტი არ გიგატანია!")
            self.__borrowed_items.remove(item)
            item.is_available = True
        except ValueError as e:
            raise e

    @staticmethod
    def library_info():
        print("ბიბლიოთეკა გახსნილია 9:00-18:00")

    def __str__(self):
        return f"{self.name} (ID: {self.member_id}) - ნასესხები: {len(self.borrowed_items)} ელემენტი"

    def __lt__(self, other):
        return len(self.borrowed_items) < len(other.borrowed_items)

    def __eq__(self, other):
        return len(self.borrowed_items) == len(other.borrowed_items)
