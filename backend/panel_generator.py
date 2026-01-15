def generate_panels(config):
    W, H, D = config["external_mm"]
    T = config["material_thickness_mm"]
    down_firing = config["configuration"] == "down_firing"
    double_front = config.get("double_front", False)

    panels = []

    panels.append({"name":"Lateral","qty":2,"x":H,"y":D,"thickness":T})
    panels.append({"name":"Tapa superior","qty":1,"x":W-2*T,"y":D,"thickness":T})
    panels.append({"name":"Base","qty":1,"x":W-2*T,"y":D,"thickness":T})

    if down_firing:
        panels.append({"name":"Base inferior (doble)","qty":1,"x":W-2*T,"y":D,"thickness":T})

    panels.append({"name":"Frente","qty":1,"x":W-2*T,"y":H-2*T,"thickness":T})

    if double_front:
        panels.append({"name":"Frente (doble)","qty":1,"x":W-2*T,"y":H-2*T,"thickness":T})

    panels.append({"name":"Trasera","qty":1,"x":W-2*T,"y":H-2*T,"thickness":T})

    return panels