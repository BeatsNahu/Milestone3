import math


def parser() -> tuple(float):
    user_input: list(float) = ()
    user_input = input("Enter new coordinates as floats in format 'x,y,z': ")


def get_player_pos():
    print("Get a first set of coordinates")
    first = tuple(float)
    while len(first) != 3:
        try:
            first = parser()
        except Error as err:
            print(f"{err}")

    print("Get a second set of coordinates")
    second = tuple(float)
    while len(second) != 3:
        try:
            second = parser()
        except Error as err:
            print(f"{err}")
    distance = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
    print(f"Distance between the 2 sets of coordinates: {distance}")

def main() -> None:
    print("=== Game Coordinate System ===")
    print()


if __name__ == "__main__":
    main()
