## Importē random bibliotēku
import random


## Spēles funkcija
def spele_quiz(jautajumi: list, vards: str) -> int:
    ## Izvēlas 5 nejaušus jautājumus
    izveletie = random.sample(jautajumi, 5)

    ## Sākumā punktu skaits ir 0
    punkti = 0

    ## Iziet cauri jautājumiem
    for j in izveletie:
        print("\n" + j["teksts"])

        ## Izdrukā atbilžu variantus
        for numurs, variants in enumerate(j["varianti"], 1):
            print(f"{numurs}. {variants}")

        ## Pārbauda, vai ievadīts derīgs atbildes numurs
        while True:
            try:
                atbilde = int(input("Atbilde (1-3): ")) - 1

                if 0 <= atbilde < len(j["varianti"]):
                    break
                else:
                    print("Izvēlies kādu no dotajiem variantiem!")

            except ValueError:
                print("Ievadi atbildes numuru!")

        ## Pārbauda atbildi
        if atbilde == j["pareizais"]:
            print("Pareizi!")
            punkti += 1
        else:
            print("Nepareizi!")

    ## Piešķir bonusa punktu par visām pareizām atbildēm
    if punkti == 5:
        punkti += 1
        print("Apsveicu! Tu saņem bonusa punktu!")

    ## Izdrukā rezultātu
    print(f"\n{vards}, tavs rezultāts: {punkti}/6")

    ## Atgriež punktus
    return punkti
