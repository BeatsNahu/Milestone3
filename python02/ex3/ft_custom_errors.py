class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def check_plant() -> None:
    plant = "tomato"
    days = 42
    if days >= 31:
        raise PlantError(f"The {plant} plant is wilting!")


def check_water() -> None:
    water = 0
    if water <= 0:
        raise WaterError("Not enough water in the tank!")


def test_custom_errors() -> None:
    print("Testing PlantError...")
    try:
        check_plant()
    except PlantError as err:
        print(f"Caught PlantError: {err}")
    print()

    print("Testing WaterError...")
    try:
        check_water()
    except WaterError as err:
        print(f"Caught WaterError: {err}")
    print()

    print("Testing catching all garden errors...")
    try:
        check_plant()
    except GardenError as err:
        print(f"Caught GardenError: {err}")
    try:
        check_water()
    except GardenError as err:
        print(f"Caught GardenError: {err}")
    print()
    print("All custom error types work correctly!")


def main() -> None:
    print("=== Custom Garden Errors Demo ===")
    print()

    test_custom_errors()


if __name__ == "__main__":
    main()
