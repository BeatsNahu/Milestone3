import sys


def main() -> None:
    print("=== Command Quest ===")
    if sys.argv:
        print(f"Program name: {sys.argv[0]}")
    if len(sys.argv) > 1:
        print(f"Arguments received: {len(sys.argv) - 1}")
        index = 1
        while index < len(sys.argv):
            print(f"Argument {index}: {sys.argv[index]}")
            index += 1
    else:
        print("No arguments provided!")
    print(f"Total arguments: {len(sys.argv)}")


if __name__ == "__main__":
    main()
