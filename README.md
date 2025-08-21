## 📬 DBA Disc Golf Scraper

En Python-baseret web scraper, der automatisk henter og sorterer produkt annoncer fra dba.dk. Projektet sender automatisk de nyeste annoncer (seneste 30 dage) via e-mail – komplet med pris, placering, dato og billede.

## 🛠 Funktioner:
- Webscraper til DBA med søgning på "disc golf" (kan ændres)
- Filtrering: viser kun annoncer fra de seneste 30 dage
- Sortering efter pris (lavest først)
- Automatisk e-mail med pæn HTML-formattering og billeder
- Brug af .env til sikker håndtering af loginoplysninger
- Let at udvide eller tilpasse til andre søgeord

## 📸 Eksempel på mail
![img.png](img.png)

## 🔧 Installation

1. Klon projektet:

`git clone https://github.com/mathildethiim/DBA-Webscraper.git`

`bash cd DBA-Webscraper`


2. Opret og aktiver et virtuelt miljø (anbefalet):

`python -m venv venv
source venv/bin/activate` # På Windows: venv\Scripts\activate


3. Installer dependencies:

`pip install -r requirements.txt
`

4. Opret en .env-fil i projektmappen:

`EMAIL_SENDER=dinmail@gmail.com 
EMAIL_PASSWORD=din-app-password`

## ▶️ Brug

Kør programmet fra terminalen:
 `python main.py`

Det vil:
- Scrape annoncer fra DBA
- Filtrere dem
- Sende HTML-e-mails til en liste af modtagere (defineret i main.py)


## Tests

Projektet bruger [pytest](https://docs.pytest.org/) til at køre tests.

### Kørsel af tests

Installer først dependencies (hvis du ikke allerede har gjort det):

`pip install -r requirements.txt`

Kør derefter alle tests med:
`pytest`

### Mock test
Der findes både en “rigtig” test af scraperen (test_scraper.py) og en mock test (test_scraper_mock.py), som bruger faked HTML til at validere logikken uden at kalde DBA’s hjemmeside.

Dette gør det nemt at teste funktionaliteten, selv hvis DBA ændrer deres indhold eller hvis du ikke har internetforbindelse.

## 🛡 Sikkerhed

- Sørg for aldrig at committe din .env fil!
- Projektet bruger .gitignore til at sikre, at .env ikke bliver uploadet til GitHub.
- Brug app passwords til e-mail, ikke almindelige adgangskoder.

## 📬 Fremtidige forbedringer (idéer)

- Tilføj CLI eller web UI til brugerdefinerede søgninger
- Automatisk daglig scraping via cronjob

## 🙋‍♀️ Kontakt
Projektet er lavet af Mathilde Thiim.  
Kontakt: thiimmathilde@gmail.com  
Feedback og forslag er meget velkomne! 🎯

