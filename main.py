import src.taken as taken
import src.studie_uren as studie_uren
import src.menu as menu

taken_lijst = taken.laad_taken()
uren_dict = studie_uren.laad_uren()

print("Welkom bij Study Planner!")

while True:
    menu.toon_menu()
    keuze = input("Wat wil je doen? ")
    
    if keuze == "1":
        taken.voeg_taak_toe(taken_lijst)
    elif keuze == "2":
        taken.bekijk_taken(taken_lijst)
    elif keuze == "3":
        taken.verwijder_taak(taken_lijst)
    elif keuze == "4":
        studie_uren.voeg_uren_toe(uren_dict)
    elif keuze == "5":
        studie_uren.bekijk_uren(uren_dict)
    elif keuze == "6":
        print("Tot ziens!")
        break
    else:
        print("Kies 1 t/m 6")
