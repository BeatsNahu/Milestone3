def ft_print_days(days):
    if days > 0:
        ft_print_days(days - 1)
        print(f"Day {days}")


def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    if days < 0:
        print("BAD NEGATIVE VALUE")
        return

    ft_print_days(days)
    print("Harvest time!")
