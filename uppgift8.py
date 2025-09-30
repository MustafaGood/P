"""Uppgift 8: Multiplikation genom upprepad addition.

Skrivet av: Mustafa Salahuddin Al-Jashaami - mual2503
"""

def product_by_repeated_addition(x: int, y: int) -> int:
    sign = 1
    if x < 0:
        x = -x
        sign *= -1
    if y < 0:
        y = -y
        sign *= -1

    antal = 0
    svar = 0
    while antal < x:
        svar += y
        antal += 1
    return sign * svar


def main() -> None:
    try:
        x = int(input("Ange x (heltal): "))
        y = int(input("Ange y (heltal): "))
    except ValueError:
        print("Fel: Ange heltal.")
        return

    result = product_by_repeated_addition(x, y)
    print(f"{x} * {y} = {result}")


if __name__ == "__main__":
    main()
