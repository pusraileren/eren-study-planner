import json
import os

# laad alle studie-uren uit het JSON bestand
def laad_uren():
    if os.path.exists("data/studie_uren.json"):
        bestand = open("data/studie_uren.json", "r")
        data = json.load(bestand)
        bestand.close()
        return data
    return {}

def sla_uren_op(uren_dict):
    try:
        os.makedirs("data")
    except:
        pass
    
    f = open("data/studie_uren.json", "w")
    json.dump(uren_dict, f)
    f.close()

def voeg_uren_toe(studie_uren_dict):
    print()
    vak = input("Voor welk vak? ")
    hoeveel = input("Hoeveel uren heb je gestudeerd? ")
    
    if vak.strip() == "":
        print("Vul een vak in!")
        return
    
    try:
        uren = float(hoeveel)
        # check op negatieve waarden
        if uren < 0:
            print("Je kunt geen negatieve uren invoeren")
            return
        
        # tel op bij bestaande uren of maak nieuwe aan
        if vak in studie_uren_dict:
            oude_uren = studie_uren_dict[vak]
            nieuwe_uren = oude_uren + uren
            studie_uren_dict[vak] = nieuwe_uren
        else:
            studie_uren_dict[vak] = uren
        
        sla_uren_op(studie_uren_dict)
        totaal = studie_uren_dict[vak]
        print("Toegevoegd! Totaal voor " + vak + ": " + str(totaal) + " uur")
    except ValueError:
        print("Voer een getal in")
    except:
        print("Er ging iets fout")

def bekijk_uren(studie_uren_dict):
    print()
    if len(studie_uren_dict) == 0:
        print("Nog geen uren geregistreerd")
    else:
        print("Studie-uren:")
        totaal = 0
        for vak, uren in studie_uren_dict.items():
            regel = vak + ": " + str(uren) + " uur"
            print(regel)
            totaal = totaal + uren
        print("Totaal: " + str(totaal) + " uur")

