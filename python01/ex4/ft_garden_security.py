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

    def show(self) -> None:
        print(f"{self.name}: {self.get_height()}cm", end="")
        print(f", {self.get_age()} days old")


def main():
    print("=== Garden Security System ===")
    specimen = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    specimen.show()
    print()

    specimen.set_height(25)
    specimen.set_age(30)
    print()

    specimen.set_height(-42)
    specimen.set_age(-42)

    print()
    print("Current state: ", end="")
    specimen.show()


if __name__ == "__main__":
    main()
