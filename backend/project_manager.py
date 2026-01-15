# project_manager.py

import json
from pathlib import Path
from datetime import datetime

def save_project(base_path, config, volume, panels, cutlist, bracing):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    project_dir = Path(base_path) / f"cajon_{timestamp}"
    project_dir.mkdir(parents=True, exist_ok=True)

    project_data = {
        "meta": {
            "created_at": timestamp
        },
        "input": config,
        "output": volume,
        "panels": panels,
        "cutlist": cutlist,
        "bracing": bracing
    }

    with open(project_dir / "project.json", "w") as f:
        json.dump(project_data, f, indent=2)

    return project_dir