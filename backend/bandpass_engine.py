# bandpass_engine.py

def bandpass_volumes(sealed_ideal_l, order):
    if order == 4:
        return {
            "rear_l": round(sealed_ideal_l * 0.6, 1),
            "front_l": round(sealed_ideal_l * 1.2,