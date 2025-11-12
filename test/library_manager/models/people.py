class Person:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def __str__(self):
        return f"{self.name} ({self.email})"

class Author(Person):
    def __init__(self, name, email, bio):
        super().__init__(name, email)
        self.bio = bio

    def __repr__(self):
        return f"Author(name={self.name}, email={self.email})"

class Reader(Person):
    def __init__(self, name, email, card_number):
        super().__init__(name, email)
        self.card_number = card_number

class PremiumReader(Reader):
    def __init__(self, name, email, card_number, bonus_points=0):
        super().__init__(name, email, card_number)
        self.bonus_points = bonus_points
