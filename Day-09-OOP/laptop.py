class Laptop:
    def __init__ (self,Brand,Processor,RAM):
        self.Brand = Brand
        self.Processor = Processor
        self.RAM = RAM
    def display(self):
        print("Laptop Brand: ", self.Brand)
        print("Laptop Processor: ", self.Processor)
        print("Laptop RAM: ", self.RAM)
Laptop1 = Laptop("Dell", "i7", "16GB")
Laptop1.display()