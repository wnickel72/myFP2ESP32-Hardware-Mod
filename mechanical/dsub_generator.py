#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import ezdxf
import math

def create_dsub9_socket_front(filename="d_sub9_buchse_front.dxf"):
    doc = ezdxf.new(dxfversion='AC1015')
    doc.header['$INSUNITS'] = 4  # Einheiten explizit auf Millimeter setzen
    msp = doc.modelspace()

    # Layer definieren
    doc.layers.add('GEHAEUSE', color=7)   # Weiß
    doc.layers.add('PINS', color=4)       # Cyan
    doc.layers.add('TEXT', color=3)       # Grün

    # Normgerechte Maße für das DE-9 Steckgesicht (in mm)
    height = 8.36
    w_top = 19.32  
    angle_deg = 10.0
    delta_x = height * math.tan(math.radians(angle_deg))
    w_bot = w_top - (2 * delta_x)

    half_top = w_top / 2.0
    half_bot = w_bot / 2.0
    h_half = height / 2.0

    # Gehäuse-Trapez (scharfe Ecken zum manuellen Abrunden in LibreCAD)
    p1 = (-half_top, h_half)   # Oben links
    p2 = (half_top, h_half)    # Oben rechts
    p3 = (half_bot, -h_half)   # Unten rechts
    p4 = (-half_bot, -h_half)  # Unten links

    housing_points = [p1, p2, p3, p4, p1]
    msp.add_lwpolyline(housing_points, dxfattribs={'layer': 'GEHAEUSE'})

    # Pins einzeichnen & Nummerieren
    pitch = 2.74
    row_spacing = 2.84
    top_y = h_half - 2.2
    bot_y = top_y - row_spacing
    pin_radius = 0.5

    # Obere Reihe (Buchse: Pin 1 liegt rechts -> 5 bis 1)
    start_x_top = -2.0 * pitch
    for i in range(5):
        cx = start_x_top + (i * pitch)
        cy = top_y
        pin_num = 5 - i  
        
        # Pin-Kreis
        msp.add_circle((cx, cy), pin_radius, dxfattribs={'layer': 'PINS'})
        
        # Markierung für Pin 1 (Viereck)
        if pin_num == 1:
            sq_r = 0.75
            sq_points = [
                (cx - sq_r, cy - sq_r),
                (cx + sq_r, cy - sq_r),
                (cx + sq_r, cy + sq_r),
                (cx - sq_r, cy + sq_r),
                (cx - sq_r, cy - sq_r)
            ]
            msp.add_lwpolyline(sq_points, dxfattribs={'layer': 'PINS'})

        # Text
        msp.add_text(
            str(pin_num),
            dxfattribs={'layer': 'TEXT', 'height': 0.8}
        ).set_placement((cx - 0.3, cy + 0.8))

    # Untere Reihe (Buchse: 9 bis 6)
    start_x_bot = -1.5 * pitch
    for i in range(4):
        cx = start_x_bot + (i * pitch)
        cy = bot_y
        pin_num = 9 - i  
        
        msp.add_circle((cx, cy), pin_radius, dxfattribs={'layer': 'PINS'})
        msp.add_text(
            str(pin_num),
            dxfattribs={'layer': 'TEXT', 'height': 0.8}
        ).set_placement((cx - 0.3, cy - 1.6))

    # WICHTIG: lowercase 'saveas' für ezdxf!
    doc.saveas(filename)
    print(f"DXF-Datei '{filename}' erfolgreich erstellt!")

if __name__ == "__main__":
    create_dsub9_socket_front()
