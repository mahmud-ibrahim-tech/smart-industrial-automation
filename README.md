<p align="center"><img src="https://raw.githubusercontent.com/mahmud-ibrahim-tech/mahmud-ibrahim-tech/main/docs/logo.webp" alt="Mahmud Ibrahim" width="72"></p>

# Smart Industrial Automation

**Wie kann eine Produktionsanlage Produkte erkennen, prüfen, sortieren und auf Störungen reagieren?**

Eine interaktive Lernsimulation einer Fertigungsanlage mit Förderband, Sensorik und HMI.

[**Interaktive Demo öffnen**](https://mahmud-industrial-automation.streamlit.app/) · [Tests & GitHub Actions](https://github.com/mahmud-ibrahim-tech/smart-industrial-automation/actions) · [Technikportfolio](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/)

## Einblick in die Live-Demo

![Screenshot der tatsächlichen Lernsimulation](docs/preview.webp)

*Aufnahme der laufenden Lernanwendung im Dezember 2026, vor Aktualisierung des Logos. Alle Werte sind simuliert.*

[![Automatisierte Tests](https://github.com/mahmud-ibrahim-tech/smart-industrial-automation/actions/workflows/portfolio-tests.yml/badge.svg)](https://github.com/mahmud-ibrahim-tech/smart-industrial-automation/actions/workflows/portfolio-tests.yml)

## So funktioniert das Modell

```mermaid
flowchart LR
  A["Förderband / Produkte"] --> B["Simulierte Sensorik"]
  B --> C["Steuerungslogik"]
  C --> D["Qualitätsprüfung"]
  D --> E["Sortierung"]
  C --> F["HMI und Ereignisse"]
  G["Störung / Not-Aus"] --> C
```

*Vereinfachtes Funktionsmodell, keine industrielle Schaltungs- oder Sicherheitsdokumentation.*

## Selbst ausprobieren

Fördergeschwindigkeit verändern, eine Motorstörung auslösen und das Verhalten beim Neustart beobachten. Anschließend die Ereignisse und die Qualitätsstatistik prüfen.

**Fragen zum Weiterlernen:** Warum sollte eine Anlage nach einem Not-Aus nicht unkontrolliert anlaufen? Welche zusätzlichen Schutzmechanismen braucht eine reale Anlage?

---

## Technische Dokumentation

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

## Mahmud Ibrahim — Engineering Portfolio

[Interactive Mahmud Ibrahim portfolio](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/) · [LinkedIn](https://www.linkedin.com/in/mahmud-ibrahim-tech/)

Explore all five independent learning simulations and interactive challenges in one place.

## Portfolio

[Weitere Lernprojekte / More learning projects](https://github.com/mahmud-ibrahim-tech)

## Online-Demo

[Streamlit-Anwendung öffnen](https://mahmud-industrial-automation.streamlit.app) (Kostenloser Dienst; die Anwendung kann bei Inaktivität pausieren.)


## Herkunft, Rechte und Datenschutz

[Quellen- und Rechtehinweise](SOURCE_PROVENANCE.md) · [Drittanbieter-Lizenzen](THIRD_PARTY_NOTICES.md) · [Nutzungs- und Datenschutzhinweise](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/privacy.html). Lernprojekt mit KI-Unterstützung; keine industrielle Zertifizierung oder geschäftliche Zugehörigkeit.
