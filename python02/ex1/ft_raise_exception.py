def input_temperature(temp_str: str) -> int:
    temp_int = int(temp_str)
    if temp_int < 0:
        raise ValueError(f"{temp_int}°C is too cold for plants (min 0°C)")
    elif temp_int > 40:
        raise ValueError(f"{temp_int}°C is too hot for plants (max 40°C)")
    else:
        return temp_int


def check_temperature(temp_str: str) -> None:
    print(f"Input data is '{temp_str}'")
    try:
        result = input_temperature(temp_str)
    except ValueError as err:
        print(f"Caught input_temperature error: {err}")
    else:
        print(f"Temperature is now {result}°C")
    print()


def test_temperature() -> None:
    check_temperature("25")
    check_temperature("abc")
    check_temperature("100")
    check_temperature("-50")

    print("All tests completed - program didn't crash!")


def main() -> None:
    print("=== Garden Temperature Checker ===")
    print()

    test_temperature()


if __name__ == "__main__":
    main()
