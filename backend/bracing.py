# bracing.py

def generate_bracing(internal_mm, thickness_mm):
    W, H, _ = internal_mm

    frame = 50  # mm

    return {
        "name": "Refuerzo ventana",
        "outer": (W, H),
        "inner": (W - 2*frame, H - 2*frame),
        "thickness": thickness_mm
    }