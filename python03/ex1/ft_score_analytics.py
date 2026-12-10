import sys


def parser(args: list[str]) -> list[int]:
    arguments: list[int] = []
    index = 1
    while index < len(args):
        try:
            arguments.append(int(args[index]))
        except ValueError:
            print(f"Invalid parameter: '{args[index]}'")
        index += 1
    return arguments


def show_stats(scores: list[int]) -> None:
    print(f"Scores processed: {scores}")
    print(f"Total players: {len(scores)}")
    print(f"Total score: {sum(scores)}")
    print(f"Average score: {sum(scores) / len(scores)}")
    print(f"High score: {max(scores)}")
    print(f"Low score: {min(scores)}")
    print(f"Score range: {max(scores) - min(scores)}")


def main() -> None:
    print("=== Player Score Analytics ===")

    scores: list[int] = parser(sys.argv)
    if len(scores) == 0:
        print(
              "No scores provided. "
              f"Usage: python3 {sys.argv[0]} <score1> <score2> ..."
             )
    else:
        show_stats(scores)


if __name__ == "__main__":
    main()
