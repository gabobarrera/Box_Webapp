from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi import FastAPI
from fastapi.responses import FileResponse
from models import CajonConfig
from volume_engine import volume_engine
from panel_generator import generate_panels
from export.cutlist import generate_cutlist
from export.pdf_export import export_pdf
from export.dxf_export import export_dxf
import uuid
import os

from bracing import generate_bracing
from project_manager import save_project
from presets import DRIVER_PRESETS
from material_presets import MATERIAL_PRESETS
@app.post("/render/plan2d")
def render_plan2d(config: CajonConfig):
    volume = volume_engine(config.dict())
    panels = generate_panels({...})

    output = "static/generated/plan_2d.png"
    render_plan_2d(panels, output)

    return {"image": "/static/generated/plan_2d.png"}

@app.get("/presets/materials")
def get_material_presets():
    return MATERIAL_PRESETS
@app.get("/presets/drivers")
def get_driver_presets():
    return DRIVER_PRESETS
    
@app.post("/export/project")
def export_project(config: CajonConfig):
    cfg = config.dict()
    volume = volume_engine(cfg)

    panels = generate_panels({
        "external_mm": volume["external_mm"],
        "material_thickness_mm": cfg["material_thickness_mm"],
        "configuration": cfg["configuration"],
        "double_front": cfg["double_front"]
    })

    cutlist = generate_cutlist(panels)

    bracing = None
    if volume["gross_volume_l"] >= 12:
        bracing = generate_bracing(
            volume["internal_mm"],
            cfg["material_thickness_mm"]
        )

    project_dir = save_project(
        base_path="projects",
        config=cfg,
        volume=volume,
        panels=panels,
        cutlist=cutlist,
        bracing=bracing
    )

    # Exportar archivos dentro del proyecto
    export_pdf(project_dir / "cajon_tecnico.pdf", volume, panels, cutlist)
    export_dxf(project_dir / "cajon_paneles.dxf", panels, bracing)

    return {
        "status": "ok",
        "project_path": str(project_dir)
    }
@app.post("/export/dxf")
def export_dxf_endpoint(config: CajonConfig):
    volume_data = volume_engine(config.dict())

    panels = generate_panels({
        "external_mm": volume_data["external_mm"],
        "material_thickness_mm": config.material_thickness_mm,
        "configuration": config.configuration,
        "double_front": config.double_front
    })

    bracing = None
    if volume_data["gross_volume_l"] >= 12:
        bracing = generate_bracing(
            volume_data["internal_mm"],
            config.material_thickness_mm
        )

    filename = f"/tmp/cajon.dxf"
    export_dxf(filename, panels, bracing)

    return FileResponse(filename, filename="cajon_paneles_con_refuerzo.dxf")

app = FastAPI(title="Cajón Designer V1")
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
def frontend():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/design")
def design_cajon(config: CajonConfig):
    volume_data = volume_engine(config.dict())

    panels = generate_panels({
        "external_mm": volume_data["external_mm"],
        "material_thickness_mm": config.material_thickness_mm,
        "configuration": config.configuration,
        "double_front": config.double_front
    })

    cutlist = generate_cutlist(panels)

    return {
        "volume": volume_data,
        "panels": panels,
        "cutlist": cutlist
    }

@app.post("/export/pdf")
def export_pdf_endpoint(config: CajonConfig):
    volume_data = volume_engine(config.dict())
    panels = generate_panels({
        "external_mm": volume_data["external_mm"],
        "material_thickness_mm": config.material_thickness_mm,
        "configuration": config.configuration,
        "double_front": config.double_front
    })
    cutlist = generate_cutlist(panels)

    filename = f"/mnt/data/cajon_{uuid.uuid4().hex}.pdf"
    export_pdf(filename, volume_data, panels, cutlist)
    return FileResponse(filename, media_type="application/pdf", filename="cajon_tecnico.pdf")

@app.post("/export/dxf")
def export_dxf_endpoint(config: CajonConfig):
    volume_data = volume_engine(config.dict())
    panels = generate_panels({
        "external_mm": volume_data["external_mm"],
        "material_thickness_mm": config.material_thickness_mm,
        "configuration": config.configuration,
        "double_front": config.double_front
    })

    filename = f"/mnt/data/cajon_{uuid.uuid4().hex}.dxf"
    export_dxf(filename, panels)
    return FileResponse(filename, media_type="application/dxf", filename="cajon_paneles.dxf")
    return {
    "gross_volume_l": round(gross_l, 2),
    "internal_mm": internal,
    "external_mm": external
    material = MATERIAL_PRESETS[cfg["material_id"]]

if volume["gross_volume_l"] >= material["rules"]["force_bracing_l"]:
    bracing = generate_bracing(...)

if cfg["configuration"] == "down_firing" and material["rules"]["down_firing_double_base"]:
    double_base = True
}