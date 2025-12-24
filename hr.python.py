
class car:
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color

    def start(self):
        print(f"{self.color} {self.brand}  is moving.")
    def stop(self):
        print(f"{self.color} {self.brand}  is stopped.")

car1 =car("skoda","blue")
car2 =car("honda","red")

car2.stop()

#single level inheritance
class father:
    def bike(self):
        print("father have a bike")
class son(father):
    def iphone(self):
        print("son have a iphone")

s=son()
s.bike()
s.iphone()


#multiple inheritence
class father:
    def driving(self):
        print("father knows driving")
class mother:
    def cooking(self):
        print("mother knows cooking")
class gfather:
    def land(self):
        print("Gfather have land")
class son(father, mother, gfather):
    def dancing(self):
        print("son knows dancing")
c=son()
c.dancing()
c.cooking()
c.land()
c.driving()


#multilevel inheritence
class a:
    def land(self):
        print("grandfather veetu land")

class b(a):
    def house(self):
        print("father veetu house")
class c(b):
    def car(self):
        print("son veetu car")
class d(c):
    def bike(self):
        print("gson veetu bike")

s=d()
s.land()
s.car()
s.house()
s.bike()

#hirarchical inheritence
#one parent class many child classes
#parent classes
class shape:
    def area(self):
        print("area calculation depanda on shape")

#child class 1
class circle(shape):
    def area(self,radius):
        print("circle area:",3.14 * radius * radius)

#child class 2
class rectangle(shape):
    def area(self,length,width):
        print("rectangle area:",length * width)

#child class 3
class square(shape):
    def area(self,side):
        print("squre area:",side * side)

#objects
a=shape()
c = circle()
r = rectangle()
s = square()

a.area()
c.area(5)
r.area(4,6)
s.area(4)

#hybrid inheritence

#base class
class device:
    def power(self):
        print("device needs power to run")

#child class 1
class mobile(device):
    def feature(self):
        print("mobile can make calls and browse internet")

#child class 2
class laptop(device):
    def feature(self):
        print("laptop can be used for  work and gaming")

#child class 3
class smartdevice(mobile,laptop):
    def extra(self):
        print("smartdevice can act like both mobile and laptop")


#object creation
sd=smartdevice()
sd.power()
sd.feature()
sd.extra()

while True:print(eval(input("enter your value:")))

#defalt overloading
class Greeting():
   def Hello(self,name="user"):
    print("Hello ",{name})

g=Greeting()
g.Hello()
g.hello("hari")
g.hello("haran")

#args
class Add():
    def numbers(self,*args):
        total=sum(args)
        print("sum is",total)

d=add()
d.numbers(2,7,225,15,154,415,)
d.numbers(2,7,225,15,154,415,)


















