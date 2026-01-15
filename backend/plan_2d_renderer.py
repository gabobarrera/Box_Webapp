# plan_2d_renderer.py

import matplotlib.pyplot as plt

def render_plan_2d(panels, output_png):
    fig, ax = plt.subplots()
    x = 0
    y = 0
    margin = 20

    for p in panels:
        for _ in range(p["qty"]):
            rect = plt.Rectangle(
                (x, y),
                p["x"],
                p["y"],
                fill=False
            )
            ax.add_patch(rect)
            ax.text(
                x + 5,
                y + 5,
                f'{p["name"]}\\n{p["x"]}×{p["y"]}',
                fontsize=8
            )
            x += p["x"] + margin
        y += p["y"] + margin
        x = 0

    ax.set_aspect("equal")
    ax.axis("off")
    plt.savefig(output_png, dpi=200, bbox_inches="tight")
    plt.close()