class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self.set_height(height, False)
        self._age = 0
        self.set_age(age, False)

    def set_height(self, value: float, notify: bool = True) -> None:
        if value < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = value
            if notify:
                print(f"Height updated: {int(self.get_height())}cm")

    def set_age(self, value: int, notify: bool = True) -> None:
        if value < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = value
            if notify:
                print(f"Age updated: {self.get_age()} days")

    def get_height(self) -> float:
        return (self._height)

    def get_age(self) -> int:
        return (self._age)

    def grow(self, amount: float) -> None:
        self._height += amount

    def age(self, amount: int) -> None:
        self._age += amount

    def show(self) -> None:
        print(f"{self.name}: {round(self.get_height(), 1)}cm", end="")
        print(f", {self.get_age()} days old")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._is_bloomed: bool = False

    def bloom(self) -> None:
        self._is_bloomed = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self._is_bloomed:
            print(f" {self.name} is blooming beautifully!")
            print()
        else:
            print(f" {self.name} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"Tree {self.name} ", end="")
        print("now produces a shade of ", end="")
        print(f"{round(self.get_height(), 1)}cm ", end="")
        print(f"long and {round(self._trunk_diameter, 1)}cm wide.")
        print()

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {round(self._trunk_diameter, 1)}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str) -> None:
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def age(self, amount: int) -> None:
        super().age(amount)

    def grow(self, amount: float) -> None:
        super().grow(amount)
        self._nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {self._nutritional_value}")


def main() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    flower = Flower("Rose", 15.0, 10, "red")
    flower.show()
    flower.bloom()
    print(f"[asking the {flower.name} to bloom]")
    flower.show()

    print("=== Tree")
    tree = Tree("Oak", 200.0, 365, 5.0)
    tree.show()
    print(f"[asking the {tree.name} to produce shade]")
    tree.produce_shade()

    print("=== Vegetable")
    vegetable = Vegetable("Tomato", 5.0, 10, "April")
    vegetable.show()
    print(f"[make {vegetable.name} grow and age for 20 days]")
    for days in range(20):
        vegetable.grow(2.1)
        vegetable.age(1)
    vegetable.show()


if __name__ == "__main__":
    main()
