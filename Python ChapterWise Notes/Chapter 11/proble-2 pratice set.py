class animals:
    print("Animals is a Parent class")
class pets(animals):
    print("Pets class Inheriate from Animals class")
class dog(pets):
    @staticmethod
    def show():
        print("BOw Bow")

a=dog()
a.show()

