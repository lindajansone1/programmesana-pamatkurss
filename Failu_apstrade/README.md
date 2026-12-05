# Viktorīnas spēle

## Apraksts
Python viktorīnas spēle, kurā spēlētājs atbild uz pieciem nejauši izvēlētiem jautājumiem un saņem punktus.

## Palaišana
Atver projekta mapi VS Code terminālī un izpildi:

```bash
python3 Failu_apstrade/66.py
```

## Failu struktūra
- `66.py` – galvenais programmas fails.
- `data_66.py` – jautājumu ielāde no JSON.
- `spele_66.py` – spēles cikls un punktu skaitīšana.
- `highscore_66.py` – rezultātu saglabāšana un TOP 5.
- `66_jautajumi.json` – jautājumu dati.
- `66_highscore.csv` – spēlētāju rezultāti.

## JSON formāts
Katram jautājumam ir trīs atslēgas:
- `teksts` – jautājuma teksts.
- `varianti` – atbilžu saraksts.
- `pareizais` – pareizās atbildes indekss, sākot no 0.

## Spēles noteikumi
- Katrā spēlē tiek izvēlēti 5 nejauši jautājumi.
- Par katru pareizu atbildi piešķir 1 punktu.
- Par visām 5 pareizām atbildēm piešķir 1 bonusa punktu.
- Maksimālais rezultāts ir 6 punkti.

## Rezultāti
Spēles rezultāti tiek saglabāti CSV failā. Programma parāda TOP 5 un spēļu statistiku.