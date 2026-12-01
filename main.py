import argparse


def fibonacci(n):
    if n < 0:
        raise ValueError("n має бути невід’ємним")

    current, following = 0, 1
    for _ in range(n):
        current, following = following, current + following

    return current


def main():
    parser = argparse.ArgumentParser(description="Обчислення числа Фібоначчі")
    parser.add_argument("n", type=int, nargs="?", help="Індекс числа Фібоначчі")
    args = parser.parse_args()

    if args.n is not None:
        print(f"Число Фібоначчі для n={args.n}: {fibonacci(args.n)}")
        return

    while True:
        value = input("Введи n (Enter без числа — вихід): ").strip()
        if not value:
            break

        try:
            print(fibonacci(int(value)))
        except ValueError as error:
            print(f"Помилка: {error}")


if __name__ == "__main__":
    main()