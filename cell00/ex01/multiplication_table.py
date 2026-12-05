def main() -> None:
    try:
        num = int(input("Enter a number\n"))
    except ValueError:
        return

    for i in range(10):
        print(f"{i} x {num} = {i * num}")


if __name__ == "__main__":
    main()
