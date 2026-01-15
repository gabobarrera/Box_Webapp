from pydantic import BaseModel

class CajonConfig(BaseModel):
    net_volume_l: float
    driver_displacement_l: float
    bracing_displacement_l: float
    material_thickness_mm: int
    configuration: str
    double_front: bool = False