# port_engine.py

import math
# regla base
port_width = internal_width
port_height = 35 if driver <= 8" else 45

def slot_port(volume_l, fb_hz, width_mm, height_mm):
    A = (width_mm * height_mm) / 100  # mm² → cm²
    V = volume_l
    Fb = fb_hz

    L_cm = (23562.5 * A) / (V * Fb**2) - (0.732 * math.sqrt(A))
    L_mm = round(L_cm * 10)

    port_volume_l = (width_mm * height_mm * L_mm) / 1_000_000

    return {
        "type": "slot",
        "width_mm": width_mm,
        "height_mm": height_mm,
        "length_mm": L_mm,
        "volume_l": round(port_volume_l, 2),
        "fb_hz": Fb
    }
    front_port = slot_port(
    volume_l=volumes["front_l"],
    fb_hz=config["fb_front_hz"],
    width_mm=front_internal_w,
    height_mm=35
)
rear_port = slot_port(
    volume_l=volumes["rear_l"],
    fb_hz=config["fb_rear_hz"],
    width_mm=rear_internal_w,
    height_mm=35
)