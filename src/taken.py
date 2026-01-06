import json
import os

# laad alle taken uit het JSON bestand
def laad_taken():
    
    if os.path.exists("data/taken.json"):
        f = open("data/taken.json", "r")
        data = json.load(f)
        f.close()
        return data
    else:
        return []

def sla_taken_op(taken_lijst):
    try:
        os.makedirs("data")
    except:
        pass
    
    with open("data/taken.json", "w") as bestand:
        json.dump(taken_lijst, bestand)

# voeg een nieuwe taak toe aan de lijst
def voeg_taak_toe(taken_lijst):
    print()
    print("Taak toevoegen")
    vak_naam = input("Welk vak? ")
    wat = input("Wat moet je doen? ")
    wanneer = input("Wanneer is de deadline? ")
    
    # check of alle velden zijn ingevuld
    if vak_naam.strip() == "" or wat.strip() == "" or wanneer.strip() == "":
        print("Vul alles in!")
        return
    
    nieuwe_taak = {}
    nieuwe_taak["vak"] = vak_naam
    nieuwe_taak["beschrijving"] = wat
    nieuwe_taak["deadline"] = wanneer
    
    taken_lijst.append(nieuwe_taak)
    sla_taken_op(taken_lijst)
    print("Taak opgeslagen!")

def bekijk_taken(taken_lijst):
    print()
    if len(taken_lijst) == 0:
        print("Je hebt nog geen taken")
    else:
        print("Jouw taken:")
        nummer = 1
        for taak in taken_lijst:
            output = str(nummer) + ". " + taak["vak"] + " - " + taak["beschrijving"]
            print(output)
            print("   Deadline: " + taak["deadline"])
            nummer = nummer + 1

def verwijder_taak(taken_lijst):
    print()
    if len(taken_lijst) == 0:
        print("Geen taken om te verwijderen")
        return
    
    bekijk_taken(taken_lijst)
    print()
    welke = input("Welk nummer wil je verwijderen? ")
    
    try:
        num = int(welke)
        index = num - 1
        if index >= 0 and index < len(taken_lijst):
            verwijderd = taken_lijst.pop(index)
            sla_taken_op(taken_lijst)
            print("Taak verwijderd: " + verwijderd["beschrijving"])
        else:
            print("Dat nummer bestaat niet")
    except ValueError:
        print("Geef een nummer op")
    except:
        print("Er ging iets mis")

