# myFP2ESP32 Hardware-Mod (Maksutov-Teleskop)

Dieses Repository dokumentiert meinen eigenen Hardware-Nachbau eines motorisierten Fokussierers für mein Maksutov-Teleskop. Als technische Basis und Vorlage diente das Open-Source-Projekt **myFocuserPro2ESP32 (myFP2ESP32)** von Robert Brown.

## Hintergrund & Konzept

Für die Astrofotografie an meinem Maksutov-Teleskop benötigte ich eine zuverlässige, spielfreie Fokuslösung, die den Drehknopf am Teleskop präzise über einen Schrittmotor ansteuert und sich nahtlos in mein Setup (inklusive KStars/EKOS) integriert. Anstatt das Original-Layout unverändert zu übernehmen, habe ich eine eigene Platine sowie eine passende mechanische Halterung für den Schrittmotor entworfen und gefertigt.

Auf Software-Seite wird die originale **myFP2ESP32-Firmware 1:1 ohne Änderungen** eingesetzt, sodass die volle Kompatibilität zu INDI/EKOS und ASCOM erhalten bleibt.

---

## Features & Änderungen am Platinenlayout

Die Schaltung basiert auf einem **ESP32-Entwicklungsboard** und wurde gegenüber dem Original um folgende Hardware-Funktionen erweitert:

* **12 V Eingang & Schutzschaltungen:** Ausgelegt für den mobilen Betrieb an einer 12 V Autobatterie, abgesichert gegen Verpolung mittels **MOSFET** sowie gegen Überlastung durch eine **Sicherung**.
* **Integrierte 5,1 V Versorgung (LM2596-Adj):** Ein einstellbarer Step-Down-Regler stellt stabile **5,1 V** bereit. Damit lässt sich ein Raspberry Pi direkt von der Platine aus versorgen – inklusive ausreichend Leistungsreserve für stromhungrige Verbraucher wie Astro-Kameras. Der Abgriff erfolgt wahlweise über Klemmschrauben oder eine dedizierte USB-A-Buchse.
* **Mechanisch entlasteter USB-Datenanschluss:** Um die empfindliche USB-Buchse direkt auf dem ESP32-Dev-Board mechanisch zu schonen, erfolgt die Datenverbindung zum Steuerrechner indirekt über eine gestackte Doppel-USB-A-Buchse auf der Hauptplatine (ein Port führt per kurzem Patchkabel zum ESP32, der andere zum Rechner). Alternativ lassen sich diese Ports per Jumper als reine Ladeports konfigurieren.
* **Flexible Schrittmotor-Ansteuerung:** Der Motor kann wahlweise direkt über ein **TMC2209-Modul** (Anschluss via D-Sub9-Buchse) oder über eine **externe industrielle Schrittmotor-Endstufe** (Anschluss via Klemmleiste mit 5 V Logikpegel über einen **74HCT125**-Pegelwandler) betrieben werden. *(Hinweis: Ein paralleler Betrieb beider Varianten ist nicht vorgesehen.)*
* **Erweiterungs-Header:** Nicht genutzte GPIO-Pins des ESP32 sind für spätere Erweiterungen auf die Stiftleisten **J21, J22 und J23** herausgeführt.
* **EMV-Schirmungskonzept:** Über Lötbrücken (Solder-Jumper) lassen sich die Metallgehäuse der USB- und D-Sub9-Buchsen sowie die Eck-Befestigungspunkte der Platine bei Bedarf gezielt an die Schirmung anbinden.

---

## Jumper-Konfiguration & Inbetriebnahme

### Spannungsversorgung & Firmware-Flashen
* **5V-Bridge:** Trennt die 5,1 V Ausgangsspannung des LM2596-Reglers vom Rest der Platine.
* **3.3V-Bridge:** Trennt alle Verbraucher, die vom ESP32-Entwicklungsboard gespeist werden.
* **Wichtig beim Flashen neuer Firmware:** Beim Aufspielen von Firmware über USB darf das ESP32-Board ausschließlich über den USB-Port versorgt werden. **Beide Brücken (5V-Bridge und 3.3V-Bridge) müssen dabei zwingend geöffnet sein.**

### Motorauswahl (HCT-Bridge)
* **Betrieb mit TMC2209-Modul:** Die **HCT-Bridge** (Versorgung des Pegelwandlers 74HCT125) muss **geöffnet** sein, um den ESP32 nicht unnötig zu belasten.
* **Betrieb mit externer Endstufe (STEP / DIR / ENABLE auf 5 V):** Die **HCT-Bridge** wird **geschlossen** und das TMC2209-Modul muss aus dem Sockel abgezogen werden.

### USB-Lade- & Port-Konfiguration
* **Einfacher USB-Port (reine Spannungsversorgung):** Über einen Solder-Jumper lassen sich `D+` und `D-` brücken, damit angeschlossene Geräte (z. B. Smartphones) einen höheren Ladestrom anfordern können. Da dieser Port nur zur Stromversorgung dient, kann die Brücke bedenkenlos geschlossen werden.
* **Gestackter Doppel-USB-Port (`J17` & `J18`):**
  * *Datenbetrieb (Standard für ESP32):* **`J17` und `J18` unbedingt offen lassen**, um Rückströme vom LM2596 in Richtung Rechner/ESP32 zu verhindern.
  * *Reiner Ladebetrieb:* **`J17` schließen** (schaltet die LM2596-Spannung auf die Ports) und bei Bedarf **`J18` schließen** (`D+`/`D-`-Brücke für Schnellladung).

---

## Pinbelegung D-Sub9-Buchse (Schrittmotor)

Um den Leiterwiderstand gering zu halten, wird jede Motorwicklung über ein doppeltes Aderpaar geführt. Die Schirmung bzw. Masse (`GND`) am Steckergehäuse lässt sich über den Solder-Jumper **J10** zuschalten.

| Motorsignal | D-Sub9 Pin(s) | Hinweis |
| :--- | :--- | :--- |
| **A1** | Pin 1, 2 | Aderpaar Wicklung A |
| **B1** | Pin 3, 4 | Aderpaar Wicklung B |
| **A2** | Pin 6, 7 | Aderpaar Wicklung A |
| **B2** | Pin 8, 9 | Aderpaar Wicklung B |
| **GND / Schirm** | Pin 5, Gehäuse | Konfigurierbar über Solder-Jumper `J10` |

---

## Repository-Struktur

* `pcb/` – Schaltpläne, Platinen-Layouts und Fertigungsdaten der modifizierten Platine
* `mechanical/` – CAD-Zeichnungen (DXF) und Bohrschablonen für die Schrittmotor-Halterung am Maksutov
* `images/` – Fotos vom Aufbau der Platine und der montierten Mechanik *(folgen)*

## Danksagung & Basisprojekt

Die Firmware sowie das ursprüngliche Schaltungskonzept stammen aus dem Projekt [myFocuserPro2ESP32](https://sourceforge.net/projects/myfocuserpro2-esp32/) von Robert Brown. Dieses Repository enthält ausschließlich meine eigenen Hardware-Modifikationen und mechanischen Konstruktionen[cite: 1].
