"""Uppgift 5: """
def main() -> None:
    try:
        number_str = input("Skriv in ett heltal: ")
        number = int(number_str)
    except ValueError:
        print("Fel: Ange ett heltal.")
        return

    if number % 2 == 0:
        print(f"{number} ar ett jamnt tal")
    else:
        print(f"{number} ar ett udda tal")


if __name__ == "__main__":
    main()
