# Smart Industrial Automation

Interaktive Simulation einer industriellen
Produktionsanlage mit HMI-Dashboard.

## Projektziel

Simulation einer automatisierten Fertigungsanlage
mit Förderband, Sensorik, Qualitätskontrolle,
Sortierung und Anlagenüberwachung.

## Funktionen

- Interaktive HMI-Bedienoberfläche
- Visualisierung des Förderbands
- Einstellbare Fördergeschwindigkeit
- Simulierte Produkterkennung durch Sensoren
- Automatische Qualitätskontrolle und Sortierung
- Produktionsstatistik und Qualitätsrate
- Simulation von Motorstörungen
- Simulierte NOT-AUS-Funktion
- Wiederanlaufsperre bei aktiver Störung
- Ereignisprotokoll mit deutscher Zeitzone
- CSV-Datenexport
- 12 automatisierte Unit-Tests

## Technologien

- Python
- Objektorientierte Programmierung (OOP)
- Streamlit
- Pandas
- Plotly
- Unittest und Mocking
- Git und GitHub

## Projektstruktur

| Datei | Beschreibung |
|---|---|
| main.py | Steuerungslogik |
| app.py | HMI-Dashboard |
| test_main.py | Automatisierte Tests |
| requirements.txt | Python-Abhängigkeiten |

## Installation

```bash
pip install -r requirements.txt
```

## Anwendung starten

```bash
streamlit run app.py
```

## Tests ausführen

```bash
python -m unittest -v
```

## Testergebnisse

12 von 12 Unit-Tests erfolgreich bestanden.

## Lernziele

- Industrielle Automatisierung
- Sensorik und Steuerungslogik
- Anlagenüberwachung
- Fehlerbehandlung
- Qualitätsmanagement
- Softwareentwicklung und Testing

## Hinweis

Dieses Projekt ist ein Lernprojekt im Bereich
Mechatronik und Automatisierung.

Alle Produktionsdaten, Sensoren und Störungen
werden simuliert.

Die Anwendung ist nicht für die Steuerung realer
Maschinen oder sicherheitskritischer Anlagen geeignet.

## Autor

Mahmud Ibrahim

## Portfolio

[Weitere Lernprojekte / More learning projects](https://github.com/mahmud-ibrahim-tech)

## Online-Demo

[Streamlit-Anwendung öffnen](https://mahmud-industrial-automation.streamlit.app) (Kostenloser Dienst; die Anwendung kann bei Inaktivität pausieren.)
