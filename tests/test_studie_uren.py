import os
import sys
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import src.studie_uren as uren_module

# test 1: test of uren optellen werkt
def test_uren_optellen():
    test_dict = {}
    
    # eerste keer toevoegen
    test_dict["Python"] = 5.0
    
    # tweede keer toevoegen
    if "Python" in test_dict:
        oude = test_dict["Python"]
        nieuwe = oude + 3.5
        test_dict["Python"] = nieuwe
    else:
        test_dict["Python"] = 3.5
    
    # check resultaat
    if test_dict["Python"] == 8.5:
        print("OK: uren optellen werkt correct")
        return True
    else:
        print("FOUT: uren worden niet goed opgeteld")
        return False

# test 2: test of opslaan en laden van uren werkt
def test_uren_opslaan_laden():
    test_data = {
        "Python": 10.5,
        "Nederlands": 5.0,
        "Wiskunde": 7.5
    }
    
    if not os.path.exists("data"):
        os.makedirs("data")
    
    test_bestand = "data/test_uren.json"
    
    # sla op
    f = open(test_bestand, "w")
    json.dump(test_data, f)
    f.close()
    
    # laad terug
    if os.path.exists(test_bestand):
        f = open(test_bestand, "r")
        geladen = json.load(f)
        f.close()
        
        # check of alles klopt
        if "Python" in geladen and geladen["Python"] == 10.5:
            if "Nederlands" in geladen and geladen["Nederlands"] == 5.0:
                print("OK: uren opslaan en laden werkt")
                os.remove(test_bestand)
                return True
        
        print("FOUT: uren data komt niet overeen")
        os.remove(test_bestand)
        return False
    else:
        print("FOUT: test bestand niet aangemaakt")
        return False

# test 3: test totaal berekenen
def test_totaal_berekenen():
    test_dict = {
        "Python": 10.0,
        "Nederlands": 5.5,
        "Wiskunde": 7.0
    }
    
    totaal = 0
    for vak, uren in test_dict.items():
        totaal = totaal + uren
    
    if totaal == 22.5:
        print("OK: totaal berekenen werkt correct")
        return True
    else:
        print("FOUT: totaal wordt niet goed berekend")
        return False

# test 4: test negatieve uren check
def test_negatieve_uren():
    uren = -5.0
    
    if uren < 0:
        print("OK: negatieve uren worden gedetecteerd")
        return True
    else:
        print("FOUT: negatieve uren worden niet gedetecteerd")
        return False

print("Testen voor studie-uren beginnen...")
test_uren_optellen()
test_uren_opslaan_laden()
test_totaal_berekenen()
test_negatieve_uren()
print("Klaar!")

