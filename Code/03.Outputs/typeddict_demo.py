from typing import TypedDict

class Person(TypedDict):
    name: str
    age: int

new_person: Person = {'name':'ali', 'age': 123}
print(new_person)