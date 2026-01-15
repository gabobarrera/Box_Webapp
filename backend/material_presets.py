# material_presets.py

MATERIAL_PRESETS = {
    "MDF": {
        "name": "MDF",
        "density": 730,
        "thickness_mm": [12, 15, 18],
        "default_thickness_mm": 15,
        "rules": {
            "force_bracing_l": 12,
            "down_firing_double_base": True
        }
    },
    "TRIPLAY": {
        "name": "Triplay",
        "density": 600,
        "thickness_mm": [12, 15],
        "default_thickness_mm": 12,
        "rules": {
            "force_bracing_l": 15,
            "down_firing_double_base": False
        }
    },
    "FIBERGLASS": {
        "name": "Fibra de vidrio",
        "density": 1850,
        "thickness_mm": [6, 8, 10],
        "default_thickness_mm": 8,
        "rules": {
            "force_bracing_l": 20,
            "down_firing_double_base": False
        }
    }
}