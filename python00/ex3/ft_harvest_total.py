def ft_harvest_total():
    one = int(input("Day 1 harvest: "))
    if one < 0:
        print("BAD NEGATIVE VALUE")
        return

    two = int(input("Day 2 harvest: "))
    if two < 0:
        print("BAD NEGATIVE VALUE")
        return

    three = int(input("Day 3 harvest: "))
    if three < 0:
        print("BAD NEGATIVE VALUE")
        return

    print(f"Total harvest: {one + two + three}")
