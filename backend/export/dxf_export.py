
import ezdxf

def export_dxf(filename, panels):
    doc = ezdxf.new(dxfversion="R2010")
    msp = doc.modelspace()

    x_offset = 0
    y_offset = 0
    margin = 10  # mm between panels

    for panel in panels:
        for _ in range(panel["qty"]):
            x1, y1 = x_offset, y_offset
            x2, y2 = x_offset + panel["x"], y_offset + panel["y"]

            msp.add_lwpolyline([
                (x1, y1),
                (x2, y1),
                (x2, y2),
                (x1, y2),
                (x1, y1)
            ])

            msp.add_text(
                f'{panel["name"]} {panel["x"]}x{panel["y"]}',
                dxfattribs={
                    "height": 8,
                    "insert": (x1 + 5, y1 + 5)
                }
            )

            x_offset += panel["x"] + margin

        y_offset += panel["y"] + margin
        x_offset = 0

    doc.saveas(filename)
