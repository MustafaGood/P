Namn: Mustafa Salahuddin Al-Jashaami — mual2503
Kurs: Programvaruteknik introduktion (DV043G)
Datum: 30 september 2025

## Filer i projektet
- `uppgift1.py` — demonstration av utskrift och stränghantering
- `uppgift2.py` — programhuvud och enkel utskrift
- `uppgift3.py` — for-loop och repetition
- `uppgift4.py` — beräkna moms (25%)
- `uppgift5.py` — jämnt/udda-test med modulus
- `uppgift6.py` — while-loop-exempel
- `uppgift7.py` — Euklides algoritm (SGD)
- `uppgift8.py` — multiplikation via upprepad addition
- `README.md` — laborationsrapport (PM)

## Syfte
Syftet med laborationen är att öva grundläggande Python-konstruktioner: sekvens, villkor, upprepningar (for/while), in- och utmatning samt enklare algoritmer. Rapporten dokumenterar arbetet och visar koden för uppgift 1–8.

## Metod
Varje uppgift implementerades i ett separat skript (`uppgift1.py`–`uppgift8.py`). Arbetsgången var:

- läsa och tolka uppgiftsformuleringen,
- skriva pseudokod vid behov,
- implementera Python-lösning,
- testa med representativa indata och verifiera utskrifter.

## Resultat
Samtliga skript kördes manuellt och gav förväntade utskrifter/resulter vid testkörning. Nedan följer per-uppgift redogörelse med kodexempel, kort förklaring och testnoteringar.

---

# Uppgift 1

Syfte
- Träna grundläggande utskrifter och stränghantering.

Kod
Se filen `uppgift1.py`.

Kommentar / test
- Körning: `python uppgift1.py`.
- Förväntat: flera exempelrader med "Hello World" och demonstration av olika sätt att skriva ut text.

---

# Uppgift 2

Syfte
- Visa hur ett programhuvud/docstring kan användas och enkel utskrift.

Kod
Se filen `uppgift2.py`.

Kommentar / test
- Körning: `python uppgift2.py`.
- Förväntat: "Hello World" skrivs ut.

---

# Uppgift 3

Syfte
- Öva for-loop och repetition.

Kod
Se filen `uppgift3.py`.

Kommentar / test
- Körning: `python uppgift3.py`.
- Förväntat: "Hello World" skrivs ut 4 gånger.

---

# Uppgift 4

Syfte
- Beräkna moms (mervärdesskatt) och visa formatering av numeriskt resultat.

Kod
Se filen `uppgift4.py`.

Kommentar / test
- Körning: `python uppgift4.py` och mata in t.ex. `100` → förväntat utskrift: "Moms: 25.00 kr" och "Pris med moms: 125.00 kr".

---

# Uppgift 5

Syfte
- Bestämma om ett heltal är jämnt eller udda med hjälp av modulus.

Kod
Se filen `uppgift5.py`.

Kommentar / test
- Körning: `python uppgift5.py` och mata in `7` → förväntat: "7 är ett udda tal".

---

# Uppgift 6

Syfte
- Öva while-loop och kontroll av loopvariabler.

Kod
Se filen `uppgift6.py`.

Kommentar / test
- Körning: `python uppgift6.py` → förväntat: sifferraden 0, 1, 2, ... 9 och sedan "Efter loopen är i = 10".

---

# Uppgift 7

Syfte
- Implementera Euklides algoritm för att beräkna största gemensamma delare (SGD/GCD).

Kod
Se filen `uppgift7.py`.

Kommentar / test
- Körning: `python uppgift7.py` och mata in `54` och `24` → förväntat: "SGD(54, 24) = 6".

---

# Uppgift 8

Syfte
- Visa multiplikation genom upprepad addition (illustrera loop och teckenhantering).

Kod
Se filen `uppgift8.py`.

Kommentar / test
- Körning: `python uppgift8.py` och mata in `3` och `4` → förväntat: "3 * 4 = 12".

---

## Diskussion / Reflektion

Genom laborationen har jag lärt mig:

- hur man använder print() och hanterar strängar (uppgift 1),
- vikten av programhuvud, kommentarer och programmeringsstil (uppgift 2),
- hur loopar (for, while) fungerar (uppgift 3 och 6),
- hur man räknar moms med en konstant (uppgift 4),
- att använda if och modulus för udda/jämnt (uppgift 5),
- hur Euklides algoritm fungerar i praktiken (uppgift 7),
- och hur man översätter ett flödesschema till kod (uppgift 8).

Det som var enklast var utskrifter och for-loopar. Det svåraste var Euklides algoritm, men efter att ha följt stegen från föreläsningen fick jag programmet att fungera.

---

## Avslutning

Laborationen har gett mig en bra grund i Python och tränat mig i att analysera problem, skriva kod och reflektera över resultat. Jag har fått en tydlig förståelse för sekvens, val och upprepning i programmering.
