"""Uppgift 6: Öva while-loop och kontroll av loopvariabler.

Skrivet av: Mustafa Salahuddin Al-Jashaami - mual2503
"""

def main() -> None:
    i = 0
    while i < 10:
        print(i, end=", ")
        i += 1

    print()
    print(f"Efter loopen är i = {i}")


if __name__ == "__main__":
    main()
