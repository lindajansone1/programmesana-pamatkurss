## Importē csv bibliotēku
import csv

## 1. UZDEVUMS – Notīra datus ar strip() un int()

## Atver CSV failu un nolasa visas rindas
with open("Failu_apstrade/63_pasaule.csv", mode="r", encoding="utf-8") as f:
    rindas = list(csv.DictReader(f))

## Izdrukā ID sākotnējo vērtību
for rinda in rindas:
    print("Sākotnējais ID:", repr(rinda["id"]))

## Notīra atstarpes ar strip()
for rinda in rindas:
    print("Pēc strip():", repr(rinda["id"].strip()))

## Pārvērš ID par veselu skaitli ar int()
for rinda in rindas:
    id_skaitlis = int(rinda["id"].strip())
    print("ID kā skaitlis:", id_skaitlis)
    print("Datu tips:", type(id_skaitlis))

## Pārbauda int() un strip() darbību
print(int(" 2 "), " 2 " == "2")


## 2. UZDEVUMS – Izveido vārdnīcu pēc ID

## Izveido tukšu vārdnīcu
pasaules_karte = {}

## Pievieno katru lokāciju vārdnīcai
for rinda in rindas:
    id_skaitlis = int(rinda["id"].strip())
    pasaules_karte[id_skaitlis] = rinda

## Izdrukā otrās lokācijas tekstu
print("Otrās lokācijas teksts:")
print(pasaules_karte[2]["teksts"])

## Izdrukā lokāciju skaitu
print("Lokāciju skaits:", len(pasaules_karte))


## 3. UZDEVUMS – Salīdzina meklēšanu sarakstā un vārdnīcā

## Izveido mainīgo, kas skaita pārbaudes
parbaudes = 0

## Meklē lokāciju ar ID 3 sarakstā
for rinda in rindas:
    parbaudes += 1

    if int(rinda["id"].strip()) == 3:
        atrasta_lokacija = rinda
        break

## Izdrukā, cik pārbaudes bija nepieciešamas
print("Sarakstā veiktās pārbaudes:", parbaudes)

## Izdrukā atrasto lokāciju
print("Atrasta lokācija:", atrasta_lokacija["nosaukums"])

## Atrod to pašu lokāciju vārdnīcā
print("Vārdnīcā atrasta lokācija:", pasaules_karte[3]["nosaukums"])

## Pārbauda, ko nozīmētu meklēšana 50 lokāciju sarakstā
print("Ja ID 3 būtu pēdējais no 50, būtu vajadzīgas 50 pārbaudes.")

## Vārdnīcā nepieciešama tikai viena meklēšanas darbība
print("Vārdnīcā nepieciešamās meklēšanas darbības: 1")

## Secinājums: Saraksts ir labāks par vārdnīcu, ja nepieciešams saglabāt elementu secību vai apstrādāt visus elementus pēc kārtas, nevis meklēt konkrētu elementu pēc ID.


## 4. PAPILDU UZDEVUMS – Pārbauda tukšus datus

## Pārbauda, vai izvēles mērķis nav tukšs
for rinda in rindas:
    if rinda["merkis_a"].strip() != "":
        merka_id = int(rinda["merkis_a"].strip())
        print("Izvēles mērķis:", merka_id)
    else:
        print("Brīdinājums! Izvēles mērķis nav norādīts.")
