class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age_days = age

    def age(self) -> None:
        self.age_days += 1

    def grow(self) -> None:
        self.height += 2.1

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age_days} days old")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.bloomed = False

    def bloom(self):
        self.bloomed = True
    
    def show(self):
        super().show()
        print(f"Color: {self.color}")
        if self.bloomed:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter      

    def produce_shade(self):
        print(
            f"Tree {self.name} now produces a shade "
            f"of {self.height:.1f}cm long and "
            f"{self.trunk_diameter}cm wide."
            )

    def show(self):
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(self, name, height, age, harvest_season):
        super().__init__(name, height, age)
        self.nutritional_value = 0
        self.harvest_season = harvest_season

    def age(self):
        super().age()
        self.nutritional_value += 1

    def show(self):
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")


def main():
    print("=== Garden Plant Types ===\n=== Flower")

    flower = Flower("Rose", 15, 10, "red")
    flower.show()
    print("[asking the rose to bloom]")
    flower.bloom()
    flower.show()

    tree = Tree("Oak", 200, 365, 5)
    print("\n=== Tree")

    tree.show()
    print("[asking the oak to produce shade]")
    tree.produce_shade()

    vegetable = Vegetable("Tomato", 5, 10, "April")
    print("\n=== Vegetable")

    vegetable.show()
    print("[make tomato grow and age for 20 days]")

    for _ in range(20):
        vegetable.age()
        vegetable.grow()

    vegetable.show()


if __name__ == "__main__":
    main()