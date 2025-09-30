"""Uppgift 7: Implementera Euklides algoritm för SGD/GCD.

Skrivet av: Mustafa Salahuddin Al-Jashaami - mual2503
"""

def gcd(a: int, b: int) -> int:

    a = abs(a)
    b = abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def main() -> None:
    try:
        first = int(input("Ange första heltalet: "))
        second = int(input("Ange andra heltalet: "))
    except ValueError:
        print("Fel: Ange heltal.")
        return

    result = gcd(first, second)
    print(f"SGD({first}, {second}) = {result}")


if __name__ == "__main__":
    main()

