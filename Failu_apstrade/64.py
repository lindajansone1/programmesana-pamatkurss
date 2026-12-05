# 1 UZDEVUMS
## Importē json bibliotēku
import json

## Mēģina nolasīt JSON failu
try:
    with open("Failu_apstrade/64_scores.json", "r", encoding="utf-8") as f:
        top = json.load(f)

## Ja faila nav, izveido tukšu sarakstu
except FileNotFoundError:
    top = []

## Izdrukā sarakstu
print(top)

# 2 UZDEVUMS
## Izveido jaunu rezultātu
jauns = {"vards": "Drosmīgais", "punkti": 120}

## Pārbauda, vai šāds vārds jau eksistē
ir_atkartojums = False

for ieraksts in top:
    if ieraksts["vards"] == jauns["vards"]:
        ir_atkartojums = True

## Pievieno rezultātu tikai tad, ja vārds vēl nav sarakstā
if not ir_atkartojums:
    top.append(jauns)
else:
    print("Šāds vārds jau eksistē!")

## Saglabā visus rezultātus JSON failā
with open("Failu_apstrade/64_scores.json", "w", encoding="utf-8") as f:
    json.dump(top, f, indent=4)

## Izdrukā saglabātos datus
print(top)

## Atbilde: Izmantojam "w", jo tas pārraksta visu failu ar jaunajiem datiem. "a" pievienotu tekstu faila beigās un varētu sabojāt JSON struktūru.

# 3 UZDEVUMS
## Sakārto rezultātus no lielākā uz mazāko
top.sort(key=lambda x: x["punkti"], reverse=True)

## Izdrukā TOP 5 rezultātus
for numurs, ieraksts in enumerate(top[:5], start=1):
    print(numurs, ieraksts["vards"], ieraksts["punkti"])

## Atstāj tikai piecus labākos rezultātus
top = top[:5]

## Saglabā sakārtotos rezultātus JSON failā
with open("Failu_apstrade/64_scores.json", "w", encoding="utf-8") as f:
    json.dump(top, f, indent=4)


## Secinājums: Ja sarakstā ir tikai trīs ieraksti, top[:5] paņems visus trīs. Kļūda neradīsies, jo Python paņem tik elementu, cik sarakstā ir pieejami.