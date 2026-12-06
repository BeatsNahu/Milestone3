def input_temperature(temp_str: str) -> int:
    if int(temp_str) >= 0 and int(temp_str) <= 40:
        temp_int = int(temp_str)
        return temp_int
    else:
        raise InvalidTemperature(temp_str)


def test_temperature(temp_str: str) -> None:
    try:
        result = input_temperature(temp_str)
    except ValueError:
        print("Caught input_temperature error: "
              "invalid literal for int() with base 10: "
              f"'{temp_str}'"
              )
    else:
        print(f"Temperature is now {result}°C")


def main() -> None:
    print("=== Garden Temperature Checker ===")
    print()

    temp_str = "25"
    print(f"Input data is '{temp_str}'")
    test_temperature(temp_str)
    print()

    temp_str = "abc"
    print(f"Input data is '{temp_str}'")
    test_temperature(temp_str)
    print()

    temp_str = "100"
    print(f"Input data is '{temp_str}'")
    test_temperature(temp_str)
    print()

    temp_str = "-50"
    print(f"Input data is '{temp_str}'")
    test_temperature(temp_str)
    print()

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    main()
