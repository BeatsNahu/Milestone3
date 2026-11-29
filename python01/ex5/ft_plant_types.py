class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0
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

    def grow(self) -> None:
        self.height += 0.8

    def age(self) -> None:
        self._age += 1

    def show(self) -> None:
        print(f"{self.name}: {self.get_height()}cm", end="")
        print(f", {self.get_age()} days old")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._is_bloomed: bool = False

    def bloom(self, notify: bool = True) -> None:
        if notify == False:
            print(f"{self.name} has not bloomed yet")
            print("[asking the rose to bloom]")
        else:
            print("Rose is blooming beautifully!")
            print()
        
    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int, 
            trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print("[asking the oak to produce shade]")
        print(f"Tree {self.name}", end="")
        print(f"now produces a shade of ", end="")
        print(f"{round(super()._get_height, 1)}cm ", end="")
        print(f"long and {round(selt._trunk_diameter, 1)}cm wide.")
        print()

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {round(self._trunk_diameter, 1)}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, 
            harvest_season: str, nutritional_value: int) -> None:
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def show(self) -> None:
        super().show()
        print(f"Haverst season: {self._harvest_season}")
        print(f"Nutritional value: {self._nutritional_value}")


def main():
    print("=== Garden Plant Types ===")
    print("=== Flower")
    flower = flower("Rose", 15.0, 10)
    flower.show()
    flower.bloom(False)
    flower.show()
    flower.bloom()

    print("=== Tree")

    print("=== Vegetable")


if __name__ == "__main__":
    main()
