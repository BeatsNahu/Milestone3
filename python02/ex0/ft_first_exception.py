def input_temperature(temp_str: str) -> int:
    temp_int = int(temp_str)
    return temp_int


def test_temperature() -> None:
    temp_str = "25"
    print(f"Input data is '{temp_str}'")
    try:
        result = input_temperature(temp_str)
    except ValueError as err:
        print(f"Caught input_temperature error: {err}")
    else:
        print(f"Temperature is now {result}°C")
    print()

    temp_str = "abc"
    print(f"Input data is '{temp_str}'")
    try:
        result = input_temperature(temp_str)
    except ValueError as err:
        print(f"Caught input_temperature error: {err}")
    else:
        print(f"Temperature is now {result}°C")
    print()


def main() -> None:
    print("=== Garden Temperature ===")
    print()

    test_temperature()

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    main()
