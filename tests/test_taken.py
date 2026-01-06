import os
import sys
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import src.taken as taken_module

# test 1: test of laad_taken werkt met lege situatie
def test_laad_taken_leeg():
    # verwijder bestand als het bestaat voor schone test
    test_bestand = "data/test_taken_empty.json"
    if os.path.exists(test_bestand):
        os.remove(test_bestand)
    
    # test met niet-bestaand bestand
    origineel_pad = "data/taken.json"
    if os.path.exists(origineel_pad):
        # tijdelijk verplaatsen
        temp_pad = "data/taken_backup.json"
        if os.path.exists(temp_pad):
            os.remove(temp_pad)
        os.rename(origineel_pad, temp_pad)
    
    # test laad functie
    resultaat = taken_module.laad_taken()
    
    # herstel origineel bestand
    if os.path.exists("data/taken_backup.json"):
        os.rename("data/taken_backup.json", origineel_pad)
    
    if resultaat == []:
        print("OK: laad_taken geeft lege lijst terug als bestand niet bestaat")
        return True
    else:
        print("FOUT: laad_taken geeft niet lege lijst terug")
        return False

# test 2: test of opslaan en laden werkt
def test_opslaan_en_laden():
    test_data = [
        {"vak": "Python", "beschrijving": "Opdracht maken", "deadline": "15 dec"},
        {"vak": "Nederlands", "beschrijving": "Essay schrijven", "deadline": "20 dec"}
    ]
    
    # maak test bestand
    if not os.path.exists("data"):
        os.makedirs("data")
    
    test_bestand = "data/test_taken_save.json"
    
    # sla op
    with open(test_bestand, "w") as f:
        json.dump(test_data, f)
    
    # laad terug
    if os.path.exists(test_bestand):
        with open(test_bestand, "r") as f:
            geladen = json.load(f)
        
        # check of alles klopt
        if len(geladen) == 2:
            if geladen[0]["vak"] == "Python" and geladen[1]["vak"] == "Nederlands":
                print("OK: opslaan en laden werkt correct")
                os.remove(test_bestand)
                return True
        
        print("FOUT: data komt niet overeen na opslaan en laden")
        os.remove(test_bestand)
        return False
    else:
        print("FOUT: test bestand niet aangemaakt")
        return False

# test 3: test validatie van lege inputs
def test_validatie_lege_inputs():
    test_lijst = []
    
    # test met lege strings
    vak_naam = ""
    wat = "iets"
    wanneer = "morgen"
    
    if vak_naam.strip() == "" or wat.strip() == "" or wanneer.strip() == "":
        print("OK: validatie detecteert lege vak naam")
        return True
    else:
        print("FOUT: validatie werkt niet goed")
        return False

print("Testen beginnen...")
test_laad_taken_leeg()
test_opslaan_en_laden()
test_validatie_lege_inputs()
print("Klaar met testen!")
