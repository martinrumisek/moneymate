from tracker import FinanceTracker, Transaction, CATEGORIES
from storage import save_data, load_data, delete_data


def print_header(title: str) -> None:
    """Vytiskne formátovaný nadpis sekce."""
    print("\n" + "=" * 45)
    print(f"  {title}")
    print("=" * 45)


def print_transaction_list(transactions: list) -> None:

    if not transactions:
        print("  Žádné transakce nenalezeny.")
        return
    for i, t in enumerate(transactions, 1):
        prefix = "[+]" if t.is_income() else "[-]"
        print(f"  {i:2}. {prefix} {t}")


def show_summary(tracker: FinanceTracker) -> None:
    print_header("Finanční přehled")
    print(f"  Příjmy celkem :  {tracker.get_total_income():>10.2f} Kč")
    print(f"  Výdaje celkem :  {tracker.get_total_expenses():>10.2f} Kč")
    balance = tracker.get_balance()
    sign = "[+]" if balance >= 0 else "[-]"
    print(f"  Zůstatek      :  {balance:>10.2f} Kč  {sign}")

    biggest = tracker.get_largest_expense()
    if biggest:
        print(f"\n  Největší výdaj: {biggest.amount:.2f} Kč ({biggest.description})")

    print("\n  --- Přehled dle kategorií ---")
    summary = tracker.get_summary_by_category()
    for cat, total in sorted(summary.items(), key=lambda x: x[1]):
        bar = "█" * min(int(abs(total) / 200), 20)
        print(f"  {cat:<12} {total:>10.2f} Kč  {bar}")


def add_transaction_interactive(tracker: FinanceTracker) -> None:

    print_header("Přidat transakci")
    try:
        typ = input("  Typ (1 = příjem, 2 = výdaj): ").strip()
        if typ not in ("1", "2"):
            print("  Chyba: neplatna volba.")
            return

        amount = float(input("  Částka (Kč): ").strip())
        if amount <= 0:
            print("  Chyba: castka musi byt kladna.")
            return
        if typ == "2":
            amount = -amount

        print(f"  Kategorie: {', '.join(CATEGORIES)}")
        category = input("  Kategorie: ").strip().lower()
        if category not in CATEGORIES:
            print(f"  Upozorneni: neznama kategorie – ukladam jako '{category}'.")

        description = input("  Popis: ").strip()
        if not description:
            print("  Chyba: popis nesmi byt prazdny.")
            return

        t = Transaction(amount=amount, category=category, description=description)
        tracker.add_transaction(t)
        print(f"  Transakce pridana: {t}")

    except ValueError:
        print(" Neplatný vstup – zadejte číslo.")


def filter_menu(tracker: FinanceTracker) -> None:
    print_header("Filtrovat transakce")
    print("  1. Dle kategorie")
    print("  2. Dle měsíce")
    volba = input("  Vaše volba: ").strip()

    if volba == "1":
        cat = input("  Zadejte kategorii: ").strip().lower()
        results = tracker.filter_by_category(cat)
        print(f"\n  Transakce v kategorii '{cat}':")
        print_transaction_list(results)

    elif volba == "2":
        try:
            year = int(input("  Rok (např. 2024): ").strip())
            month = int(input("  Měsíc (1-12): ").strip())
            results = tracker.filter_by_month(year, month)
            print(f"\n  Transakce za {year}-{month:02d}:")
            print_transaction_list(results)
        except ValueError:
            print("  Chyba: neplatny rok nebo mesic.")
    else:
        print("  Chyba: neplatna volba.")


def main() -> None:
    tracker = load_data()
    print("\n  Vitejte v MoneyMate")
    print(f"  Načteno {len(tracker.transactions)} transakcí.")

    while True:
        print("\n" + "-" * 45)
        print("  1. Zobrazit přehled")
        print("  2. Přidat transakci")
        print("  3. Zobrazit všechny transakce")
        print("  4. Filtrovat transakce")
        print("  5. Reset dat")
        print("  0. Konec")
        print("-" * 45)

        choice = input("  Vaše volba: ").strip()

        if choice == "1":
            show_summary(tracker)

        elif choice == "2":
            add_transaction_interactive(tracker)
            save_data(tracker)

        elif choice == "3":
            print_header("Všechny transakce")
            print_transaction_list(tracker.transactions)

        elif choice == "4":
            filter_menu(tracker)

        elif choice == "5":
            confirm = input("  Opravdu smazat všechna data? (ano/ne): ").strip()
            if confirm.lower() == "ano":
                delete_data()
                tracker = FinanceTracker()
                print("  Data byla smazana.")

        elif choice == "0":
            save_data(tracker)
            print("  Data ulozena. Na shledanou.")
            break

        else:
            print("  Chyba: neplatna volba, zkuste znovu.")


if __name__ == "__main__":
    main()
