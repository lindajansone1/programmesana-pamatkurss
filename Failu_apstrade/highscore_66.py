## Funkcija rezultāta saglabāšanai
def saglaba(vards: str, punkti: int) -> None:
    with open("Failu_apstrade/66_highscore.csv", "a", encoding="utf-8") as fails:
        fails.write(f"{vards},{punkti}\n")


## Funkcija TOP 5 un statistikas parādīšanai
def paradi_top() -> None:
    rezultati = []

    ## Nolasa CSV failu
    try:
        with open("Failu_apstrade/66_highscore.csv", "r", encoding="utf-8") as fails:
            for rinda in fails:
                dati = rinda.strip().split(",")

                if len(dati) == 2:
                    try:
                        vards = dati[0]
                        punkti = int(dati[1])
                        rezultati.append((vards, punkti))
                    except ValueError:
                        print("Izlaista nederīga CSV rinda.")

    except FileNotFoundError:
        print("Pagaidām nav saglabātu rezultātu.")

    ## Ja rezultātu nav, beidz funkciju
    if not rezultati:
        print("Nav rezultātu, ko parādīt.")
        return

    ## Sakārto rezultātus dilstošā secībā
    rezultati.sort(key=lambda x: x[1], reverse=True)

    ## Izdrukā TOP 5
    print("\n--- TOP 5 SPĒLĒTĀJI ---")

    for vieta, (vards, punkti) in enumerate(rezultati[:5], 1):
        print(f"{vieta}. {vards} – {punkti} punkti")

    ## Aprēķina vidējo punktu skaitu
    videjais = sum(punkti for vards, punkti in rezultati) / len(rezultati)

    ## Atrod labāko rezultātu
    labakais = rezultati[0][1]

    ## Izdrukā statistiku
    print("\n--- SPĒLES STATISTIKA ---")
    print(f"Kopējais spēļu skaits: {len(rezultati)}")
    print(f"Vidējais punktu skaits: {videjais:.1f}")
    print(f"Labākais rezultāts: {labakais}")
