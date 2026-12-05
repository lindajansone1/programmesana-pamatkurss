## Importē json bibliotēku
import json

## Atver JSON failu un nolasa datus
with open("Failu_apstrade/65_scores.json", "r", encoding="utf-8") as f:
    top = json.load(f)

## Izveido mainīgo punktu summai
kopa = 0

## Saskaita visus punktus
for ieraksts in top:
    kopa += ieraksts["punkti"]

## Izdrukā kopējo punktu summu
print("Punktu summa:", kopa)

## Aprēķina vidējo punktu skaitu
videjais = kopa / len(top)

## Izdrukā vidējo ar vienu ciparu aiz komata
print(f"Vidējais punktu skaits: {videjais:.1f}")

## Izveido vārdnīcu vārdu biežuma skaitīšanai
biežums = {}

## Saskaita, cik reižu katrs vārds parādās
for ieraksts in top:
    vards = ieraksts["vards"]

    if vards in biežums:
        biežums[vards] += 1
    else:
        biežums[vards] = 1

## Izdrukā vārdu biežumu
for vards, skaits in biežums.items():
    print(vards, skaits)

## 2 uzdevums 
## Izveido vārdnīcu ar lokāciju skaitu
statistika = {"Mežs": 15, "Ala": 8, "Pils": 3}
## Izdrukā diagrammas virsrakstu
print("--- LOKĀCIJU POPULARITĀTE ---")

## Izveido stabiņus katrai lokācijai
for vieta, skaits in statistika.items():
    stabins = "#" * skaits
    print(f"{vieta:10} {stabins}")
## Atbilde: Skaitlis 10 aiz kola nosaka, ka nosaukumam tiek atvēlētas 10 rakstzīmju vietas. Tādēļ visi stabiņi sākas vienā līnijā.

## 3 uzdevums
## Atrod lokāciju ar lielāko skaitu
lielaka_vieta = max(statistika, key=statistika.get)

## Iegūst lielāko skaitu
lielakais_skaits = statistika[lielaka_vieta]

## Izdrukā nosaukumu un skaitu
print("Populārākā lokācija:", lielaka_vieta)
print("Gadījumu skaits:", lielakais_skaits)

## Aprēķina visu gadījumu kopskaitu
visu_gadijumu_skaits = sum(statistika.values())

## Aprēķina lielākās vērtības procentuālo daļu
procenti = lielakais_skaits / visu_gadijumu_skaits * 100

## Izdrukā procentus
print(f"Lielākās lokācijas īpatsvars: {procenti:.1f}%")

## Secinājums: Mežs ir populārākā lokācija, jo tajā ir 15 no 26 gadījumiem jeb 57.7%.
## Ieteikums:Vajadzētu padarīt pārējās lokācijas interesantākas, lai spēlētāji izvēlētos arī citas vietas.


## Sakārto lokācijas pēc skaita no lielākā uz mazāko
sakartota_statistika = sorted(statistika.items(), key=lambda x: x[1], reverse=True)

## Izdrukā sakārtoto diagrammu
print("--- SAKĀRTOTA DIAGRAMMA ---")

for vieta, skaits in sakartota_statistika:
    stabins = "#" * skaits
    print(f"{vieta:10} {stabins} ({skaits})")