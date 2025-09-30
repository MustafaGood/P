"""Uppgift 1: demonstration av olika sätt att skriva ut text i Python.

Skrivet av: Mustafa Salahuddin Al-Jashaami - mual2503
"""

def main():
    # 1. Enkel utskrift med automatisk radbrytning
    print("Hello World")

    # 2. Med \n i strängen (ger en tom rad efter texten)
    print("Hello World\n")

    # 3. Flera strängar
    print("Hello Earth", " and Mars too.")
    print("Hello Earth" + " and Mars too.")

    # 4. Delat över två rader (intilliggande strängar klistras ihop)
    print(
        "Hello Earth"
        " and Mars too."
    )

    # 5. Två separata utskrifter
    print("Hello Earth")
    print(" and Mars too.")

    # 6. Tom rad före utskrift
    print()
    print("Hello World")

    # 7. Svenska tecken
    print("åäö ÅÄÖ")

    # 8. Flera radbrytningar och tabbar
    print("\n\n\n\n\tEmpty\n\taround\n\n\n\n\n")

    # 9. Utskrift av ett uttryck
    print(2 + 3)

    # 10. Blanda text och uttryck
    print("2+3 =", 2 + 3)


if __name__ == "__main__":
    main()
