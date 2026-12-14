class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age_days = age
        self._stats = Plant.Stats()

    def age(self) -> None:
        self.age_days += 1
        self._stats.age_count += 1

    def grow(self) -> None:
        self.height += 1.5
        self._stats.grow_count += 1

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age_days} days old")
        self._stats.show_count += 1
    
    class Stats:
        def __init__(self) -> None:
            self.grow_count = 0
            self.age_count = 0
            self.show_count = 0

        def display(self) -> None:
            print(
                f"Stats: {self.grow_count} grow, "
                f"{self.age_count} age, "
                f"{self.show_count} show"
                )
    
    @staticmethod
    def older_than_year(days) -> bool:
        return days > 365

    @classmethod
    def anonymous(cls) -> Plant:
        return cls("Unknown plant", 0.0, 0)

    def display_extra_stats(self):
        pass

            
class Flower(Plant):
    def __init__(self, name, height, age, color) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.bloomed = False

    def bloom(self):
        self.bloomed = True
        self.height += 0.5
    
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
        self.shade_count = 0     

    def produce_shade(self):
        print(
            f"Tree {self.name} now produces a shade "
            f"of {self.height:.1f}cm long and "
            f"{self.trunk_diameter}cm wide."
            )
        self.shade_count += 1

    def show(self):
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

    def display_extra_stats(self):
        print(f"{self.shade_count} shade")


class Seed(Flower):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age, color)
        self.seeds = 0

    def bloom(self):
        super().bloom()
        self.seeds = 42

    def show(self):
        super().show()
        print(f"Seeds: {self.seeds}")


def display_statistics(plant):
    print(f"[statistics for {plant.name}]")
    plant._stats.display()
    plant.display_extra_stats()


def main():

    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(
        "Is 30 days more than a year? ->",
        Plant.older_than_year(30)
    )
    print(
        "Is 400 days more than a year? ->",
        Plant.older_than_year(400)
    )

    print("\n=== Flower")

    rose = Flower("Rose", 15.0, 10, "red")

    rose.show()
    display_statistics(rose)

    print("[asking the rose to grow and bloom]")

    for i in range(5):
        rose.grow()
    rose.bloom()

    rose.show()
    display_statistics(rose)

    print("\n=== Tree")

    oak = Tree("Oak", 200.0, 365, 5.0)

    oak.show()
    display_statistics(oak)

    print("[asking the oak to produce shade]")

    oak.produce_shade()
    display_statistics(oak)

    print("\n=== Seed")

    sunflower = Seed(
        "Sunflower",
        80.0,
        45,
        "yellow"
    )

    sunflower.show()

    print("[make sunflower grow, age and bloom]")

    for i in range(20):
        sunflower.grow()
        sunflower.age()
    sunflower.bloom()

    sunflower.show()
    display_statistics(sunflower)

    print("\n=== Anonymous")

    unknown = Plant.anonymous()

    unknown.show()
    display_statistics(unknown)


if __name__ == "__main__":
    main()