class Animal:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def make_sound(self, sound):
        print(f"Tovush: {sound}")

class Toy:
    def play(self):
        print(f"Oddiy method")

class Zoo:
    def test_sound(self, animal, sound):
        if hasattr(animal, "sound"):
            animal.sound()

        else:
            print(f"sound methodi topilmadi!")


a1 = Animal("Kuchuk", "Jigarrang")
t1 = Toy()

zoo = Zoo()
zoo.test_sound(a1, "vov - vov")
a1.make_sound("vov - vov")
zoo.test_sound(a1, "vov - vov")
