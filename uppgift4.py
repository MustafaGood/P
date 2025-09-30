"""Uppgift 4: Beräkna moms (mervärdesskatt) och formatera numeriskt resultat.

Skrivet av: Mustafa Salahuddin Al-Jashaami - mual2503
"""

VAT_RATE_PERCENT: float = 25.0

def main() -> None:
    try:
        price_without_vat_str = input("Mata in pris i kr, utan moms: ")
        price_without_vat = float(price_without_vat_str)
    except ValueError:
        print("Fel: Ange ett numeriskt pris.")
        return

    vat_amount = (VAT_RATE_PERCENT / 100.0) * price_without_vat
    price_with_vat = price_without_vat + vat_amount

    print(f"Moms: {vat_amount:.2f} kr")
    print(f"Pris med moms: {price_with_vat:.2f} kr")


if __name__ == "__main__":
    main()

