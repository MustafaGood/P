"""Uppgift 5: Bestäm om ett heltal är jämnt eller udda med modulus.

Skrivet av: Mustafa Salahuddin Al-Jashaami - mual2503
"""

def main() -> None:
    try:
        number_str = input("Skriv in ett heltal: ")
        number = int(number_str)
    except ValueError:
        print("Fel: Ange ett heltal.")
        return

    if number % 2 == 0:
        print(f"{number} är ett jämnt tal")
    else:
        print(f"{number} är ett udda tal")


if __name__ == "__main__":
    main()
