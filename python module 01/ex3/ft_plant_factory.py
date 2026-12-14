class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.day = age

    def age(self) -> None:
        self.day += 1

    def grow(self) -> None:
        self.height += 0.8

    def show(self) -> None:
        print(f"Created: {self.name}: {self.height:.1f}cm, {self.day} day old")


def main():

    plants = [
        Plant("Rose", 25, 30),
        Plant("Oak", 200, 365),
        Plant("Cactus", 5, 90),
        Plant("Sunflower", 80, 45),
        Plant("Fern", 15, 120),
    ]

    print("=== Plant Factory Output ===")

    for plant in plants:
        plant.show()   


if __name__ == "__main__":
    main()