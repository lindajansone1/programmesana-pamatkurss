## 1. UZDEVUMS - Ieraksti un nolasi teksta failu

## Atver failu rakstīšanas režīmā
with open("61_dati.txt", "w", encoding="utf-8") as f:

    ## Ieraksta tekstu failā
    f.write("Pirmā rinda\n")


## Atver failu lasīšanas režīmā
with open("61_dati.txt", "r", encoding="utf-8") as f:

    ## Nolasa un izdrukā visu faila saturu
    print(f.read())

## 2. UZDEVUMS
## 1. Izveido jaunu teksta failu un ieraksta tajā tekstu
with open("61_dati.txt", "w", encoding="utf-8") as f:
    f.write("Šī ir pirmā rinda.\n")
    f.write("Šī ir otrā rinda.\n")

## 2. Pievieno failam jaunu tekstu, izmantojot režīmu "a"
with open("61_dati.txt", "a", encoding="utf-8") as f:
    f.write("Šī ir trešā rinda.\n")

## 3. Nolasa visu faila saturu
with open("61_dati.txt", "r", encoding="utf-8") as f:
    saturs = f.read()
    print("Faila saturs:")
    print(saturs)

## 4. Mēģina nolasīt failu, kas neeksistē
try:
    with open("neeksistejos_fails.txt", "r", encoding="utf-8") as f:
        saturs = f.read()
        print(saturs)

## 5. Apstrādā kļūdu, ja fails nav atrasts
except FileNotFoundError:
    print("Kļūda! Šāds fails neeksistē.")

## 3. UZDEVUMS
## Importē json bibliotēku darbam ar JSON failiem
import json

## 1.  Izveido jaunu teksta failu un ieraksta tajā tekstu
with open("61_dati.txt", "w", encoding="utf-8") as f:
    f.write("Šī ir pirmā rinda.\n")
    f.write("Šī ir otrā rinda.\n")

## 2.  Pievieno failam jaunu tekstu, izmantojot režīmu "a"
with open("61_dati.txt", "a", encoding="utf-8") as f:
    f.write("Šī ir trešā rinda.\n")

## Nolasa visu teksta faila saturu
with open("61_dati.txt", "r", encoding="utf-8") as f:
    saturs = f.read()
    print("Faila saturs:")
    print(saturs)

## Pārbauda, kas notiek, ja mēģina atvērt neeksistējošu failu
try:
    with open("neeksistejos_fails.txt", "r", encoding="utf-8") as f:
        saturs = f.read()
        print(saturs)

## Apstrādā kļūdu, ja fails nav atrasts
except FileNotFoundError:
    print("Kļūda! Šāds fails neeksistē.")

## 3. uzdevums – Izveido vārdnīcu ar datiem
dati = {
    "vards": "Anna",
    "punkti": 100,
    "materiali": ["marķieris"]
}

## Saglabā vārdnīcu JSON failā
with open("61_save.json", "w", encoding="utf-8") as f:
    json.dump(dati, f, indent=4, ensure_ascii=False)

## Nolasa datus no JSON faila
with open("61_save.json", "r", encoding="utf-8") as f:
    ieladetie_dati = json.load(f)

## Izvada punktu skaitu
print("Punktu skaits:", ieladetie_dati["punkti"])
