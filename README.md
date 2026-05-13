# MoneyMate — Osobní finanční tracker

Jednoduchý CLI nástroj pro sledování příjmů a výdajů napsaný v Pythonu.

## Funkce

- Přidávání příjmů a výdajů s kategorií a popisem
- Zobrazení celkového přehledu (zůstatek, příjmy, výdaje)
- Filtrování transakcí dle kategorie nebo měsíce
- ukládání dat do JSON souboru
- Reset dat

## Struktura projektu

```
moneymate/
├── main.py          # CLI rozhraní — vstupní bod aplikace
├── tracker.py       # Třídy Transaction a FinanceTracker (hlavní logika)
├── storage.py       # Načítání a ukládání dat (JSON)
├── data.json        # Datový soubor (vytvoří se automaticky)
├── tests/
│   └── test_moneymate.py  # Unit testy (pytest)
├
└── README.md        # Tato dokumentace
```

## Spuštění

```bash
python main.py
```

Nevyžaduje žádné externí závislosti — stačí standardní Python 3.10+.

## Spuštění testů

```bash
# Instalace závislostí pro vývoj
pip install pytest pytest-cov flake8

# Testy
pytest tests/

# Testy s pokrytím kódu
pytest tests/ --cov=. --cov-report=term-missing

# Statická analýza
flake8 . --max-line-length=99
```

## GitLab CI/CD pipeline

Pipeline se automaticky spustí při každém push a provede:

| Fáze | Nástroj | Co dělá |
|------|---------|---------|
| `lint` | flake8 | Statická analýza kódu (PEP 8) |
| `test` | pytest + coverage | Unit testy + pokrytí ≥ 70 % |
| `docs` | Sphinx | Automatická HTML dokumentace |

## Kategorie transakcí

`jídlo`, `doprava`, `bydlení`, `zábava`, `zdraví`, `oblečení`, `vzdělání`, `příjem`, `ostatní`

## Příklad použití

```
  Vitejte v MoneyMate
  Nacteno 0 transakci.

---------------------------------------------
  1. Zobrazit prehled
  2. Pridat transakci
  3. Zobrazit vsechny transakce
  4. Filtrovat transakce
  5. Reset dat
  0. Konec
---------------------------------------------
  Vase volba: 2

  Typ (1 = prijem, 2 = vydaj): 1
  Castka (Kc): 25000
  Kategorie: prijem
  Popis: Vyplata rijen
  Transakce pridana: [2024-10-01] +25000.00 Kc | prijem | Vyplata rijen
```

# Testování – MoneyMate

Projekt obsahuje automatické testy pokrývající hlavní logiku aplikace. Testy jsou rozděleny do tří tříd podle oblasti, kterou testují.

## Spuštění testů

```bash
python -m pytest tests/test_moneymate.py -v
```

## Struktura testů

### TestTransaction
Testuje chování třídy `Transaction`, která reprezentuje jednu finanční transakci.

| Test | Popis |
|---|---|
| `test_expense_is_negative` | Ověří, že transakce se zápornou částkou je rozpoznána jako výdaj |
| `test_income_is_positive` | Ověří, že transakce s kladnou částkou je rozpoznána jako příjem |
| `test_default_date_is_today` | Ověří, že při vytvoření transakce bez data se automaticky nastaví dnešní datum |
| `test_custom_date` | Ověří, že ručně zadané datum se uloží přesně tak, jak bylo zadáno |
| `test_to_dict_and_from_dict` | Ověří, že transakci lze převést na slovník a zpět bez ztráty dat (základ pro JSON ukládání) |
| `test_repr_contains_amount` | Ověří, že textová reprezentace transakce obsahuje správně formátovanou částku |

---

### TestFinanceTracker
Testuje logiku třídy `FinanceTracker`, která spravuje seznam transakcí. Každý test pracuje s předpřipraveným trackerem obsahujícím čtyři transakce: výplata (+10 000 Kč), supermarket (−500 Kč), MHD (−200 Kč), nájem (−1 500 Kč).

| Test | Popis |
|---|---|
| `test_balance` | Ověří, že zůstatek je správně vypočítán (10 000 − 2 200 = 7 800 Kč) |
| `test_total_income` | Ověří, že součet příjmů odpovídá 10 000 Kč |
| `test_total_expenses` | Ověří, že součet výdajů odpovídá −2 200 Kč |
| `test_filter_by_category` | Ověří, že filtrování dle kategorie vrátí pouze odpovídající transakce |
| `test_filter_by_category_case_insensitive` | Ověří, že filtrování funguje bez ohledu na velikost písmen |
| `test_filter_by_month` | Ověří, že filtrování dle měsíce vrátí všechny transakce z aktuálního měsíce |
| `test_filter_by_month_no_results` | Ověří, že filtrování neexistujícího měsíce vrátí prázdný seznam |
| `test_summary_by_category` | Ověří, že přehled dle kategorií správně sečte transakce do skupin |
| `test_largest_expense` | Ověří, že je správně identifikován největší výdaj (nájem −1 500 Kč) |
| `test_largest_expense_no_expenses` | Ověří, že tracker pouze s příjmy vrátí `None` místo největšího výdaje |
| `test_empty_tracker_balance` | Ověří, že prázdný tracker má zůstatek 0 |

---

### TestStorage
Testuje ukládání a načítání dat pomocí funkcí v `storage.py`. Po každém testu se dočasný soubor automaticky smaže (`teardown_method`).

| Test | Popis |
|---|---|
| `test_save_and_load` | Uloží transakci do JSON souboru, načte ji zpět a ověří, že data jsou identická |
| `test_load_nonexistent_file` | Ověří, že načtení neexistujícího souboru nehodí chybu, ale vrátí prázdný tracker |
| `test_delete_data` | Ověří, že smazání souboru proběhne úspěšně a soubor po té neexistuje |
| `test_delete_nonexistent` | Ověří, že pokus o smazání neexistujícího souboru vrátí `False` místo chyby |

---

### Samostatné testy

| Test | Popis |
|---|---|
| `test_categories_not_empty` | Ověří, že seznam kategorií `CATEGORIES` není prázdný |
| `test_categories_contains_prijem` | Ověří, že seznam kategorií obsahuje kategorii `"příjem"` |

---

## Závislosti

Pro spuštění testů je potřeba mít nainstalovaný pytest:

```bash
pip install pytest
```

## Autor

Závěrečný projekt — UTB, Pokročilé nástroje pro vývoj | Martin Rumíšek
