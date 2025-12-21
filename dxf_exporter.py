import ezdxf
from ezdxf import units
import math
from io import StringIO


def export_to_dxf(component, params, part_name):
    # ================= DOCUMENT =================
    doc = ezdxf.new("R2018", setup=True)
    doc.units = units.MM
    msp = doc.modelspace()

    # ================= LAYERS =================
    layers = {
        "OUTLINE": {"color": 7},
        "HIDDEN": {"color": 8, "linetype": "DASHED"},
        "CENTER": {"color": 2, "linetype": "CENTER"},
        "DIM": {"color": 1},
        "TEXT": {"color": 3},
    }

    for name, attribs in layers.items():
        if name not in doc.layers:
            doc.layers.new(name, dxfattribs=attribs)

    # ================= DIM STYLE =================
    if "MECH" not in doc.dimstyles:
        d = doc.dimstyles.new("MECH")
        d.dxf.dimtxt = 2.5
        d.dxf.dimasz = 2.5
        d.dxf.dimexe = 1.25
        d.dxf.dimexo = 1.25

    # ================= VIEW OFFSETS =================
    TOP = (0, 0)
    FRONT = (90, 0)
    SIDE = (180, 0)

    # =========================================================
    # HELICAL GEAR
    # =========================================================
    if component == "Helical Gear":
        module = params["module"]
        teeth = params["teeth"]
        fw = params["face_width"]
        beta = params["helix_angle"]

        r = (module * teeth) / 2
        bore = r * 0.4

        # ---------- TOP VIEW ----------
        msp.add_circle(TOP, r, dxfattribs={"layer": "OUTLINE"})
        msp.add_circle(TOP, bore, dxfattribs={"layer": "HIDDEN"})

        msp.add_line((-r, 0), (r, 0), dxfattribs={"layer": "CENTER"})
        msp.add_line((0, -r), (0, r), dxfattribs={"layer": "CENTER"})

        msp.add_diameter_dim(
            center=TOP,
            mpoint=(r, 0),
            dimstyle="MECH",
            dxfattribs={"layer": "DIM"},
        )

        msp.add_text(
            f"β = {beta}°",
            dxfattribs={"height": 2.5, "layer": "TEXT"},
        ).set_placement((r * 0.65, -r * 0.65))

        # ---------- FRONT VIEW ----------
        x, y = FRONT
        msp.add_lwpolyline(
            [(x - r, y), (x + r, y), (x + r, y + fw), (x - r, y + fw), (x - r, y)],
            dxfattribs={"layer": "OUTLINE"},
        )

        msp.add_lwpolyline(
            [(x - bore, y), (x + bore, y), (x + bore, y + fw),
             (x - bore, y + fw), (x - bore, y)],
            dxfattribs={"layer": "HIDDEN"},
        )

        msp.add_line((x, y), (x, y + fw), dxfattribs={"layer": "CENTER"})

        msp.add_linear_dim(
            base=(x + r + 8, y),
            p1=(x + r, y),
            p2=(x + r, y + fw),
            dimstyle="MECH",
            dxfattribs={"layer": "DIM"},
        )

        # ---------- SIDE VIEW ----------
        xs, ys = SIDE
        msp.add_lwpolyline(
            [(xs, ys - r), (xs + fw, ys - r), (xs + fw, ys + r),
             (xs, ys + r), (xs, ys - r)],
            dxfattribs={"layer": "OUTLINE"},
        )

    # =========================================================
    # BEVEL GEAR
    # =========================================================
    elif component == "Bevel Gear":
        module = params["module"]
        teeth = params["teeth"]
        delta = params["cone_angle"]

        r = (module * teeth) / 2
        h = r * math.tan(math.radians(delta))

        msp.add_circle(TOP, r, dxfattribs={"layer": "OUTLINE"})
        msp.add_line((-r, 0), (r, 0), dxfattribs={"layer": "CENTER"})
        msp.add_line((0, -r), (0, r), dxfattribs={"layer": "CENTER"})

        msp.add_diameter_dim(
            center=TOP,
            mpoint=(r, 0),
            dimstyle="MECH",
            dxfattribs={"layer": "DIM"},
        )

        x, y = FRONT
        msp.add_lwpolyline(
            [(x - r, y), (x, y + h), (x + r, y), (x - r, y)],
            dxfattribs={"layer": "OUTLINE"},
        )

        msp.add_text(
            f"δ = {delta}°",
            dxfattribs={"height": 2.5, "layer": "TEXT"},
        ).set_placement((x, y + h * 0.6))

        xs, ys = SIDE
        msp.add_lwpolyline(
            [(xs, ys - r), (xs + h, ys), (xs, ys + r), (xs, ys - r)],
            dxfattribs={"layer": "OUTLINE"},
        )

    # =========================================================
    # WORM WHEEL
    # =========================================================
    elif component == "Worm Wheel":
        d = params["diameter"]
        fw = params["face_width"]

        r = d / 2
        bore = r * 0.4

        msp.add_circle(TOP, r, dxfattribs={"layer": "OUTLINE"})
        msp.add_circle(TOP, bore, dxfattribs={"layer": "HIDDEN"})

        msp.add_line((-r, 0), (r, 0), dxfattribs={"layer": "CENTER"})
        msp.add_line((0, -r), (0, r), dxfattribs={"layer": "CENTER"})

        msp.add_diameter_dim(
            center=TOP,
            mpoint=(r, 0),
            dimstyle="MECH",
            dxfattribs={"layer": "DIM"},
        )

        x, y = FRONT
        msp.add_lwpolyline(
            [(x - r, y), (x + r, y), (x + r, y + fw),
             (x - r, y + fw), (x - r, y)],
            dxfattribs={"layer": "OUTLINE"},
        )

        msp.add_lwpolyline(
            [(x - bore, y), (x + bore, y), (x + bore, y + fw),
             (x - bore, y + fw), (x - bore, y)],
            dxfattribs={"layer": "HIDDEN"},
        )

        msp.add_linear_dim(
            base=(x + r + 8, y),
            p1=(x + r, y),
            p2=(x + r, y + fw),
            dimstyle="MECH",
            dxfattribs={"layer": "DIM"},
        )

        xs, ys = SIDE
        msp.add_lwpolyline(
            [(xs, ys - r), (xs + fw, ys - r), (xs + fw, ys + r),
             (xs, ys + r), (xs, ys - r)],
            dxfattribs={"layer": "OUTLINE"},
        )

    # =========================================================
    # CASTLE NUT
    # =========================================================
    elif component == "Castle Nut":
        af = params["across_flats"]
        h = params["height"]

        r = af / math.sqrt(3)

        hex_pts = [
            (r * math.cos(i * math.pi / 3), r * math.sin(i * math.pi / 3))
            for i in range(7)
        ]
        msp.add_lwpolyline(hex_pts, dxfattribs={"layer": "OUTLINE"})

        msp.add_line((-r, 0), (r, 0), dxfattribs={"layer": "CENTER"})
        msp.add_line((0, -r), (0, r), dxfattribs={"layer": "CENTER"})

        x, y = FRONT
        msp.add_lwpolyline(
            [(x - r, y), (x + r, y), (x + r, y + h),
             (x - r, y + h), (x - r, y)],
            dxfattribs={"layer": "OUTLINE"},
        )

        msp.add_text(
            f"AF = {af} mm",
            dxfattribs={"height": 2.5, "layer": "TEXT"},
        ).set_placement((x - r, y + h + 4))

        xs, ys = SIDE
        msp.add_lwpolyline(
            [(xs, ys - r), (xs + h, ys - r), (xs + h, ys + r),
             (xs, ys + r), (xs, ys - r)],
            dxfattribs={"layer": "OUTLINE"},
        )

    # ================= EXPORT =================
    text_stream = StringIO()
    doc.write(text_stream)
    return text_stream.getvalue().encode("utf-8")
