import sys


def main() -> None:
    if len(sys.argv) > 1:
        print("none")
        return

    table = 0
    while table <= 10:
        row = f"Table de {table}:"
        multiplier = 0
        while multiplier <= 10:
            row += f" {table * multiplier}"
            multiplier += 1
        print(row)
        table += 1


if __name__ == "__main__":
    main()
