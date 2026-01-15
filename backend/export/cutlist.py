def generate_cutlist(panels):
    cutlist = {}
    for p in panels:
        key = (p["x"], p["y"], p["thickness"])
        if key not in cutlist:
            cutlist[key] = {
                "x": p["x"],
                "y": p["y"],
                "thickness": p["thickness"],
                "qty": p["qty"],
                "names": [p["name"]]
            }
        else:
            cutlist[key]["qty"] += p["qty"]
            cutlist[key]["names"].append(p["name"])

    result = list(cutlist.values())
    result.sort(key=lambda p: (p["x"] * p["y"]), reverse=True)
    return result