## Importē funkcijas no pārējiem moduļiem
from data_66 import ielade_jautajumus
from spele_66 import spele_quiz
from highscore_66 import saglaba, paradi_top


## Ielādē jautājumus
jautajumi = ielade_jautajumus()

## Izdrukā jautājumu skaitu
print(f"Ielādēti {len(jautajumi)} jautājumi.")

## Ievada spēlētāja vārdu
vards = input("\nIevadi savu vārdu: ")

## Sāk spēli
punkti = spele_quiz(jautajumi, vards)

## Saglabā rezultātu
saglaba(vards, punkti)

## Parāda TOP 5
paradi_top()
