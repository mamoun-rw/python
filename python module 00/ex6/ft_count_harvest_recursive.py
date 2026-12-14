
def ft_count_recursive(days: int, num: int) -> None:
    if days < 1:
        return
    print("Day", num)
    ft_count_recursive(days - 1, num + 1)


def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))
    ft_count_recursive(days, 1)