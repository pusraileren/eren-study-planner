# Study Planner

Een simpele console applicatie om je studie te plannen.

## Wat doet het?

Met deze applicatie kun je:
- Taken toevoegen voor verschillende vakken
- Je taken bekijken
- Taken verwijderen
- Studie-uren per vak bijhouden
- Je totale studie-uren bekijken

## Hoe gebruik je het?

1. Run `python main.py` in de terminal
2. Kies een optie uit het menu (1-6)
3. Volg de instructies op het scherm

## Projectstructuur

```
python concept/
├── main.py              - Hoofdbestand met de main loop
├── src/                  - Source code
│   ├── taken.py         - Functies voor taken beheren
│   ├── studie_uren.py   - Functies voor studie-uren bijhouden
│   └── menu.py          - Menu weergave
├── tests/               - Test bestanden
│   ├── test_taken.py    - Tests voor de taken functionaliteit
│   └── test_studie_uren.py - Tests voor studie-uren functionaliteit
└── data/                - Data opslag (wordt automatisch aangemaakt)
```

## Data opslag

Alle data wordt opgeslagen in de `data` map:
- `taken.json` - Opgeslagen taken
- `studie_uren.json` - Opgeslagen studie-uren

## Installatie

1. Clone of download dit project
2. Zorg dat je Python 3.x geïnstalleerd hebt
3. Open een terminal in de project folder
4. Run `python main.py`

## Tests uitvoeren

Om de tests uit te voeren:
```bash
python tests/test_taken.py
python tests/test_studie_uren.py
```

## Requirements

- Python 3.x
- Geen externe libraries nodig (gebruikt alleen standaard Python modules)

## Auteur

Gemaakt als schoolproject voor Python Advanced module.

## Licentie

Dit project is gemaakt voor educatieve doeleinden.

