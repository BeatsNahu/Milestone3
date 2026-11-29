def ft_plot_area():
    length = int(input("Enter length: "))
    if length < 0:
        print("BAD NEGATIVE VALUE")
        return
    width = int(input("Enter width: "))
    if width < 0:
        print("BAD NEGATIVE VALUE")
        return
    print(f"Plot area: {length * width}")
