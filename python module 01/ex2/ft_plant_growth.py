class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age_days = age

    def age(self) -> None:
        self.age_days += 1

    def grow(self) -> None:
        self.height += 0.8

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f} cm, {self.age_days} days old")


def main():
    plant = Plant("Rose", 25.0, 30)

    print("=== Garden Plant Growth ===")
    plant.show()
    plant.grow()
    plant.age()

    start_height = plant.height

    for i in range(7):
        print("=== Day", i, "===")
        plant.show()
        plant.grow()
        plant.age()
        i += 1

    print(f"Growth this week: {plant.height - start_height:.1f}cm")


if __name__ == "__main__":
    main()