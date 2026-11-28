class Plant:
    def __init__(self, name: str, height: float, _age: int) -> None:
        self.name = name
        self.initial_heigth = height
        self.height = height
        self._age = _age

    def grow(self) -> None:
        self.height += 0.8

    def age(self) -> None:
        self._age += 1

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self._age} days old")


def main() -> None:
    print("=== Plant Factory Output ===")
    plants: list[Plant] = [
        Plant("Rose", 25.0, 30),
        Plant("Oak", 200.0, 365),
        Plant("Cactus", 5.0, 90),
        Plant("Sunflower", 80.0, 45),
        Plant("Fern", 15.0, 120),
    ]

    for i in range(5):
        print("Created: ", end="")
        plants[i].show()


if __name__ == "__main__":
    main()
