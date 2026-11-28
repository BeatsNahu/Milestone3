def show(name: str, heigth: int, age: int) -> None:
    print(f"Plant: {name}")
    print(f"Heigth : {heigth}cm")
    print(f"Age: {age} days")


def main():
    print("=== Welcome to My Garden ===")
    name = "Rose"
    height = 25
    age = 30
    show(name, height, age)
    print()
    print("=== End of Program ===")


if __name__ == "__main__":
    main()
