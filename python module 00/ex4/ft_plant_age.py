
def ft_plant_age() -> None:
    day = int(input("Enter plant in day: "))
    if day > 60:
        print("Plant is ready to harvest!")
    else:
        print("PLant needs more time to grow.")