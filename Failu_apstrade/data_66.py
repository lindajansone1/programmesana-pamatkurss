## Importē JSON bibliotēku
import json


## Funkcija jautājumu ielādei
def ielade_jautajumus(fails="Failu_apstrade/66_jautajumi.json"):
    try:
        ## Atver JSON failu
        with open(fails, "r", encoding="utf-8") as f:
            jautajumi = json.load(f)

        ## Pārbauda, vai ir vismaz 5 jautājumi
        if not isinstance(jautajumi, list) or len(jautajumi) < 5:
            raise ValueError("JSON failā jābūt vismaz 5 jautājumiem.")

        ## Pārbauda katra jautājuma formātu
        for j in jautajumi:
            if not all(k in j for k in ["teksts", "varianti", "pareizais"]):
                raise ValueError("Kādam jautājumam trūkst nepieciešamo datu.")

            if not isinstance(j["varianti"], list) or not isinstance(j["pareizais"], int):
                raise ValueError("Nepareizs atbilžu formāts.")

            if not 0 <= j["pareizais"] < len(j["varianti"]):
                raise ValueError("Pareizās atbildes indekss nav derīgs.")

        return jautajumi

    except FileNotFoundError:
        print("Kļūda! JSON fails nav atrasts.")
        raise

    except json.JSONDecodeError:
        print("Kļūda! JSON failā ir nepareizs formāts.")
        raise

    except ValueError as kluda:
        print(f"Kļūda datos: {kluda}")
        raise
