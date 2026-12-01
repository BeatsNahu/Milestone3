class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self.set_height(height, False)
        self._age = 0
        self.set_age(age, False)
        self._stats = self.Statistics()

    @staticmethod
    def check_year(days: int) -> bool:
        return days > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    class Statistics:
        def __init__(self) -> None:
            self._grow_calls: int = 0
            self._age_calls: int = 0
            self._show_calls: int = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def display(self) -> None:
            print(
                f"Stats: {self._grow_calls} grow, "
                f"{self._age_calls} age, "
                f"{self._show_calls} show"
            )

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

    def grow(self, amount: float = 0.8) -> None:
        self._height += amount
        self._stats.record_grow()

    def age(self, amount: int = 1) -> None:
        self._age += amount
        self._stats.record_age()

    def show(self) -> None:
        print(f"{self.name}: {round(self.get_height(), 1)}cm", end="")
        print(f", {self.get_age()} days old")
        self._stats.record_show()

    def display_stats(self) -> None:
        self._stats.display()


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
        else:
            print(f" {self.name} has not bloomed yet")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self._seed = 0

    def bloom(self) -> None:
        super().bloom()
        self._seed = 42

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self._seed}")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter
        self._produce_shade = 0

    def produce_shade(self) -> None:
        print(
            f"Tree {self.name} now produces a shade of "
            f"{round(self.get_height(), 1)}cm "
            f"long and {round(self._trunk_diameter, 1)}cm wide."
        )
        self._produce_shade += 1

    def display_stats(self) -> None:
        super().display_stats()
        print(f" {self._produce_shade} shade")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {round(self._trunk_diameter, 1)}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str) -> None:
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def age(self, amount: int = 1) -> None:
        super().age(amount)
        self._nutritional_value += 1

    def grow(self, amount: float = 0.8) -> None:
        super().grow(amount)
        self._nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {self._nutritional_value}")


def show(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.display_stats()


def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    days = 30
    print(f"Is {days} days more than a year? -> {Plant.check_year(days)}")
    days = 400
    print(f"Is {days} days more than a year? -> {Plant.check_year(days)}")
    print()

    print("=== Flower")
    flower = Flower("Rose", 15.0, 10, "red")
    flower.show()
    show(flower)
    print(f"[asking the {flower.name} to grown and bloom]")
    flower.grow(8.0)
    flower.bloom()
    flower.show()
    show(flower)
    print()

    print("=== Tree")
    tree = Tree("Oak", 200.0, 365, 5.0)
    tree.show()
    show(tree)
    print(f"[asking the {tree.name} to produce shade]")
    tree.produce_shade()
    show(tree)
    print()

    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print(f"[make {sunflower.name} grow, age and bloom]")
    sunflower.grow(30.0)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    show(sunflower)
    print()

    print("=== Anonymous")
    anonymous = Plant.create_anonymous()
    anonymous.show()
    show(anonymous)


if __name__ == "__main__":
    main()
