
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello! Docker deployment is working."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
------------------
a = 10
b = 5

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
------------------------

name = "Kruthik"

print(f"Hello, {name}!")
print("Welcome to the Python project.")
------------------------------------------
number = 10

if number % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")
    -----------------------------------------------
    number = 5
factorial = 1

for i in range(1, number + 1):
    factorial *= i

print("Factorial:", factorial)

------------------------------------------------------------

def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


print("Addition:", add(10, 20))
print("Multiplication:", multiply(5, 4))
----------------------------------------------------------
students = ["Rahul", "Kruthik", "Anil", "Suresh"]

print("Students:")

for student in students:
    print(student)

print("Total students:", len(students))

---------------------------------------
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


student = Student("Kruthik", 25)
student.display()
------------------------------------------------
import json

student = {
    "name": "Kruthik",
    "course": "DevOps",
    "status": "Active"
}

print(json.dumps(student, indent=2))
--------------------------------------------------

