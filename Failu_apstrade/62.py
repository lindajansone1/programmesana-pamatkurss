## Importē csv bibliotēku
import csv

## Atver CSV failu lasīšanai
with open("Failu_apstrade/62_pasaule.csv", mode="r", encoding="utf-8") as f:

    ## Nolasa visas CSV faila rindas sarakstā
    rindas = list(csv.DictReader(f))

## Izdrukā katru rindu
for rinda in rindas:
    print(rinda)

## Izveido tukšu sarakstu lokāciju ID glabāšanai
visi_id = []

## Pievieno visu lokāciju ID sarakstam
for rinda in rindas:
    visi_id.append(rinda["id"])


## Pārbauda, vai katras izvēles mērķis eksistē
for rinda in rindas:
    if rinda["merkis_a"] not in visi_id:
        print("Brīdinājums! Lokācija ar ID", rinda["merkis_a"], "neeksistē!")
