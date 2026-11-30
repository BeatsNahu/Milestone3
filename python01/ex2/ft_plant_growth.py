class Plant:
    def __init__(self, name: str, height: float, _age: int) -> None:
        self.name = name
        self.initial_height = height
        self.height = height
        self._age = _age

    def grow(self, value: float) -> None:
        self.height += value

    def age(self, value: int) -> None:
        self._age += value

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 2)}cm, {self._age} days old")


def main() -> None:
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25.0, 30)
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow(0.8)
        rose.age(1)
        rose.show()
    print(f"Growth this week: {round(rose.height - rose.initial_height, 1)}cm")


if __name__ == "__main__":
    main()
