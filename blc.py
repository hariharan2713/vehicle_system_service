
#object
class laptop:
    def __init__(self, processor, ram ,price):

        self.processor = processor
        self.ram = ram
        self.price = price

    def hp(self):
        print(f"the hp laptop is {self.processor} {self.ram} {self.price}")
    def dell(self):
        print(f"the dell laptop is {self.processor} {self.ram} {self.price}")
    def lenova(self):
        print(f"the lenova laptop is {self.processor} {self.ram} {self.price}")
laptop1=laptop("windows i3 processor","8gb","80,000 rs")
laptop2=laptop("windows i5 processor","6gb ram","60,000 rs")
laptop3=laptop("windows i7 processor","4gb ram","40,000 rs")
laptop1.hp()
laptop2.dell()
laptop3.lenova()




