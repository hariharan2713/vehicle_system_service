

# duck typing
class Cat():
    def speak(self):
        print("cat sound")
class Dog():
    def speak(self):
        print("dog sound")
class Common():
    def person(self ,name):
        name.speak() c= common()

a = cat()
b = dog()
c.person(a)
c.person(b)


# **kwargs
class person():
    def library(self, **kwargs):
        print(kwargs)


p = person()
p.library()
p.library(name="hari", age=20)
p.library(department="python", college="paavai")


# for type
class person():
    def library(self, **kwargs):
        for key, value in kwargs.items():
            print(f"{key}={value}")


p = person()
p.library()
p.library(name="hari", age=20)
p.library(department="python", college="paavai")


# operator overloading
class book:
    def __init__(self, pages):
        self.pages = pages

    def __add__(self, other):
        return self.pages + other.pages


b1 = book(3000)
b2 = book(400)
print(b1 + b2)


# division
class book:
    def __init__(self, pages):
        self.pages = pages

    def __truediv__(self, other):
        return self.pages / other.pages


b1 = book(3000)
b2 = book(400)
print(b1 / b2)


# subtraction

class book:
    def __init__(self, pages):
        self.pages = pages

    def __sub__(self, other):
        return self.pages - other.pages


b1 = book(3000)
b2 = book(400)
print(b1 - b2)


# multiplication
class book:
    def __init__(self, pages):
        self.pages = pages

    def __mul__(self, other):
        return self.pages * other.pages


b1 = book(3000)
b2 = book(400)
print(b1 * b2)


# overriding
class Employee:
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary


class Developer(Employee):
    def calculate_salary(self):
        return self.base_salary + 20000


class manager(Employee):
    def calculate_salary(self):
        return self.base_salary + 50000


dev = Developer(name="hari", base_salary=20000)
mgr = manager(name="sandy", base_salary=50000)
dv = Developer(name="abi", base_salary=70000)

print(dev.name, "salary:", dev.calculate_salary())
print(mgr.name, "salary:", mgr.calculate_salary())
print(dv.name, "salary:", dv.calculate_salary())


class College:
    def __init__(self, name, dept):
        self.name = name
        self.dept = dept


class Teacher(College):


#exception handling
def checkout():
    try:
        cart_total = 3000
        payment = int(input("enter payment amount:"))

        if payment < 0:
            raise ValueError("payment cannot be negative.")

        elif payment < cart_total:
            raise ValueError("insufficient payment.")

        elif payment > 10000:
            raise ValueError("payment cannot be greater than 10000.")

    except ValueError as e:
       print("error",e)

    else:
        change=payment-cart_total
        print(f"payment succesful.change returned: {change}")

    finally:
        print("thank you for shopping with us...............")













