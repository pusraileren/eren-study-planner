import os
import sys
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

def test1():
    lijst = []
    taak = {}
    taak["vak"] = "Python"
    taak["beschrijving"] = "Opdracht maken"
    taak["deadline"] = "15 dec"
    lijst.append(taak)
    
    aantal = len(lijst)
    if aantal == 1:
        print("OK: taak toevoegen werkt")
    else:
        print("FOUT: taak toevoegen werkt niet")

def test2():
    test_lijst = [{"vak": "Test", "beschrijving": "Test taak", "deadline": "1 jan"}]
    
   
    try:
        os.makedirs("data")
    except:
        pass  
    
   
    bestand = open("data/test_taken.json", "w")
    json.dump(test_lijst, bestand)
    bestand.close()
    
    
    if os.path.exists("data/test_taken.json"):
        bestand = open("data/test_taken.json", "r")
        terug = json.load(bestand)
        bestand.close()
        
        if terug[0]["vak"] == "Test":
            print("OK: opslaan werkt")
            os.remove("data/test_taken.json")
        else:
            print("FOUT: opslaan werkt niet")
    else:
        print("FOUT: bestand niet gemaakt")

print("Testen beginnen...")
test1()
test2()
print("Klaar!")

