from math import pow

def liters_to_mm3(liters):
    return liters * 1_000_000

def calculate_gross_volume(net_l, driver_l, bracing_l):
    return net_l + driver_l + bracing_l

def calculate_internal_dimensions(gross_volume_l, ratio=(1.0, 1.0, 0.9)):
    v_mm3 = liters_to_mm3(gross_volume_l)
    r_w, r_h, r_d = ratio
    k = pow(v_mm3 / (r_w * r_h * r_d), 1/3)
    return round(r_w * k), round(r_h * k), round(r_d * k)

def apply_material_thickness(internal_dims, thickness_mm, double_base=False, double_front=False):
    w_i, h_i, d_i = internal_dims
    w_e = w_i + thickness_mm * 2
    h_e = h_i + thickness_mm * 2
    d_e = d_i + thickness_mm * 2
    if double_base:
        h_e += thickness_mm
    if double_front:
        d_e += thickness_mm
    return w_e, h_e, d_e

def volume_engine(config):
    gross_l = calculate_gross_volume(
        config["net_volume_l"],
        config["driver_displacement_l"],
        config["bracing_displacement_l"]
    )
    internal = calculate_internal_dimensions(gross_l)
    external = apply_material_thickness(
        internal,
        config["material_thickness_mm"],
        config["configuration"] == "down_firing",
        config.get("double_front", False)
    )
    return {
        "gross_volume_l": round(gross_l, 2),
        "internal_mm": internal,
        "external_mm": external
    }
    if box_type == "bass_reflex":
    port = slot_port(
        volume_l=config["net_volume_l"],
        fb_hz=config["fb_hz"],
        width_mm=internal_mm[0],
        height_mm=35
    )

    gross_volume_l += port["volume_l"]
