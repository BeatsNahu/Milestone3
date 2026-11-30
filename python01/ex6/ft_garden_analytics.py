class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self.set_height(height, False)
        self._age = 0
        self.set_age(age, False)

    @staticmethod
    def check_age(days: int) -> bool:
        return days > 365

    @classmethod
    def create_anonymous(self) -> None:
        self.name = "Anonymous"
        self._height = self.set_height(0.0, False)
        self._age = self.set_age(0, False)

    class Stadistics:
        def __init__(self):
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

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


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._seed = 0

    def show(self) -> None:
        super().show()
        print(f"Seed: {self._seed}")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(
            f"Tree {self.name} "
            "now produces a shade of "
            f"{round(self.get_height(), 1)}cm "
            f"long and {round(self._trunk_diameter, 1)}cm wide."
        )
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


def show() -> None:
    print(f"stadistics for {super().self.name}")
    print(f"Stats: {self._grow_calls} grow, ", end="")
    print(f"{self._age_calls} age, ", end="")
    print(f"{self._show_calls} show")


def main() -> None:
    print("=== Garden stadistics ===")
    print("=== Check year-old")
    days = 30
    print(f"Is {days} more than a year? -> {Plant.check_year(days)}")
    days = 400
    print(f"is {days} more than a year? -> {Plant.check_year(days)}")
    print()

    print("=== Flower")
    flower = Flower("Rose", 15.0, 10, "red")
    flower.show()
    print(f"[asking the {flower.name} to bloom]")
    flower.bloom()
    flower.show()

    print("=== Tree")
    tree = Tree("Oak", 200.0, 365, 5.0)
    tree.show()
    print(f"[asking the {tree.name} to produce shade]")
    tree.produce_shade()

    print("=== Seed")
    sunflower = Flower("Sunflower", 80.0, 45, "Yellow")
    sunflower.show()
    print(f"[make {sunflower.name} grow, age and bloom]")
    sunflower.bloom()
    sunflower.show()

    print("=== Anonymous")
    anonymous = Plant.Anonymous()
    anonymous.show()


if __name__ == "__main__":
    main()
