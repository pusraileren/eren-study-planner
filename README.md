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
│   └── test_taken.py    - Tests voor de taken functionaliteit
└── data/                - Data opslag (wordt automatisch aangemaakt)
```

## Data opslag

Alle data wordt opgeslagen in de `data` map:
- `taken.json` - Opgeslagen taken
- `studie_uren.json` - Opgeslagen studie-uren

## Requirements

- Python 
- Geen externe libraries

