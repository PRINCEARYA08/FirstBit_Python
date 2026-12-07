class Ageerror(Exception):
    def __init__(self, age):
        self.age = age
    def __str__(self):
        return f"Your age {self.age} is invalid for voting."