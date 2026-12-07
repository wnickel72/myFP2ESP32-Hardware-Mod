# myFP2ESP32 Hardware-Mod (Maksutov-Teleskop)

Dieses Repository dokumentiert meinen eigenen Hardware-Nachbau eines motorisierten Fokussierers für mein Maksutov-Teleskop. Als technische Basis und Vorlage diente das hervorragende Open-Source-Projekt **myFocuserPro2ESP32 (myFP2ESP32)** von Robert Brown.

## Hintergrund & Konzept

Für die Astrofotografie an meinem Maksutov-Teleskop benötigte ich eine zuverlässige, spielfreie Fokuslösung, die sich nahtlos in mein bestehendes Setup integrieren lässt. Anstatt das Original-Layout unverändert zu übernehmen, habe ich eine eigene Platine sowie eine passende mechanische Halterung für den Schrittmotor entworfen und gefertigt. 

Auf Software-Seite wird die originale **myFP2ESP32-Firmware 1:1 ohne Änderungen** eingesetzt, sodass die volle Kompatibilität zu INDI/EKOS und ASCOM erhalten bleibt.

## Wesentliche Änderungen am Platinenlayout

Um die Verkabelung am Teleskop im Feldeinsatz so kompakt und störungsfrei wie möglich zu halten, wurde das Platinenlayout gegenüber dem Original an folgenden Stellen angepasst:

* **Integrierte 5,1 V Stromversorgung für den Raspberry Pi:** Da das gesamte Setup im mobilen Einsatz über eine 12 V Autobatterie gespeist wird, verfügt die Platine über einen entsprechend dimensionierten Step-Down-Spannungswandler. Dieser stellt stabile **5,1 V** bereit, um einen Raspberry Pi (z. B. für KStars/EKOS) direkt und ohne separates Netzteil von der Fokussierer-Platine aus zuverlässig mit Energie zu versorgen.

## Repository-Struktur

* `pcb/` – Schaltpläne, Platinen-Layouts und Fertigungsdaten der modifizierten Platine
* `mechanical/` – CAD-Zeichnungen (DXF) und Bohrschablonen für die Schrittmotor-Halterung am Maksutov
* `images/` – Fotos vom Aufbau der Platine und der montierten Mechanik *(folgen)*

## Danksagung & Basisprojekt

Die Firmware sowie das ursprüngliche Schaltungskonzept stammen aus dem Projekt [myFocuserPro2ESP32](https://sourceforge.net/projects/myfocuserpro2-esp32/) von Robert Brown. Dieses Repository enthält ausschließlich meine eigenen Hardware-Modifikationen und mechanischen Konstruktionen.
