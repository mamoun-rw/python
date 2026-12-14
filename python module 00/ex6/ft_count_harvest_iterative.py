

def ft_count_harvest_iterative() -> None:
    day = int(input("Days until harvest: "))
    if day < 1:
        return
    i = 1
    while i <= day:
        print("Day", i)
        i += 1